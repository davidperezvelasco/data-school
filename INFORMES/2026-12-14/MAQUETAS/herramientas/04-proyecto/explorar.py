# -*- coding: utf-8 -*-
import re, json, os, glob, csv, collections, statistics

base_apr = r"F:\Proyectos\ProyectoServidor\aprender"
ds_root = os.path.join(base_apr, "web", "datos", "datasets")

print("=== datasets dir ===")
for f in sorted(os.listdir(ds_root)):
    print(f)

print("\n=== proyectos.js: ids y busqueda luz ===")
t = open(os.path.join(base_apr, "sitio", "proyectos.js"), encoding="utf-8", errors="replace").read()
print("len", len(t))
ids = re.findall(r'id:\s*"(P\d+)"', t)
print("ids count", len(ids), ids)
for kw in ["luz", "PVPC", "precio", "eléctric", "electric"]:
    idxs = [m.start() for m in re.finditer(kw, t, re.I)]
    print(kw, len(idxs))
    for i in idxs[:4]:
        print("  ...", t[max(0,i-120):i+160].replace("\n"," ")[:280])

print("\n=== app.js: bloques proyecto / 8 bloques ===")
app = open(os.path.join(base_apr, "sitio", "app.js"), encoding="utf-8", errors="replace").read()
print("app len", len(app))
for kw in ["bloque", "roadmap", "hitos", "rubrica", "rúbrica", "entregable", "verificar", "comprobar"]:
    print(kw, len(re.findall(kw, app, re.I)))

print("\n=== paquetes.js ===")
pk = open(os.path.join(base_apr, "web", "datos", "paquetes.js"), encoding="utf-8", errors="replace").read()
print(pk[:2000])

print("\n=== datasets.json ===")
dj = open(os.path.join(base_apr, "web", "datos", "datasets.json"), encoding="utf-8", errors="replace").read()
print(dj[:6000])

print("\n=== precios-luz.csv cabecera y primeras filas ===")
for name in ["precios-luz.csv", "precios-luz-2024.csv"]:
    p = os.path.join(ds_root, name)
    if os.path.exists(p):
        rows = list(csv.reader(open(p, encoding="utf-8", errors="replace")))
        print(name, "filas totales (con cabecera)", len(rows), "cabecera", rows[0])
        for r in rows[1:6]:
            print("  ", r)
        print("   ultimas:", rows[-3:])

print("\n=== buscar proyecto luz en contenido md ===")
for path in glob.glob(os.path.join(base_apr, "contenido", "**", "*.md"), recursive=True):
    try:
        txt = open(path, encoding="utf-8", errors="replace").read()
    except Exception:
        continue
    if re.search(r"PVPC|precio de la luz", txt):
        print(path)

print("\n=== proyectos data-school: fichas ===")
for d in sorted(glob.glob(r"F:\Proyectos\data-school\proyectos\*\ficha.py"))[:5]:
    print(d)
# catalogo
cat = r"F:\Proyectos\data-school\proyectos\CATALOGO.md"
if os.path.exists(cat):
    print(open(cat, encoding="utf-8", errors="replace").read()[:4000])
