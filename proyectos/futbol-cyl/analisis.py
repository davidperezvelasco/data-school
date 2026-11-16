#!/usr/bin/env python
"""Fútbol · análisis de la base de Castilla y León.

Lee los CSV que salen de las consultas de `consultas/` (base canónica del servidor) y calcula:

  · goles por partido y reparto local / empate / visitante;
  · puntos esperados por equipo y temporada y quién rinde por encima de ellos;
  · goles por jornada, comparando aficionados (fútbol 11 adulto) con la base.

Los puntos esperados salen de un modelo de Poisson sencillo: cada equipo marca con su
media de goles a favor y recibe con su media en contra, y el partido se juega contra un
rival medio. No es una predicción: es una forma de separar «suerte en el marcador» de
«juego» para poder decir quién rinde por encima de lo que sus goles dicen.

    python analisis.py
"""

from __future__ import annotations

import csv
import json
import math
import pathlib
from collections import defaultdict

RAIZ = pathlib.Path(__file__).resolve().parent
DATOS = RAIZ / "data"
MINIMO_PARTIDOS = 20      # un equipo entra en el ranking con al menos esta temporada jugada
def poisson(k: int, lam: float) -> float:
    return math.exp(-lam) * lam ** k / math.factorial(k)


def puntos_esperados(gf: float, ga: float, partidos: int) -> float:
    """Puntos que «debería» sacar un equipo con esos goles, contra un rival medio.

    La cola se dimensiona con lambda: en alevines hay equipos con 13,6 goles por partido
    y truncar en 12 dejaría la distribución sin masa (y los puntos esperados a cero).
    """
    if partidos <= 0:
        return 0.0
    lam_f = gf / partidos
    lam_a = ga / partidos
    tope = max(30, int(max(lam_f, lam_a) * 2) + 15)
    p_f = [poisson(i, lam_f) for i in range(tope + 1)]
    p_a = [poisson(i, lam_a) for i in range(tope + 1)]
    # masa acumulada de la portería rival, para no repetir el doble bucle
    acum_a = []
    total = 0.0
    for p in p_a:
        total += p
        acum_a.append(total)
    p_win = sum(p_f[i] * acum_a[i - 1] for i in range(1, tope + 1))
    p_draw = sum(p_f[i] * p_a[i] for i in range(tope + 1))
    masa = (sum(p_f) * sum(p_a))
    if masa > 0:
        p_win, p_draw = p_win / masa, p_draw / masa
    return round(partidos * (3 * p_win + p_draw), 3)


def residuos(filas: list[dict], minimo: int = MINIMO_PARTIDOS) -> list[dict]:
    """Equipos con más o menos puntos de los que dicen sus goles, por partido jugado."""
    salida = []
    for fila in filas:
        # las filas con huecos (equipo sin categoría o sin marcador) no se evaluan
        if not all(fila.get(k) not in (None, "") for k in ("partidos", "gf", "ga", "puntos")):
            continue
        partidos = int(fila["partidos"])
        if partidos < minimo:
            continue
        gf, ga, puntos = int(fila["gf"]), int(fila["ga"]), int(fila["puntos"])
        xp = puntos_esperados(gf, ga, partidos)
        residuo = puntos - xp
        salida.append({
            **fila,
            "puntos_esperados": round(xp, 2),
            "residuo": round(residuo, 2),
            "residuo_por_partido": round(residuo / partidos, 3),
            "xp_por_partido": round(xp / partidos, 3),
            "puntos_por_partido": round(puntos / partidos, 3),
        })
    salida.sort(key=lambda f: (-f["residuo_por_partido"], -int(f["partidos"])))
    return salida


def leer_csv(ruta: pathlib.Path) -> list[dict]:
    with ruta.open(encoding="utf-8") as entrada:
        return list(csv.DictReader(entrada, delimiter=";"))


def resumen_local(filas: list[dict]) -> dict:
    """Goles y resultados a partir de las filas de partidos (goles_local/visitante no están aquí)."""
    total = len(filas)
    if total == 0:
        return {}
    return {"partidos": total}


def main() -> int:
    equipos = leer_csv(DATOS / "equipos-temporada.csv")
    jornadas = leer_csv(DATOS / "goles-jornada-grupo.csv")

    ranking = residuos(equipos, MINIMO_PARTIDOS)
    por_categoria: dict[str, list[dict]] = defaultdict(list)
    for fila in ranking:
        por_categoria[fila["categoria"]].append(fila)

    # goles por jornada: media por grupo
    jor: dict[str, list[dict]] = defaultdict(list)
    for fila in jornadas:
        jor[fila["grupo"]].append({
            "jornada": int(fila["jornada"]),
            "partidos": int(fila["partidos"]),
            "goles_por_partido": float(fila["goles_por_partido"]),
        })

    resultado = {
        "equipos_temporada": len(equipos),
        "equipos_evaluados": len(ranking),
        "minimo_partidos": MINIMO_PARTIDOS,
        "mejores_por_residuo": [
            {k: f[k] for k in ("temporada", "categoria", "nombre_publicado", "equipo",
                               "partidos", "gf", "ga", "puntos", "puntos_esperados",
                               "residuo", "residuo_por_partido")}
            for f in ranking[:10]
        ],
        "peores_por_residuo": [
            {k: f[k] for k in ("temporada", "categoria", "nombre_publicado", "equipo",
                               "partidos", "gf", "ga", "puntos", "puntos_esperados",
                               "residuo", "residuo_por_partido")}
            for f in ranking[-10:]
        ],
        "mejores_por_categoria": {
            categoria: [
                {k: f[k] for k in ("temporada", "equipo", "partidos", "puntos",
                                   "puntos_esperados", "residuo_por_partido")}
                for f in grupo[:3]
            ]
            for categoria, grupo in sorted(por_categoria.items()) if categoria
        },
        "goles_por_jornada": {grupo: filas for grupo, filas in jor.items()},
    }
    (DATOS / "analisis.json").write_text(
        json.dumps(resultado, ensure_ascii=False, indent=1), encoding="utf-8"
    )

    print(f"Equipos-temporada: {len(equipos)} · evaluados (>= {MINIMO_PARTIDOS} partidos): {len(ranking)}")
    print("\nRinden por encima de sus goles:")
    for f in ranking[:5]:
        print(f"  {f['equipo'][:34]:<34} {f['temporada']} {f['categoria']:<12} "
              f"{f['puntos']} pts vs {f['puntos_esperados']:.1f} esperados "
              f"({f['residuo_por_partido']:+.3f}/partido)")
    print("\nRinden por debajo:")
    for f in ranking[-5:]:
        print(f"  {f['equipo'][:34]:<34} {f['temporada']} {f['categoria']:<12} "
              f"{f['puntos']} pts vs {f['puntos_esperados']:.1f} esperados "
              f"({f['residuo_por_partido']:+.3f}/partido)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
