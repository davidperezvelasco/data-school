#!/usr/bin/env python3
"""Puerta del proyecto P68 (GitHub como fuente de datos).

Ejecuta la ingesta en modo sin red sobre las páginas de `datos-ejemplo/` y comprueba el resultado de
verdad: paginación con Link, caché condicional, espera tras 429, deduplicación por id y catálogo curado.
La segunda ejecución tiene que resolverse con 304 y con el mismo catálogo. No usa red.

Uso:
    python verificar.py      # 0 si todo cuadra; 1 si algo falla
"""
from __future__ import annotations

import csv
import json
import sys
import tempfile
from pathlib import Path

import ingesta

fallos: list[str] = []
comprobaciones = 0


def ok(condicion: bool, mensaje: str) -> bool:
    global comprobaciones
    comprobaciones += 1
    print(("OK    " if condicion else "FALLO ") + mensaje)
    if not condicion:
        fallos.append(mensaje)
    return condicion


def leer_catalogo(ruta: Path) -> list[dict[str, str]]:
    with ruta.open(encoding="utf-8", newline="") as fichero:
        return list(csv.DictReader(fichero))


def leer_excluidos(ruta: Path) -> list[dict[str, str]]:
    with ruta.open(encoding="utf-8", newline="") as fichero:
        return list(csv.DictReader(fichero))


def main() -> int:
    print("== Puerta del proyecto P68 · GitHub como fuente de datos ==")

    # Paso 1 · Comprueba los datos de ejemplo: 3 páginas con la forma que devuelve la API
    # Por qué: si una página de ejemplo no es una lista de repositorios, todo lo demás mide otra cosa.
    # Salida esperada: "datos-ejemplo: 3 páginas y un fixture con fecha 2026-11-06".
    # Si falla: JSONDecodeError → revisa datos-ejemplo/pagina-*.json (deben ser arrays).
    fixture = json.loads((ingesta.DATOS_EJEMPLO / "paginas.json").read_text(encoding="utf-8"))
    paginas_fixture = sorted(fixture["paginas"])
    tamanos = []
    for clave in sorted(fixture["paginas"]):
        ficha = fixture["paginas"][clave]
        datos = json.loads((ingesta.DATOS_EJEMPLO / ficha["fichero"]).read_text(encoding="utf-8"))
        tamanos.append(len(datos))
    ok(len(paginas_fixture) == 3 and fixture.get("fecha") == "2026-11-06",
       f"datos-ejemplo: {len(paginas_fixture)} páginas y fecha {fixture.get('fecha')}")
    ok(tamanos == [3, 3, 2], f"datos-ejemplo: repositorios por página {tamanos}")

    with tempfile.TemporaryDirectory(prefix="p68-verificacion-") as carpeta:
        destino = Path(carpeta)

        # Paso 2 · Primera ejecución sin red: 4 peticiones, un 429 con espera y 8 repositorios brutos
        # Por qué: el reintento tras el límite es parte del contrato; si no ocurre, la prueba no cubre
        #          el caso y el ejemplo deja de demostrar el backoff.
        # Salida esperada: peticiones 4 con estados 200,429,200,200; esperas [2].
        # Si falla: el transporte local no marcó `limite_simulado` o el bucle no reintenta.
        transporte1 = ingesta.TransporteLocal(ingesta.DATOS_EJEMPLO)
        esperas1: list[int] = []
        cifras1 = ingesta.ejecutar_ingesta(
            transporte1, destino=destino, dormir=lambda segundos: esperas1.append(segundos)
        )
        ok(cifras1["peticiones"] == 4 and cifras1["estados"] == [200, 429, 200, 200],
           f"primera pasada: peticiones {cifras1['peticiones']} con estados {cifras1['estados']}")
        ok(esperas1 == [2], f"el 429 espera lo que dice Retry-After: {esperas1} s")
        ok(cifras1["paginas"] == 3 and cifras1["brutos"] == 8,
           f"paginación: {cifras1['paginas']} páginas y {cifras1['brutos']} repositorios brutos")

        # Paso 3 · Deduplicación por id: la segunda página repite un repositorio con otro pushed_at
        # Por qué: la clave estable de GitHub es `id`; el nombre puede cambiar y una página puede repetir.
        # Salida esperada: "únicos: 7" y beta con pushed_at 2026-10-30 (la foto más reciente).
        # Si falla: "únicos: 8" → se está deduplicando por nombre o no se deduplica.
        ok(cifras1["unicos"] == 7, f"deduplicación: {cifras1['unicos']} repositorios únicos de 8 brutos")
        catalogo1 = leer_catalogo(cifras1["rutas"]["catalogo"])
        beta = next((fila for fila in catalogo1 if fila["id"] == "2"), None)
        ok(beta is not None and beta["pushed_at"] == "2026-10-30T10:00:00Z",
           f"el duplicado se resuelve con la foto más reciente: {beta['pushed_at'] if beta else 'ausente'}")

        # Paso 4 · Catálogo curado: licencias permitidas y exclusiones con motivo
        # Por qué: público no es libre. Se comprueba que el catálogo solo lleva licencias de la lista y
        #          que las cuatro exclusiones del ejemplo están contadas con su motivo.
        # Salida esperada: 3 en el catálogo, 4 excluidos; 3 + 4 = 7 únicos.
        # Si falla: aparece una licencia fuera de la lista o falta un motivo.
        excluidos1 = leer_excluidos(cifras1["rutas"]["excluidos"])
        ok([fila["id"] for fila in catalogo1] == ["1", "2", "5"], f"catálogo: ids {[f['id'] for f in catalogo1]}")
        ok(all(fila["spdx_id"] in ingesta.LICENCIAS_PERMITIDAS for fila in catalogo1),
           f"catálogo: licencias {[f['spdx_id'] for f in catalogo1]}")
        motivos = sorted(fila["motivo"] for fila in excluidos1)
        ok(motivos == ["archivado", "fork", "licencia no permitida: GPL-3.0", "sin licencia"],
           f"excluidos: motivos {motivos}")
        ok(len(catalogo1) + len(excluidos1) == cifras1["unicos"],
           f"catálogo + excluidos = únicos: {len(catalogo1)} + {len(excluidos1)} = {cifras1['unicos']}")

        # Paso 5 · Snapshot fechado: una página por fichero y su recuento cuadra con los brutos
        # Por qué: el snapshot es la evidencia de lo que devolvió la API; se separa del catálogo curado.
        # Salida esperada: 3 ficheros pagina-*.json que suman 8 repositorios.
        # Si falla: faltan páginas → el bucle se cortó antes de la última.
        ficheros = sorted((cifras1["rutas"]["snapshot"]).glob("pagina-*.json"))
        total_snapshot = sum(len(json.loads(f.read_text(encoding="utf-8"))) for f in ficheros)
        ok(len(ficheros) == 3 and total_snapshot == 8, f"snapshot: {len(ficheros)} páginas y {total_snapshot} filas")

        # Paso 6 · Segunda ejecución con la caché: los 3 ETag están y todo se resuelve con 304
        # Por qué: la petición condicional es lo que evita descargar otra vez; si no hay 304, la caché
        #          no está funcionando o no se envía If-None-Match.
        # Salida esperada: peticiones 3 con estados 304,304,304 y el mismo catálogo byte a byte.
        # Si falla: estados 200 → revisa `pedir_con_cache` (ETag y cuerpo guardados juntos).
        cache = json.loads(cifras1["rutas"]["cache"].read_text(encoding="utf-8"))
        ok(len(cache) == 3 and all("etag" in entrada and "cuerpo" in entrada for entrada in cache.values()),
           f"caché: {len(cache)} entradas con ETag y cuerpo")
        catalogo_antes = cifras1["rutas"]["catalogo"].read_bytes()
        transporte2 = ingesta.TransporteLocal(ingesta.DATOS_EJEMPLO)
        cifras2 = ingesta.ejecutar_ingesta(
            transporte2, destino=destino, dormir=lambda segundos: None
        )
        ok(cifras2["peticiones"] == 3 and cifras2["estados"] == [304, 304, 304],
           f"segunda pasada con caché: peticiones {cifras2['peticiones']} con estados {cifras2['estados']}")
        ok(cifras2["rutas"]["catalogo"].read_bytes() == catalogo_antes,
           "segunda pasada: el catálogo sale idéntico al de la primera")

        # Paso 7 · Cuota registrada: cada petición con su estado y el restante de la cabecera
        # Por qué: sin este registro no se puede auditar cuánto costó el snapshot ni cuándo tocó esperar.
        # Salida esperada: resultados/cuota.csv con 3 filas de la segunda pasada, todas 304.
        # Si falla: falta el CSV → la escritura de resultados se saltó.
        with (destino / "resultados" / "cuota.csv").open(encoding="utf-8", newline="") as fichero:
            cuota = list(csv.DictReader(fichero))
        ok(len(cuota) == 3 and all(fila["estado"] == "304" for fila in cuota),
           f"cuota.csv: {len(cuota)} peticiones, estados {[fila['estado'] for fila in cuota]}")

    # Paso 8 · Comprueba que la entrega es offline y sin secretos
    # Por qué: el ZIP se comparte; una clave o una llamada de red en la verificación romperían la promesa.
    # Salida esperada: "la verificación usa el transporte local" y "el código no contiene claves".
    # Si falla: aparece un token en el código o alguien cambió la verificación a la API real.
    ok(isinstance(transporte1, ingesta.TransporteLocal) and isinstance(transporte2, ingesta.TransporteLocal),
       "la verificación usa el transporte local (sin red)")
    codigo = (ingesta.RAIZ / "ingesta.py").read_text(encoding="utf-8")
    ok("ghp_" not in codigo and "github_pat_" not in codigo,
       "ingesta.py no contiene claves ni tokens literales")
    datos = "\n".join(ruta.read_text(encoding="utf-8") for ruta in (ingesta.DATOS_EJEMPLO).glob("*.json"))
    ok("ghp_" not in datos and "github_pat_" not in datos, "los datos de ejemplo no contienen tokens")

    print(f"\ncomprobaciones: {comprobaciones}")
    if fallos:
        print(f"RESULTADO: ROJO — {len(fallos)} comprobación(es) sin cumplir")
        return 1
    print("RESULTADO: VERDE — todas las comprobaciones pasan")
    return 0


if __name__ == "__main__":
    sys.exit(main())
