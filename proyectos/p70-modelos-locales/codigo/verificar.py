#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Puerta del proyecto P70: comprueba de verdad las medidas del modo simulado.

Es offline: no habla con Ollama ni con ninguna API y no lanza procesos hijos. Importa
`medir.py` y `comparar.py`, ejecuta sus `main()` sobre la semilla fija, recalcula el resumen
desde el CSV y comprueba el determinismo y la comparación.

Uso:
    python verificar.py

Termina con `RESULTADO: VERDE` (exit 0) si todas las comprobaciones pasan.
"""

from __future__ import annotations

import contextlib
import csv
import io
import json
import shutil
import statistics
import sys
from pathlib import Path

import comparar
import medir

BASE = Path(__file__).resolve().parent
SALIDA = BASE / "resultados" / "medidas.csv"
RESUMEN = BASE / "resultados" / "resumen.json"
COMPARACION = BASE / "resultados" / "comparacion.csv"
TMP = BASE / "resultados" / "verificacion"

# La salida se fuerza a UTF-8: la puerta lanza este script con stdout redirigido y la consola de
# Windows en cp1252 no puede escribir «·», «—» ni «≤».
for _flujo in (sys.stdout, sys.stderr):
    if hasattr(_flujo, "reconfigure"):
        _flujo.reconfigure(encoding="utf-8")

comprobaciones = 0
fallos: list[str] = []


def check(condicion: bool, mensaje: str) -> bool:
    """Una comprobación, una línea. Si falla, se anota y el resultado final será ROJO."""
    global comprobaciones
    comprobaciones += 1
    if condicion:
        print(f"OK   · {mensaje}")
    else:
        print(f"FALLA· {mensaje}")
        fallos.append(mensaje)
    return condicion


def ejecutar_main(modulo, argumentos: list[str]) -> tuple[int, str]:
    """Llama al main() del módulo en el mismo proceso y captura lo que imprime."""
    buffer = io.StringIO()
    with contextlib.redirect_stdout(buffer):
        codigo = modulo.main(argumentos)
    return codigo, buffer.getvalue()


def percentil(valores: list[float], p: float) -> float:
    ordenados = sorted(valores)
    if len(ordenados) == 1:
        return ordenados[0]
    posicion = (len(ordenados) - 1) * p / 100
    inferior = int(posicion)
    if inferior == posicion:
        return ordenados[inferior]
    return ordenados[inferior] + (ordenados[inferior + 1] - ordenados[inferior]) * (posicion - inferior)


# Paso 1 · La ficha del modelo: licencia, gating, idioma y tamaño
# Por qué: un modelo sin licencia clara no entra, y el idioma decide qué mide la batería.
# Salida esperada: apache-2.0, gated=false, 134.515.008 parámetros y language=[en].
# Si falla: KeyError en cardData → la captura del Hub está incompleta.
ficha = json.loads((BASE / "datos-ejemplo" / "modelo-ficha.json").read_text(encoding="utf-8"))
check(ficha.get("id") == "HuggingFaceTB/SmolLM2-135M-Instruct",
      "la ficha es del modelo SmolLM2-135M-Instruct")
check(ficha.get("cardData", {}).get("license") == "apache-2.0",
      "la licencia del modelo es apache-2.0")
check(ficha.get("gated") is False, "el modelo no está restringido (gated=false)")
check(ficha.get("safetensors", {}).get("total") == 134515008,
      "la ficha declara 134.515.008 parámetros")
check(ficha.get("cardData", {}).get("language") == ["en"],
      "la ficha declara que el modelo es de inglés")

prompts = json.loads((BASE / "prompts.json").read_text(encoding="utf-8"))
check(len(prompts) == 6 and len({p["id"] for p in prompts}) == 6,
      "hay 6 prompts fijos con id único")

# Paso 2 · Ejecuta el modo simulado real del proyecto
# Por qué: la puerta ejecuta el mismo comando que el README, no una función interna.
# Salida esperada: exit 0, 18 filas y un resumen con p50/p95.
# Si falla: exit 2 → modo mal elegido; exit 1 → error de lectura de prompts o ficha.
codigo, salida = ejecutar_main(medir, ["--simulado"])
check(codigo == 0, f"medir.py --simulado sale con 0; salió {codigo}")
check("18 filas" in salida, "la salida anuncia 18 filas (6 prompts × 3 repeticiones)")
check(SALIDA.is_file(), "se ha escrito resultados/medidas.csv")
check(RESUMEN.is_file(), "se ha escrito resultados/resumen.json")

# Paso 3 · Revisa el CSV: forma, recuento y rangos
# Por qué: un CSV con filas de menos o valores absurdos invalida cualquier mediana.
# Salida esperada: 18 filas, 6 de calentamiento, TTFT y caudal positivos y memoria de ~271 MB.
# Si falla: 0 filas → el CSV se escribió vacío; memoria 0 → no se midió con el modelo cargado.
with SALIDA.open(encoding="utf-8", newline="") as fichero:
    lector = csv.DictReader(fichero)
    campos = lector.fieldnames
    filas = list(lector)
check(campos == ["modo", "modelo", "prompt_id", "repeticion", "calentamiento",
                 "ttft_ms", "tokens", "eval_duration_ms", "tokens_s", "memoria_mb"],
      "el CSV tiene las diez columnas del contrato")
check(len(filas) == 18, f"el CSV tiene 18 filas (tiene {len(filas)})")
check(sum(1 for f in filas if f["calentamiento"] == "si") == 6,
      "hay 6 filas marcadas como calentamiento (la primera de cada prompt)")
check(sum(1 for f in filas if f["calentamiento"] == "no") == 12,
      "hay 12 medidas útiles para el resumen")
check(all(float(f["ttft_ms"]) > 0 and float(f["tokens_s"]) > 0 for f in filas),
      "todos los TTFT y tokens/s son positivos")
check(all(0 < float(f["tokens_s"]) < 100 for f in filas),
      "el caudal simulado está en un rango razonable (0–100 tokens/s)")
check(all(250 <= float(f["memoria_mb"]) <= 290 for f in filas),
      "la memoria simulada ronda los 271 MB del modelo")
check(all(f["modo"] == "simulado" and f["modelo"] == "smollm2:135m" for f in filas),
      "todas las filas son del modo simulado y del modelo declarado")

# Paso 4 · Recalcula el resumen: p50/p95, mediana y licencia
# Por qué: no se cree el resumen que escribe el propio programa; se recalcula desde las filas.
# Salida esperada: las cifras del JSON coinciden con las recalculadas y p50 ≤ p95.
# Si falla: diferencia de más de 0,01 → el resumen usa otra muestra (p. ej. incluye calentamiento).
resumen = json.loads(RESUMEN.read_text(encoding="utf-8"))
utiles = [f for f in filas if f["calentamiento"] == "no"]
ttfts = [float(f["ttft_ms"]) for f in utiles]
caudales = [float(f["tokens_s"]) for f in utiles]
memorias = [float(f["memoria_mb"]) for f in utiles]
check(abs(resumen["ttft_p50_ms"] - percentil(ttfts, 50)) < 0.01,
      "el p50 del resumen coincide con el recalculado desde el CSV")
check(abs(resumen["ttft_p95_ms"] - percentil(ttfts, 95)) < 0.01,
      "el p95 del resumen coincide con el recalculado desde el CSV")
check(resumen["ttft_p50_ms"] <= resumen["ttft_p95_ms"], "p50 ≤ p95 en el resumen")
check(abs(resumen["tokens_s_mediana"] - statistics.median(caudales)) < 0.01,
      "la mediana de tokens/s coincide con la recalculada")
check(resumen["medidas_utiles"] == 12 and resumen["calentamiento_descartado"] is True,
      "el resumen declara 12 medidas útiles y el calentamiento descartado")
check(resumen["memoria_mb_mediana"] is not None and 250 <= resumen["memoria_mb_mediana"] <= 290,
      "la memoria mediana está en el entorno de los 271 MB")
check(resumen["licencia_modelo"] == "apache-2.0",
      "el resumen cita la licencia del modelo")

# Paso 5 · Determinismo: misma semilla, mismo CSV
# Por qué: sin determinismo, la puerta no podría comparar y el lector no podría reproducir.
# Salida esperada: el CSV de la segunda ejecución es idéntico byte a byte.
# Si falla: se usa random sin semilla, el reloj o el orden del sistema de ficheros.
TMP.mkdir(parents=True, exist_ok=True)
try:
    segundo, _ = ejecutar_main(medir, [
        "--simulado",
        "--salida", "resultados/verificacion/medidas.csv",
        "--resumen", "resultados/verificacion/resumen.json",
    ])
    check(segundo == 0, "la segunda ejecución del modo simulado sale con 0")
    check((TMP / "medidas.csv").read_bytes() == SALIDA.read_bytes(),
          "dos ejecuciones con la misma semilla producen el mismo CSV")
finally:
    if TMP.exists():
        shutil.rmtree(TMP)

# Paso 6 · Comparación remota y modo real presentes
# Por qué: el entregable incluye comparar; y el modo real debe existir aunque la puerta no lo ejecute.
# Salida esperada: comparacion.csv con local y remoto, aviso de modelos distintos y --ollama en la ayuda.
# Si falla: falta comparacion.csv → comparar.py no encontró el CSV local o la captura remota.
codigo_comparar, salida_comparar = ejecutar_main(comparar, [])
check(codigo_comparar == 0, f"comparar.py sale con 0; salió {codigo_comparar}")
check("modelos distintos" in salida_comparar,
      "la comparación declara que los modelos son distintos")
with COMPARACION.open(encoding="utf-8", newline="") as fichero:
    filas_comparacion = list(csv.DictReader(fichero))
check(len(filas_comparacion) == 2, "la comparación tiene dos filas (local y remoto)")
check({f["modo"] for f in filas_comparacion} == {"local", "remoto"},
      "la comparación distingue local y remoto")
check(any(f["modo"] == "remoto" and f["memoria_mb"] == "" for f in filas_comparacion),
      "el remoto deja la memoria sin dato (no se puede medir desde aquí)")
buffer_ayuda = io.StringIO()
with contextlib.redirect_stdout(buffer_ayuda), contextlib.suppress(SystemExit):
    medir.main(["--help"])
ayuda = buffer_ayuda.getvalue()
check("--ollama" in ayuda and "--simulado" in ayuda,
      "medir.py ofrece los modos --simulado y --ollama")

# Cierre
print()
if fallos:
    print(f"RESULTADO: ROJO — {len(fallos)} de {comprobaciones} comprobaciones sin cumplir")
    sys.exit(1)
print(f"RESULTADO: VERDE — {comprobaciones} comprobaciones pasan")
sys.exit(0)
