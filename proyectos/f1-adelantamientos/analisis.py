#!/usr/bin/env python
"""F1 · posiciones ganadas y perdidas de la parrilla a la meta.

Lee `data/resultados.csv` (lo escribe descargar.py) y calcula **dos medidas distintas**, que no
se pueden mezclar:

  1. **Parrilla completa** — todos los que salen, con el abandono en la posición final que le
     asigna la clasificación. Es lo que se ve en la hoja de tiempos. Incluye el efecto de las
     retiradas: si el de delante se rompe, tú acabas más arriba sin haber adelantado.
  2. **Solo los que llegan** — se reordenan los clasificados entre sí y se compara su orden de
     salida con el de llegada. Mide movimiento de verdad: una permutación, que suma cero.

Y se separa por circuito y por tramo (1950–1999 / 2000+). Las dos medidas se publican juntas
para no atribuir a «adelantar» lo que es «que se retiren los de delante».

    python analisis.py       # escribe data/analisis.json e imprime el resumen
"""

from __future__ import annotations

import csv
import json
import pathlib
from collections import defaultdict

RAIZ = pathlib.Path(__file__).resolve().parent
DATOS = RAIZ / "data"
UMBRAL_CIRCUITO = 20
TRAMOS = [("1950-1999", 1950, 1999), ("2000+", 2000, 9999)]


# --- cálculo ---------------------------------------------------------------

def sin_duplicados(filas: list[dict]) -> tuple[list[dict], int]:
    """Quita las carreras en las que un piloto figura dos veces (dos coches, años 50)."""
    vistas = set()
    unicas = []
    apartadas = 0
    for fila in filas:
        clave = (int(fila["temporada"]), int(fila["ronda"]), fila["piloto_id"])
        if clave in vistas:
            apartadas += 1
            continue
        vistas.add(clave)
        unicas.append(fila)
    return unicas, apartadas


def delta_puesto(parrilla: int, orden_meta: int) -> int | None:
    """Puestos ganados (positivo) o perdidos (negativo). None si salió desde boxes (parrilla 0)."""
    if parrilla is None or orden_meta is None or parrilla <= 0:
        return None
    return parrilla - orden_meta


def deltas_carrera(filas: list[dict]) -> list[dict]:
    """Por carrera: deltas brutos (todos) y deltas entre los que llegan (reordenados)."""
    por_carrera: dict[tuple, list[dict]] = defaultdict(list)
    for fila in filas:
        por_carrera[(int(fila["temporada"]), int(fila["ronda"]))].append(fila)

    salida = []
    for (temporada, ronda), grupo in sorted(por_carrera.items()):
        grupo = [f for f in grupo if f["parrilla"] > 0]
        if not grupo:
            continue
        bruto = [delta_puesto(f["parrilla"], f["orden_meta"]) for f in grupo]
        bruto = [d for d in bruto if d is not None]

        llegan = [f for f in grupo if f["clasificado"]]
        clasificados: list[int] = []
        if len(llegan) >= 2:
            orden_salida = {f["piloto_id"]: i + 1 for i, f in enumerate(sorted(llegan, key=lambda f: f["parrilla"]))}
            for i, fila in enumerate(sorted(llegan, key=lambda f: f["orden_meta"])):
                clasificados.append(orden_salida[fila["piloto_id"]] - (i + 1))

        salida.append({
            "temporada": temporada,
            "ronda": ronda,
            "circuito_id": grupo[0]["circuito_id"],
            "circuito": grupo[0]["circuito"],
            "pais": grupo[0].get("pais", ""),
            "bruto": bruto,
            "clasificados": clasificados,
        })
    return salida


def resumir(deltas: list[int]) -> dict:
    n = len(deltas)
    if n == 0:
        return {"n": 0, "ganan": 0, "pierden": 0, "quedan_igual": 0, "media": 0.0,
                "media_abs": 0.0, "pct_ganan": 0.0, "pct_pierden": 0.0, "pct_igual": 0.0,
                "mayor_ganancia": 0, "mayor_perdida": 0}
    ganan = [d for d in deltas if d > 0]
    pierden = [d for d in deltas if d < 0]
    return {
        "n": n,
        "ganan": len(ganan),
        "pierden": len(pierden),
        "quedan_igual": n - len(ganan) - len(pierden),
        "media": round(sum(deltas) / n, 3),
        "media_abs": round(sum(abs(d) for d in deltas) / n, 3),
        "pct_ganan": round(100 * len(ganan) / n, 1),
        "pct_pierden": round(100 * len(pierden) / n, 1),
        "pct_igual": round(100 * (n - len(ganan) - len(pierden)) / n, 1),
        "mayor_ganancia": max(deltas),
        "mayor_perdida": min(deltas),
    }


def _agrupar(carreras: list[dict], clave: str) -> dict[str, list[dict]]:
    grupos: dict[str, list[dict]] = defaultdict(list)
    for carrera in carreras:
        grupos[carrera[clave]].append(carrera)
    return grupos


def por_circuito(carreras: list[dict], minimo: int = UMBRAL_CIRCUITO, medida: str = "bruto",
                 minimo_carreras: int = 3) -> list[dict]:
    """Un registro por circuito: cuánto se mueve la parrilla hasta la meta.

    Un circuito con una sola carrera no es un circuito: es una anécdota. Se exigen 3.
    """
    tabla = []
    for circuito_id, grupo in _agrupar(carreras, "circuito_id").items():
        deltas = [d for c in grupo for d in c[medida]]
        r = resumir(deltas)
        if r["n"] < minimo or len(grupo) < minimo_carreras:
            continue
        tabla.append({
            "circuito_id": circuito_id,
            "circuito": grupo[0]["circuito"],
            "pais": grupo[0].get("pais", ""),
            "carreras": len(grupo),
            **r,
        })
    tabla.sort(key=lambda c: (-c["media_abs"], -c["n"]))
    return tabla


def por_tramo(carreras: list[dict], medida: str = "bruto") -> dict:
    salida = {}
    for nombre, desde, hasta in TRAMOS:
        deltas = [d for c in carreras if desde <= c["temporada"] <= hasta for d in c[medida]]
        salida[nombre] = resumir(deltas)
    return salida


def tasa_abandono(carreras: list[dict]) -> dict:
    salida = {}
    for nombre, desde, hasta in TRAMOS:
        grupo = [c for c in carreras if desde <= c["temporada"] <= hasta]
        salidas = sum(len(c["bruto"]) for c in grupo)
        llegan = sum(len(c["clasificados"]) for c in grupo)
        salida[nombre] = {
            "salidas": salidas,
            "llegan": llegan,
            "abandonos_pct": round(100 * (1 - llegan / salidas), 1) if salidas else 0.0,
        }
    return salida


# --- lectura y salida ------------------------------------------------------

def leer(ruta: pathlib.Path) -> list[dict]:
    with ruta.open(encoding="utf-8") as entrada:
        filas = list(csv.DictReader(entrada))
    for fila in filas:
        fila["temporada"] = int(fila["temporada"])
        fila["ronda"] = int(fila["ronda"])
        fila["parrilla"] = int(fila["parrilla"])
        fila["orden_meta"] = int(fila["orden_meta"])
        fila["clasificado"] = fila["clasificado"] == "True"
    return filas


def main() -> int:
    filas_brutas = leer(DATOS / "resultados.csv")
    filas, duplicadas = sin_duplicados(filas_brutas)
    carreras = deltas_carrera(filas)

    bruto = [d for c in carreras for d in c["bruto"]]
    clasif = [d for c in carreras for d in c["clasificados"]]

    resultado = {
        "fuente": "jolpica-f1 (api.jolpi.ca), resultados de todas las carreras",
        "filas_totales": len(filas_brutas),
        "filas_unicas": len(filas),
        "filas_apartadas_por_duplicado": duplicadas,
        "carreras": len(carreras),
        "parrilla_completa": resumir(bruto),
        "solo_los_que_llegan": resumir(clasif),
        "por_tramo_parrilla_completa": por_tramo(carreras, "bruto"),
        "por_tramo_los_que_llegan": por_tramo(carreras, "clasificados"),
        "abandonos": tasa_abandono(carreras),
        "circuitos_parrilla_completa": por_circuito(carreras, UMBRAL_CIRCUITO, "bruto"),
        "circuitos_los_que_llegan": por_circuito(carreras, UMBRAL_CIRCUITO, "clasificados")[:10],
        "circuitos_evaluados": len(por_circuito(carreras, UMBRAL_CIRCUITO, "bruto")),
    }
    (DATOS / "analisis.json").write_text(
        json.dumps(resultado, ensure_ascii=False, indent=1), encoding="utf-8"
    )

    g = resultado["parrilla_completa"]
    print(f"Carreras: {len(carreras)} · salidas: {g['n']} · filas apartadas: {duplicadas}")
    print(f"Parrilla completa: gana {g['pct_ganan']} % · pierde {g['pct_pierden']} % · igual {g['pct_igual']} % "
          f"· movimiento medio {g['media_abs']} puestos")
    l = resultado["solo_los_que_llegan"]
    print(f"Solo los que llegan: n={l['n']} · gana {l['pct_ganan']} % · pierde {l['pct_pierden']} % "
          f"· movimiento medio {l['media_abs']} puestos")
    for tramo, r in resultado["por_tramo_parrilla_completa"].items():
        print(f"  {tramo}: n={r['n']} movimiento {r['media_abs']} · "
              f"abandonos {resultado['abandonos'][tramo]['abandonos_pct']} %")
    print("\nCircuitos con más movimiento:")
    for c in resultado["circuitos_parrilla_completa"][:5]:
        print(f"  {c['circuito'][:38]:<38} n={c['n']:<5} movimiento {c['media_abs']:.2f}")
    print("\nCircuitos con menos movimiento:")
    for c in resultado["circuitos_parrilla_completa"][-5:]:
        print(f"  {c['circuito'][:38]:<38} n={c['n']:<5} movimiento {c['media_abs']:.2f}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
