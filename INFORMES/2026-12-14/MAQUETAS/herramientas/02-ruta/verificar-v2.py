import pathlib, re, sys, glob
sys.stdout.reconfigure(encoding="utf-8", errors="replace")

BASE = pathlib.Path(r"F:\Proyectos\data-school\conceptos")

def fichas():
    """Lee id, titulo y prerrequisitos del frontmatter de cada ficha en conceptos."""
    by = {}
    for fp in glob.glob(str(BASE / "**" / "*.md"), recursive=True):
        txt = pathlib.Path(fp).read_text(encoding="utf-8")
        m = re.search(r"^---\n(.*?)\n---\n", txt, re.S)
        if not m:
            continue
        fm = m.group(1)
        mid = re.search(r"^id:\s*(.+)$", fm, re.M)
        tit = re.search(r"^titulo:\s*(.+)$", fm, re.M)
        pre = re.search(r"^prerequisitos:\s*\[(.*?)\]", fm, re.M)
        if not mid or not tit:
            continue
        cid = mid.group(1).strip()
        by[cid] = {
            "titulo": tit.group(1).strip(),
            "prerequisitos": [x.strip() for x in pre.group(1).split(",") if x.strip()] if pre else [],
        }
    return by

by = fichas()

tronco = ["como-estudiar","entorno-python","tipos-y-estructuras-python","ficheros-y-encoding","numpy-fundamentos","pandas-fundamentos","notacion-matematica","probabilidad-axiomas","medidas-de-centralidad","medidas-de-dispersion","sql-select-y-filtros","sql-joins","sql-agregaciones-y-group-by","train-val-test"]
analista = ["sql-subconsultas-y-cte","pandas-agrupaciones-y-joins","calidad-de-datos","storytelling-con-datos","visualizacion-honesta","escribir-un-informe"]
de = ["calidad-de-datos","sql-modelado-y-normalizacion","oltp-vs-olap","modelado-dimensional","etl-vs-elt","contratos-de-datos","orquestacion-y-dag","apis-y-peticiones-http","idempotencia-y-reintentos"]
ds = ["probabilidad-condicional","missing-data","imputacion-de-datos","covarianza-y-correlacion","regresion-lineal","matriz-de-confusion","metricas-de-clasificacion","validacion-cruzada","fuga-de-datos","pipelines-de-ml"]
ia = ["embeddings","tokenizacion","como-funciona-un-llm","prompting","ventanas-de-contexto","structured-output","rag-arquitectura","alucinaciones-y-limites"]

def check(nombre, seq):
    seen = set(tronco); viol = []; ext = {}
    for cid in seq:
        if cid not in by:
            print(f"  !! MISSING {cid}")
            continue
        for pre in by[cid]["prerequisitos"]:
            if pre in seq or pre in tronco:
                if pre not in seen:
                    viol.append((cid, pre))
            else:
                ext.setdefault(cid, []).append((pre, by.get(pre, {}).get("titulo", "MISSING")))
        seen.add(cid)
    print(f"\n{nombre}: violaciones-en-secuencia = {viol if viol else 'ninguna'}")
    if ext:
        print(f"  prereq-externos (fuera del tronco y de la rama):")
        for cid, lst in ext.items():
            print(f"    {cid} -> " + "; ".join(f"{p} ({t})" for p, t in lst))

for n, s in [("TRONCO", tronco), ("ANALISTA", analista), ("DE", de), ("DS", ds), ("IA", ia)]:
    check(n, s)

print(f"\nTotal fichas leídas de conceptos: {len(by)}")
