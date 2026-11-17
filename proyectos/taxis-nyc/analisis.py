"""Taxis amarillos de Nueva York: ¿cuántas recogidas habrá en cada zona dentro de una hora?

Entrada: data/yellow_2024-*.parquet (TLC, 12 meses) y data/taxi_zone_lookup.csv.
Salida: data/panel.parquet (zona-hora) y data/resultados.json con la comparación de modelos.

Se procesa mes a mes para no cargar 40 millones de filas de golpe: cada fichero se agrega a
zona-hora y se guarda. El panel final es pequeño y se puede modelar.
"""

from __future__ import annotations

import json
import pathlib

import numpy as np
import pandas as pd
from sklearn.ensemble import HistGradientBoostingRegressor
from sklearn.linear_model import Ridge
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score
import xgboost as xgb

RAIZ = pathlib.Path(__file__).resolve().parent
DATOS = RAIZ / "data"
PANEL = DATOS / "panel.parquet"
RESULTADOS = DATOS / "resultados.json"

# Zonas que no son recogidas reales (aeropuertos fuera, desconocidas, sin zona).
ZONAS_FUERA = {264, 265}


def construir_panel() -> pd.DataFrame:
    if PANEL.exists():
        return pd.read_parquet(PANEL)
    trozos = []
    for fichero in sorted(DATOS.glob("yellow_2024-*.parquet")):
        df = pd.read_parquet(fichero, columns=["tpep_pickup_datetime", "PULocationID"])
        df["hora"] = pd.to_datetime(df["tpep_pickup_datetime"]).dt.floor("h")
        # Fuera del año pedido y zonas que no son ciudad.
        df = df[(df["hora"] >= "2024-01-01") & (df["hora"] < "2025-01-01")]
        df = df[~df["PULocationID"].isin(ZONAS_FUERA)]
        tabla = df.groupby(["PULocationID", "hora"]).size().rename("recogidas").reset_index()
        trozos.append(tabla)
        print(fichero.name, len(df), "viajes ·", len(tabla), "filas zona-hora")
    panel = pd.concat(trozos, ignore_index=True)
    panel = panel.groupby(["PULocationID", "hora"], as_index=False)["recogidas"].sum()
    panel.to_parquet(PANEL, index=False)
    return panel


def con_retardos(panel: pd.DataFrame) -> pd.DataFrame:
    panel = panel.sort_values(["PULocationID", "hora"]).copy()
    g = panel.groupby("PULocationID")["recogidas"]
    panel["lag_1h"] = g.shift(1)
    panel["lag_24h"] = g.shift(24)
    panel["lag_168h"] = g.shift(168)
    panel["media_24h"] = g.transform(lambda s: s.shift(1).rolling(24, min_periods=12).mean())
    panel["media_168h"] = g.transform(lambda s: s.shift(1).rolling(168, min_periods=48).mean())
    panel["hora_dia"] = panel["hora"].dt.hour
    panel["dia_semana"] = panel["hora"].dt.dayofweek
    panel["mes"] = panel["hora"].dt.month
    panel["es_finde"] = (panel["dia_semana"] >= 5).astype(int)
    panel["zona"] = panel["PULocationID"].astype("category").cat.codes
    return panel


VARIABLES = ["lag_1h", "lag_24h", "lag_168h", "media_24h", "media_168h", "hora_dia", "dia_semana",
             "mes", "es_finde", "zona"]


def evaluar(panel: pd.DataFrame) -> dict:
    panel = panel.dropna(subset=["lag_168h", "media_168h"]).copy()
    corte = panel["hora"].max() - pd.Timedelta(days=56)
    train = panel[panel["hora"] <= corte]
    test = panel[panel["hora"] > corte]
    X_tr, y_tr = train[VARIABLES], train["recogidas"].to_numpy()
    X_te, y_te = test[VARIABLES], test["recogidas"].to_numpy()
    print("entreno", len(train), "prueba", len(test), "hasta", corte)

    resultados = {}
    # Línea base 1: misma hora de la semana anterior.
    pred = test["lag_168h"].to_numpy()
    resultados["Misma hora, semana anterior"] = metricas(y_te, pred)
    # Línea base 2: media de las 24 horas anteriores.
    resultados["Media 24 h anteriores"] = metricas(y_te, test["media_24h"].fillna(test["media_168h"]).to_numpy())

    modelos = {
        "Ridge (retardos)": Ridge(alpha=1.0),
        "HistGradientBoosting": HistGradientBoostingRegressor(max_iter=400, learning_rate=0.08, random_state=7),
        "XGBoost": xgb.XGBRegressor(n_estimators=600, learning_rate=0.06, max_depth=7, subsample=0.9,
                                    colsample_bytree=0.9, random_state=7, n_jobs=-1),
    }
    for nombre, modelo in modelos.items():
        modelo.fit(X_tr, y_tr)
        pred = np.clip(modelo.predict(X_te), 0, None)
        resultados[nombre] = metricas(y_te, pred)

    # Error por hora del día del ganador (XGBoost) y por zona.
    modelo = modelos["XGBoost"]
    pred = np.clip(modelo.predict(X_te), 0, None)
    test = test.assign(pred=pred)
    por_hora = test.groupby("hora_dia").apply(lambda d: float(mean_absolute_error(d["recogidas"], d["pred"])), include_groups=False).round(2)
    por_zona = test.groupby("PULocationID").apply(lambda d: float(mean_absolute_error(d["recogidas"], d["pred"])), include_groups=False)
    top_zonas = por_zona.sort_values(ascending=False).head(8).round(2).to_dict()

    return {
        "modelos": resultados,
        "por_hora": {int(k): float(v) for k, v in por_hora.items()},
        "peores_zonas": {int(k): float(v) for k, v in top_zonas.items()},
        "filas_entreno": int(len(train)),
        "filas_prueba": int(len(test)),
        "corte": str(corte),
        "zonas": int(panel["PULocationID"].nunique()),
        "horas": int(panel["hora"].nunique()),
        "recogidas_totales": int(panel["recogidas"].sum()),
        "media_por_zona_hora": float(panel["recogidas"].mean()),
    }


def metricas(real, pred) -> dict:
    return {
        "MAE": float(mean_absolute_error(real, pred)),
        "RMSE": float(np.sqrt(mean_squared_error(real, pred))),
        "R2": float(r2_score(real, pred)),
    }


def main() -> None:
    panel = con_retardos(construir_panel())
    print("panel", panel.shape, "zonas", panel["PULocationID"].nunique())
    datos = evaluar(panel)
    RESULTADOS.write_text(json.dumps(datos, ensure_ascii=False, indent=1), encoding="utf-8")
    for nombre, m in datos["modelos"].items():
        print(f"{nombre:32s} MAE {m['MAE']:7.2f} · RMSE {m['RMSE']:7.2f} · R2 {m['R2']:.3f}")
    print("escrito", RESULTADOS)


if __name__ == "__main__":
    main()
