"""Taxis amarillos de Nueva York: recogidas por zona y hora.

Correcciones tras la revisión de Codex y Claude:
  · panel completo zona-hora con ceros explícitos (antes, las horas sin viajes no existían y
    ``shift(168)`` era «la fila anterior observada», no la hora de la semana pasada).
  · evaluación en tres cortes temporales con ventana expansiva, no un único corte.
  · error relativo a la demanda media y tiempos de entrenamiento.
  · Ridge con zona codificada en one-hot (antes, un entero ordinal).
"""

from __future__ import annotations

import json
import pathlib
import time

import numpy as np
import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.ensemble import HistGradientBoostingRegressor
from sklearn.linear_model import Ridge
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder
import xgboost as xgb

RAIZ = pathlib.Path(__file__).resolve().parent
DATOS = RAIZ / "data"
PANEL = DATOS / "panel.parquet"
RESULTADOS = DATOS / "resultados.json"
ZONAS_FUERA = {264, 265}
CORTES = ["2024-03-01", "2024-07-01", "2024-11-01"]  # prueba: los 14 días siguientes


def construir_panel() -> pd.DataFrame:
    if PANEL.exists():
        return pd.read_parquet(PANEL)
    trozos = []
    for fichero in sorted(DATOS.glob("yellow_2024-*.parquet")):
        df = pd.read_parquet(fichero, columns=["tpep_pickup_datetime", "PULocationID"])
        df["hora"] = pd.to_datetime(df["tpep_pickup_datetime"]).dt.floor("h")
        df = df[(df["hora"] >= "2024-01-01") & (df["hora"] < "2025-01-01")]
        df = df[~df["PULocationID"].isin(ZONAS_FUERA)]
        trozos.append(df.groupby(["PULocationID", "hora"]).size().rename("recogidas").reset_index())
        print(fichero.name, len(df), "viajes")
    panel = pd.concat(trozos, ignore_index=True).groupby(["PULocationID", "hora"], as_index=False)["recogidas"].sum()

    # Panel completo: todas las zonas con datos × todas las horas de 2024, con cero donde no hubo.
    zonas = sorted(panel["PULocationID"].unique())
    horas = pd.date_range("2024-01-01", "2024-12-31 23:00", freq="h")
    indice = pd.MultiIndex.from_product([zonas, horas], names=["PULocationID", "hora"])
    panel = panel.set_index(["PULocationID", "hora"]).reindex(indice, fill_value=0).reset_index()
    panel.to_parquet(PANEL, index=False)
    return panel


def con_retardos(panel: pd.DataFrame) -> pd.DataFrame:
    panel = panel.sort_values(["PULocationID", "hora"]).copy()
    g = panel.groupby("PULocationID")["recogidas"]
    panel["lag_1h"] = g.shift(1)
    panel["lag_24h"] = g.shift(24)
    panel["lag_168h"] = g.shift(168)
    panel["media_24h"] = g.transform(lambda s: s.shift(1).rolling(24, min_periods=24).mean())
    panel["media_168h"] = g.transform(lambda s: s.shift(1).rolling(168, min_periods=168).mean())
    panel["hora_dia"] = panel["hora"].dt.hour
    panel["dia_semana"] = panel["hora"].dt.dayofweek
    panel["mes"] = panel["hora"].dt.month
    panel["es_finde"] = (panel["dia_semana"] >= 5).astype(int)
    return panel.dropna(subset=["lag_1h", "lag_24h", "lag_168h", "media_24h", "media_168h"]).copy()


NUMERICAS = ["lag_1h", "lag_24h", "lag_168h", "media_24h", "media_168h", "hora_dia", "dia_semana", "mes", "es_finde"]


def pipeline_ridge() -> Pipeline:
    pre = ColumnTransformer([
        ("num", "passthrough", NUMERICAS),
        ("zona", OneHotEncoder(handle_unknown="ignore", sparse_output=True), ["PULocationID"]),
    ])
    return Pipeline([("pre", pre), ("m", Ridge(alpha=1.0))])


def metricas(real, pred, media: float) -> dict:
    return {
        "MAE": float(mean_absolute_error(real, pred)),
        "RMSE": float(np.sqrt(mean_squared_error(real, pred))),
        "R2": float(r2_score(real, pred)),
        "MAE_relativo": float(mean_absolute_error(real, pred) / media) if media else None,
    }


def evaluar(panel: pd.DataFrame) -> dict:
    por_corte = {}
    for corte in CORTES:
        fin = pd.Timestamp(corte) + pd.Timedelta(days=14)
        train = panel[panel["hora"] < pd.Timestamp(corte)]
        test = panel[(panel["hora"] >= pd.Timestamp(corte)) & (panel["hora"] < fin)]
        X_tr, y_tr = train[NUMERICAS + ["PULocationID"]], train["recogidas"].to_numpy()
        X_te, y_te = test[NUMERICAS + ["PULocationID"]], test["recogidas"].to_numpy()
        media = float(y_te.mean())
        print(corte, "entreno", len(train), "prueba", len(test), "media", round(media, 1))

        r = {}
        r["Misma hora, semana anterior"] = metricas(y_te, test["lag_168h"].to_numpy(), media)
        r["Media 24 h anteriores"] = metricas(y_te, test["media_24h"].to_numpy(), media)
        modelos = {
            "Ridge (retardos + zona)": pipeline_ridge(),
            "HistGradientBoosting": HistGradientBoostingRegressor(max_iter=300, learning_rate=0.08, random_state=7),
            "XGBoost": xgb.XGBRegressor(n_estimators=400, learning_rate=0.06, max_depth=7, subsample=0.9,
                                        colsample_bytree=0.9, random_state=7, n_jobs=-1),
        }
        for nombre, modelo in modelos.items():
            t0 = time.perf_counter()
            modelo.fit(X_tr, y_tr)
            segundos = time.perf_counter() - t0
            pred = np.clip(modelo.predict(X_te), 0, None)
            r[nombre] = metricas(y_te, pred, media)
            r[nombre]["segundos"] = round(segundos, 1)
            if nombre == "XGBoost":
                test = test.assign(pred=pred)
        por_corte[corte] = r

    # Resumen: media y desviación entre cortes.
    resumen = {}
    for nombre in por_corte[CORTES[0]]:
        maes = [por_corte[c][nombre]["MAE"] for c in CORTES]
        rmses = [por_corte[c][nombre]["RMSE"] for c in CORTES]
        resumen[nombre] = {
            "MAE": float(np.mean(maes)),
            "MAE_desviacion": float(np.std(maes)),
            "RMSE": float(np.mean(rmses)),
            "R2": float(np.mean([por_corte[c][nombre]["R2"] for c in CORTES])),
            "MAE_relativo": float(np.mean([por_corte[c][nombre]["MAE_relativo"] for c in CORTES])),
            "segundos": por_corte[CORTES[-1]][nombre].get("segundos"),
        }

    ganador = min(resumen.items(), key=lambda kv: kv[1]["MAE"])[0]
    test_final = panel[panel["hora"] >= pd.Timestamp(CORTES[-1])][NUMERICAS]
    modelo = xgb.XGBRegressor(n_estimators=400, learning_rate=0.06, max_depth=7, subsample=0.9,
                              colsample_bytree=0.9, random_state=7, n_jobs=-1)
    train_final = panel[panel["hora"] < pd.Timestamp(CORTES[-1])]
    modelo.fit(train_final[NUMERICAS], train_final["recogidas"])
    pred_final = np.clip(modelo.predict(panel.loc[panel["hora"] >= pd.Timestamp(CORTES[-1]), NUMERICAS]), 0, None)
    ultimo = panel[panel["hora"] >= pd.Timestamp(CORTES[-1])].assign(pred=pred_final)
    por_hora = ultimo.groupby("hora_dia").apply(lambda d: float(mean_absolute_error(d["recogidas"], d["pred"])), include_groups=False).round(2)
    por_hora_volumen = ultimo.groupby("hora_dia")["recogidas"].mean().round(1)
    por_zona = ultimo.groupby("PULocationID").apply(lambda d: float(mean_absolute_error(d["recogidas"], d["pred"])), include_groups=False)

    return {
        "por_corte": por_corte,
        "resumen": resumen,
        "ganador": ganador,
        "por_hora": {int(k): float(v) for k, v in por_hora.items()},
        "volumen_por_hora": {int(k): float(v) for k, v in por_hora_volumen.items()},
        "peores_zonas": por_zona.sort_values(ascending=False).head(8).round(2).to_dict(),
        "cortes": CORTES,
        "zonas": int(panel["PULocationID"].nunique()),
        "horas": int(panel["hora"].nunique()),
        "filas_panel": int(len(panel)),
        "filas_sin_viajes": int((panel["recogidas"] == 0).sum()),
        "recogidas_totales": int(panel["recogidas"].sum()),
        "media_por_zona_hora": float(panel["recogidas"].mean()),
    }


def main() -> None:
    panel = con_retardos(construir_panel())
    print("panel", panel.shape, "zonas", panel["PULocationID"].nunique())
    datos = evaluar(panel)
    RESULTADOS.write_text(json.dumps(datos, ensure_ascii=False, indent=1, default=str), encoding="utf-8")
    for nombre, m in datos["resumen"].items():
        seg = f" · {m['segundos']} s" if m.get("segundos") else ""
        print(f"{nombre:30s} MAE {m['MAE']:6.2f} ± {m['MAE_desviacion']:.2f} · RMSE {m['RMSE']:6.2f} · rel {m['MAE_relativo']*100:.1f} %{seg}")
    print("escrito", RESULTADOS)


if __name__ == "__main__":
    main()
