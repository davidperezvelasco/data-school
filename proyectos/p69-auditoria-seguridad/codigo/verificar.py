#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Puerta del proyecto P69: comprueba de verdad la auditoría del stack de ejemplo.

Es offline: no llama a Docker, a curl ni a la red, y no lanza procesos hijos. Importa
`auditar.py`, ejecuta su `main()` sobre las evidencias de `datos-ejemplo/stack/`, revisa el
JSON resultante y comprueba que el auditor detecta lo que debe detectar y sale con el código
correcto.

Uso:
    python verificar.py

Termina con `RESULTADO: VERDE` (exit 0) si todas las comprobaciones pasan.
"""

from __future__ import annotations

import contextlib
import io
import json
import sys
from pathlib import Path

import auditar

BASE = Path(__file__).resolve().parent
DATOS = BASE / "datos-ejemplo" / "stack"
SALIDA = BASE / "resultados" / "hallazgos.json"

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


def ejecutar_main(argumentos: list[str]) -> tuple[int, str]:
    """Llama a auditar.main() en el mismo proceso y captura lo que imprime."""
    buffer = io.StringIO()
    with contextlib.redirect_stdout(buffer):
        codigo = auditar.main(argumentos)
    return codigo, buffer.getvalue()


# Paso 1 · Ejecuta el auditor sobre las evidencias
# Por qué: la puerta no lee un JSON de ejemplo: ejecuta el programa real que entrega el proyecto.
# Salida esperada: código 1, porque el stack de ejemplo tiene hallazgos graves a propósito.
# Si falla: "no existe la carpeta" → comprueba que existe datos-ejemplo/stack/.
codigo, salida = ejecutar_main(["--datos", str(DATOS), "--salida", str(SALIDA)])
check(codigo == 1, f"auditar.py sale con 1 (graves); salió {codigo}")
check("GRAVES" in salida, "la salida del auditor explica que hay hallazgos graves")
check(SALIDA.is_file(), "se ha escrito resultados/hallazgos.json")

# Paso 2 · Lee el informe y comprueba su forma
# Por qué: un JSON mal formado no se puede revisar; la forma es parte del contrato.
# Salida esperada: un objeto con inventario, cabeceras, tls, hallazgos y resumen.
# Si falla: JSONDecodeError → el auditor terminó antes de escribir el fichero.
informe = json.loads(SALIDA.read_text(encoding="utf-8"))
check(set(informe) >= {"alcance", "inventario", "cabeceras", "tls", "hallazgos", "resumen"},
      "el informe trae alcance, inventario, cabeceras, tls, hallazgos y resumen")
check("sin red" in informe["alcance"] and "terceros" in informe["alcance"],
      "el alcance declara auditoría local, sin red y sin terceros")

# Paso 3 · Inventario: cuatro servicios con su imagen
# Por qué: si el inventario no cuadra, el resto de hallazgos se refiere a otro stack.
# Salida esperada: proxy, db, web y monitor.
# Si falla: 3 servicios → docker-compose-ps.txt perdió una línea.
inventario = informe["inventario"]
check(len(inventario) == 4, f"el inventario tiene 4 servicios (tiene {len(inventario)})")
check({s["servicio"] for s in inventario} == {"proxy", "db", "web", "monitor"},
      "el inventario nombra proxy, db, web y monitor")
check(all(s["imagen"] for s in inventario), "cada servicio del inventario declara su imagen")

# Paso 4 · Hallazgos: recuento, categorías y severidades
# Por qué: el auditor tiene que cubrir las siete familias de comprobación, no solo la fácil.
# Salida esperada: 5 altas y 6 medias; siete categorías representadas.
# Si falla: faltan hallazgos → alguna evidencia no se está leyendo.
hallazgos = informe["hallazgos"]
resumen = informe["resumen"]
check(resumen == {"alta": 5, "media": 6, "baja": 0, "total": 11},
      f"resumen 5 altas / 6 medias / 11 totales; salió {resumen}")
check(len(hallazgos) == 11, "hay 11 hallazgos en el informe")
check({h["categoria"] for h in hallazgos} ==
      {"puertos", "cabeceras", "tls", "secretos", "historial", "usuario", "permisos"},
      "están las siete categorías: puertos, cabeceras, tls, secretos, historial, usuario y permisos")
check(all(h["severidad"] in {"alta", "media", "baja"} for h in hallazgos),
      "todas las severidades son alta, media o baja")
check(all(h["titulo"] and h["evidencia"] and h["recomendacion"] for h in hallazgos),
      "cada hallazgo trae título, evidencia y recomendación")
check(sum(1 for h in hallazgos if h["severidad"] == "alta") == 5,
      "hay 5 hallazgos de severidad alta")

# Paso 5 · Casos concretos: el auditor no solo cuenta, encuentra lo que debe
# Por qué: un auditor que se inventa hallazgos o los pierde no sirve; se comprueba el contenido.
# Salida esperada: el 5432, POSTGRES_PASSWORD, la URL con credenciales, el ARG, root, TLS y 644.
# Si falla: mira el hallazgo concreto; suele ser una evidencia con formato distinto.
texto = json.dumps(informe, ensure_ascii=False)
check(any(h["id"] == "PUERTOS-5432" and "5432" in h["evidencia"] for h in hallazgos),
      "detecta el puerto 5432 publicado en el host")
check(any(h["id"].startswith("SECRETOS-COMPOSE") and "POSTGRES_PASSWORD" in h["evidencia"]
          for h in hallazgos),
      "detecta el secreto en claro POSTGRES_PASSWORD del compose")
check(any(h["id"].startswith("SECRETOS-URL") for h in hallazgos),
      "detecta las credenciales embebidas en la URL de conexión")
check(any(h["categoria"] == "historial" for h in hallazgos),
      "detecta el secreto en el historial de la imagen (ARG)")
check(any(h["id"] == "USUARIO-web" and h["severidad"] == "alta" for h in hallazgos),
      "marca el contenedor web como root y con severidad alta")
check(any(h["id"] == "USUARIO-proxy" and h["severidad"] == "media" for h in hallazgos),
      "marca el proxy root con severidad media")
check(any("strict-transport-security" in h["evidencia"] and "content-security-policy" in h["evidencia"]
          for h in hallazgos),
      "detecta las cabeceras de seguridad ausentes")
check(any("nginx/1.25.1" in h["evidencia"] for h in hallazgos),
      "detecta la fuga de versión del servidor")
check(any("TLSv1.1" in h["evidencia"] for h in hallazgos),
      "detecta el protocolo TLS obsoleto")
check(any(h["id"] == "PERMISOS-.env" and "644" in h["evidencia"] for h in hallazgos),
      "detecta los permisos 644 del .env")

# Paso 6 · Redacción y determinismo
# Por qué: el informe se comparte; no puede repetir el secreto, y dos ejecuciones deben dar lo mismo.
# Salida esperada: el valor de ejemplo no aparece en el JSON y la segunda ejecución coincide.
# Si falla: el secreto se copió en evidencia, o el auditor imprime rutas o fechas variables.
check("ejemplo-no-es-un-secreto" not in texto,
      "el informe no repite el valor del secreto (redactado)")

informe_dos = auditar.cargar_todo(DATOS)
check(informe_dos["hallazgos"] == informe["hallazgos"],
      "dos ejecuciones producen los mismos hallazgos (determinista)")
check(informe_dos["resumen"] == informe["resumen"],
      "dos ejecuciones producen el mismo resumen")

# Cierre
print()
if fallos:
    print(f"RESULTADO: ROJO — {len(fallos)} de {comprobaciones} comprobaciones sin cumplir")
    sys.exit(1)
print(f"RESULTADO: VERDE — {comprobaciones} comprobaciones pasan")
sys.exit(0)
