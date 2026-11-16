#!/usr/bin/env python
"""Fútbol · análisis de la base de Castilla y León.

Lee los CSV que salen de las consultas de `consultas/` (base canónica del servidor) y calcula:

  · goles por partido y reparto local / empate / visitante;
  · puntos esperados por equipo y temporada y quién rinde por encima de ellos;
  · goles por tercio de temporada dentro de cada grupo.

Los **puntos esperados** no salen de una fórmula teórica: se ajustan por mínimos cuadrados a
lo que de verdad ha pasado en estos datos (puntos por partido frente a diferencia de goles por
partido, recortado a [0, 3]). «Esperado» significa entonces «lo que suelen sacar los equipos con
esa diferencia de goles», que es una vara de medir que se puede comprobar. No es una predicción.

    python analisis.py
"""

from __future__ import annotations

import csv
import json
import pathlib
from collections import defaultdict

RAIZ = pathlib.Path(__file__).resolve().parent
DATOS = RAIZ / "data"
MINIMO_PARTIDOS = 20      # un equipo entra en el ranking con al menos esta temporada jugada
MINIMO_AJUSTE = 10        # partidos mínimos para que un equipo aporte al ajuste


def leer_csv(ruta: pathlib.Path) -> list[dict]:
    with ruta.open(encoding="utf-8") as entrada:
        return list(csv.DictReader(entrada, delimiter=";"))


def _limpia(fila: dict) -> dict | None:
    """Devuelve la fila con números, o None si le falta algo (no se inventa un cero)."""
    if not all(fila.get(k) not in (None, "") for k in ("partidos", "gf", "ga", "puntos")):
        return None
    return {
        **fila,
        "partidos": int(fila["partidos"]),
        "gf": int(fila["gf"]),
        "ga": int(fila["ga"]),
        "puntos": int(fila["puntos"]),
    }


def ajustar(filas: list[dict], minimo: int = MINIMO_AJUSTE) -> tuple[float, float]:
    """Recta puntos/partido = a + b · (diferencia de goles/partido), por mínimos cuadrados."""
    pares = []
    for fila in filas:
        limpia = _limpia(fila)
        if limpia is None or limpia["partidos"] < minimo:
            continue
        x = (limpia["gf"] - limpia["ga"]) / limpia["partidos"]
        y = limpia["puntos"] / limpia["partidos"]
        pares.append((x, y))
    n = len(pares)
    if n < 2:
        return 1.5, 0.2  # sin datos suficientes: valores de partida, nunca se usan aquí
    sx = sum(x for x, _ in pares)
    sy = sum(y for _, y in pares)
    sxx = sum(x * x for x, _ in pares)
    sxy = sum(x * y for x, y in pares)
    denominador = n * sxx - sx * sx
    if denominador == 0:
        return 1.5, 0.2
    b = (n * sxy - sx * sy) / denominador
    a = (sy - b * sx) / n
    return round(a, 4), round(b, 4)


def puntos_esperados(gf: float, ga: float, partidos: int, a: float, b: float) -> float:
    """Puntos que «suelen» sacar los equipos con esa diferencia de goles, recortados a [0, 3n]."""
    if partidos <= 0:
        return 0.0
    x = (gf - ga) / partidos
    ppg = a + b * x
    ppg = max(0.0, min(3.0, ppg))
    return round(ppg * partidos, 3)


def residuos(
    filas: list[dict],
    minimo: int = MINIMO_PARTIDOS,
    ajuste: tuple[float, float] | None = None,
) -> list[dict]:
    """Equipos con más o menos puntos de los que predice su diferencia de goles, por partido."""
    a, b = ajuste if ajuste is not None else ajustar(filas)
    salida = []
    for fila in filas:
        limpia = _limpia(fila)
        if limpia is None or limpia["partidos"] < minimo:
            continue
        xp = puntos_esperados(limpia["gf"], limpia["ga"], limpia["partidos"], a, b)
        # en el suelo o el techo del recorte el modelo no informa: ese residuo es un artefacto
        if xp <= 0.0 or xp >= 3.0 * limpia["partidos"] - 1e-9:
            continue
        residuo = limpia["puntos"] - xp
        salida.append({
            **limpia,
            "categoria": limpia.get("categoria") or "sin categoría",
            "puntos_esperados": round(xp, 2),
            "residuo": round(residuo, 2),
            "residuo_por_partido": round(residuo / limpia["partidos"], 3),
            "xp_por_partido": round(xp / limpia["partidos"], 3),
            "puntos_por_partido": round(limpia["puntos"] / limpia["partidos"], 3),
        })
    salida.sort(key=lambda f: (-f["residuo_por_partido"], -f["partidos"]))
    return salida


def main() -> int:
    # Solo equipos cuyo cómputo cuadra con la clasificación oficial: si a un equipo le
    # falta una jornada o suma partidos de otra fase, su balance no es comparable.
    todos = leer_csv(DATOS / "equipos-validados.csv")
    equipos = [f for f in todos if f.get("cuadra") == "t"]
    tramos = leer_csv(DATOS / "tramos-temporada.csv")

    a, b = ajustar(equipos)
    ranking = residuos(equipos, MINIMO_PARTIDOS, (a, b))
    por_categoria: dict[str, list[dict]] = defaultdict(list)
    for fila in ranking:
        por_categoria[fila["categoria"]].append(fila)

    claves = ("temporada", "categoria", "nombre_publicado", "equipo", "partidos", "gf", "ga",
              "puntos", "puntos_esperados", "residuo", "residuo_por_partido")
    resultado = {
        "equipos_temporada": len(todos),
        "equipos_cuadran_con_oficial": len(equipos),
        "equipos_evaluados": len(ranking),
        "minimo_partidos": MINIMO_PARTIDOS,
        "ajuste": {"a": a, "b": b},
        "mejores_por_residuo": [{k: f[k] for k in claves} for f in ranking[:10]],
        "peores_por_residuo": [{k: f[k] for k in claves} for f in ranking[-10:]],
        "mejores_por_categoria": {
            categoria: [
                {k: f[k] for k in ("temporada", "equipo", "partidos", "puntos",
                                   "puntos_esperados", "residuo_por_partido")}
                for f in grupo[:3]
            ]
            for categoria, grupo in sorted(por_categoria.items()) if categoria
        },
        "tramos_temporada": tramos,
    }
    (DATOS / "analisis.json").write_text(
        json.dumps(resultado, ensure_ascii=False, indent=1), encoding="utf-8"
    )

    print(f"Equipos-temporada: {len(todos)} · cuadran con la oficial: {len(equipos)} "
          f"· evaluados (>= {MINIMO_PARTIDOS} partidos): {len(ranking)}")
    print(f"Ajuste: puntos/partido = {a} + {b} · (diferencia de goles/partido)")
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
