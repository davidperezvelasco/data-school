"""Airbnb Madrid: ¿de qué depende el precio por noche? Comparación de cinco métodos.

Correcciones tras la revisión de Codex y Claude:
  · log1p/expm1 coherentes (antes se restaba ~1 € por predicción).
  · validación agrupada por anfitrión (GroupKFold), no por anuncio: un anfitrión con 40 pisos no
    puede estar en entrenamiento y prueba a la vez.
  · desviación del error entre particiones, no solo la media.
  · importancia por permutación medida en euros sobre una partición reservada.
  · error por segmento (tipo y cuartil de precio) que la ficha publica.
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
from sklearn.model_selection import GroupKFold
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler
import xgboost as xgb

RAIZ = pathlib.Path(__file__).resolve().parent
DATOS = RAIZ / "data"
SALIDA = DATOS / "resultados.json"
SEMILLA = 20261117
CENTRO = (40.4168, -3.7038)


def cargar() -> tuple[pd.DataFrame, dict]:
    df = pd.read_csv(DATOS / "listings.csv.gz", low_memory=False)
    total = len(df)
    precio = (
        pd.to_numeric(df["price"].astype(str).str.replace("$", "", regex=False).str.replace(",", "", regex=False).str.strip(),
                      errors="coerce")
    )
    sin_precio = int(precio.isna().sum())
    df["precio"] = precio
    rango = df[(df["precio"] >= 15) & (df["precio"] <= 1500)].copy()
    fuera_rango = int(len(df) - sin_precio - len(rango))
    df = rango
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
    # Grupo para la validación: el anfitrión. Sin host_id, cada anuncio es su propio grupo.
    df["grupo"] = df["host_id"].astype(str) if "host_id" in df.columns else df.index.astype(str)
    return df, {"filas_totales": total, "sin_precio": sin_precio, "fuera_rango": fuera_rango, "filas_utiles": len(df)}


NUMERICAS = ["capacidad", "dormitorios", "camas", "min_noches", "disponibilidad", "resenas", "nota",
             "anuncios_anfitrion", "superanfitrion", "reserva_instantanea", "lat", "lon",
             "dist_centro_km", "servicios", "descripcion_larga", "titulo_largo"]
CATEGORICAS = ["tipo", "propiedad", "distrito"]


def preprocesador() -> ColumnTransformer:
    return ColumnTransformer([
        ("num", Pipeline([("imp", SimpleImputer(strategy="median")), ("esc", StandardScaler())]), NUMERICAS),
        ("cat", OneHotEncoder(handle_unknown="ignore", min_frequency=30, sparse_output=False), CATEGORICAS),
    ])


def modelos() -> dict:
    return {
        "Ridge": Pipeline([("pre", preprocesador()), ("m", Ridge(alpha=1.0))]),
        "Bosque aleatorio": Pipeline([("pre", preprocesador()), ("m", RandomForestRegressor(n_estimators=300, min_samples_leaf=3, n_jobs=-1, random_state=SEMILLA))]),
        "HistGradientBoosting": Pipeline([("pre", preprocesador()), ("m", HistGradientBoostingRegressor(max_iter=300, learning_rate=0.08, random_state=SEMILLA))]),
        "XGBoost": Pipeline([("pre", preprocesador()), ("m", xgb.XGBRegressor(n_estimators=400, learning_rate=0.06, max_depth=6, subsample=0.9,
                                                                 colsample_bytree=0.9, random_state=SEMILLA, n_jobs=-1))]),
    }


def metricas(real: np.ndarray, pred: np.ndarray) -> dict:
    return {
        "MAE": float(mean_absolute_error(real, pred)),
        "RMSE": float(np.sqrt(mean_squared_error(real, pred))),
        "R2": float(r2_score(real, pred)),
    }


def evaluar(df: pd.DataFrame) -> dict:
    y = np.log1p(df["precio"].to_numpy())
    X = df[NUMERICAS + CATEGORICAS]
    grupos = df["grupo"].to_numpy()
    kf = GroupKFold(n_splits=5)
    resultados: dict[str, dict] = {}
    predicciones: dict[str, np.ndarray] = {}

    pred_base = np.zeros_like(y)
    maes_base = []
    for train, test in kf.split(X, y, grupos):
        mediana = df.iloc[train].groupby("tipo")["precio"].median()
        pred_base[test] = np.log1p(df.iloc[test]["tipo"].map(mediana).fillna(df.iloc[train]["precio"].median()))
        maes_base.append(mean_absolute_error(np.expm1(y[test]), np.expm1(pred_base[test])))
    resultados["Mediana por tipo"] = metricas(np.expm1(y), np.expm1(pred_base))
    resultados["Mediana por tipo"]["MAE_entre_particiones"] = float(np.std(maes_base))
    resultados["Mediana por tipo"]["MAE_particiones"] = [float(m) for m in maes_base]

    for nombre, modelo in modelos().items():
        pred = np.zeros_like(y)
        maes = []
        for train, test in kf.split(X, y, grupos):
            modelo.fit(X.iloc[train], y[train])
            pred[test] = modelo.predict(X.iloc[test])
            maes.append(mean_absolute_error(np.expm1(y[test]), np.expm1(pred[test])))
        resultados[nombre] = metricas(np.expm1(y), np.expm1(pred))
        resultados[nombre]["MAE_entre_particiones"] = float(np.std(maes))
        resultados[nombre]["MAE_particiones"] = [float(m) for m in maes]
        predicciones[nombre] = np.expm1(pred)

    real = np.expm1(y)
    ganador = min(resultados.items(), key=lambda kv: kv[1]["MAE"])[0]
    # Error por segmento del ganador.
    df["error"] = np.abs(real - predicciones[ganador])
    por_tipo = df.groupby("tipo")["error"].agg(["count", "mean", "median"]).round(2)
    df["cuartil_precio"] = pd.qcut(df["precio"], 4, labels=["Q1 barato", "Q2", "Q3", "Q4 caro"])
    por_cuartil = df.groupby("cuartil_precio", observed=True)["error"].agg(["count", "mean"]).round(2)

    # Importancia por permutación medida en EUROS sobre una partición reservada.
    train, test = next(iter(kf.split(X, y, grupos)))
    modelo = modelos()[ganador]
    modelo.fit(X.iloc[train], y[train])
    base_mae = mean_absolute_error(np.expm1(y[test]), np.expm1(modelo.predict(X.iloc[test])))
    rng = np.random.default_rng(SEMILLA)
    importancias = {}
    for columna in X.columns:
        deltas = []
        for _ in range(3):
            X_alt = X.iloc[test].copy()
            X_alt[columna] = rng.permutation(X_alt[columna].to_numpy())
            deltas.append(mean_absolute_error(np.expm1(y[test]), np.expm1(modelo.predict(X_alt))) - base_mae)
        importancias[columna] = float(np.mean(deltas))

    return {
        "modelos": resultados,
        "ganador": ganador,
        "importancias": dict(sorted(importancias.items(), key=lambda kv: -kv[1])[:10]),
        "importancias_base_mae": float(base_mae),
        "por_tipo_error": por_tipo.to_dict(orient="index"),
        "por_cuartil_error": {str(k): v for k, v in por_cuartil.to_dict(orient="index").items()},
    }


def main() -> None:
    df, recuento = cargar()
    datos = evaluar(df)
    datos["recuento"] = recuento
    datos["precio_medio"] = float(df["precio"].mean())
    datos["precio_mediano"] = float(df["precio"].median())
    datos["por_tipo"] = df.groupby("tipo")["precio"].agg(["count", "median", "mean"]).round(2).to_dict(orient="index")
    datos["por_distrito"] = df.groupby("distrito")["precio"].agg(["count", "median", "mean"]).round(2).sort_values("count", ascending=False).head(10).to_dict(orient="index")
    # Rejilla geográfica para el mapa: precio medio por celda, solo donde hay suficientes anuncios.
    geo = df.dropna(subset=["lat", "lon"]).copy()
    geo["lat_c"] = pd.cut(geo["lat"], 26)
    geo["lon_c"] = pd.cut(geo["lon"], 26)
    celdas = geo.groupby(["lat_c", "lon_c"], observed=True).agg(precio=("precio", "mean"), n=("precio", "size")).reset_index()
    datos["mapa"] = [
        {"lat": float(c.mid), "lon": float(l.mid), "precio": float(r.precio), "n": int(r.n)}
        for c, l, r in zip(celdas["lat_c"], celdas["lon_c"], celdas.itertuples())
        if r.n >= 12
    ]
    SALIDA.write_text(json.dumps(datos, ensure_ascii=False, indent=1), encoding="utf-8")
    for nombre, m in datos["modelos"].items():
        print(f"{nombre:22s} MAE {m['MAE']:6.2f} ± {m['MAE_entre_particiones']:.2f} € · RMSE {m['RMSE']:6.2f} · R2 {m['R2']:.3f}")
    print("ganador", datos["ganador"], "| importancias", list(datos["importancias"].items())[:4])
    print("error por tipo", datos["por_tipo_error"])
    print("error por cuartil", datos["por_cuartil_error"])


if __name__ == "__main__":
    main()
