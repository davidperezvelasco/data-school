"""Airbnb Madrid: ¿de qué depende el precio por noche? Comparación de cinco métodos.

Entrada: data/listings.csv.gz (Inside Airbnb, snapshot 2026-09-17).
Salida: data/resultados.json con métricas por modelo, importancia de variables y errores típicos.
"""

from __future__ import annotations

import json
import pathlib

import numpy as np
import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.ensemble import HistGradientBoostingRegressor, RandomForestRegressor
from sklearn.impute import SimpleImputer
from sklearn.linear_model import Ridge
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score
from sklearn.model_selection import KFold
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler
import xgboost as xgb

RAIZ = pathlib.Path(__file__).resolve().parent
DATOS = RAIZ / "data"
SALIDA = DATOS / "resultados.json"
SEMILLA = 20261117

CENTRO = (40.4168, -3.7038)  # Puerta del Sol


def cargar() -> pd.DataFrame:
    df = pd.read_csv(DATOS / "listings.csv.gz", low_memory=False)
    df["precio"] = (
        df["price"].astype(str).str.replace("$", "", regex=False).str.replace(",", "", regex=False).str.strip()
    )
    df["precio"] = pd.to_numeric(df["precio"], errors="coerce")
    total = len(df)
    df = df[(df["precio"] >= 15) & (df["precio"] <= 1500)].copy()
    filtrados = len(df)
    df["distrito"] = df["neighbourhood_cleansed"].fillna("(sin distrito)")
    df["tipo"] = df["room_type"].fillna("(sin tipo)")
    df["propiedad"] = df["property_type"].fillna("(sin tipo)")
    df["capacidad"] = pd.to_numeric(df["accommodates"], errors="coerce")
    df["dormitorios"] = pd.to_numeric(df["bedrooms"], errors="coerce")
    df["camas"] = pd.to_numeric(df["beds"], errors="coerce")
    df["min_noches"] = pd.to_numeric(df["minimum_nights"], errors="coerce")
    df["disponibilidad"] = pd.to_numeric(df["availability_365"], errors="coerce")
    df["resenas"] = pd.to_numeric(df["number_of_reviews"], errors="coerce")
    df["nota"] = pd.to_numeric(df["review_scores_rating"], errors="coerce")
    df["anuncios_anfitrion"] = pd.to_numeric(df["calculated_host_listings_count"], errors="coerce")
    df["superanfitrion"] = (df["host_is_superhost"].astype(str).str.upper() == "T").astype(int)
    df["reserva_instantanea"] = (df["instant_bookable"].astype(str).str.upper() == "T").astype(int)
    df["lat"] = pd.to_numeric(df["latitude"], errors="coerce")
    df["lon"] = pd.to_numeric(df["longitude"], errors="coerce")
    df["dist_centro_km"] = np.sqrt(((df["lat"] - CENTRO[0]) * 111) ** 2 + ((df["lon"] - CENTRO[1]) * 85) ** 2)
    df["servicios"] = df["amenities"].fillna("[]").str.count(",") + 1
    df["descripcion_larga"] = df["description"].fillna("").str.len()
    df["titulo_largo"] = df["name"].fillna("").str.len()
    return df, {"filas_totales": total, "filas_utiles": filtrados}


NUMERICAS = ["capacidad", "dormitorios", "camas", "min_noches", "disponibilidad", "resenas", "nota",
             "anuncios_anfitrion", "superanfitrion", "reserva_instantanea", "lat", "lon",
             "dist_centro_km", "servicios", "descripcion_larga", "titulo_largo"]
CATEGORICAS = ["tipo", "propiedad", "distrito"]


def modelos() -> dict:
    pre = ColumnTransformer([
        ("num", Pipeline([("imp", SimpleImputer(strategy="median")), ("esc", StandardScaler())]), NUMERICAS),
        ("cat", OneHotEncoder(handle_unknown="ignore", min_frequency=30, sparse_output=False), CATEGORICAS),
    ])
    return {
        "Ridge": Pipeline([("pre", pre), ("m", Ridge(alpha=1.0))]),
        "Bosque aleatorio": Pipeline([("pre", pre), ("m", RandomForestRegressor(n_estimators=300, min_samples_leaf=3, n_jobs=-1, random_state=SEMILLA))]),
        "HistGradientBoosting": Pipeline([("pre", pre), ("m", HistGradientBoostingRegressor(max_iter=300, learning_rate=0.08, random_state=SEMILLA))]),
        "XGBoost": Pipeline([("pre", pre), ("m", xgb.XGBRegressor(n_estimators=400, learning_rate=0.06, max_depth=6, subsample=0.9,
                                                                 colsample_bytree=0.9, random_state=SEMILLA, n_jobs=-1))]),
    }


def evaluar(df: pd.DataFrame) -> dict:
    y = np.log(df["precio"].to_numpy())
    X = df[NUMERICAS + CATEGORICAS]
    kf = KFold(n_splits=5, shuffle=True, random_state=SEMILLA)
    resultados = {}

    # Línea base honesta: mediana por tipo de alojamiento, sin mirar nada más.
    pred_base = np.zeros_like(y)
    for train, test in kf.split(X):
        mediana = df.iloc[train].groupby("tipo")["precio"].median()
        pred_base[test] = np.log(df.iloc[test]["tipo"].map(mediana).fillna(df.iloc[train]["precio"].median()))
    resultados["Mediana por tipo"] = metricas(np.expm1(y), np.expm1(pred_base))

    for nombre, modelo in modelos().items():
        pred = np.zeros_like(y)
        for train, test in kf.split(X):
            modelo.fit(X.iloc[train], y[train])
            pred[test] = modelo.predict(X.iloc[test])
        resultados[nombre] = metricas(np.expm1(y), np.expm1(pred))
        if nombre == "XGBoost":
            mejor = modelo
    # Importancia por permutación del ganador, en euros de error.
    from sklearn.inspection import permutation_importance
    modelo = mejor
    modelo.fit(X, y)
    imp = permutation_importance(modelo, X, y, n_repeats=5, random_state=SEMILLA, scoring="neg_mean_absolute_error")
    orden = np.argsort(imp.importances_mean)[::-1][:10]
    importancias = {X.columns[i]: float(imp.importances_mean[i]) for i in orden}
    return {"modelos": resultados, "importancias": importancias, "n": int(len(df))}


def metricas(real: np.ndarray, pred: np.ndarray) -> dict:
    return {
        "MAE": float(mean_absolute_error(real, pred)),
        "RMSE": float(np.sqrt(mean_squared_error(real, pred))),
        "R2": float(r2_score(real, pred)),
        "error_mediano": float(np.median(np.abs(real - pred))),
    }


def main() -> None:
    df, recuento = cargar()
    print("filas", recuento)
    print(df["precio"].describe())
    datos = evaluar(df)
    datos["recuento"] = recuento
    datos["precio_medio"] = float(df["precio"].mean())
    datos["precio_mediano"] = float(df["precio"].median())
    datos["por_tipo"] = df.groupby("tipo")["precio"].agg(["count", "median", "mean"]).round(2).to_dict(orient="index")
    datos["por_distrito"] = df.groupby("distrito")["precio"].agg(["count", "median", "mean"]).round(2).sort_values("count", ascending=False).head(10).to_dict(orient="index")
    SALIDA.write_text(json.dumps(datos, ensure_ascii=False, indent=1), encoding="utf-8")
    for nombre, m in datos["modelos"].items():
        print(f"{nombre:22s} MAE {m['MAE']:.2f} € · RMSE {m['RMSE']:.2f} € · R2 {m['R2']:.3f}")
    print("importancias", list(datos["importancias"])[:5])
    print("escrito", SALIDA)


if __name__ == "__main__":
    main()
