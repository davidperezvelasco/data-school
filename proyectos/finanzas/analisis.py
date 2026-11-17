"""Factura de la luz: ¿cuánto se ahorra de verdad moviendo el consumo?

Tres preguntas, un solo conjunto de datos (PVPC horario, primer trimestre de 2024):
  · ¿cuánto varía el precio entre horas y entre días?
  · ¿se puede anticipar el precio con el calendario? Comparación de métodos.
  · ¿qué ahorro queda si se mueve el consumo con reglas realistas, no con el mejor caso?

Resultados en data/resultados.json. Sin dependencias de red: usa el CSV descargado.
"""

from __future__ import annotations

import json
import pathlib

import numpy as np
import pandas as pd
from sklearn.ensemble import HistGradientBoostingRegressor
from sklearn.linear_model import Ridge
from sklearn.metrics import mean_absolute_error
from sklearn.model_selection import KFold
import xgboost as xgb

RAIZ = pathlib.Path(__file__).resolve().parent
DATOS = RAIZ / "data"
SALIDA = DATOS / "resultados.json"
SEMILLA = 20261117

# Consumo doméstico de referencia: 270 kWh al mes ≈ 9 kWh al día.
CONSUMO_DIA_KWH = 9.0
# Perfil horario de una vivienda (pesos relativos, no medidos): poco de madrugada, picos al
# mediodía y a la noche. Se usa para no suponer que el consumo es plano, que era el supuesto
# anterior y el que hacía que mover 2 kWh pareciera un 18 % del total.
PESOS_HORA = {0: .55, 1: .45, 2: .4, 3: .4, 4: .45, 5: .55, 6: .8, 7: 1.2, 8: 1.35, 9: 1.2,
              10: 1.0, 11: .95, 12: 1.1, 13: 1.25, 14: 1.2, 15: 1.0, 16: .95, 17: 1.05,
              18: 1.2, 19: 1.45, 20: 1.6, 21: 1.55, 22: 1.25, 23: .85}


def cargar() -> tuple[pd.DataFrame, dict]:
    df = pd.read_csv(DATOS / "precios-luz-2024.csv")
    df["fecha"] = pd.to_datetime(df["fecha"])
    df["hora"] = df["hora"].astype(int)
    df = df.sort_values(["fecha", "hora"]).reset_index(drop=True)
    df["dia_semana"] = df["fecha"].dt.dayofweek
    df["mes"] = df["fecha"].dt.month
    df["es_finde"] = (df["dia_semana"] >= 5).astype(int)
    # Horas por día: el 31 de marzo tuvo 23 por el cambio de horario.
    por_dia = df.groupby("fecha").size()
    control = {
        "filas": int(len(df)),
        "duplicados": int(df.duplicated(["fecha", "hora"]).sum()),
        "dias": int(df["fecha"].nunique()),
        "dias_de_23_horas": [str(f.date()) for f in por_dia[por_dia == 23].index],
        "precio_medio": float(df["precio_eur_mwh"].mean()),
        "precio_mediano": float(df["precio_eur_mwh"].median()),
        "precio_min": float(df["precio_eur_mwh"].min()),
        "precio_max": float(df["precio_eur_mwh"].max()),
    }
    return df, control


def perfiles(df: pd.DataFrame) -> dict:
    por_hora = df.groupby("hora")["precio_eur_mwh"].mean().round(2)
    por_hora_finde = df[df["es_finde"] == 1].groupby("hora")["precio_eur_mwh"].mean().round(2)
    por_hora_laborable = df[df["es_finde"] == 0].groupby("hora")["precio_eur_mwh"].mean().round(2)
    matriz = df.pivot_table(index="dia_semana", columns="hora", values="precio_eur_mwh", aggfunc="mean")
    return {
        "por_dia_hora": {int(d): {int(h): float(matriz.loc[d, h]) for h in matriz.columns if not pd.isna(matriz.loc[d, h])} for d in matriz.index},
        "por_hora": {int(k): float(v) for k, v in por_hora.items()},
        "por_hora_finde": {int(k): float(v) for k, v in por_hora_finde.items()},
        "por_hora_laborable": {int(k): float(v) for k, v in por_hora_laborable.items()},
        "por_mes": {int(k): float(v) for k, v in df.groupby("mes")["precio_eur_mwh"].mean().round(2).items()},
    }


def comparar_modelos(df: pd.DataFrame) -> dict:
    """Predecir el precio con el calendario: hora, día de la semana y mes. Nada de precios pasados."""
    y = df["precio_eur_mwh"].to_numpy()
    X = pd.get_dummies(df[["hora", "dia_semana", "mes"]].astype("category"), drop_first=False)
    # Corte temporal: dos meses para entrenar y el último mes para probar. Un reparto aleatorio
    # dejaría horas del mismo día en los dos lados y prometería una precisión que no existe.
    corte = df["fecha"].max() - pd.Timedelta(days=31)
    tr_idx = (df["fecha"] <= corte).to_numpy()
    te_idx = ~tr_idx
    class _Corte:
        def split(self, X, y=None, groups=None):
            yield np.where(tr_idx)[0], np.where(te_idx)[0]
    kf = _Corte()

    resultados = {}
    # Solo se mide en la prueba: las filas de entrenamiento no tienen predicción.
    tr_idx, te_idx = next(iter(kf.split(X)))
    # Referencia: media por hora del entrenamiento.
    pred = np.zeros(len(te_idx))
    media_hora = df.iloc[tr_idx].groupby("hora")["precio_eur_mwh"].mean()
    pred = df.iloc[te_idx]["hora"].map(media_hora).to_numpy()
    resultados["Media por hora"] = {"MAE": float(mean_absolute_error(y[te_idx], pred))}

    modelos = {
        "Ridge (calendario)": Ridge(alpha=1.0),
        "HistGradientBoosting": HistGradientBoostingRegressor(max_iter=200, learning_rate=0.08, random_state=SEMILLA),
        "XGBoost": xgb.XGBRegressor(n_estimators=300, learning_rate=0.06, max_depth=5, random_state=SEMILLA, n_jobs=-1),
    }
    for nombre, modelo in modelos.items():
        pred = np.zeros(len(te_idx))
        for tr, te in kf.split(X):
            modelo.fit(X.iloc[tr], y[tr])
            pred = modelo.predict(X.iloc[te])
        resultados[nombre] = {"MAE": float(mean_absolute_error(y[te_idx], pred))}
    # Cuánto explica el calendario de la variación total.
    var_total = float(np.var(y))
    resultados["varianza_precio"] = var_total
    resultados["desviacion_precio"] = float(np.std(y))
    return resultados


def ahorro(df: pd.DataFrame) -> dict:
    """Tres reglas de desplazamiento, con la misma factura de partida."""
    # El 31 de marzo tiene 23 horas: se recorre cada día con las horas que existen de verdad.
    por_dia = {d: dict(zip(g["hora"], g["precio_eur_mwh"])) for d, g in df.groupby("fecha")}
    # Fuera el 1 de abril: el fichero trae una sola hora de ese día y no es un día de consumo.
    dias = sorted(d for d, horas in por_dia.items() if len(horas) >= 20)
    base = mejor = realista = hora_barata = 0.0
    for d in dias:
        precios = por_dia[d]
        horas = list(precios)
        pesos = {h: PESOS_HORA.get(h, 1.0) for h in horas}
        suma_pesos = sum(pesos.values())
        consumo = {h: CONSUMO_DIA_KWH * pesos[h] / suma_pesos for h in horas}
        barata = min(precios, key=precios.get)

        coste_perfil = sum(consumo[h] * precios[h] for h in horas) / 1000
        base += coste_perfil
        mejor += CONSUMO_DIA_KWH * precios[barata] / 1000

        # Regla realista: se quitan 2 kWh de las horas caras de la tarde-noche (19-22) y se
        # llevan a la hora más barata del día, manteniendo el total diario.
        pico_horas = [h for h in (20, 21, 19, 22) if h in precios] or [max(precios, key=precios.get)]
        mover = min(2.0, CONSUMO_DIA_KWH)
        retirado, restante = 0.0, mover
        coste_retirado = 0.0
        for h in pico_horas:
            toma = min(consumo[h], restante)
            coste_retirado += toma * precios[h]
            retirado += toma
            restante -= toma
            if restante <= 0:
                break
        coste_regla = coste_perfil - coste_retirado / 1000 + retirado * precios[barata] / 1000
        realista += coste_regla
        hora_barata += coste_perfil - coste_retirado / 1000 + retirado * precios[pico_horas[0]] / 1000
    return {
        "consumo_dia_kwh": CONSUMO_DIA_KWH,
        "perfil": "vivienda con picos al mediodía y a la noche (pesos relativos)",
        "factura_plana_eur": round(base, 2),
        "todo_a_la_hora_mas_barata_eur": round(mejor, 2),
        "ahorro_teorico_pct": round((base - mejor) / base * 100, 1),
        "regla_2kwh_al_pico_eur": round(realista, 2),
        "mismo_consumo_al_pico_eur": round(hora_barata, 2),
        "ahorro_realista_pct": round((hora_barata - realista) / hora_barata * 100, 1),
        "ahorro_vs_perfil_eur": round(base - realista, 2),
        "ahorro_vs_perfil_pct": round((base - realista) / base * 100, 1),
        "coste_2kwh_pico_eur": round(hora_barata - base, 2),
    }


def main() -> None:
    df, control = cargar()
    datos = {
        "control": control,
        "perfiles": perfiles(df),
        "modelos": comparar_modelos(df),
        "ahorro": ahorro(df),
    }
    SALIDA.write_text(json.dumps(datos, ensure_ascii=False, indent=1), encoding="utf-8")
    print("control", control)
    print("modelos", {k: (round(v, 2) if isinstance(v, float) else v) for k, v in datos["modelos"].items()})
    print("ahorro", datos["ahorro"])


if __name__ == "__main__":
    main()
