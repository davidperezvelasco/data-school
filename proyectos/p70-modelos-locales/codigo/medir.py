#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Mide un modelo de lenguaje servido en local: TTFT, tokens/s, p50/p95 y memoria.

Dos modos, con el mismo formato de salida:

    python medir.py --simulado     # sin modelos ni red: datos deterministas (semilla fija)
    python medir.py --ollama       # real: habla con Ollama en http://localhost:11434

El modo simulado existe para que el proyecto se pueda ejecutar y verificar en cualquier
máquina; el modo real es el que produce las cifras que se publican.

Escribe:
    resultados/medidas.csv   una fila por prompt y repetición
    resultados/resumen.json  p50/p95 de TTFT, mediana de tokens/s y de memoria
"""

from __future__ import annotations

import argparse
import csv
import json
import math
import random
import statistics
import sys
import time
import urllib.error
import urllib.request
from pathlib import Path

BASE = Path(__file__).resolve().parent

# La salida se fuerza a UTF-8: la puerta puede lanzar este script con la salida redirigida y la
# consola de Windows en cp1252, que no sabe escribir «·», «—» ni «≤».
for _flujo in (sys.stdout, sys.stderr):
    if hasattr(_flujo, "reconfigure"):
        _flujo.reconfigure(encoding="utf-8")
CAMPOS = ("modo", "modelo", "prompt_id", "repeticion", "calentamiento",
          "ttft_ms", "tokens", "eval_duration_ms", "tokens_s", "memoria_mb")
SEED_POR_DEFECTO = 20261106


def leer_json(ruta: Path) -> dict | list:
    return json.loads(ruta.read_text(encoding="utf-8"))


def percentil(valores: list[float], p: float) -> float:
    """Percentil con interpolación lineal; sin numpy, para no añadir dependencias."""
    if not valores:
        raise ValueError("no hay valores para calcular el percentil")
    ordenados = sorted(valores)
    if len(ordenados) == 1:
        return ordenados[0]
    posicion = (len(ordenados) - 1) * p / 100
    inferior, superior = math.floor(posicion), math.ceil(posicion)
    if inferior == superior:
        return ordenados[inferior]
    return ordenados[inferior] + (ordenados[superior] - ordenados[inferior]) * (posicion - inferior)


# Paso 1 · Lee la ficha del modelo y los prompts fijos ─────────────────────────────
# Por qué: la licencia y el idioma se leen antes de medir; la batería se congela antes de ver salidas.
# Salida esperada: 6 prompts y una licencia «apache-2.0» con gated=false.
# Si falla: FileNotFoundError → ejecuta desde codigo/ o pasa --prompts/--ficha con la ruta.
def cargar_entradas(prompts_path: Path, ficha_path: Path) -> tuple[list[dict], dict]:
    prompts = leer_json(prompts_path)
    ficha = leer_json(ficha_path)
    if not isinstance(prompts, list) or not prompts:
        raise ValueError("prompts.json debe ser una lista no vacía")
    if not isinstance(ficha, dict):
        raise ValueError("modelo-ficha.json debe ser un objeto")
    return prompts, ficha


# Paso 2 · Simula las medidas con semilla fija (modo sin modelos) ──────────────────
# Por qué: la puerta y el lector tienen que poder ejecutar el proyecto sin GPU, sin Ollama y sin red.
# Salida esperada: 18 filas (6 prompts × 3 repeticiones) deterministas y la primera como calentamiento.
# Si falla: dos ejecuciones dan CSV distinto → se está usando random sin semilla o el reloj.
def medir_simulado(prompts: list[dict], repeticiones: int, seed: int, modelo: str) -> list[dict]:
    rng = random.Random(seed)
    filas = []
    for caso in prompts:
        # Modelo de juguete: el TTFT y el caudal dependen del prompt de forma estable.
        base_ttft = 120.0 + 2.1 * len(caso["prompt"])
        for repeticion in range(1, repeticiones + 1):
            ttft_ms = base_ttft + repeticion * 3.5 + rng.uniform(-6.0, 6.0)
            tokens = 20 + (len(caso["prompt"]) % 9)
            tokens_s = 36.0 + (len(caso["prompt"]) % 7) + rng.uniform(-1.5, 1.5)
            eval_duration_ms = tokens / tokens_s * 1000
            memoria_mb = 271.0 + rng.uniform(-6.0, 6.0)
            filas.append({
                "modo": "simulado",
                "modelo": modelo,
                "prompt_id": caso["id"],
                "repeticion": repeticion,
                "calentamiento": "si" if repeticion == 1 else "no",
                "ttft_ms": round(ttft_ms, 2),
                "tokens": tokens,
                "eval_duration_ms": round(eval_duration_ms, 2),
                "tokens_s": round(tokens_s, 2),
                "memoria_mb": round(memoria_mb, 1),
            })
    return filas


# Paso 3 · Mide contra Ollama de verdad, en streaming ─────────────────────────────
# Por qué: el TTFT solo se puede medir si se pide en streaming; el caudal sale del objeto final.
# Salida esperada: ttft_ms > 0, tokens = num_predict y tokens_s = eval_count / eval_duration.
# Si falla: URLError → Ollama no está arrancado (`ollama serve`) o el puerto no es 11434.
def medir_ollama(prompt: str, modelo: str, url: str, num_predict: int) -> dict:
    cuerpo = json.dumps({
        "model": modelo,
        "prompt": prompt,
        "stream": True,
        "options": {"temperature": 0, "num_predict": num_predict},
    }).encode("utf-8")
    peticion = urllib.request.Request(
        f"{url.rstrip('/')}/api/generate", data=cuerpo,
        headers={"Content-Type": "application/json"},
    )
    inicio = time.perf_counter()
    primer_token, final = None, None
    with urllib.request.urlopen(peticion, timeout=120) as respuesta:
        for linea in respuesta:
            if not linea.strip():
                continue
            objeto = json.loads(linea)
            if objeto.get("response") and primer_token is None:
                primer_token = time.perf_counter()
            if objeto.get("done"):
                final = objeto
    if primer_token is None or final is None:
        raise RuntimeError("Ollama no devolvió tokens; revisa el modelo y la versión")
    ttft_ms = (primer_token - inicio) * 1000
    eval_ms = final["eval_duration"] / 1e6
    return {
        "ttft_ms": round(ttft_ms, 2),
        "tokens": final["eval_count"],
        "eval_duration_ms": round(eval_ms, 2),
        "tokens_s": round(final["eval_count"] / (final["eval_duration"] / 1e9), 2),
    }


# Paso 4 · Mide la memoria que ocupa el modelo cargado ────────────────────────────
# Por qué: la memoria es del servicio, no del fichero; `/api/ps` la dice con el modelo en memoria.
# Salida esperada: memoria_mb ≈ tamaño del modelo en RAM/VRAM (None si no está cargado).
# Si falla: None en todas las filas → el modelo se descargó entre peticiones; repite la medición.
def memoria_ollama(url: str, modelo: str) -> float | None:
    try:
        with urllib.request.urlopen(f"{url.rstrip('/')}/api/ps", timeout=5) as respuesta:
            datos = json.loads(respuesta.read().decode("utf-8"))
    except (urllib.error.URLError, TimeoutError, json.JSONDecodeError):
        return None
    for cargado in datos.get("models", []):
        if cargado.get("name") == modelo or cargado.get("model") == modelo:
            return round(cargado.get("size", 0) / (1024 * 1024), 1)
    return None


# Paso 5 · Ejecuta la batería completa y escribe las filas ────────────────────────
# Por qué: un CSV con una fila por prompt y repetición permite recalcular todo sin repetir la medición.
# Salida esperada: medidas.csv con 18 filas y la columna `calentamiento` marcando la primera.
# Si falla: csv.Error de campos → alguna fila no tiene las diez columnas de CAMPOS.
def ejecutar(prompts: list[dict], repeticiones: int, seed: int, modelo: str,
             modo: str, url: str, num_predict: int) -> list[dict]:
    if modo == "simulado":
        return medir_simulado(prompts, repeticiones, seed, modelo)
    filas = []
    for caso in prompts:
        for repeticion in range(1, repeticiones + 1):
            medida = medir_ollama(caso["prompt"], modelo, url, num_predict)
            filas.append({
                "modo": "ollama",
                "modelo": modelo,
                "prompt_id": caso["id"],
                "repeticion": repeticion,
                "calentamiento": "si" if repeticion == 1 else "no",
                "memoria_mb": memoria_ollama(url, modelo),
                **medida,
            })
    return filas


# Paso 6 · Resume con las medidas útiles: la repetición 1 es calentamiento ────────
# Por qué: incluir la carga del modelo en el TTFT infla la cifra y no representa al servicio caliente.
# Salida esperada: p50 ≤ p95, tokens/s mediana positiva y memoria mediana no nula.
# Si falla: p50 > p95 → el percentil está mal calculado o los datos están desordenados.
def resumir(filas: list[dict], ficha: dict, prompts: int, repeticiones: int) -> dict:
    utiles = [f for f in filas if f["calentamiento"] == "no"]
    ttfts = [f["ttft_ms"] for f in utiles]
    caudales = [f["tokens_s"] for f in utiles]
    memorias = [f["memoria_mb"] for f in utiles if f["memoria_mb"] is not None]
    return {
        "modelo": filas[0]["modelo"] if filas else "",
        "modo": filas[0]["modo"] if filas else "",
        "prompts": prompts,
        "repeticiones": repeticiones,
        "calentamiento_descartado": True,
        "medidas_utiles": len(utiles),
        "ttft_p50_ms": round(percentil(ttfts, 50), 2),
        "ttft_p95_ms": round(percentil(ttfts, 95), 2),
        "tokens_s_mediana": round(statistics.median(caudales), 2),
        "memoria_mb_mediana": round(statistics.median(memorias), 1) if memorias else None,
        "licencia_modelo": ficha.get("cardData", {}).get("license", "no declarada"),
    }


# Paso 7 · CLI y salida: un comando, dos modos, mismos ficheros ────────────────────
# Por qué: cambiar de simulado a real no debe cambiar el formato; solo la fuente de las medidas.
# Salida esperada: resumen con p50/p95, tokens/s y memoria, y exit 0.
# Si falla: "elige un solo modo" → pasaste --simulado y --ollama a la vez.
def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Mide TTFT, tokens/s y memoria de un modelo local.")
    modo = parser.add_mutually_exclusive_group()
    modo.add_argument("--simulado", action="store_true",
                      help="datos deterministas con semilla fija; no necesita modelos ni red")
    modo.add_argument("--ollama", action="store_true",
                      help="mide contra Ollama en --ollama-url (requiere el modelo descargado)")
    parser.add_argument("--prompts", default="prompts.json")
    parser.add_argument("--ficha", default="datos-ejemplo/modelo-ficha.json")
    parser.add_argument("--salida", default="resultados/medidas.csv")
    parser.add_argument("--resumen", default="resultados/resumen.json")
    parser.add_argument("--repeticiones", type=int, default=3)
    parser.add_argument("--seed", type=int, default=SEED_POR_DEFECTO)
    parser.add_argument("--modelo", default="smollm2:135m")
    parser.add_argument("--ollama-url", default="http://localhost:11434")
    parser.add_argument("--num-predict", type=int, default=32)
    args = parser.parse_args(argv)

    elegido = "ollama" if args.ollama else "simulado"
    prompts, ficha = cargar_entradas(BASE / args.prompts, BASE / args.ficha)

    print(f"== Medición · modo {elegido} · modelo {args.modelo} · "
          f"{len(prompts)} prompts × {args.repeticiones} repeticiones ==")
    try:
        filas = ejecutar(prompts, args.repeticiones, args.seed, args.modelo,
                         elegido, args.ollama_url, args.num_predict)
    except urllib.error.URLError as error:
        print(f"ERROR: no se pudo hablar con Ollama en {args.ollama_url}: {error.reason}")
        print("Comprueba `ollama serve` y que el modelo esté descargado con `ollama pull`.")
        return 2

    salida = BASE / args.salida
    salida.parent.mkdir(parents=True, exist_ok=True)
    with salida.open("w", encoding="utf-8", newline="") as fichero:
        escritor = csv.DictWriter(fichero, fieldnames=CAMPOS)
        escritor.writeheader()
        escritor.writerows(filas)

    informe = resumir(filas, ficha, len(prompts), args.repeticiones)
    salida_resumen = BASE / args.resumen
    salida_resumen.parent.mkdir(parents=True, exist_ok=True)
    salida_resumen.write_text(json.dumps(informe, ensure_ascii=False, indent=2) + "\n",
                              encoding="utf-8")

    print(f"{len(filas)} filas escritas en {args.salida} "
          f"(la repetición 1 es calentamiento y se descarta del resumen)")
    print(f"TTFT p50: {informe['ttft_p50_ms']} ms · p95: {informe['ttft_p95_ms']} ms")
    print(f"tokens/s (mediana): {informe['tokens_s_mediana']} · "
          f"memoria (mediana): {informe['memoria_mb_mediana']} MB")
    print(f"Licencia del modelo: {informe['licencia_modelo']}")
    print(f"RESULTADO: {len(filas)} filas · {informe['medidas_utiles']} medidas útiles")
    return 0


if __name__ == "__main__":
    sys.exit(main())
