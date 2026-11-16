#!/usr/bin/env python
"""F1 · ¿dónde está el corte que cambia los datos: 2009 (fin del repostaje) o 2014 (era híbrida)?

Calcula, por tramo, las métricas que usa la ficha (abandonos y movimiento de la parrilla) y
mide si el salto entre tramos es mayor que el ruido entre temporadas.

    python cortes.py
"""

from __future__ import annotations

import csv
import pathlib
import statistics

RAIZ = pathlib.Path(__file__).resolve().parent
DATOS = RAIZ / "data" / "resultados.csv"

TRAMOS = [
    ("1950-2008", 1950, 2008),
    ("2010-2013", 2010, 2013),
    ("2014-2026", 2014, 2026),
]


def leer() -> list[dict]:
    with DATOS.open(encoding="utf-8") as entrada:
        filas = list(csv.DictReader(entrada))
    vistos, unicas = set(), []
    for f in filas:
        clave = (f["temporada"], f["ronda"], f["piloto_id"])
        if clave in vistos:
            continue
        vistos.add(clave)
        unicas.append({
            "temporada": int(f["temporada"]), "ronda": int(f["ronda"]),
            "parrilla": int(f["parrilla"]), "meta": int(f["orden_meta"]),
            "clasificado": f["clasificado"] == "True",
        })
    return unicas


def resumen(filas: list[dict]) -> dict:
    salidas = [f for f in filas if f["parrilla"] > 0]
    if not salidas:
        return {}
    movimiento = [abs(f["parrilla"] - f["meta"]) for f in salidas]
    llegan = [f for f in salidas if f["clasificado"]]
    mov_llegan = [abs(f["parrilla"] - f["meta"]) for f in llegan]
    return {
        "salidas": len(salidas),
        "abandonos_pct": round(100 * (1 - len(llegan) / len(salidas)), 1),
        "movimiento_medio": round(statistics.mean(movimiento), 2),
        "movimiento_llegan": round(statistics.mean(mov_llegan), 2) if mov_llegan else 0.0,
        "pct_arriba": round(100 * sum(1 for d in (f["parrilla"] - f["meta"] for f in salidas) if d > 0) / len(salidas), 1),
    }


def por_temporada(filas: list[dict]) -> dict[int, dict]:
    temporadas: dict[int, list[dict]] = {}
    for f in filas:
        temporadas.setdefault(f["temporada"], []).append(f)
    return {t: resumen(v) for t, v in sorted(temporadas.items())}


def main() -> int:
    filas = leer()
    print("Tramo         salidas  abandonos%  mov.medio  mov.llegan  %arriba")
    for nombre, desde, hasta in TRAMOS:
        grupo = [f for f in filas if desde <= f["temporada"] <= hasta]
        r = resumen(grupo)
        print(f"{nombre:<12} {r['salidas']:>8} {r['abandonos_pct']:>10} "
              f"{r['movimiento_medio']:>10} {r['movimiento_llegan']:>11} {r['pct_arriba']:>8}")

    temporadas = por_temporada(filas)
    print("\nPor temporada (abandonos % y movimiento entre los que llegan):")
    for t, r in temporadas.items():
        if t >= 2004:
            print(f"  {t}: abandonos {r['abandonos_pct']:>5} % · movimiento llegan {r['movimiento_llegan']:.2f} "
                  f"· movimiento todos {r['movimiento_medio']:.2f}")

    # salto entre tramos frente a la variación normal entre temporadas
    def dispersion(desde: int, hasta: int) -> float:
        valores = [r["movimiento_llegan"] for t, r in temporadas.items()
                   if desde <= t <= hasta and r]
        return round(statistics.pstdev(valores), 3)

    print(f"\nDesviación entre temporadas del movimiento (llegan):")
    print(f"  1950-2008: {dispersion(1950, 2008)}")
    print(f"  2010-2026: {dispersion(2010, 2026)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
