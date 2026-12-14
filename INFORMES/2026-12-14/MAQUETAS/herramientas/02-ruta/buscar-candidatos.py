import pathlib, json, re
base = pathlib.Path(r"F:\Proyectos\data-school\INFORMES\2026-12-14\MAQUETAS\herramientas\02-ruta\catalogo.json")
items = json.loads(base.read_text(encoding="utf-8"))
by_id = {i["id"]: i for i in items}
def show(title, ids):
    print(f"\n### {title}")
    for cid in ids:
        i = by_id.get(cid)
        if i:
            print(f"- {cid} | {i['titulo']} | {i['nivel']} f{i['fase']} rutas={','.join(i['rutas'])} pre={','.join(i['prerequisitos'])} | {i['resumen'][:120]}")
        else:
            print(f"- {cid} NO EXISTE")
def search(q):
    q=q.lower()
    print(f"\n### buscar: {q}")
    hits=[i for i in items if q in i["id"] or q in i["titulo"].lower() or q in " ".join(i["tags"]).lower()]
    for i in hits[:30]:
        print(f"- {i['id']} | {i['titulo']} | {i['nivel']} f{i['fase']} rutas={','.join(i['rutas'])} pre={','.join(i['prerequisitos'])}")
    print(f"  ({len(hits)} hits)")

# itinerarios completos
p = pathlib.Path(r"F:\Proyectos\ProyectoServidor\aprender\web\datos\itinerarios.js").read_text(encoding="utf-8",errors="replace")
m=re.search(r"window\.ITINERARIOS\s*=\s*(\[.*\])\s*;?\s*$", p, re.S)
itin=json.loads(m.group(1))
print(f"ITINERARIOS: {len(itin)}")
for it in itin:
    print(f"- {it['id']} ruta={it['ruta']} titulo={it['titulo']} conceptos={len(it['conceptos'])} proyecto={it.get('proyecto',{}).get('titulo','')}")
    print(f"    resultado: {it['resultado'][:160]}")

# proyectos en portal.js
pp = pathlib.Path(r"F:\Proyectos\ProyectoServidor\aprender\web\datos\portal.js").read_text(encoding="utf-8",errors="replace")
# find project-like titles Pxx
print("\n### portal.js window keys")
for mm in re.finditer(r"window\.(\w+)\s*=", pp):
    print(mm.group(1))
for kw in ["sql","pandas","pipeline","etl","regresion","clasificacion","dashboard","informe","modelo","llm","rag","api","visualiz","test","validacion"]:
    search(kw)
