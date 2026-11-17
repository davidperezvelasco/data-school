#!/usr/bin/env python
"""Clasificación simulada · métricas, modelos y validación temporal.

Tres familias de modelo para el 1X2 de cada partido:

  · línea base: frecuencias de victoria local / empate / victoria visitante del entrenamiento;
  · Elo: un número por equipo, actualizado partido a partido, y una regresión logística que
    convierte la diferencia de Elo en probabilidades;
  · Poisson: ataque y defensa por equipo más ventaja de casa, ajustados con lo jugado hasta
    esa jornada (es la familia de Maher/Dixon-Coles);
  · ML: regresión logística con variables construidas (Elo, forma, descanso, cambio de
    entrenador, impacto de jugadores).

La validación es temporal: se entrena con 2018-19 a 2022-23 y se predice 2023-24 a 2025-26,
siempre con la información disponible antes de cada partido.

    python evaluar.py
"""

from __future__ import annotations

import csv
import math
import pathlib
from collections import defaultdict

import numpy as np
from scipy.optimize import minimize

RAIZ = pathlib.Path(__file__).resolve().parent
DATOS = RAIZ / "data"
RESULTADOS = ["local", "empate", "visitante"]
TEMPORADAS_ENTRENO = {"2012-13", "2013-14", "2014-15", "2015-16", "2016-17", "2017-18",
                      "2018-19", "2019-20", "2020-21", "2021-22", "2022-23"}
TEMPORADAS_PRUEBA = {"2023-24", "2024-25", "2025-26", "2026-27"}


# --- métricas --------------------------------------------------------------

def log_loss(probabilidades: list[list[float]], reales: list[int]) -> float:
    total = 0.0
    for p, y in zip(probabilidades, reales):
        total -= math.log(max(p[y], 1e-12))
    return total / len(probabilidades)


def brier(probabilidades: list[list[float]], reales: list[int]) -> float:
    total = 0.0
    for p, y in zip(probabilidades, reales):
        total += sum((p[k] - (1.0 if k == y else 0.0)) ** 2 for k in range(3))
    return total / len(probabilidades)


def acierto(probabilidades: list[list[float]], reales: list[int]) -> float:
    return sum(int(np.argmax(p)) == y for p, y in zip(probabilidades, reales)) / len(reales)


def calibracion(probabilidades: list[list[float]], reales: list[int], clase: int = 0,
                bins: int = 10) -> list[dict]:
    filas = []
    for b in range(bins):
        desde, hasta = b / bins, (b + 1) / bins
        dentro = [(p[clase], y == clase) for p, y in zip(probabilidades, reales)
                  if desde <= p[clase] < hasta or (b == bins - 1 and p[clase] == 1.0)]
        if not dentro:
            continue
        predicho = sum(p for p, _ in dentro) / len(dentro)
        observado = sum(1 for _, acierta in dentro if acierta) / len(dentro)
        filas.append({"bin": f"{desde:.1f}-{hasta:.1f}", "n": len(dentro),
                      "predicho": round(predicho, 3), "observado": round(observado, 3)})
    return filas


# --- modelos ---------------------------------------------------------------

def tau_dixon_coles(x: int, y: int, lam: float, mu: float, rho: float) -> float:
    """Corrección de Dixon-Coles para los cuatro marcadores bajos."""
    if x == 0 and y == 0:
        return 1 - lam * mu * rho
    if x == 0 and y == 1:
        return 1 + lam * rho
    if x == 1 and y == 0:
        return 1 + mu * rho
    if x == 1 and y == 1:
        return 1 - rho
    return 1.0


def probabilidades_poisson(lam_local: float, lam_visitante: float, tope: int = 10,
                           rho: float | None = None) -> list[float]:
    def poisson(k: int, lam: float) -> float:
        return math.exp(-lam) * lam ** k / math.factorial(k)

    p_local = p_empate = p_visitante = 0.0
    for i in range(tope + 1):
        for j in range(tope + 1):
            p = poisson(i, lam_local) * poisson(j, lam_visitante)
            if rho is not None:
                p *= tau_dixon_coles(i, j, lam_local, lam_visitante, rho)
            if i > j:
                p_local += p
            elif i == j:
                p_empate += p
            else:
                p_visitante += p
    total = p_local + p_empate + p_visitante
    return [p_local / total, p_empate / total, p_visitante / total]


def ajustar_poisson(partidos: list[dict], equipos: list[str], regularizacion: float = 0.05,
                    dc: bool = False) -> dict:
    """Ataque, defensa y ventaja de casa por máxima verosimilitud con ridge."""
    indice = {e: i for i, e in enumerate(equipos)}
    n = len(equipos)

    def negativo(theta: np.ndarray) -> float:
        ataque = np.exp(theta[:n])
        defensa = np.exp(theta[n:2 * n])
        gamma = math.exp(theta[2 * n])
        rho = theta[-1] if dc else 0.0
        ataque = ataque / np.exp(np.mean(np.log(ataque)))
        total = 0.0
        for p in partidos:
            i, j = indice[p["local_id"]], indice[p["visitante_id"]]
            lh = ataque[i] * defensa[j] * gamma
            la = ataque[j] * defensa[i]
            correccion = 1.0
            if dc:
                correccion = tau_dixon_coles(p["gl"], p["gv"], lh, la, rho)
                correccion = max(correccion, 1e-9)
            total -= math.log(correccion) + p["gl"] * math.log(lh) - lh + p["gv"] * math.log(la) - la
        return total + regularizacion * n * float(np.sum(theta[:2 * n] ** 2)) + 0.1 * rho ** 2

    inicio = np.zeros(2 * n + 2 if dc else 2 * n + 1)
    inicio[2 * n] = math.log(1.3)
    limites = [(None, None)] * (2 * n + 1) + ([(-0.2, 0.2)] if dc else [])
    r = minimize(negativo, inicio, method="L-BFGS-B", bounds=limites, options={"maxiter": 300})
    theta = r.x
    ataque = np.exp(theta[:n])
    ataque = ataque / np.exp(np.mean(np.log(ataque)))
    salida = {"ataque": dict(zip(equipos, ataque)), "defensa": dict(zip(equipos, np.exp(theta[n:2 * n]))),
              "gamma": math.exp(theta[2 * n])}
    if dc:
        salida["rho"] = float(theta[-1])
    return salida


def predecir_poisson(ajuste: dict, local: str, visitante: str) -> list[float]:
    lh = ajuste["ataque"][local] * ajuste["defensa"][visitante] * ajuste["gamma"]
    la = ajuste["ataque"][visitante] * ajuste["defensa"][local]
    return probabilidades_poisson(lh, la, rho=ajuste.get("rho"))


def ajustar_logistica(x: np.ndarray, y: np.ndarray, clases: int = 3, l2: float = 1.0) -> np.ndarray:
    """Regresión logística multinomial por descenso de gradiente (sin dependencias)."""
    n, d = x.shape
    w = np.zeros((d + 1, clases))
    xb = np.hstack([np.ones((n, 1)), x])
    for _ in range(400):
        z = xb @ w
        z -= z.max(axis=1, keepdims=True)
        p = np.exp(z)
        p /= p.sum(axis=1, keepdims=True)
        grad = xb.T @ (p - np.eye(clases)[y]) / n
        grad[1:] += l2 * w[1:] / n
        w -= 0.5 * grad
    return w


def predecir_logistica(w: np.ndarray, x: np.ndarray) -> list[list[float]]:
    xb = np.hstack([np.ones((len(x), 1)), x])
    z = xb @ w
    z -= z.max(axis=1, keepdims=True)
    p = np.exp(z)
    p /= p.sum(axis=1, keepdims=True)
    return p.tolist()


# --- lectura y variables ---------------------------------------------------

def leer(nombre: str) -> list[dict]:
    with (DATOS / nombre).open(encoding="utf-8") as entrada:
        return list(csv.DictReader(entrada))


def cargar() -> dict:
    partidos = []
    sin_fecha = 0
    for f in leer("partidos.csv"):
        if not f["fecha"]:
            sin_fecha += 1
            continue
        temporada = f["temporada"]
        if "-" not in temporada and temporada.isdigit():
            temporada = f"{temporada}-{(int(temporada) + 1) % 100:02d}"
        partidos.append({
            "temporada": temporada, "grupo": f["grupo"], "jornada": int(f["jornada"]),
            "partido": f["partido"], "fecha": f["fecha"],
            "local_id": f["local_id"], "local": f["local"],
            "visitante_id": f["visitante_id"], "visitante": f["visitante"],
            "gl": int(f["gl"]), "gv": int(f["gv"]),
            "resultado": 0 if int(f["gl"]) > int(f["gv"]) else (1 if int(f["gl"]) == int(f["gv"]) else 2),
        })
    partidos.sort(key=lambda p: (p["fecha"], p["partido"]))
    return {"partidos": partidos, "sin_fecha": sin_fecha, "tecnicos": leer("tecnicos.csv"),
            "jugadores": leer("jugadores_puntos.csv")}


def impacto_por_equipo(equipos: dict, jugadores: list[dict]) -> dict[tuple[str, str], float]:
    """Impacto del bloque: media de los 11 jugadores con más partidos de la temporada anterior.

    'Con el jugador' son los puntos por partido en sus partidos; 'sin él', los del equipo en el
    resto. El índice del equipo es la media de los once con más partidos.
    """
    por_equipo: dict[tuple[str, str], list[tuple[float, int]]] = defaultdict(list)
    for j in jugadores:
        equipo, temporada = j["equipo_id"], j["temporada"]
        partidos = int(j["partidos"])
        puntos = float(j["puntos_con"])
        total = equipos.get((temporada, equipo))
        if not total or partidos == 0:
            continue
        resto = total["partidos"] - partidos
        if resto <= 0:
            continue
        con = puntos / partidos
        sin = (total["puntos"] - puntos) / resto
        por_equipo[(temporada, equipo)].append((con - sin, partidos))
    salida = {}
    for clave, valores in por_equipo.items():
        valores.sort(reverse=True)
        elegidos = valores[:11]
        salida[clave] = sum(v for v, _ in elegidos) / len(elegidos)
    return salida


def tabla_equipos(partidos: list[dict]) -> dict[tuple[str, str], dict]:
    equipos: dict[tuple[str, str], dict] = {}
    for p in partidos:
        for equipo, gf, gc in ((p["local_id"], p["gl"], p["gv"]), (p["visitante_id"], p["gv"], p["gl"])):
            clave = (p["temporada"], equipo)
            datos = equipos.setdefault(clave, {"partidos": 0, "puntos": 0})
            datos["partidos"] += 1
            datos["puntos"] += 3 if gf > gc else (1 if gf == gc else 0)
    return equipos


def elo_partidos(partidos: list[dict], k: float = 20.0, casa: float = 60.0) -> list[float]:
    """Diferencia de Elo previa a cada partido (positiva = favorito el local)."""
    elo: dict[str, float] = defaultdict(lambda: 1500.0)
    salida = []
    for p in partidos:
        diff = elo[p["local_id"]] + casa - elo[p["visitante_id"]]
        salida.append(diff)
        esperado = 1 / (1 + 10 ** (-diff / 400))
        real = 1.0 if p["gl"] > p["gv"] else (0.5 if p["gl"] == p["gv"] else 0.0)
        cambio = k * (real - esperado)
        elo[p["local_id"]] += cambio
        elo[p["visitante_id"]] -= cambio
    return salida


def forma(partidos: list[dict], ventana: int = 5) -> tuple[list[float], list[float]]:
    """Puntos y diferencia de goles en los últimos `ventana` partidos, antes de cada partido."""
    historial: dict[str, list[tuple[int, int]]] = defaultdict(list)
    puntos, difs = [], []
    for p in partidos:
        for equipo, gf, gc in ((p["local_id"], p["gl"], p["gv"]), (p["visitante_id"], p["gv"], p["gl"])):
            h = historial[equipo][-ventana:]
            pts = sum(3 if a > b else (1 if a == b else 0) for a, b in h) / max(1, len(h))
            dif = sum(a - b for a, b in h) / max(1, len(h))
            historial[equipo].append((gf, gc))
            if equipo == p["local_id"]:
                p["forma_local"], p["dif_local"] = pts, dif
            else:
                p["forma_visitante"], p["dif_visitante"] = pts, dif
    for p in partidos:
        puntos.append(p.get("forma_local", 1.0) - p.get("forma_visitante", 1.0))
        difs.append(p.get("dif_local", 0.0) - p.get("dif_visitante", 0.0))
    return puntos, difs


def descanso(partidos: list[dict]) -> list[float]:
    """Días de descanso del local menos los del visitante (antes de cada partido)."""
    ultimo: dict[str, object] = {}
    salida = []
    for p in partidos:
        from datetime import date
        fecha = date.fromisoformat(p["fecha"][:10])
        def dias(equipo: str) -> float:
            anterior = ultimo.get(equipo)
            return 7.0 if anterior is None else min(30.0, (fecha - anterior).days)
        salida.append(dias(p["local_id"]) - dias(p["visitante_id"]))
        ultimo[p["local_id"]] = fecha
        ultimo[p["visitante_id"]] = fecha
    return salida


def cambios_entrenador(partidos: list[dict], tecnicos: list[dict]) -> tuple[list[float], list[float]]:
    """1 si el equipo cambió de entrenador en los últimos 30 días, 0 si no."""
    from datetime import date
    por_equipo: dict[tuple[str, str], list[str]] = defaultdict(list)
    for t in tecnicos:
        por_equipo[(t["temporada"], t["equipo_id"])].append(t["primer_partido"][:10])
    for clave in por_equipo:
        por_equipo[clave].sort()
    local, visitante = [], []
    for p in partidos:
        fecha = date.fromisoformat(p["fecha"][:10])
        def cambio(equipo: str) -> float:
            # Solo cuentan los cambios ya ocurridos antes del partido. Antes se miraba el último
            # cambio de toda la temporada, que puede ser posterior: eso era fuga de información.
            fechas = por_equipo.get((p["temporada"], equipo), [])
            anteriores = [f for f in fechas if date.fromisoformat(f) <= fecha]
            if len(fechas) < 2 or not anteriores:
                return 0.0
            return 1.0 if (fecha - date.fromisoformat(anteriores[-1])).days <= 30 else 0.0
        local.append(cambio(p["local_id"]))
        visitante.append(cambio(p["visitante_id"]))
    return local, visitante
