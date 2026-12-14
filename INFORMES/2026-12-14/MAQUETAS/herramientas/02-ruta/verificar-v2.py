import pathlib, json, sys
sys.stdout.reconfigure(encoding="utf-8", errors="replace")
items=json.loads(pathlib.Path(r"F:\Proyectos\data-school\INFORMES\2026-12-14\MAQUETAS\herramientas\02-ruta\catalogo.json").read_text(encoding="utf-8"))
by={i["id"]:i for i in items}
for cid in ["notacion-matematica","probabilidad-condicional","poblacion-y-muestra","covarianza-y-correlacion","escalado-y-transformacion","sesgo-varianza","desbalanceo-de-clases","batch-vs-streaming","calidad-y-slas","hacer-preguntas-buenas","mapa-del-portal","fechas-y-horas"]:
    i=by.get(cid)
    print(f"{cid} | {i['titulo']} | {i['nivel']} f{i['fase']} pre={','.join(i['prerequisitos'])} | {i['resumen'][:100]}" if i else f"MISSING {cid}")

tronco=["como-estudiar","entorno-python","tipos-y-estructuras-python","ficheros-y-encoding","numpy-fundamentos","pandas-fundamentos","notacion-matematica","probabilidad-axiomas","medidas-de-centralidad","medidas-de-dispersion","sql-select-y-filtros","sql-joins","sql-agregaciones-y-group-by","train-val-test"]
analista=["sql-subconsultas-y-cte","pandas-agrupaciones-y-joins","calidad-de-datos","storytelling-con-datos","visualizacion-honesta","escribir-un-informe"]
de=["calidad-de-datos","sql-modelado-y-normalizacion","oltp-vs-olap","modelado-dimensional","etl-vs-elt","contratos-de-datos","orquestacion-y-dag","apis-y-peticiones-http","idempotencia-y-reintentos"]
ds=["probabilidad-condicional","missing-data","imputacion-de-datos","covarianza-y-correlacion","regresion-lineal","matriz-de-confusion","metricas-de-clasificacion","validacion-cruzada","fuga-de-datos","pipelines-de-ml"]
ia=["embeddings","tokenizacion","como-funciona-un-llm","prompting","ventanas-de-contexto","structured-output","rag-arquitectura","alucinaciones-y-limites"]
def check(name,seq):
    seen=set(tronco); viol=[]; ext=[]
    for cid in seq:
        for pre in by[cid]["prerequisitos"]:
            if pre in seq or pre in tronco:
                if pre not in seen: viol.append((cid,pre))
            else:
                ext.append((cid,pre))
        seen.add(cid)
    print(f"\n{name}: violaciones-en-secuencia={viol if viol else 'ninguna'}")
    print(f"  prereq-externos(no incluidos): {sorted(set(ext))}")
for n,s in [("ANALISTA",analista),("DE",de),("DS",ds),("IA",ia)]: check(n,s)
seen=set(); viol=[]; ext=[]
for cid in tronco:
    for pre in by[cid]["prerequisitos"]:
        if pre in tronco:
            if pre not in seen: viol.append((cid,pre))
        else: ext.append((cid,pre))
    seen.add(cid)
print(f"\nTRONCO viol={viol if viol else 'ninguna'} ext={sorted(set(ext))}")
for n,s in [("TRONCO",tronco),("ANALISTA",analista),("DE",de),("DS",ds),("IA",ia)]:
    print(n, len(s), "pasos; niveles:", [by[c]["nivel"] for c in s])
