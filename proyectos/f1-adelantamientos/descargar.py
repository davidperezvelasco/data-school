#!/usr/bin/env python
"""F1 · descarga los resultados de todas las carreras con el cliente jolpica.

Fuente: API pública jolpica (`https://api.jolpi.ca/ergast/f1/`), la continuación
mantenida de Ergast. No hay paquete instalable con el nombre `jolpica-f1` en PyPI
(comprobado el 2026-11-16: `pip install jolpica-f1` → no matching distribution),
así que este fichero *es* el cliente: habla el mismo protocolo y guarda el JSON
en crudo para no depender de la red al repetir el análisis.

    python descargar.py            # todo: 1950 → última temporada publicada
    python descargar.py --desde 2000

Salida:
    data/raw/resultados-<temporada>.json   JSON en crudo, tal cual llega
    data/raw/huellas.json                  sha256 de cada fichero crudo
    data/resultados.csv                    una fila por piloto y carrera
    data/validacion.json                   conteos y comprobaciones
"""

from __future__ import annotations

import argparse
import csv
import hashlib
import json
import pathlib
import time
import urllib.error
import urllib.request
from datetime import date

RAIZ = pathlib.Path(__file__).resolve().parent
DATOS = RAIZ / "data"
CRUDO = DATOS / "raw"
BASE = "https://api.jolpi.ca/ergast/f1"
CABECERAS = {"User-Agent": "data-school-f1/1.0 (proyecto de aprendizaje, datos publicos)"}
PAGINA = 100          # la API no sirve más de 100 resultados por página
PAUSA = 1.2           # cortesía entre peticiones (la API devuelve 429 si se va rápido)
REINTENTOS = 6

COLUMNAS = [
    "temporada", "ronda", "carrera", "fecha", "circuito_id", "circuito", "pais", "ciudad",
    "piloto_id", "piloto", "escuderia_id", "escuderia",
    "parrilla", "orden_meta", "posicion_texto", "puntos", "estado", "clasificado",
    "vuelta_rapida", "vuelta_rapida_seg",
]


def descargar_json(ruta: str) -> dict:
    """GET con reintentos; si la API responde 429, espera de verdad antes de insistir."""
    url = f"{BASE}/{ruta}"
    ultimo: Exception | None = None
    for intento in range(1, REINTENTOS + 1):
        try:
            peticion = urllib.request.Request(url, headers=CABECERAS)
            with urllib.request.urlopen(peticion, timeout=90) as respuesta:
                return json.loads(respuesta.read())
        except urllib.error.HTTPError as error:
            ultimo = error
            espera = 20 * intento if error.code == 429 else 2 * intento
            print(f"    HTTP {error.code} en {ruta}; espero {espera} s", flush=True)
            if intento < REINTENTOS:
                time.sleep(espera)
        except (urllib.error.URLError, TimeoutError, json.JSONDecodeError) as error:
            ultimo = error
            if intento < REINTENTOS:
                time.sleep(3 * intento)
    raise RuntimeError(f"No se pudo descargar {url}: {ultimo}")


def temporadas(desde: int) -> list[int]:
    datos = descargar_json("seasons.json?limit=200")
    lista = [int(s["season"]) for s in datos["MRData"]["SeasonTable"]["Seasons"]]
    return sorted(t for t in lista if t >= desde)


def resultados_temporada(temporada: int) -> dict:
    """Todas las carreras de una temporada, paginando de 100 en 100."""
    carreras: dict[tuple, dict] = {}
    total = None
    offset = 0
    while total is None or offset < total:
        datos = descargar_json(f"{temporada}/results.json?limit={PAGINA}&offset={offset}")
        mr = datos["MRData"]
        total = int(mr["total"])
        for carrera in mr["RaceTable"]["Races"]:
            clave = (int(carrera["round"]), carrera["Circuit"]["circuitId"])
            carreras.setdefault(clave, {**carrera, "Results": []})["Results"].extend(
                carrera["Results"]
            )
        if not mr["RaceTable"]["Races"]:
            break
        offset += PAGINA
        time.sleep(PAUSA)
    # el reparto por páginas puede cortar una carrera a la mitad: se reordena por ronda
    return {
        "temporada": temporada,
        "carreras": [carreras[k] for k in sorted(carreras)],
    }


def entero(valor) -> int | None:
    """La API antigua devuelve números como texto y a veces no los devuelve."""
    try:
        return int(valor)
    except (TypeError, ValueError):
        return None


def fila_de(carrera: dict, resultado: dict, temporada: int) -> dict:
    estado = resultado["status"]
    # Lapped = dio vueltas pero le faltaban: está clasificado. Disqualified y DNS no.
    clasificado = estado in ("Finished", "Lapped") or estado.startswith("+")
    vuelta = resultado.get("FastestLap") or {}
    tiempo_vuelta = (vuelta.get("Time") or {}).get("time")
    return {
        "temporada": temporada,
        "ronda": int(carrera["round"]),
        "carrera": carrera["raceName"],
        "fecha": carrera.get("date", ""),
        "circuito_id": carrera["Circuit"]["circuitId"],
        "circuito": carrera["Circuit"]["circuitName"],
        "pais": carrera["Circuit"]["Location"].get("country", ""),
        "ciudad": carrera["Circuit"]["Location"].get("locality", ""),
        "piloto_id": resultado["Driver"]["driverId"],
        "piloto": f"{resultado['Driver'].get('givenName','')} {resultado['Driver'].get('familyName','')}".strip(),
        "escuderia_id": resultado["Constructor"]["constructorId"],
        "escuderia": resultado["Constructor"]["name"],
        "parrilla": entero(resultado.get("grid")),
        # 1950–1959 no traen positionOrder: se usa position, que es el mismo puesto
        "orden_meta": entero(resultado.get("positionOrder")) or entero(resultado.get("position")),
        "posicion_texto": resultado["positionText"],
        "puntos": float(resultado["points"]),
        "estado": estado,
        "clasificado": clasificado,
        "vuelta_rapida": bool(tiempo_vuelta),
        "vuelta_rapida_seg": segundos(tiempo_vuelta) if tiempo_vuelta else "",
    }


def segundos(texto: str) -> float:
    """'1:32.608' → 92.608"""
    if ":" in texto:
        minutos, resto = texto.split(":")
        return round(int(minutos) * 60 + float(resto), 3)
    return round(float(texto), 3)


def sha256(ruta: pathlib.Path) -> str:
    return hashlib.sha256(ruta.read_bytes()).hexdigest()


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--desde", type=int, default=1950)
    args = ap.parse_args()

    CRUDO.mkdir(parents=True, exist_ok=True)
    lista = temporadas(args.desde)
    filas: list[dict] = []
    por_temporada: dict[int, dict] = {}
    huellas: dict[str, str] = {}

    print(f"Temporadas a descargar: {len(lista)} ({lista[0]}–{lista[-1]})")
    for temporada in lista:
        destino = CRUDO / f"resultados-{temporada}.json"
        if destino.exists():
            # reanudar: si ya está descargada y se puede leer, no se pide otra vez
            datos = json.loads(destino.read_text(encoding="utf-8"))
        else:
            datos = resultados_temporada(temporada)
            destino.write_text(json.dumps(datos, ensure_ascii=False, indent=1), encoding="utf-8")
        huellas[destino.name] = sha256(destino)
        carreras = datos["carreras"]
        filas_temporada = [fila_de(c, r, temporada) for c in carreras for r in c["Results"]]
        filas.extend(filas_temporada)
        por_temporada[temporada] = {
            "carreras": len(carreras),
            "filas": len(filas_temporada),
            "pilotos": len({f["piloto_id"] for f in filas_temporada}),
        }
        print(f"  {temporada}: {len(carreras):>3} carreras · {len(filas_temporada):>4} filas", flush=True)

    # CSV ordenado y estable
    filas.sort(key=lambda f: (f["temporada"], f["ronda"], f["orden_meta"] or 999, f["piloto_id"]))
    csv_destino = DATOS / "resultados.csv"
    with csv_destino.open("w", newline="", encoding="utf-8") as salida:
        escritor = csv.DictWriter(salida, fieldnames=COLUMNAS)
        escritor.writeheader()
        escritor.writerows(filas)

    (CRUDO / "huellas.json").write_text(
        json.dumps({"generado": date.today().isoformat(), "ficheros": huellas}, indent=1, ensure_ascii=False),
        encoding="utf-8",
    )

    # --- validación: lo que se comprueba antes de analizar -------------------
    claves = [(f["temporada"], f["ronda"], f["piloto_id"]) for f in filas]
    # En los años 50 un piloto podía correr dos coches en la misma carrera (relevos y coches
    # compartidos). Son filas legítimas de la fuente: se cuentan y se apartan del análisis.
    duplicados = len(claves) - len(set(claves))
    temporadas_duplicadas = sorted({c[0] for c in claves if claves.count(c) > 1})
    sin_parrilla = [f for f in filas if f["parrilla"] is None]
    sin_meta = [f for f in filas if f["orden_meta"] is None]
    parrillas_raras = [f for f in filas if f["parrilla"] is not None and not (0 <= f["parrilla"] <= 40)]
    metas_raras = [f for f in filas if f["orden_meta"] is not None and not (1 <= f["orden_meta"] <= 40)]
    temporadas_sin_carrera = [t for t, v in por_temporada.items() if v["carreras"] == 0]
    carreras = len({(f["temporada"], f["ronda"]) for f in filas})

    validacion = {
        "generado": date.today().isoformat(),
        "fuente": f"{BASE}/seasons.json → results.json",
        "temporadas": len(lista),
        "primera_temporada": lista[0],
        "ultima_temporada": lista[-1],
        "carreras": carreras,
        "filas": len(filas),
        "pilotos_distintos": len({f["piloto_id"] for f in filas}),
        "circuitos_distintos": len({f["circuito_id"] for f in filas}),
        "duplicados_temporada_ronda_piloto": duplicados,
        "temporadas_con_duplicados": temporadas_duplicadas,
        "nota_duplicados": "pilotos con dos coches en la misma carrera (años 50); se apartan del cálculo",
        "sin_puesto_salida": len(sin_parrilla),
        "sin_puesto_meta": len(sin_meta),
        "parrilla_fuera_de_rango": len(parrillas_raras),
        "orden_meta_fuera_de_rango": len(metas_raras),
        "temporadas_sin_carreras": temporadas_sin_carrera,
        "por_temporada": por_temporada,
        "sha256_csv": sha256(csv_destino),
        "sha256_crudos": huellas,
    }
    (DATOS / "validacion.json").write_text(
        json.dumps(validacion, ensure_ascii=False, indent=1), encoding="utf-8"
    )

    print(f"\nTotal: {len(filas)} filas · {carreras} carreras · {len(lista)} temporadas")
    print(f"Filas duplicadas (dos coches, años 50): {duplicados} · sin parrilla: {len(sin_parrilla)} · sin meta: {len(sin_meta)} "
          f"· parrilla rara: {len(parrillas_raras)} · meta rara: {len(metas_raras)}")
    print(f"sha256 CSV: {validacion['sha256_csv']}")
    if parrillas_raras or metas_raras or temporadas_sin_carrera or sin_meta:
        print("AVISO: la validación encontró algo que hay que mirar")
        return 1
    print("Validación OK")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
