#!/usr/bin/env python
"""Finanzas · PVPC del primer trimestre de 2024: validación y cálculo del ahorro.

Lee el CSV descargado de Red Eléctrica (2.184 filas de precio horario), comprueba que el
periodo está completo teniendo en cuenta el cambio de hora del 31 de marzo, calcula media,
mediana, precio por hora del día y la simulación de 270 kWh al mes.

    python precios.py            # imprime el resumen de la ficha
"""

from __future__ import annotations

import csv
import statistics
from decimal import Decimal, ROUND_HALF_UP
from collections import defaultdict
from pathlib import Path

DATOS = Path(__file__).resolve().parent / "data" / "precios-luz-2024.csv"
KWH_MES = 270


def leer() -> list[tuple[str, int, float]]:
    with DATOS.open(encoding="utf-8") as entrada:
        return [(f["fecha"], int(f["hora"]), float(f["precio_eur_mwh"]))
                for f in csv.DictReader(entrada)]


def validar(filas: list[tuple[str, int, float]]) -> dict:
    """Cuenta los días y las horas de cada mes, con el cambio de hora del 31 de marzo.

    El trimestre son 91 días: 31 + 29 (2024 es bisiesto) + 31. El 31 de marzo tuvo 23 horas
    por el cambio de hora, y la última hora del trimestre llega con fecha 1 de abril en la
    fuente (es la hora UTC que cierra el día local). Total: 744 + 696 + 743 + 1 = 2184.
    """
    por_mes: dict[str, int] = defaultdict(int)
    por_dia: dict[str, int] = defaultdict(int)
    for fecha, _, _ in filas:
        por_mes[fecha[:7]] += 1
        por_dia[fecha] += 1
    claves = {(fecha, hora) for fecha, hora, _ in filas}
    esperado = {"2024-01": 744, "2024-02": 696, "2024-03": 743, "2024-04": 1}
    return {
        "filas": len(filas),
        "por_mes": dict(por_mes),
        "cuadra": dict(por_mes) == esperado,
        "duplicados": len(filas) - len(claves),
        "dia_corto": min(por_dia.items(), key=lambda x: x[1]),
        "primera": min(filas)[:2],
        "ultima": max(filas)[:2],
    }


def calcular(filas: list[tuple[str, int, float]]) -> dict:
    precios = [p for _, _, p in filas]
    media = statistics.mean(precios)
    mediana = float(Decimal(str(statistics.median(precios))).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP))
    por_hora: dict[int, list[float]] = defaultdict(list)
    por_mes: dict[str, list[float]] = defaultdict(list)
    for fecha, hora, precio in filas:
        por_hora[hora].append(precio)
        por_mes[fecha[:7]].append(precio)

    horas = sorted(((h, statistics.mean(v)) for h, v in por_hora.items()), key=lambda x: x[1])
    barata, cara = horas[0], horas[-1]
    coste_medio = KWH_MES * media / 1000
    coste_barato = KWH_MES * barata[1] / 1000
    return {
        "media": media,
        "mediana": mediana,
        "hora_barata": barata,
        "hora_cara": cara,
        "coste_medio": coste_medio,
        "coste_barato": coste_barato,
        "ahorro_pct": 100 * (1 - coste_barato / coste_medio),
        "por_mes": {m: statistics.mean(v) for m, v in sorted(por_mes.items())},
        "por_hora": dict(horas),
    }


def main() -> int:
    filas = leer()
    v = validar(filas)
    c = calcular(filas)
    print("Validación:", v)
    print(f"Media {c['media']:.2f} €/MWh · mediana {c['mediana']:.2f} €/MWh")
    print(f"Hora más barata: {c['hora_barata'][0]:02d}:00 a {c['hora_barata'][1]:.2f} €/MWh")
    print(f"Hora más cara:   {c['hora_cara'][0]:02d}:00 a {c['hora_cara'][1]:.2f} €/MWh")
    print(f"270 kWh/mes: {c['coste_medio']:.2f} € a precio medio frente a "
          f"{c['coste_barato']:.2f} € a la hora barata -> ahorro {c['ahorro_pct']:.1f} %")
    for mes, precio in c["por_mes"].items():
        print(f"  {mes}: {precio:.2f} €/MWh")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
