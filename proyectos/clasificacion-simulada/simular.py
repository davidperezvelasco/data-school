#!/usr/bin/env python
"""Monte Carlo de las jornadas que quedan: probabilidad de cada puesto.

Corta la temporada en la jornada indicada, ajusta el Poisson con lo jugado y simula el resto
miles de veces. Compara la posición estimada con la real (backtest).

    python simular.py --temporada 2025-26 --jornada 12 --simulaciones 20000
"""

from __future__ import annotations

import argparse
import json
import pathlib
from collections import defaultdict

import numpy as np

import modelos as M

RAIZ = pathlib.Path(__file__).resolve().parent
SALIDA = RAIZ / "data" / "simulacion.json"


def tabla(partidos: list[dict]) -> dict[str, dict]:
    datos: dict[str, dict] = defaultdict(lambda: {"puntos": 0, "gf": 0, "gc": 0})
    for p in partidos:
        if p["gl"] is None:
            continue
        for equipo, gf, gc in ((p["local_id"], p["gl"], p["gv"]), (p["visitante_id"], p["gv"], p["gl"])):
            datos[equipo]["puntos"] += 3 if gf > gc else (1 if gf == gc else 0)
            datos[equipo]["gf"] += gf
            datos[equipo]["gc"] += gc
    return datos


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--temporada", default="2025-26")
    ap.add_argument("--grupo", default=None, help="id de grupo; por defecto, el de 18 equipos")
    ap.add_argument("--jornada", type=int, default=12)
    ap.add_argument("--simulaciones", type=int, default=20000)
    ap.add_argument("--semilla", type=int, default=20261116)
    args = ap.parse_args()

    datos = M.cargar()
    nombres = {}
    for p in datos["partidos"]:
        nombres[p["local_id"]] = p["local"]
    partidos = [p for p in datos["partidos"] if p["temporada"] == args.temporada]
    grupos = defaultdict(list)
    for p in partidos:
        grupos[p["grupo"]].append(p)
    if args.grupo:
        grupo = args.grupo
    else:
        grupo = max(grupos, key=lambda g: len({p["local_id"] for p in grupos[g]}))
    liga = grupos[grupo]
    equipos = sorted({p["local_id"] for p in liga} | {p["visitante_id"] for p in liga})
    print(f"Temporada {args.temporada} · grupo {grupo} · {len(equipos)} equipos · {len(liga)} partidos")

    previos = [p for p in liga if p["jornada"] <= args.jornada]
    pendientes = [p for p in liga if p["jornada"] > args.jornada]
    ajuste = M.ajustar_poisson(previos, equipos)
    base = tabla(previos)

    rng = np.random.default_rng(args.semilla)
    n = len(equipos)
    indice = {e: i for i, e in enumerate(equipos)}
    ataque = np.array([ajuste["ataque"][e] for e in equipos])
    defensa = np.array([ajuste["defensa"][e] for e in equipos])
    gamma = ajuste["gamma"]
    puntos = np.zeros((args.simulaciones, n), dtype=np.int16)
    puntos[:, :] = [base[e]["puntos"] for e in equipos]

    for p in pendientes:
        i, j = indice[p["local_id"]], indice[p["visitante_id"]]
        gl = rng.poisson(ataque[i] * defensa[j] * gamma, args.simulaciones)
        gv = rng.poisson(ataque[j] * defensa[i], args.simulaciones)
        puntos[:, i] += np.where(gl > gv, 3, np.where(gl == gv, 1, 0))
        puntos[:, j] += np.where(gv > gl, 3, np.where(gl == gv, 1, 0))

    orden = np.argsort(-puntos, axis=1, kind="stable")
    posiciones = np.empty_like(orden)
    posiciones[np.arange(args.simulaciones)[:, None], orden] = np.arange(1, n + 1)

    real = sorted(equipos, key=lambda e: (-base[e]["puntos"], -(base[e]["gf"] - base[e]["gc"])))
    # tabla real de toda la temporada (para el backtest)
    completa = tabla(liga)
    real_final = sorted(equipos, key=lambda e: (-completa[e]["puntos"], -(completa[e]["gf"] - completa[e]["gc"])))
    posicion_real = {e: i + 1 for i, e in enumerate(real_final)}

    filas = []
    for e in equipos:
        k = indice[e]
        puestos = posiciones[:, k]
        filas.append({
            "equipo": nombres.get(e, e),
            "puesto_real": posicion_real[e],
            "posicion_media": round(float(puestos.mean()), 2),
            "posicion_p10": int(np.percentile(puestos, 10)),
            "posicion_p90": int(np.percentile(puestos, 90)),
            "puntos_esperados": round(float(puntos[:, k].mean()), 1),
            "puntos_p10": int(np.percentile(puntos[:, k], 10)),
            "puntos_p90": int(np.percentile(puntos[:, k], 90)),
            "p_champion": round(float((puestos == 1).mean()), 3),
            "p_top5": round(float((puestos <= 5).mean()), 3),
            "p_descenso": round(float((puestos >= n - 3).mean()), 3),
        })
    filas.sort(key=lambda f: f["posicion_media"])
    mae = round(float(np.mean([abs(f["posicion_media"] - f["puesto_real"]) for f in filas])), 2)
    salida = {
        "temporada": args.temporada, "grupo": grupo, "equipos": n,
        "corte_jornada": args.jornada, "partidos_previos": len(previos),
        "partidos_simulados": len(pendientes), "simulaciones": args.simulaciones,
        "gamma": round(gamma, 3), "mae_posicion": mae,
        "p_campeon_real": next(f["p_champion"] for f in filas if f["puesto_real"] == 1),
        "tabla": filas,
        "calibracion": {"p_top5": round(sum(f["p_top5"] for f in filas if f["puesto_real"] <= 5) / 5, 3)},
    }
    SALIDA.write_text(json.dumps(salida, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"Error medio de posición: {mae} · P(campeón real) = {salida['p_campeon_real']}")
    print(f"{'equipo':<28} {'real':>4} {'est':>6} {'pts':>6} {'P(1º)':>6}")
    for f in filas[:8]:
        print(f"{f['equipo'][:28]:<28} {f['puesto_real']:>4} {f['posicion_media']:>6} "
              f"{f['puntos_esperados']:>6} {f['p_champion']:>6}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
