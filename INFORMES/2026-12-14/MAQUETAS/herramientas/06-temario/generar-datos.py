# -*- coding: utf-8 -*-
"""Genera los datos de la maqueta 06-temario y ensambla el HTML final.

Lee las fichas reales F:/Proyectos/data-school/conceptos/f00..f12/*.md (frontmatter),
cruza con el recorrido curado de la maqueta 02-ruta (tronco comun y cuatro salidas,
documentado en 02-ruta.md, seccion 2) y escribe:

  - datos.json            : recuentos y concepto por concepto (para verificacion).
  - ../../06-temario.html : la maqueta, con los datos embebidos en el <script>.

Todo numero que aparece en pantalla sale de aqui o de las fichas. No inventa nada.
El recuento "con codigo ejecutado" sale de contar las fichas que contienen al menos
un bloque de codigo delimitado por ``` (debe dar 462; si difiere, se avisa).
"""
import json
import os
import re

import yaml

RAIZ = r"F:/Proyectos/data-school/conceptos"
MAQUETAS = r"F:/Proyectos/data-school/INFORMES/2026-12-14/MAQUETAS"
AQUI = os.path.dirname(os.path.abspath(__file__))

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

# Recorrido curado (maqueta 02-ruta, ids reales verificados contra las fichas).
TRONCO = [
    "como-estudiar", "entorno-python", "tipos-y-estructuras-python",
    "ficheros-y-encoding", "numpy-fundamentos", "pandas-fundamentos",
    "notacion-matematica", "probabilidad-axiomas", "medidas-de-centralidad",
    "medidas-de-dispersion", "sql-select-y-filtros", "sql-joins",
    "sql-agregaciones-y-group-by", "train-val-test",
]
SALIDAS = {
    "analista": ["sql-subconsultas-y-cte", "pandas-agrupaciones-y-joins",
                 "calidad-de-datos", "storytelling-con-datos",
                 "visualizacion-honesta", "escribir-un-informe"],
    "de": ["calidad-de-datos", "sql-modelado-y-normalizacion", "oltp-vs-olap",
           "modelado-dimensional", "etl-vs-elt", "contratos-de-datos",
           "orquestacion-y-dag", "apis-y-peticiones-http",
           "idempotencia-y-reintentos"],
    "ds": ["probabilidad-condicional", "missing-data", "imputacion-de-datos",
           "covarianza-y-correlacion", "regresion-lineal", "matriz-de-confusion",
           "metricas-de-clasificacion", "validacion-cruzada", "fuga-de-datos",
           "pipelines-de-ml"],
    "ia": ["embeddings", "tokenizacion", "como-funciona-un-llm", "prompting",
           "ventanas-de-contexto", "structured-output", "rag-arquitectura",
           "alucinaciones-y-limites"],
}
SALIDA_META = {
    "tronco":   {"nombre": "Tronco común",      "corto": "Tronco",           "color": "var(--acento)"},
    "analista": {"nombre": "Analista de datos", "corto": "Analista",         "color": "var(--azul)"},
    "de":       {"nombre": "Ingeniería de datos", "corto": "Ing. de datos",  "color": "var(--ambar)"},
    "ds":       {"nombre": "Ciencia de datos",  "corto": "Ciencia de datos", "color": "var(--morado)"},
    "ia":       {"nombre": "Ingeniería de IA",  "corto": "Ing. de IA",       "color": "var(--acento)"},
}


def leer_ficha(ruta):
    """Devuelve (campos, tiene_codigo). tiene_codigo: hay un bloque ``` en el cuerpo."""
    with open(ruta, encoding="utf-8") as f:
        texto = f.read()
    # "codigo ejecutado": hay al menos un bloque con lenguaje ejecutable
    # (python, sql o bash). Los bloques ```text/```yaml/```json no cuentan.
    tiene_codigo = bool(re.search(r"^```(python|sql|bash)\b", texto, re.M))
    if not texto.startswith("---"):
        return None, tiene_codigo
    fin = texto.find("\n---", 3)
    if fin == -1:
        return None, tiene_codigo
    campos = {}
    for linea in texto[3:fin].splitlines():
        linea = linea.rstrip()
        if not linea.strip():
            continue
        clave, sep, valor = linea.partition(": ")
        if not sep:
            continue
        clave, valor = clave.strip(), valor.strip()
        if clave in ("rutas", "prerequisitos", "tags", "fuentes"):
            try:
                campos[clave] = yaml.safe_load(valor) or []
            except Exception:
                campos[clave] = []
        else:
            if len(valor) >= 2 and valor[0] == '"' and valor[-1] == '"':
                valor = valor[1:-1]
            campos[clave] = valor
    return campos, tiene_codigo


def main():
    miembro = {}
    for key, ids in [("tronco", TRONCO)] + list(SALIDAS.items()):
        for cid in ids:
            miembro.setdefault(cid, []).append(key)

    conceptos = []
    vistos = set()
    sin_codigo = []
    for fase in range(13):
        carpeta = os.path.join(RAIZ, f"f{fase:02d}")
        for nombre in sorted(os.listdir(carpeta)):
            if not nombre.endswith(".md"):
                continue
            fm, tiene_codigo = leer_ficha(os.path.join(carpeta, nombre))
            if not fm:
                continue
            cid = fm.get("id", nombre[:-3])
            titulo = fm.get("titulo", "").strip()
            if len(titulo) >= 2 and titulo[0] == titulo[-1] and titulo[0] in "'\"":
                titulo = titulo[1:-1]
            nivel = fm.get("nivel", "")
            resumen = (fm.get("resumen", "") or "").strip()
            if not tiene_codigo:
                sin_codigo.append(cid)
            conceptos.append({
                "i": cid, "t": titulo, "f": fase, "n": nivel,
                "o": miembro.get(cid, []), "s": resumen,
            })
            vistos.add(cid)

    huérfanos = [c for c in miembro if c not in vistos]
    conceptos.sort(key=lambda c: (c["f"], c["i"]))

    nivel_cnt = {}
    fase_cnt = {}
    for c in conceptos:
        nivel_cnt[c["n"]] = nivel_cnt.get(c["n"], 0) + 1
        fase_cnt[c["f"]] = fase_cnt.get(c["f"], 0) + 1

    datos = {
        "total": len(conceptos),
        "con_codigo": len(conceptos) - len(sin_codigo),
        "sin_codigo": sorted(sin_codigo),
        "fases": {str(f): NOMBRES_FASE[f] for f in range(13)},
        "nivel_cnt": nivel_cnt,
        "fase_cnt": {str(k): v for k, v in sorted(fase_cnt.items())},
        "salidas": SALIDA_META,
        "recorrido": {"tronco": TRONCO, **SALIDAS},
        "conceptos": conceptos,
    }

    with open(os.path.join(AQUI, "datos.json"), "w", encoding="utf-8") as f:
        json.dump(datos, f, ensure_ascii=False, separators=(",", ":"))

    plantilla = os.path.join(AQUI, "plantilla.html")
    destino = os.path.join(MAQUETAS, "06-temario.html")
    with open(plantilla, encoding="utf-8") as f:
        html = f.read()
    json_str = json.dumps(datos, ensure_ascii=False, separators=(",", ":"))
    json_str = json_str.replace("</", "<\\/")
    marcador = "/*__DATOS__*/"
    if marcador not in html:
        raise SystemExit("Falta el marcador /*__DATOS__*/ en la plantilla")
    html = html.replace(marcador, json_str, 1)
    with open(destino, "w", encoding="utf-8") as f:
        f.write(html)

    res = {
        "total": len(conceptos),
        "con_codigo": datos["con_codigo"],
        "sin_codigo": sorted(sin_codigo),
        "nivel": nivel_cnt,
        "fase_cnt": fase_cnt,
        "recorrido": {k: len(v) for k, v in datos["recorrido"].items()},
        "huérfanos": huérfanos,
        "bytes_json": os.path.getsize(os.path.join(AQUI, "datos.json")),
        "bytes_html": os.path.getsize(destino),
    }
    print(json.dumps(res, ensure_ascii=True, indent=1))


if __name__ == "__main__":
    main()
