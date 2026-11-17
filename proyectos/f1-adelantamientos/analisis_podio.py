"""F1: ¿qué probabilidad hay de acabar en el podio según la posición de salida?

Compara cuatro formas de estimarlo con el mismo corte temporal:
  · frecuencia por bloque de parrilla (referencia tonta),
  · regresión logística con parrilla y época,
  · boosting por histogramas con parrilla, época, circuito y escudería,
  · XGBoost con las mismas variables.

Entrada: data/resultados.csv (26.313 filas piloto-carrera, 1950-2024).
Salida: data/podio.json con métricas, calibración y probabilidad por posición de salida.
"""

from __future__ import annotations

import json
import pathlib

import numpy as np
import pandas as pd
from sklearn.ensemble import HistGradientBoostingClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import brier_score_loss, log_loss, roc_auc_score
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler
import xgboost as xgb

RAIZ = pathlib.Path(__file__).resolve().parent
DATOS = RAIZ / "data"
SALIDA = DATOS / "podio.json"
SEMILLA = 20261117


def cargar() -> tuple[pd.DataFrame, dict]:
    df = pd.read_csv(DATOS / "resultados.csv")
    total = len(df)
    df = df.dropna(subset=["parrilla", "orden_meta"]).copy()
    df = df[(df["parrilla"] >= 1) & (df["parrilla"] <= 30)]
    df["podio"] = (df["orden_meta"] <= 3).astype(int)
    df["epoca"] = pd.cut(df["temporada"], bins=[1949, 1979, 1999, 2009, 2013, 2024],
                         labels=["1950-79", "1980-99", "2000-09", "2010-13", "2014-24"])
    control = {
        "filas_totales": int(total),
        "filas_utiles": int(len(df)),
        "carreras": int(df.groupby(["temporada", "ronda"]).ngroups),
        "temporadas": int(df["temporada"].nunique()),
        "podios": int(df["podio"].sum()),
    }
    return df, control


def variables(df: pd.DataFrame) -> pd.DataFrame:
    X = pd.DataFrame({
        "parrilla": df["parrilla"].astype(float),
        "temporada": df["temporada"].astype(float),
        "circuito": df["circuito_id"].astype("category").cat.codes,
        "escuderia": df["escuderia_id"].astype("category").cat.codes,
    })
    return X


def metricas(y, p) -> dict:
    return {
        "log_loss": float(log_loss(y, p)),
        "brier": float(brier_score_loss(y, p)),
        "auc": float(roc_auc_score(y, p)),
    }


def evaluar(df: pd.DataFrame) -> dict:
    corte = 2014
    train = df[df["temporada"] < corte]
    test = df[df["temporada"] >= corte]
    y_tr, y_te = train["podio"].to_numpy(), test["podio"].to_numpy()
    X_tr, X_te = variables(train), variables(test)
    print("entreno", len(train), "prueba", len(test))

    resultados = {}
    # Referencia: frecuencia de podio por bloque de parrilla del entrenamiento.
    bloques = pd.cut(train["parrilla"], bins=[0, 3, 6, 10, 15, 30])
    frecuencia = train.groupby(bloques, observed=True)["podio"].mean()
    pred = pd.cut(test["parrilla"], bins=[0, 3, 6, 10, 15, 30]).map(frecuencia).fillna(train["podio"].mean()).to_numpy()
    resultados["Frecuencia por bloque"] = metricas(y_te, pred)

    modelos = {
        "Logística (parrilla y época)": Pipeline([("esc", StandardScaler()),
                                                 ("m", LogisticRegression(max_iter=1000))]),
        "HistGradientBoosting": HistGradientBoostingClassifier(max_iter=300, learning_rate=0.08, random_state=SEMILLA),
        "XGBoost": xgb.XGBClassifier(n_estimators=400, learning_rate=0.06, max_depth=5, subsample=0.9,
                                     colsample_bytree=0.9, random_state=SEMILLA, n_jobs=-1, eval_metric="logloss"),
    }
    columnas_logistica = ["parrilla", "temporada"]
    probabilidades = {}
    for nombre, modelo in modelos.items():
        if nombre.startswith("Logística"):
            modelo.fit(X_tr[columnas_logistica], y_tr)
            p = modelo.predict_proba(X_te[columnas_logistica])[:, 1]
        else:
            modelo.fit(X_tr, y_tr)
            p = modelo.predict_proba(X_te)[:, 1]
        resultados[nombre] = metricas(y_te, p)
        probabilidades[nombre] = p

    # Ablación: el mismo boosting con solo parrilla, para separar efecto de algoritmo y de variables.
    ablacion = HistGradientBoostingClassifier(max_iter=300, learning_rate=0.08, random_state=SEMILLA)
    ablacion.fit(X_tr[["parrilla"]], y_tr)
    p_ablacion = ablacion.predict_proba(X_te[["parrilla"]])[:, 1]
    resultados["HistGradientBoosting (solo parrilla)"] = metricas(y_te, p_ablacion)
    probabilidades["HistGradientBoosting (solo parrilla)"] = p_ablacion

    ganador = min(resultados.items(), key=lambda kv: kv[1]["log_loss"])[0]
    prob = probabilidades[ganador]

    # Calibración del ganador en 10 bandas y probabilidad observada por posición de parrilla.
    test = test.assign(prob=prob)
    test["banda"] = pd.cut(test["prob"], bins=np.linspace(0, 1, 11), include_lowest=True)
    calib = test.groupby("banda", observed=True).agg(n=("podio", "size"), predicho=("prob", "mean"), observado=("podio", "mean"))
    por_parrilla = test.groupby("parrilla").agg(n=("podio", "size"), observado=("podio", "mean"), predicho=("prob", "mean"))
    por_parrilla = por_parrilla[por_parrilla["n"] >= 20].head(15)

    return {
        "corte": corte,
        "modelos": resultados,
        "ganador": ganador,
        "tasa_no_podio": float(1 - y_te.mean()),
        "temporada_max": int(df["temporada"].max()),
        "calibracion": [
            {"banda": f"{b.left:.1f}-{b.right:.1f}", "n": int(r["n"]), "predicho": float(r["predicho"]), "observado": float(r["observado"])}
            for b, r in calib.iterrows()
        ],
        "por_parrilla": [
            {"parrilla": int(i), "n": int(r["n"]), "observado": float(r["observado"]), "predicho": float(r["predicho"])}
            for i, r in por_parrilla.iterrows()
        ],
        "filas_entreno": int(len(train)),
        "filas_prueba": int(len(test)),
    }


def main() -> None:
    df, control = cargar()
    datos = evaluar(df)
    datos["control"] = control
    SALIDA.write_text(json.dumps(datos, ensure_ascii=False, indent=1), encoding="utf-8")
    for nombre, m in datos["modelos"].items():
        print(f"{nombre:32s} log loss {m['log_loss']:.4f} · Brier {m['brier']:.4f} · AUC {m['auc']:.3f}")
    print("ganador", datos["ganador"], "· por parrilla", datos["por_parrilla"][:4])


if __name__ == "__main__":
    main()
