# -*- coding: utf-8 -*-
"""Extrae el catálogo real de conceptos (464) desde las fichas del repositorio.

Lee F:/Proyectos/data-school/conceptos/f00..f12/*.md y produce un JSON compacto
con id, titulo, fase, nivel, rutas, tags y resumen de cada concepto, mas los
recuentos por fase/nivel/ruta y las frecuencias de tags. Todo lo que salga en
las maquetas 06/07/10 sale de aqui o de los ficheros fuente del repo.

Usa el frontmatter YAML de cada ficha (pyyaml) y no inventa ningun dato.
"""
import json
import os
from collections import Counter

import yaml

RAIZ = r"F:/Proyectos/data-school/conceptos"

NOMBRES_FASE = {
    0: "Aprender a aprender",
    1: "Fundamentos matemáticos",
    2: "Inferencia y estadística",
    3: "Python, SQL y herramientas",
    4: "Ingeniería de datos",
    5: "Exploración y series temporales",
    6: "Machine learning clásico",
    7: "Deep learning",
    8: "LLMs e IA generativa",
    9: "Finanzas cuantitativas",
    10: "Algoritmos y estructuras",
    11: "Ingeniería de software",
    12: "Comunicación y carrera",
}

NIVELES = ["básico", "intermedio", "avanzado", "experto"]
RUTAS = ["core", "de", "ds", "quant", "alg"]


def leer_frontmatter(ruta):
    with open(ruta, encoding="utf-8") as f:
        texto = f.read()
    if not texto.startswith("---"):
        return None
    fin = texto.find("\n---", 3)
    if fin == -1:
        return None
    bloque = texto[3:fin]
    campos = {}
    for linea in bloque.splitlines():
        linea = linea.rstrip()
        if not linea.strip():
            continue
        clave, sep, valor = linea.partition(": ")
        if not sep:
            continue
        clave = clave.strip()
        valor = valor.strip()
        if clave in ("rutas", "prerequisitos", "tags", "fuentes"):
            try:
                campos[clave] = yaml.safe_load(valor) or []
            except Exception:
                campos[clave] = []
        else:
            if len(valor) >= 2 and valor[0] == '"' and valor[-1] == '"':
                valor = valor[1:-1]
            campos[clave] = valor
    return campos


def main():
    conceptos = []
    errores = []
    for fase in range(13):
        carpeta = os.path.join(RAIZ, f"f{fase:02d}")
        for nombre in sorted(os.listdir(carpeta)):
            if not nombre.endswith(".md"):
                continue
            ruta = os.path.join(carpeta, nombre)
            fm = leer_frontmatter(ruta)
            if not fm:
                errores.append(nombre)
                continue
            cid = fm.get("id", nombre[:-3])
            titulo = fm.get("titulo", "").strip()
            if isinstance(titulo, str) and titulo.startswith('"') and titulo.endswith('"'):
                titulo = titulo[1:-1]
            nivel = fm.get("nivel", "")
            if nivel == "básico":
                nivel = "básico"
            rutas = fm.get("rutas", []) or []
            tags = fm.get("tags", []) or []
            resumen = fm.get("resumen", "") or ""
            conceptos.append({
                "i": cid,
                "t": titulo,
                "f": fase,
                "n": nivel,
                "r": rutas,
                "g": tags,
                "s": resumen,
            })

    conceptos.sort(key=lambda c: (c["f"], c["i"]))

    fases = {}
    for c in conceptos:
        fases.setdefault(c["f"], []).append(c["i"])

    nivel_cnt = Counter(c["n"] for c in conceptos)
    ruta_cnt = Counter()
    for c in conceptos:
        for r in c["r"]:
            ruta_cnt[r] += 1
    tag_cnt = Counter()
    for c in conceptos:
        for g in c["g"]:
            tag_cnt[g] += 1

    # Nombres de fase por carpeta para embeberse en las maquetas
    fases_nombre = {str(f): NOMBRES_FASE.get(f, f"f{f:02d}") for f in range(13)}

    salida = {
        "total": len(conceptos),
        "fases": fases_nombre,
        "conceptos": conceptos,
        "nivel_cnt": dict(sorted(nivel_cnt.items())),
        "ruta_cnt": dict(sorted(ruta_cnt.items())),
        "tag_cnt": dict(tag_cnt.most_common()),
    }

    aqui = os.path.dirname(os.path.abspath(__file__))
    destino = os.path.join(aqui, "conceptos.json")
    with open(destino, "w", encoding="utf-8") as f:
        json.dump(salida, f, ensure_ascii=False, separators=(",", ":"))

    # Resumen legible a stdout
    print(f"total={len(conceptos)} errores={errores}")
    print("nivel:", dict(sorted(nivel_cnt.items())))
    print("ruta:", dict(sorted(ruta_cnt.items())))
    print("fases:", {k: len(v) for k, v in sorted(fases.items())})
    print("tags distintos:", len(tag_cnt))
    print("tags frecuentes:", tag_cnt.most_common(40))
    print("bytes json:", os.path.getsize(destino))


if __name__ == "__main__":
    main()
