#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Compara las medidas locales (medir.py) con una captura de latencias de un servicio remoto.

La comparación es honesta: el remoto es otro modelo, otra cuantización y otra máquina.
El script no llama a ninguna API; compara dos ficheros de medidas y escribe una tabla con
la diferencia de TTFT, tokens/s y memoria, dejando escrito que no es el mismo modelo.

Uso:
    python comparar.py
    python comparar.py --local resultados/medidas.csv \
        --remoto datos-ejemplo/medidas-remoto.json --salida resultados/comparacion.csv
"""

from __future__ import annotations

import argparse
import csv
import json
import statistics
import sys
from pathlib import Path

BASE = Path(__file__).resolve().parent

# La salida se fuerza a UTF-8: la puerta puede lanzar este script con la salida redirigida y la
# consola de Windows en cp1252, que no sabe escribir «·», «—» ni «≤».
for _flujo in (sys.stdout, sys.stderr):
    if hasattr(_flujo, "reconfigure"):
        _flujo.reconfigure(encoding="utf-8")


def leer_local(ruta: Path) -> dict:
    """Resume el CSV de medir.py usando solo las medidas útiles (sin calentamiento)."""
    with ruta.open(encoding="utf-8", newline="") as fichero:
        filas = [f for f in csv.DictReader(fichero) if f["calentamiento"] == "no"]
    if not filas:
        raise ValueError("el CSV local no tiene medidas útiles (¿solo calentamiento?)")
    ttfts = [float(f["ttft_ms"]) for f in filas]
    caudales = [float(f["tokens_s"]) for f in filas]
    memorias = [float(f["memoria_mb"]) for f in filas if f["memoria_mb"]]
    return {
        "modo": "local",
        "modelo": filas[0]["modelo"],
        "motor": filas[0]["modo"],
        "ttft_p50_ms": round(percentil(ttfts, 50), 2),
        "ttft_p95_ms": round(percentil(ttfts, 95), 2),
        "tokens_s_mediana": round(statistics.median(caudales), 2),
        "memoria_mb": round(statistics.median(memorias), 1) if memorias else None,
        "prompts": len({f["prompt_id"] for f in filas}),
        "fuente": str(ruta),
    }


def leer_remoto(ruta: Path) -> dict:
    """Resume la captura del remoto: mismas métricas, sin memoria (no se puede medir desde aquí)."""
    datos = json.loads(ruta.read_text(encoding="utf-8"))
    muestras = datos.get("muestras", [])
    if not muestras:
        raise ValueError("la captura remota no trae muestras")
    ttfts = [float(m["ttft_ms"]) for m in muestras]
    caudales = [float(m["tokens_s"]) for m in muestras]
    return {
        "modo": "remoto",
        "modelo": datos.get("modelo", "desconocido"),
        "motor": datos.get("proveedor", "remoto"),
        "ttft_p50_ms": round(percentil(ttfts, 50), 2),
        "ttft_p95_ms": round(percentil(ttfts, 95), 2),
        "tokens_s_mediana": round(statistics.median(caudales), 2),
        "memoria_mb": None,
        "prompts": len({m["prompt_id"] for m in muestras}),
        "fuente": f"{datos.get('proveedor', 'remoto')} · {datos.get('fecha', 'sin fecha')}",
    }


# Paso 1 · Percentiles: la misma fórmula que en medir.py ──────────────────────────
# Por qué: comparar p50 frente a media escondería la cola; los dos lados usan el mismo cálculo.
# Salida esperada: p50 ≤ p95 en las dos filas de la tabla.
# Si falla: p50 > p95 → los datos del CSV están desordenados o el percentil no interpola.
def percentil(valores: list[float], p: float) -> float:
    ordenados = sorted(valores)
    if len(ordenados) == 1:
        return ordenados[0]
    posicion = (len(ordenados) - 1) * p / 100
    inferior = int(posicion)
    if inferior == posicion:
        return ordenados[inferior]
    return ordenados[inferior] + (ordenados[inferior + 1] - ordenados[inferior]) * (posicion - inferior)


# Paso 2 · Compara las dos capturas y deja escrito qué se está comparando ─────────
# Por qué: presentar dos modelos distintos como «velocidad» es el error clásico de este proyecto.
# Salida esperada: dos filas, modelos distintos y una nota que lo declara.
# Si falla: el local no existe → ejecuta antes `python medir.py --simulado`.
def comparar(local: dict, remoto: dict) -> tuple[list[dict], str]:
    mismo_modelo = local["modelo"] == remoto["modelo"]
    if mismo_modelo:
        aviso = "mismo nombre de modelo declarado; aun así, la máquina y la cuantización pueden diferir."
    else:
        aviso = ("modelos distintos: la diferencia incluye modelo, cuantización y máquina; "
                 "no es una medida de velocidad del mismo trabajo.")
    if local["motor"] == "simulado":
        aviso += " El lado local es simulado: sus cifras no son reales hasta ejecutar --ollama."
    filas = []
    for resumen in (local, remoto):
        filas.append({
            "modo": resumen["modo"],
            "modelo": resumen["modelo"],
            "motor": resumen["motor"],
            "prompts": resumen["prompts"],
            "ttft_p50_ms": resumen["ttft_p50_ms"],
            "ttft_p95_ms": resumen["ttft_p95_ms"],
            "tokens_s_mediana": resumen["tokens_s_mediana"],
            "memoria_mb": "" if resumen["memoria_mb"] is None else resumen["memoria_mb"],
        })
    return filas, aviso


# Paso 3 · Escribe la tabla y la imprime: el entregable es el CSV ─────────────────
# Por qué: la comparación se revisa mejor en una tabla que en la consola; el CSV va al repo.
# Salida esperada: comparacion.csv con dos filas y exit 0.
# Si falla: PermissionError al escribir → cierra el CSV en Excel antes de repetir.
def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Compara medidas locales con una captura remota.")
    parser.add_argument("--local", default="resultados/medidas.csv")
    parser.add_argument("--remoto", default="datos-ejemplo/medidas-remoto.json")
    parser.add_argument("--salida", default="resultados/comparacion.csv")
    args = parser.parse_args(argv)

    ruta_local = BASE / args.local
    if not ruta_local.is_file():
        print(f"ERROR: falta {args.local}; ejecuta antes `python medir.py --simulado`.")
        return 2
    local = leer_local(ruta_local)
    remoto = leer_remoto(BASE / args.remoto)
    filas, aviso = comparar(local, remoto)

    salida = BASE / args.salida
    salida.parent.mkdir(parents=True, exist_ok=True)
    campos = ("modo", "modelo", "motor", "prompts", "ttft_p50_ms",
              "ttft_p95_ms", "tokens_s_mediana", "memoria_mb")
    with salida.open("w", encoding="utf-8", newline="") as fichero:
        escritor = csv.DictWriter(fichero, fieldnames=campos)
        escritor.writeheader()
        escritor.writerows(filas)

    print("== Comparación local vs remoto ==")
    print(f"{'modo':7} {'modelo':26} {'TTFT p50':>9} {'TTFT p95':>9} {'tok/s':>7} {'mem MB':>7}")
    for fila in filas:
        memoria = "n/d" if fila["memoria_mb"] == "" else str(fila["memoria_mb"])
        print(f"{fila['modo']:7} {fila['modelo']:26} {fila['ttft_p50_ms']:>9} "
              f"{fila['ttft_p95_ms']:>9} {fila['tokens_s_mediana']:>7} {memoria:>7}")
    print(f"Aviso: {aviso}")
    print(f"RESULTADO: comparación escrita en {args.salida}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
