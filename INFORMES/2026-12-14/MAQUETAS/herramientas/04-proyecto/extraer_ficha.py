# -*- coding: utf-8 -*-
import os, sys, re, json, csv, zipfile, hashlib, statistics, collections
sys.stdout.reconfigure(encoding="utf-8", errors="replace")
base = r"F:\Proyectos\ProyectoServidor\aprender"
outdir = r"F:\Proyectos\data-school\INFORMES\2026-12-14\MAQUETAS\herramientas\04-proyecto"
app = open(os.path.join(base,"sitio","app.js"), encoding="utf-8", errors="replace").read()
i = app.find("criterioTerminado")
seg = app[i-2000:i+22000]
open(os.path.join(outdir,"ficha_render.txt"),"w",encoding="utf-8").write(seg)
print("segmento guardado", len(seg))

# Titulos de seccion h2 en el segmento de ficha
for m in re.finditer(r"<h2[^>]*>(.*?)</h2>", seg):
    print("H2:", re.sub(r"\s+"," ", m.group(1))[:160])
for m in re.finditer(r"<h3[^>]*>(.*?)</h3>", seg):
    print("H3:", re.sub(r"\s+"," ", m.group(1))[:160])

print("\n=== ZIP P66 y P28: contenido ===")
for pid in ["P66","P28"]:
    zp = os.path.join(base,"recursos","paquetes",f"{pid}-codigo.zip")
    print(pid, os.path.exists(zp), os.path.getsize(zp) if os.path.exists(zp) else "-")
    if os.path.exists(zp):
        z = zipfile.ZipFile(zp)
        for n in z.namelist():
            info = z.getinfo(n)
            print("  ", n, info.file_size)
        # leer README y verificar.py si existen (primeros 3000)
        for cand in z.namelist():
            if cand.lower().endswith(("readme.md","verificar.py")) or "verificar" in cand.lower():
                print(f"--- {pid} :: {cand} ---")
                print(z.read(cand).decode("utf-8",errors="replace")[:3500])

print("\n=== datasets.json precios-luz ===")
dj = json.load(open(os.path.join(base,"web","datos","datasets.json"), encoding="utf-8", errors="replace"))
for c in dj["conjuntos"]:
    if c["id"]=="precios-luz":
        print(json.dumps(c, ensure_ascii=False, indent=2))
print("licencia global", dj.get("licencia"))

print("\n=== calculos reales precios-luz.csv ===")
path = os.path.join(base,"web","datos","datasets","precios-luz.csv")
rows = list(csv.DictReader(open(path, encoding="utf-8", errors="replace")))
print("filas", len(rows), "columnas", list(rows[0].keys()))
for r in rows[:5]: print(r)
print("ultimas", rows[-2:])
# detectar columna precio y hora/fecha segun cabecera
print("cabecera:", open(path,encoding="utf-8",errors="replace").readline().strip())
