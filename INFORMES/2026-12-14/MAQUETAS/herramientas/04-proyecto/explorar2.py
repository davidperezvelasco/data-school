# -*- coding: utf-8 -*-
import re, json, os, csv, statistics, collections

base = r"F:\Proyectos\ProyectoServidor\aprender"
t = open(os.path.join(base,"sitio","proyectos.js"), encoding="utf-8", errors="replace").read()
# Extract P28 and P66 blocks: find id P28 then next id
for pid in ["P28","P66"]:
    i = t.index(f'id: "{pid}"')
    j = t.index('id: "P', i+10) if 'id: "P' in t[i+10:] else i+8000
    # better: find next top-level project start "    {\n      id:"
    nxt = t.find('\n    {\n      id: "P', i+10)
    block = t[i-200:nxt if nxt!=-1 else i+9000]
    open(fr"F:\Proyectos\data-school\INFORMES\2026-12-14\MAQUETAS\herramientas\04-proyecto\{pid}.txt","w",encoding="utf-8").write(block)
    print(f"===== {pid} len {len(block)} =====")
    print(block[:9000])
    print("\n---END---\n")

print("=== datasets.json precios-luz ===")
dj = json.load(open(os.path.join(base,"web","datos","datasets.json"), encoding="utf-8", errors="replace"))
for c in dj["conjuntos"]:
    if "luz" in c["id"] or "luz" in c.get("fichero",""):
        print(json.dumps(c, ensure_ascii=False, indent=2))

print("\n=== precios-luz.csv ===")
for name in ["precios-luz.csv","precios-luz-2024.csv"]:
    p = os.path.join(base,"web","datos","datasets",name)
    rows = list(csv.DictReader(open(p, encoding="utf-8", errors="replace")))
    print(name, "filas", len(rows), "cols", rows[0].keys() if rows else None)
    for r in rows[:5]: print(r)
    print("ultimas", rows[-2:])

print("\n=== app.js schema 8 bloques? buscar etiquetas seccion proyecto ===")
app = open(os.path.join(base,"sitio","app.js"), encoding="utf-8", errors="replace").read()
for kw in ["8 bloques","ocho bloques","El encargo","Los datos","Tu entregable","Paquete","Cómo se evalúa","Como se evalua","Rúbrica","rubrica"]:
    print(kw, len(re.findall(re.escape(kw), app, re.I)))
# buscar funciones render proyecto
for m in re.finditer(r"function\s+\w*[Pp]royecto\w*", app):
    print("func", m.group(0), app[m.start():m.start()+120].replace("\n"," "))
for m in list(re.finditer(r"proyecto[a-zA-Z]*\s*\(", app))[:20]:
    pass
# imprimir trozos alrededor de 'rubrica' primera
i = app.lower().find("rúbrica")
print(app[max(0,i-1500):i+2500] if i!=-1 else "no rubrica acento")
