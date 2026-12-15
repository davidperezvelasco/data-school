# -*- coding: utf-8 -*-
"""Genera los datos de la maqueta 06-temario y ensambla el HTML final.

Lee las fichas reales F:/Proyectos/data-school/conceptos/f00..f12/*.md (frontmatter),
cruza con el recorrido curado de la maqueta 02-ruta (tronco comun y cuatro salidas,
documentado en 02-ruta.md, seccion 2), calcula el estado de evidencia desde
conceptos/verificacion (igual que tools/cifras.py) y escribe:

  - datos.json            : recuentos, recorrido, orden topologico y concepto por concepto.
  - ../../06-temario.html : la maqueta, con los datos embebidos en el <script>.

Todo numero que aparece en pantalla sale de aqui o de las fichas. No inventa nada.
El estado "con evidencia ejecutada" sale de los ficheros de conceptos/verificacion
(nombre <id>--NN.ext), no de contar bloques de codigo en el cuerpo (un bloque escrito
no prueba que se haya ejecutado). Debe dar 462 con evidencia y 2 sin: las dos excepciones
conceptuales (fuentes-y-canales, rutas-de-aprendizaje), igual que tools/cifras.py.
"""
import glob
import heapq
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
# Salidas aprobadas: NO las etiquetas antiguas (core/de/ds/quant/alg).
SALIDA_META = {
    "tronco":   {"nombre": "Tronco común",        "corto": "Tronco",           "color": "var(--acento)"},
    "analista": {"nombre": "Analista de datos",   "corto": "Analista",         "color": "var(--azul)"},
    "de":       {"nombre": "Ingeniería de datos", "corto": "Ing. de datos",    "color": "var(--ambar)"},
    "ds":       {"nombre": "Ciencia de datos",    "corto": "Ciencia de datos", "color": "var(--morado)"},
    "ia":       {"nombre": "Ingeniería de IA",    "corto": "Ing. de IA",       "color": "var(--acento)"},
}

DESC_NIVEL = {
    "básico": "Los fundamentos: método de estudio, matemáticas y el primer Python y SQL.",
    "intermedio": "El cuerpo del temario: ingeniería de datos, exploración y machine learning.",
    "avanzado": "Técnicas avanzadas de machine learning, deep learning y modelos de lenguaje.",
    "experto": "Los conceptos más exigentes, dentro del nivel avanzado.",
}


def leer_ficha(ruta):
    """Devuelve (campos, tiene_codigo). campos incluye 'prerequisitos' como lista."""
    with open(ruta, encoding="utf-8") as f:
        texto = f.read()
    if not texto.startswith("---"):
        return None
    fin = texto.find("\n---", 3)
    if fin == -1:
        return None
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
    return campos


def evidencias():
    """Ids con evidencia ejecutada (conceptos/verificacion/<id>--NN.ext), como cifras.py."""
    carpeta = os.path.join(RAIZ, "verificacion")
    ev = set()
    if os.path.isdir(carpeta):
        for nombre in os.listdir(carpeta):
            m = re.match(r"^(.*)--\d+\..*$", nombre)
            if m:
                ev.add(m.group(1))
    return ev


def orden_topologico(conceptos, prereq):
    """Orden por fase y prerequisitos (un prerequisito precede a su dependiente),
    desempate por titulo. Devuelve la lista de ids en orden."""
    by_id = {c["i"]: c for c in conceptos}
    indegree = {c["i"]: 0 for c in conceptos}
    dependientes = {}
    for c in conceptos:
        dependientes.setdefault(c["i"], [])
        for p in prereq.get(c["i"], []):
            if p in by_id and p != c["i"]:
                indegree[c["i"]] += 1
                dependientes.setdefault(p, []).append(c["i"])
    heap = []
    for c in conceptos:
        if indegree[c["i"]] == 0:
            heapq.heappush(heap, (c["f"], c["t"], c["i"]))
    orden = []
    while heap:
        f, t, cid = heapq.heappop(heap)
        orden.append(cid)
        for dep in dependientes.get(cid, []):
            indegree[dep] -= 1
            if indegree[dep] == 0:
                c = by_id[dep]
                heapq.heappush(heap, (c["f"], c["t"], c["i"]))
    if len(orden) < len(conceptos):
        vistos = set(orden)
        resto = sorted((c for c in conceptos if c["i"] not in vistos),
                       key=lambda c: (c["f"], c["t"]))
        orden.extend(c["i"] for c in resto)
    return orden


def main():
    miembro = {}
    for key, ids in [("tronco", TRONCO)] + list(SALIDAS.items()):
        for cid in ids:
            miembro.setdefault(cid, []).append(key)

    ev = evidencias()

    conceptos = []
    vistos = set()
    prereq = {}
    sin_codigo = []
    for fase in range(13):
        carpeta = os.path.join(RAIZ, f"f{fase:02d}")
        for nombre in sorted(os.listdir(carpeta)):
            if not nombre.endswith(".md"):
                continue
            fm = leer_ficha(os.path.join(carpeta, nombre))
            if not fm:
                continue
            cid = fm.get("id", nombre[:-3])
            titulo = fm.get("titulo", "").strip()
            if len(titulo) >= 2 and titulo[0] == titulo[-1] and titulo[0] in "'\"":
                titulo = titulo[1:-1]
            nivel = fm.get("nivel", "")
            resumen = (fm.get("resumen", "") or "").strip()
            pre = list(fm.get("prerequisitos", []))
            prereq[cid] = pre
            tiene_evidencia = cid in ev
            if not tiene_evidencia:
                sin_codigo.append(cid)
            conceptos.append({
                "i": cid, "t": titulo, "f": fase, "n": nivel,
                "o": miembro.get(cid, []), "s": resumen,
                "p": pre, "e": tiene_evidencia,
            })
            vistos.add(cid)

    huerfanos = [c for c in miembro if c not in vistos]
    conceptos.sort(key=lambda c: (c["f"], c["i"]))
    orden = orden_topologico(conceptos, prereq)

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
        "desc_nivel": DESC_NIVEL,
        "recorrido": {"tronco": TRONCO, **SALIDAS},
        "orden": orden,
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
        "con_evidencia": datos["con_codigo"],
        "sin_evidencia": sorted(sin_codigo),
        "nivel": nivel_cnt,
        "fase_cnt": fase_cnt,
        "recorrido": {k: len(v) for k, v in datos["recorrido"].items()},
        "huerfanos": huerfanos,
        "orden": len(orden),
        "bytes_json": os.path.getsize(os.path.join(AQUI, "datos.json")),
        "bytes_html": os.path.getsize(destino),
    }
    print(json.dumps(res, ensure_ascii=True, indent=1))


if __name__ == "__main__":
    main()
