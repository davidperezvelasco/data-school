#!/usr/bin/env python
"""Clasificación final estimada · Poisson por partido + Monte Carlo.

Modelo (Maher 1982, con pesos por recencia):

    goles del local     ~ Poisson( ataque_local  * defensa_visitante * gamma )
    goles del visitante ~ Poisson( ataque_visitante * defensa_local )

`ataque` y `defensa` se estiman por máxima verosimilitud con los partidos ya jugados,
ponderando más los recientes (forma). `gamma` es la ventaja de jugar en casa. Las jornadas
que quedan se simulan miles de veces con esos parámetros y de ahí sale la distribución de
puestos, no un único pronóstico.

    python modelo.py            # backtest sobre Tercera Federación 2025-26 (grupo 43)
    python modelo.py --jornada 20 --simulaciones 20000
"""

from __future__ import annotations

import argparse
import csv
import json
import pathlib
from collections import defaultdict

import numpy as np
from scipy.optimize import minimize

RAIZ = pathlib.Path(__file__).resolve().parent
DATOS = RAIZ / "data" / "partidos-2025-26-g43.csv"
SALIDA = RAIZ / "data" / "resultado.json"


def leer(ruta: pathlib.Path = DATOS) -> list[dict]:
    with ruta.open(encoding="utf-8") as entrada:
        filas = list(csv.DictReader(entrada))
    return [{"jornada": int(f["jornada"]), "local": f["local"], "visitante": f["visitante"],
             "gl": int(f["gl"]), "gv": int(f["gv"])} for f in filas]


def puntos_de(gl: int, gv: int) -> tuple[int, int]:
    if gl > gv:
        return 3, 0
    if gl < gv:
        return 0, 3
    return 1, 1


def tabla_final(partidos: list[dict], equipos: list[str]) -> list[dict]:
    datos = {e: {"equipo": e, "puntos": 0, "gf": 0, "gc": 0, "jugados": 0} for e in equipos}
    for p in partidos:
        if p["gl"] is None or p["gv"] is None:
            continue
        pl, pv = puntos_de(p["gl"], p["gv"])
        for equipo, gf, gc, pts in ((p["local"], p["gl"], p["gv"], pl),
                                    (p["visitante"], p["gv"], p["gl"], pv)):
            datos[equipo]["puntos"] += pts
            datos[equipo]["gf"] += gf
            datos[equipo]["gc"] += gc
            datos[equipo]["jugados"] += 1
    tabla = sorted(datos.values(), key=lambda f: (-f["puntos"], -(f["gf"] - f["gc"]), -f["gf"]))
    for i, fila in enumerate(tabla, start=1):
        fila["posicion"] = i
        fila["diferencia"] = fila["gf"] - fila["gc"]
    return tabla


def _pesos(partidos: list[dict], hasta: int, xi: float) -> list[float]:
    """Más peso a lo reciente: exp(-xi * jornadas transcurridas)."""
    return [float(np.exp(-xi * max(0, hasta - p["jornada"]))) for p in partidos]


def ajustar(partidos: list[dict], hasta_jornada: int, xi: float = 0.05,
            regularizacion: float = 0.02) -> dict:
    """Máxima verosimilitud del Poisson con ataque, defensa y ventaja de casa."""
    jugados = [p for p in partidos if p["jornada"] <= hasta_jornada]
    equipos = sorted({p["local"] for p in jugados} | {p["visitante"] for p in jugados})
    indice = {e: i for i, e in enumerate(equipos)}
    n = len(equipos)
    pesos = _pesos(jugados, hasta_jornada, xi)

    def negativo(theta: np.ndarray) -> float:
        ataque = np.exp(theta[:n])
        defensa = np.exp(theta[n:2 * n])
        gamma = np.exp(theta[-1])
        ataque = ataque / np.exp(np.mean(np.log(ataque)))   # media geométrica = 1
        total = 0.0
        for p, w in zip(jugados, pesos):
            i, j = indice[p["local"]], indice[p["visitante"]]
            lh = ataque[i] * defensa[j] * gamma
            la = ataque[j] * defensa[i]
            total -= w * (p["gl"] * np.log(lh) - lh + p["gv"] * np.log(la) - la)
        total += regularizacion * n * float(np.sum(theta ** 2))   # encoge los extremos
        return total

    inicio = np.zeros(2 * n + 1)
    inicio[-1] = np.log(1.3)              # ventaja de casa de partida
    resultado = minimize(negativo, inicio, method="L-BFGS-B",
                         options={"maxiter": 400, "ftol": 1e-9})
    theta = resultado.x
    ataque = np.exp(theta[:n])
    ataque = ataque / np.exp(np.mean(np.log(ataque)))
    return {
        "equipos": equipos,
        "ataque": {e: float(ataque[indice[e]]) for e in equipos},
        "defensa": {e: float(np.exp(theta[n:2 * n][indice[e]])) for e in equipos},
        "gamma": float(np.exp(theta[-1])),
        "hasta_jornada": hasta_jornada,
        "partidos": len(jugados),
    }


def simular(ajuste: dict, pendientes: list[dict], equipos: list[str], simulaciones: int = 5000,
            semilla: int = 20261116) -> dict:
    """Monte Carlo: cada simulación juega todas las jornadas que quedan y ordena la tabla."""
    rng = np.random.default_rng(semilla)
    n = len(equipos)
    idx = {e: i for i, e in enumerate(equipos)}
    ataque = np.array([ajuste["ataque"][e] for e in equipos])
    defensa = np.array([ajuste["defensa"][e] for e in equipos])
    gamma = ajuste["gamma"]

    puntos = np.zeros((simulaciones, n), dtype=np.int16)
    for p in pendientes:
        i, j = idx[p["local"]], idx[p["visitante"]]
        lh = ataque[i] * defensa[j] * gamma
        la = ataque[j] * defensa[i]
        gl = rng.poisson(lh, simulaciones)
        gv = rng.poisson(la, simulaciones)
        puntos[:, i] += np.where(gl > gv, 3, np.where(gl == gv, 1, 0))
        puntos[:, j] += np.where(gv > gl, 3, np.where(gl == gv, 1, 0))

    # las posiciones se ordenan por puntos (sin desempate por goles: se aproxima)
    orden = np.argsort(-puntos, axis=1, kind="stable")
    posiciones = np.empty_like(orden)
    filas = np.arange(simulaciones)[:, None]
    posiciones[filas, orden] = np.arange(1, n + 1)

    salida = {}
    for equipo in equipos:
        k = idx[equipo]
        puestos = posiciones[:, k]
        salida[equipo] = {
            "simulaciones": int(simulaciones),
            "puntos_medios": float(puntos[:, k].mean()),
            "puntos_p10": int(np.percentile(puntos[:, k], 10)),
            "puntos_p90": int(np.percentile(puntos[:, k], 90)),
            "posicion_media": float(puestos.mean()),
            "p_champion": float((puestos == 1).mean()),
            "p_top5": float((puestos <= 5).mean()),
            "p_descenso": float((puestos >= n - 3).mean()),
            "puesto_mas_probable": int(np.bincount(puestos).argmax()),
        }
    return salida


def simular_con_incertidumbre(partidos: list[dict], hasta_jornada: int, equipos: list[str],
                               remuestreos: int = 10, por_remuestreo: int = 5000,
                               semilla: int = 20261116) -> tuple[dict, dict]:
    """Mezcla remuestreos de los partidos: cada uno reajusta el modelo y simula.

    Así la incertidumbre de los parámetros entra en el resultado: no es un único juego de
    fuerzas el que decide, sino varios plausibles.
    """
    rng = np.random.default_rng(semilla)
    previos = [p for p in partidos if p["jornada"] <= hasta_jornada]
    pendientes = [p for p in partidos if p["jornada"] > hasta_jornada]
    acumulado: dict[str, dict] = {e: {"p_champion": 0.0, "p_top5": 0.0, "p_descenso": 0.0,
                                      "puntos_medios": 0.0, "posicion_media": 0.0} for e in equipos}
    ajustes = []
    total = 0
    for b in range(remuestreos):
        muestra = [previos[i] for i in rng.integers(0, len(previos), len(previos))]
        ajuste = ajustar(muestra, hasta_jornada)
        ajustes.append(ajuste)
        r = simular(ajuste, pendientes, equipos, por_remuestreo, semilla + b)
        for e in equipos:
            for clave in acumulado[e]:
                acumulado[e][clave] += r[e][clave] * por_remuestreo
        total += por_remuestreo
    for e in equipos:
        for clave in acumulado[e]:
            acumulado[e][clave] /= total
    return acumulado, {"remuestreos": remuestreos, "simulaciones": total,
                       "gamma_medio": float(np.mean([a["gamma"] for a in ajustes]))}


def backtest(partidos: list[dict], hasta_jornada: int, simulaciones: int, semilla: int) -> dict:
    equipos = sorted({p["local"] for p in partidos} | {p["visitante"] for p in partidos})
    ajuste = ajustar(partidos, hasta_jornada)
    pendientes = [p for p in partidos if p["jornada"] > hasta_jornada]
    simulacion, meta = simular_con_incertidumbre(partidos, hasta_jornada, equipos,
                                                 remuestreos=10,
                                                 por_remuestreo=max(500, simulaciones // 10),
                                                 semilla=semilla)
    real = tabla_final(partidos, equipos)
    posicion_real = {f["equipo"]: f["posicion"] for f in real}

    errores_posicion = [abs(simulacion[e]["posicion_media"] - posicion_real[e]) for e in equipos]
    # puntos: la simulación solo cuenta lo que queda; se le suma lo ya jugado
    tabla_corte = tabla_final([p for p in partidos if p["jornada"] <= hasta_jornada], equipos)
    puntos_previos = {f["equipo"]: f["puntos"] for f in tabla_corte}
    errores_puntos = [abs(puntos_previos[e] + simulacion[e]["puntos_medios"]
                          - next(f["puntos"] for f in real if f["equipo"] == e)) for e in equipos]

    campeon = real[0]["equipo"]
    return {
        "hasta_jornada": hasta_jornada,
        "partidos_previos": len([p for p in partidos if p["jornada"] <= hasta_jornada]),
        "partidos_simulados": len(pendientes),
        "equipos": len(equipos),
        "gamma": round(meta["gamma_medio"], 3),
        "remuestreos": meta["remuestreos"],
        "simulaciones": meta["simulaciones"],
        "mae_posicion": round(float(np.mean(errores_posicion)), 2),
        "mae_puntos": round(float(np.mean(errores_puntos)), 2),
        "p_campeon_real": round(simulacion[campeon]["p_champion"], 3),
        "campeon_real": campeon,
        "campeon_estimado": max(equipos, key=lambda e: simulacion[e]["p_champion"]),
        "acierta_campeon": max(equipos, key=lambda e: simulacion[e]["p_champion"]) == campeon,
        "tabla": [
            {"equipo": e, "puesto_real": posicion_real[e],
             "posicion_media": round(simulacion[e]["posicion_media"], 2),
             "puntos_estimados": round(puntos_previos[e] + simulacion[e]["puntos_medios"], 1),
             "p_champion": round(simulacion[e]["p_champion"], 3),
             "p_descenso": round(simulacion[e]["p_descenso"], 3)}
            for e in equipos
        ],
        "ajuste": ajuste,
        "simulacion": simulacion,
    }


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--jornada", type=int, default=12, help="última jornada usada para ajustar")
    ap.add_argument("--simulaciones", type=int, default=5000)
    ap.add_argument("--semilla", type=int, default=20261116)
    args = ap.parse_args()

    partidos = leer()
    resultado = backtest(partidos, args.jornada, args.simulaciones, args.semilla)
    SALIDA.write_text(json.dumps(resultado, ensure_ascii=False, indent=1), encoding="utf-8")

    print(f"Corte: jornada {resultado['hasta_jornada']} · {resultado['partidos_previos']} partidos "
          f"jugados · {resultado['partidos_simulados']} simulados · {resultado['equipos']} equipos")
    print(f"Ventaja de casa estimada: {resultado['gamma']}")
    print(f"Error medio de posición: {resultado['mae_posicion']} puestos · "
          f"de puntos: {resultado['mae_puntos']}")
    print(f"Campeón real: {resultado['campeon_real']} · estimado: {resultado['campeon_estimado']} "
          f"(P(real)={resultado['p_campeon_real']})")
    print("\nEquipo                          real  est.  pts  P(1º)")
    for fila in sorted(resultado["tabla"], key=lambda f: f["puesto_real"]):
        print(f"{fila['equipo'][:30]:<30} {fila['puesto_real']:>4} {fila['posicion_media']:>5} "
              f"{fila['puntos_estimados']:>5} {fila['p_champion']:>6}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
