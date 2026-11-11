#!/usr/bin/env python3
"""Ingesta paginada de la API de GitHub (P68): Link, ETag, backoff y catálogo curado.

Dos modos:

    python ingesta.py --sin-red          # usa las 3 páginas JSON de datos-ejemplo/; no toca la red
    python ingesta.py --org apache       # fuente real; lee GITHUB_TOKEN si existe, si no va sin token

La ingesta pagina con la cabecera `Link`, cachea con `ETag`/`If-None-Match`, espera si GitHub responde
403/429, deduplica por `id` y escribe un catálogo curado con la licencia de cada repositorio.
"""
from __future__ import annotations

import argparse
import csv
import json
import os
import sys
import time
from dataclasses import dataclass
from datetime import date
from pathlib import Path
from typing import Any
from urllib.error import HTTPError, URLError
from urllib.request import Request, urlopen

RAIZ = Path(__file__).resolve().parent
DATOS_EJEMPLO = RAIZ / "datos-ejemplo"
CABECERAS_BASE = {
    "Accept": "application/vnd.github+json",
    "X-GitHub-Api-Version": "2022-11-28",
    "User-Agent": "data-school-p68",
}
# Licencias que permiten reutilizar con atribución. El resto no entra en el catálogo.
LICENCIAS_PERMITIDAS = {"MIT", "Apache-2.0", "BSD-3-Clause", "BSD-2-Clause", "ISC", "MPL-2.0"}
CAMPOS_CATALOGO = ["id", "full_name", "html_url", "spdx_id", "stars", "pushed_at", "consultado"]


@dataclass
class Respuesta:
    """Lo que devuelve el transporte: estado, cabeceras ya en minúsculas y cuerpo crudo."""

    url: str
    estado: int
    cabeceras: dict[str, str]
    cuerpo: bytes

    @property
    def json(self) -> Any:
        return json.loads(self.cuerpo.decode("utf-8")) if self.cuerpo else None


def normalizar(cabeceras: Any) -> dict[str, str]:
    return {str(clave).lower(): str(valor) for clave, valor in dict(cabeceras).items()}


def cargar_env(ruta: Path) -> None:
    # Paso 1 · Carga el token de .env si existe; nunca se escribe en el repositorio
    # Por qué: la clave va en una variable de entorno (o en .env, que no se empaqueta) y el código se
    #          limita a leerla; así el ZIP se puede compartir sin secretos.
    # Salida esperada: ninguna línea si no hay .env; el modo --sin-red no necesita token.
    # Si falla: si el token está mal, GitHub responde 401; se borra la variable y se prueba sin ella.
    if not ruta.exists():
        return
    for linea in ruta.read_text(encoding="utf-8").splitlines():
        linea = linea.strip()
        if not linea or linea.startswith("#") or "=" not in linea:
            continue
        clave, valor = linea.split("=", 1)
        os.environ.setdefault(clave.strip(), valor.strip())


class TransporteLocal:
    """Transporte sin red: sirve las páginas capturadas de datos-ejemplo/ y simula sus cabeceras."""

    def __init__(self, carpeta: Path) -> None:
        self.carpeta = carpeta
        self.fixture = json.loads((carpeta / "paginas.json").read_text(encoding="utf-8"))
        self.paginas: dict[str, dict[str, Any]] = self.fixture["paginas"]
        self.url_inicial = self.fixture["url_inicial"]
        self.limite = int(self.fixture.get("limite", 60))
        self.fecha = self.fixture.get("fecha", "2026-11-06")
        self.peticiones = 0
        self.intentos: dict[str, int] = {}

    def cuota_inicial(self) -> dict[str, str]:
        return {"limite": str(self.limite), "restante": str(self.limite), "reset": "1794000000"}

    def get(self, url: str, cabeceras: dict[str, str] | None = None) -> Respuesta:
        cabeceras = cabeceras or {}
        ficha = self.paginas.get(url)
        if ficha is None:
            return Respuesta(url, 404, {"x-ratelimit-remaining": "0"}, b"[]")
        self.peticiones += 1
        cabeceras_respuesta = {
            "etag": ficha["etag"],
            "x-ratelimit-limit": str(self.limite),
            "x-ratelimit-remaining": str(max(0, self.limite - self.peticiones)),
            "x-ratelimit-reset": "1794000000",
        }
        enlaces = []
        if ficha.get("siguiente"):
            enlaces.append(f'<{ficha["siguiente"]}>; rel="next"')
        if ficha.get("ultima"):
            enlaces.append(f'<{ficha["ultima"]}>; rel="last"')
        if enlaces:
            cabeceras_respuesta["link"] = ", ".join(enlaces)

        # Respuesta condicional: si el cliente manda el ETag que ya tiene, el servidor ahorra el cuerpo.
        if cabeceras.get("If-None-Match") == ficha["etag"]:
            return Respuesta(url, 304, cabeceras_respuesta, b"")

        # Límite simulado: la primera petición sin ETag a la página 2 responde 429 con Retry-After.
        intentos = self.intentos.get(url, 0)
        self.intentos[url] = intentos + 1
        limite = ficha.get("limite_simulado")
        if limite and intentos == 0:
            cabeceras_respuesta["retry-after"] = str(limite["retry_after"])
            return Respuesta(url, int(limite["estado"]), cabeceras_respuesta, b'{"message":"rate limited"}')

        return Respuesta(url, 200, cabeceras_respuesta, (self.carpeta / ficha["fichero"]).read_bytes())


class TransporteRed:
    """Transporte real contra https://api.github.com/ (solo en el modo sin --sin-red)."""

    def __init__(self, org: str, token: str | None = None) -> None:
        self.url_inicial = f"https://api.github.com/orgs/{org}/repos?per_page=100&page=1"
        self.cabeceras = dict(CABECERAS_BASE)
        if token:
            self.cabeceras["Authorization"] = f"Bearer {token}"

    def cuota_inicial(self) -> dict[str, str]:
        respuesta = self.get("https://api.github.com/rate_limit")
        return {
            "limite": respuesta.cabeceras.get("x-ratelimit-limit", "?"),
            "restante": respuesta.cabeceras.get("x-ratelimit-remaining", "?"),
            "reset": respuesta.cabeceras.get("x-ratelimit-reset", "?"),
        }

    def get(self, url: str, cabeceras: dict[str, str] | None = None) -> Respuesta:
        peticion = Request(url, headers={**self.cabeceras, **(cabeceras or {})})
        try:
            with urlopen(peticion, timeout=30) as respuesta:
                return Respuesta(url, respuesta.status, normalizar(respuesta.headers), respuesta.read())
        except HTTPError as error:  # 4xx y 5xx llegan por aquí, con cabeceras
            return Respuesta(url, error.code, normalizar(error.headers), error.read())
        except URLError as error:
            raise RuntimeError(f"sin conexión con {url}: {error.reason}") from error


def siguiente_url(link: str | None) -> str | None:
    """Devuelve la URL de rel=\"next\" del Link; None en la última página."""
    for parte in (link or "").split(","):
        trozos = parte.split(";")
        if len(trozos) >= 2 and 'rel="next"' in trozos[1]:
            return trozos[0].strip().strip("<>")
    return None


def esperar_segundos(respuesta: Respuesta, ahora: float | None = None) -> int:
    # Paso 5 · Calcula cuánto esperar tras un 403 o un 429
    # Por qué: GitHub manda `Retry-After` o el instante de reanque en `X-RateLimit-Reset`; dormir 60
    #          segundos fijos puede ser demasiado poco o demasiado. La espera sale de la cabecera.
    # Salida esperada: "espera: 2 s (429, Retry-After)" en el ejemplo local; en real, el valor de la API.
    # Si falla: si no llega ninguna de las dos cabeceras, se espera 60 s como último recurso.
    if "retry-after" in respuesta.cabeceras:
        try:
            return max(1, int(respuesta.cabeceras["retry-after"]))
        except ValueError:
            pass
    if "x-ratelimit-reset" in respuesta.cabeceras:
        try:
            return max(1, int(respuesta.cabeceras["x-ratelimit-reset"]) - int(ahora if ahora else time.time()))
        except ValueError:
            pass
    return 60


def cargar_cache(ruta: Path) -> dict[str, dict[str, Any]]:
    if not ruta.exists():
        return {}
    return json.loads(ruta.read_text(encoding="utf-8"))


def pedir_con_cache(
    transporte: TransporteLocal | TransporteRed, url: str, cache: dict[str, dict[str, Any]]
) -> tuple[Respuesta, bool, Any]:
    # Paso 4 · Cachea con ETag: manda If-None-Match y reutiliza el cuerpo si llega un 304
    # Por qué: la petición condicional evita volver a descargar lo que no ha cambiado; el ETag y el
    #          cuerpo se guardan juntos, porque un 304 sin cuerpo necesita el cuerpo anterior.
    # Salida esperada: primera ejecución con estados 200 y cache llena; segunda con 304 y cuerpos de caché.
    # Si falla: un 304 sin cuerpo en caché → guarda siempre `etag` y `cuerpo` en la misma entrada.
    entrada = cache.get(url, {})
    cabeceras = {"If-None-Match": entrada["etag"]} if entrada.get("etag") else {}
    respuesta = transporte.get(url, cabeceras)
    if respuesta.estado == 304 and entrada.get("cuerpo") is not None:
        return respuesta, True, entrada["cuerpo"]
    if 200 <= respuesta.estado < 300:
        cache[url] = {"etag": respuesta.cabeceras.get("etag", ""), "cuerpo": respuesta.json}
        return respuesta, False, cache[url]["cuerpo"]
    return respuesta, False, None


def paginar(
    transporte: TransporteLocal | TransporteRed,
    cache: dict[str, dict[str, Any]],
    limite_paginas: int = 10,
    dormir: Any = time.sleep,
) -> dict[str, Any]:
    # Paso 3 · Recorre las páginas con Link y reintenta después de un 403 o un 429
    # Por qué: el número de páginas no se adivina: `Link` trae rel="next" y la última página no lo trae.
    #          Un 429 no se reintenta en caliente: se espera lo que diga la cabecera y se repite la URL.
    # Salida esperada: "páginas: 3 · peticiones: 4 (200,429,200,200)" en el ejemplo local.
    # Si falla: si el bucle no termina, revisa `siguiente_url`: puede devolver la misma URL en bucle.
    url = transporte.url_inicial
    repositorios: list[dict[str, Any]] = []
    paginas_datos: list[list[dict[str, Any]]] = []
    registros: list[dict[str, Any]] = []
    esperas: list[int] = []
    intentos: dict[str, int] = {}
    while url and len(paginas_datos) < limite_paginas:
        respuesta, desde_cache, cuerpo = pedir_con_cache(transporte, url, cache)
        registros.append(
            {
                "url": url,
                "estado": respuesta.estado,
                "restante": respuesta.cabeceras.get("x-ratelimit-remaining", ""),
                "desde_cache": desde_cache,
            }
        )
        if respuesta.estado in (403, 429):
            intentos[url] = intentos.get(url, 0) + 1
            if intentos[url] > 2:  # no se reintenta para siempre
                raise RuntimeError(f"límite de GitHub persistente en {url}")
            espera = esperar_segundos(respuesta)
            esperas.append(espera)
            print(f"  límite {respuesta.estado} en {url} -> espera {espera} s")
            dormir(espera)
            continue
        if respuesta.estado == 304 and cuerpo is not None:
            pass  # cuerpo recuperado de la caché
        elif 200 <= respuesta.estado < 300 and cuerpo is not None:
            pass
        else:
            raise RuntimeError(f"respuesta inesperada {respuesta.estado} en {url}")
        repositorios.extend(cuerpo)
        paginas_datos.append(cuerpo)
        url = siguiente_url(respuesta.cabeceras.get("link"))
    return {"repositorios": repositorios, "paginas": paginas_datos, "registros": registros, "esperas": esperas}


def deduplicar(repositorios: list[dict[str, Any]]) -> list[dict[str, Any]]:
    # Paso 6 · Deduplica por id y se queda con la foto más reciente
    # Por qué: una página puede repetir un repositorio por un reintento; el nombre cambia si se
    #          renombra, pero el id de GitHub es estable. Gana el `pushed_at` más nuevo.
    # Salida esperada: "repositorios brutos: 8 · únicos: 7" en el ejemplo local.
    # Si falla: si salen duplicados, estás usando `full_name` o `html_url` como clave.
    vistos: dict[int, dict[str, Any]] = {}
    for repositorio in repositorios:
        anterior = vistos.get(repositorio["id"])
        if anterior is None or repositorio.get("pushed_at", "") > anterior.get("pushed_at", ""):
            vistos[repositorio["id"]] = repositorio
    return [vistos[clave] for clave in sorted(vistos)]


def curar(repositorios: list[dict[str, Any]]) -> tuple[list[dict[str, Any]], list[dict[str, str]]]:
    # Paso 7 · Cura licencias y límites: el catálogo no es el volcado del snapshot
    # Por qué: público no significa libre. Se excluyen forks, archivados y licencias que no permiten
    #          reutilizar con atribución, y cada exclusión guarda su motivo.
    # Salida esperada: "catálogo: 3 · excluidos: 4 (sin licencia 1, licencia no permitida 1, archivado 1, fork 1)".
    # Si falla: si `license` es null, `(r.get("license") or {})` evita el AttributeError.
    catalogo: list[dict[str, Any]] = []
    excluidos: list[dict[str, str]] = []
    for repositorio in repositorios:
        spdx = (repositorio.get("license") or {}).get("spdx_id") or ""
        if repositorio.get("fork"):
            excluidos.append({"id": str(repositorio["id"]), "full_name": repositorio["full_name"], "motivo": "fork"})
        elif repositorio.get("archived"):
            excluidos.append({"id": str(repositorio["id"]), "full_name": repositorio["full_name"], "motivo": "archivado"})
        elif spdx not in LICENCIAS_PERMITIDAS:
            motivo = f"licencia no permitida: {spdx}" if spdx else "sin licencia"
            excluidos.append({"id": str(repositorio["id"]), "full_name": repositorio["full_name"], "motivo": motivo})
        else:
            catalogo.append(repositorio)
    return catalogo, excluidos


def escribir_salidas(
    destino: Path,
    fecha: str,
    paginas: list[list[dict[str, Any]]],
    registros: list[dict[str, Any]],
    catalogo: list[dict[str, Any]],
    excluidos: list[dict[str, str]],
    cache: dict[str, dict[str, Any]],
) -> dict[str, Path]:
    # Paso 8 · Escribe snapshot, caché, catálogo, excluidos y la cuota usada
    # Por qué: el snapshot es la evidencia fechada de lo que devolvió la API; el catálogo es la lectura
    #          curada. Se separan para poder repetir la curaduría sin volver a llamar a la API.
    # Salida esperada: rutas impresas al final de la ejecución, con 3 páginas y caché con 3 ETag.
    # Si falla: PermissionError → el catálogo está abierto en Excel; ciérralo y repite.
    snapshot = destino / "data" / "snapshot" / fecha
    cache_dir = destino / "data" / "cache"
    resultados = destino / "resultados"
    snapshot.mkdir(parents=True, exist_ok=True)
    cache_dir.mkdir(parents=True, exist_ok=True)
    resultados.mkdir(parents=True, exist_ok=True)

    for numero, cuerpo in enumerate(paginas, start=1):
        (snapshot / f"pagina-{numero}.json").write_text(
            json.dumps(cuerpo, ensure_ascii=False, indent=2), encoding="utf-8"
        )
    (cache_dir / "etag.json").write_text(json.dumps(cache, ensure_ascii=False, indent=2), encoding="utf-8")

    catalogo_csv = destino / "data" / "catalogo.csv"
    with catalogo_csv.open("w", newline="", encoding="utf-8") as fichero:
        escritor = csv.writer(fichero)
        escritor.writerow(CAMPOS_CATALOGO)
        for repositorio in sorted(catalogo, key=lambda r: r["id"]):
            escritor.writerow(
                [
                    repositorio["id"],
                    repositorio["full_name"],
                    repositorio["html_url"],
                    (repositorio.get("license") or {}).get("spdx_id", ""),
                    repositorio.get("stargazers_count", ""),
                    repositorio.get("pushed_at", ""),
                    fecha,
                ]
            )

    excluidos_csv = destino / "data" / "excluidos.csv"
    with excluidos_csv.open("w", newline="", encoding="utf-8") as fichero:
        escritor = csv.DictWriter(fichero, fieldnames=["id", "full_name", "motivo"])
        escritor.writeheader()
        escritor.writerows(sorted(excluidos, key=lambda r: int(r["id"])))

    cuota_csv = resultados / "cuota.csv"
    with cuota_csv.open("w", newline="", encoding="utf-8") as fichero:
        escritor = csv.DictWriter(fichero, fieldnames=["url", "estado", "restante", "desde_cache"])
        escritor.writeheader()
        escritor.writerows(registros)

    return {
        "snapshot": snapshot,
        "cache": cache_dir / "etag.json",
        "catalogo": catalogo_csv,
        "excluidos": excluidos_csv,
        "cuota": cuota_csv,
    }


def ejecutar_ingesta(
    transporte: TransporteLocal | TransporteRed,
    destino: Path = RAIZ,
    fecha: str | None = None,
    dormir: Any = time.sleep,
    limite_paginas: int = 10,
) -> dict[str, Any]:
    """Una ejecución completa: pagina, deduplica, cura y escribe. Devuelve las cifras para imprimir."""
    destino = Path(destino)
    fecha = fecha or getattr(transporte, "fecha", None) or date.today().isoformat()
    cache = cargar_cache(destino / "data" / "cache" / "etag.json")
    recorrido = paginar(transporte, cache, limite_paginas=limite_paginas, dormir=dormir)
    unicos = deduplicar(recorrido["repositorios"])
    catalogo, excluidos = curar(unicos)
    rutas = escribir_salidas(
        destino, fecha, recorrido["paginas"], recorrido["registros"], catalogo, excluidos, cache
    )
    return {
        "paginas": len(recorrido["paginas"]),
        "peticiones": len(recorrido["registros"]),
        "estados": [registro["estado"] for registro in recorrido["registros"]],
        "esperas": recorrido["esperas"],
        "brutos": len(recorrido["repositorios"]),
        "unicos": len(unicos),
        "catalogo": len(catalogo),
        "excluidos": len(excluidos),
        "motivos": sorted({excluido["motivo"] for excluido in excluidos}),
        "rutas": rutas,
    }


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Ingesta paginada de GitHub con caché ETag (P68)")
    parser.add_argument("--sin-red", action="store_true", help="usa los JSON de datos-ejemplo/ (sin API)")
    parser.add_argument("--org", default="apache", help="organización o usuario de GitHub (modo con red)")
    parser.add_argument("--paginas", type=int, default=10, help="tope de páginas por ejecución")
    parser.add_argument("--destino", type=Path, default=RAIZ, help="carpeta donde escribir data/ y resultados/")
    args = parser.parse_args(argv)

    cargar_env(RAIZ / ".env")

    # Paso 1 · Declara el alcance, el presupuesto y el transporte (real o sin red)
    # Por qué: antes de gastar cuota se decide cuántas páginas se piden y con qué credencial; el modo
    #          --sin-red hace el mismo recorrido con las páginas capturadas, sin tocar la red.
    # Salida esperada: "modo: sin red (datos-ejemplo)" o "modo: red (org apache)".
    # Si falla: URLError en modo red → revisa la conexión; el modo --sin-red no la necesita.
    if args.sin_red:
        transporte: TransporteLocal | TransporteRed = TransporteLocal(DATOS_EJEMPLO)
        print("modo: sin red (datos-ejemplo)")
    else:
        transporte = TransporteRed(args.org, token=os.environ.get("GITHUB_TOKEN"))
        print(f"modo: red (org {args.org}) · token {'sí' if os.environ.get('GITHUB_TOKEN') else 'no'}")

    # Paso 2 · Lee la cuota antes de gastar: /rate_limit no consume peticiones
    # Por qué: el límite es 60/h sin token y 5.000/h con token; saber cuánto queda evita cortar a mitad.
    # Salida esperada: "cuota: 60/60 · reset 1794000000" (local) o el valor real de la API.
    # Si falla: si `restante` es 0, no lances la ingesta; espera al `reset`.
    cuota = transporte.cuota_inicial()
    print(f"cuota: {cuota['restante']}/{cuota['limite']} peticiones · reset {cuota['reset']}")

    esperas: list[int] = []
    if args.sin_red:
        dormir = lambda segundos: esperas.append(segundos)  # no se duerme: solo se registra
    else:
        dormir = time.sleep

    try:
        cifras = ejecutar_ingesta(transporte, destino=args.destino, dormir=dormir, limite_paginas=args.paginas)
    except Exception as exc:
        print(f"FALLO: {exc}")
        return 1

    print(f"páginas: {cifras['paginas']} · peticiones: {cifras['peticiones']} ({','.join(map(str, cifras['estados']))})")
    print(f"esperas por límite: {sum(cifras['esperas'])} s" + (" (simuladas, no se duerme)" if args.sin_red else ""))
    print(f"repositorios brutos: {cifras['brutos']} · únicos: {cifras['unicos']}")
    print(f"catálogo: {cifras['catalogo']} · excluidos: {cifras['excluidos']} ({', '.join(cifras['motivos'])})")
    rutas = cifras["rutas"]
    print(f"snapshot: {rutas['snapshot'].relative_to(RAIZ).as_posix()}/pagina-*.json")
    print(f"catálogo: {rutas['catalogo'].relative_to(RAIZ).as_posix()}")
    print(f"cuota: {rutas['cuota'].relative_to(RAIZ).as_posix()}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
