import pathlib, json, sys
sys.stdout.reconfigure(encoding="utf-8", errors="replace")
items=json.loads(pathlib.Path(r"F:\Proyectos\data-school\INFORMES\2026-12-14\MAQUETAS\herramientas\02-ruta\catalogo.json").read_text(encoding="utf-8"))
by={i["id"]:i for i in items}
def dump(ids):
    for cid in ids:
        i=by.get(cid)
        if not i: print(f"MISSING {cid}"); continue
        print(f"{cid} | {i['titulo']} | {i['nivel']} f{i['fase']} rutas={','.join(i['rutas'])} pre={','.join(i['prerequisitos'])} | {i['resumen']}")
    print()

tronco=["como-estudiar","entorno-python","tipos-y-estructuras-python","ficheros-y-encoding","numpy-fundamentos","pandas-fundamentos","medidas-de-centralidad","medidas-de-dispersion","probabilidad-axiomas","sql-select-y-filtros","train-val-test"]
analista=["sql-joins","sql-agregaciones-y-group-by","sql-subconsultas-y-cte","pandas-agrupaciones-y-joins","calidad-de-datos","visualizacion-honesta","storytelling-con-datos","escribir-un-informe"]
de=["oltp-vs-olap","etl-vs-elt","sql-modelado-y-normalizacion","modelado-dimensional","calidad-de-datos","contratos-de-datos","orquestacion-y-dag","idempotencia-y-reintentos"]
ds=["missing-data","imputacion-de-datos","regresion-lineal","matriz-de-confusion","metricas-de-clasificacion","validacion-cruzada","fuga-de-datos","pipelines-de-ml"]
ia=["como-funciona-un-llm","tokenizacion","prompting","ventanas-de-contexto","embeddings","rag-arquitectura","evaluacion-de-llms","alucinaciones-y-limites"]
for name,ids in [("TRONCO",tronco),("ANALISTA",analista),("DE",de),("DS",ds),("IA",ia)]:
    print(f"### {name}"); dump(ids)

# prereq check: sequence position, prereq must appear earlier in tronco+branch or tronco alone
def check(name, seq):
    seen=set(tronco); bad=[]
    for cid in seq:
        for pre in by.get(cid,{}).get("prerequisitos",[]):
            if pre not in seen:
                bad.append((cid,pre))
        seen.add(cid)
    print(name, "prerequisitos fuera de secuencia:", bad if bad else "ninguno")
check("analista",analista); check("de-branch beyond tronco",de); check("ds",ds); check("ia",ia)
seen=set(); bad=[]
for cid in tronco:
    for pre in by.get(cid,{}).get("prerequisitos",[]):
        if pre not in seen: bad.append((cid,pre))
    seen.add(cid)
print("tronco prereq fuera:",bad if bad else "ninguno")
# extras candidates
print("### EXTRAS"); dump(["hacer-preguntas-buenas","variable-aleatoria","fechas-y-horas","sql-ventanas","dbt-y-transformacion","series-temporales-en-pandas","contraste-de-hipotesis","intervalos-de-confianza","atencion","transformers","structured-output","chunking-y-embeddings","evaluacion-de-rag","bases-de-datos-vectoriales","ab-testing","dashboards","bi-y-consumo","ciclo-de-vida-del-dato","particionado-y-clustering","registros-rechazados-y-cuarentena","testing-con-pytest","apis-y-peticiones-http","grover","k-means","arboles-de-decision","gradient-boosting","pytorch-fundamentos","fine-tuning-y-lora","agentes-y-herramientas","observabilidad-de-llms"])
