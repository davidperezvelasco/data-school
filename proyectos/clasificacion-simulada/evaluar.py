#!/usr/bin/env python
"""Validación temporal de los cuatro modelos de 1X2.

    python evaluar.py

Entrena con 2018-19 a 2022-23 y predice 2023-24 a 2025-26. Para cada partido de prueba se
usa solo la información anterior a ese partido: Elo actualizado, forma de los últimos cinco,
descanso, cambios de entrenador, impacto de la temporada anterior y, en Poisson, un ajuste
recalculado jornada a jornada con lo jugado hasta ese momento.
"""

from __future__ import annotations

import json
import pathlib
import time
from collections import defaultdict

import numpy as np

import modelos as M

RAIZ = pathlib.Path(__file__).resolve().parent
SALIDA = RAIZ / "data" / "evaluacion.json"


def main() -> int:
    datos = M.cargar()
    partidos = datos["partidos"]
    equipos = M.tabla_equipos(partidos)
    aficionados = M.impacto_por_equipo(equipos, datos["jugadores"])

    elo = M.elo_partidos(partidos)
    forma_diff, goles_diff = M.forma(partidos)
    descanso_diff = M.descanso(partidos)
    cambio_local, cambio_visitante = M.cambios_entrenador(partidos, datos["tecnicos"])

    # impacto: el de la temporada anterior (evita mirar el futuro)
    temporadas = sorted({p["temporada"] for p in partidos})
    anterior = {t: temporadas[i - 1] if i else None for i, t in enumerate(temporadas)}

    def impacto(temporada: str, equipo: str) -> float:
        previa = anterior.get(temporada)
        return aficionados.get((previa, equipo), 0.0) if previa else 0.0

    for i, p in enumerate(partidos):
        p["elo_diff"] = elo[i]
        p["forma_diff"] = forma_diff[i]
        p["goles_diff"] = goles_diff[i]
        p["descanso_diff"] = descanso_diff[i]
        p["cambio_local"] = cambio_local[i]
        p["cambio_visitante"] = cambio_visitante[i]
        p["impacto_diff"] = impacto(p["temporada"], p["local_id"]) - impacto(p["temporada"], p["visitante_id"])

    def matriz(filas: list[dict]) -> np.ndarray:
        return np.array([[p["elo_diff"] / 100, p["forma_diff"], p["goles_diff"], p["descanso_diff"] / 7,
                          p["cambio_local"], p["cambio_visitante"], p["impacto_diff"] * 10]
                         for p in filas], dtype=float)

    entrenamiento = [p for p in partidos if p["temporada"] in M.TEMPORADAS_ENTRENO]
    prueba = [p for p in partidos if p["temporada"] in M.TEMPORADAS_PRUEBA]
    print(f"Partidos sin fecha (fuera): {datos['sin_fecha']}")
    print(f"Entrenamiento: {len(entrenamiento)} partidos · prueba: {len(prueba)} partidos")

    # línea base: frecuencias del entrenamiento
    cuenta = np.bincount([p["resultado"] for p in entrenamiento], minlength=3)
    base = (cuenta / cuenta.sum()).tolist()

    # probabilidades de Elo: regresión logística con la diferencia de Elo
    w_elo = M.ajustar_logistica(matriz(entrenamiento)[:, :1], np.array([p["resultado"] for p in entrenamiento]))

    # ML: todas las variables
    w_ml = M.ajustar_logistica(matriz(entrenamiento), np.array([p["resultado"] for p in entrenamiento]))

    # Poisson: ajuste con lo jugado hasta la jornada, recalculado cada tres jornadas
    por_grupo: dict[tuple[str, str], list[dict]] = defaultdict(list)
    for p in partidos:
        por_grupo[(p["temporada"], p["grupo"])].append(p)
    for clave in por_grupo:
        por_grupo[clave].sort(key=lambda p: (p["jornada"], p["fecha"]))

    probabilidades = {"linea_base": [], "elo": [], "poisson": [], "dixon_coles": [], "ml": []}
    reales = []
    inicio_reloj = time.time()
    grupos = 0
    for (temporada, grupo), filas_grupo in sorted(por_grupo.items()):
        if temporada not in M.TEMPORADAS_PRUEBA:
            continue
        grupos += 1
        equipos_grupo = sorted({p["local_id"] for p in filas_grupo} | {p["visitante_id"] for p in filas_grupo})
        ajuste, dc, poisson_ok, jornada_ajuste = None, None, False, -99
        for jornada in sorted({p["jornada"] for p in filas_grupo}):
            filas = [p for p in filas_grupo if p["jornada"] == jornada]
            historial = [p for p in filas_grupo if p["jornada"] < jornada]
            if jornada - jornada_ajuste >= 3 and len(historial) >= 20:
                ajuste = M.ajustar_poisson(historial, equipos_grupo)
                dc = M.ajustar_poisson(historial, equipos_grupo, dc=True)
                poisson_ok, jornada_ajuste = True, jornada
            for p in filas:
                reales.append(p["resultado"])
                probabilidades["linea_base"].append(base)
                probabilidades["elo"].append(M.predecir_logistica(w_elo, matriz([p])[:, :1])[0])
                probabilidades["ml"].append(M.predecir_logistica(w_ml, matriz([p]))[0])
                if poisson_ok:
                    probabilidades["poisson"].append(M.predecir_poisson(ajuste, p["local_id"], p["visitante_id"]))
                    probabilidades["dixon_coles"].append(M.predecir_poisson(dc, p["local_id"], p["visitante_id"]))
                else:
                    probabilidades["poisson"].append(base)
                    probabilidades["dixon_coles"].append(base)
    print(f"{grupos} grupos · {len(reales)} partidos de prueba en {time.time() - inicio_reloj:.0f} s")

    resumen = {}
    for nombre, probs in probabilidades.items():
        resumen[nombre] = {
            "log_loss": round(M.log_loss(probs, reales), 4),
            "brier": round(M.brier(probs, reales), 4),
            "acierto": round(M.acierto(probs, reales), 4),
            "calibracion_local": M.calibracion(probs, reales, clase=0),
        }
    mejor = min(resumen, key=lambda k: resumen[k]["log_loss"])
    salida = {
        "partidos_entrenamiento": len(entrenamiento),
        "partidos_prueba": len(prueba),
        "partidos_evaluados": len(reales),
        "grupos": grupos,
        "temporadas_entreno": sorted(M.TEMPORADAS_ENTRENO),
        "temporadas_prueba": sorted(M.TEMPORADAS_PRUEBA),
        "linea_base": base,
        "modelos": resumen,
        "mejor": mejor,
        "mejora_vs_base_pct": round(100 * (1 - resumen[mejor]["log_loss"] / resumen["linea_base"]["log_loss"]), 2),
    }
    SALIDA.write_text(json.dumps(salida, ensure_ascii=False, indent=1), encoding="utf-8")

    print(f"\n{'modelo':<12} {'log loss':>9} {'Brier':>8} {'acierto':>8}")
    for nombre, r in resumen.items():
        print(f"{nombre:<12} {r['log_loss']:>9} {r['brier']:>8} {r['acierto']:>8}")
    print(f"\nMejor: {mejor} · mejora frente a la base: {salida['mejora_vs_base_pct']} %")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
