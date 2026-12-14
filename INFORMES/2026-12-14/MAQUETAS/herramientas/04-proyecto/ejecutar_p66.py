# -*- coding: utf-8 -*-
import os, sys, json, csv, zipfile, subprocess, statistics, glob, hashlib
sys.stdout.reconfigure(encoding="utf-8", errors="replace")
base = r"F:\Proyectos\ProyectoServidor\aprender"
outdir = r"F:\Proyectos\data-school\INFORMES\2026-12-14\MAQUETAS\herramientas\04-proyecto"
zip_path = os.path.join(base, "recursos", "paquetes", "P66-codigo.zip")
dest = os.path.join(outdir, "paquete-P66")
os.makedirs(dest, exist_ok=True)
with zipfile.ZipFile(zip_path) as z:
    z.extractall(dest)
    nombres = z.namelist()
print("ZIP contenido:", nombres)
sha_zip = hashlib.sha256(open(zip_path,"rb").read()).hexdigest()
print("sha256 ZIP en disco:", sha_zip, "bytes:", os.path.getsize(zip_path))

for cmd in [[sys.executable, "factura.py"], [sys.executable, "verificar.py"]]:
    print("\n=== $", " ".join(cmd), "===")
    r = subprocess.run(cmd, cwd=dest, capture_output=True, text=True, encoding="utf-8", errors="replace")
    print(r.stdout)
    if r.stderr: print("STDERR:", r.stderr)
    print("exit:", r.returncode)

print("\n=== factura.py (para citar el metodo exacto) ===")
print(open(os.path.join(dest,"factura.py"), encoding="utf-8", errors="replace").read())

csv_path = os.path.join(base, "web", "datos", "datasets", "precios-luz.csv")
rows = list(csv.DictReader(open(csv_path, encoding="utf-8", errors="replace")))
print("\n=== calculo independiente (script propio, no el del paquete) ===")
print("filas", len(rows), "columnas", list(rows[0].keys()))
print("primeras 5:", rows[:5])
medias = {}
for h in range(24):
    vals = [float(r["precio_eur_mwh"]) for r in rows if int(r["hora"])==h]
    medias[h] = statistics.fmean(vals)
    print(f"hora {h:02d}: n={len(vals)} media={medias[h]:.3f}")
orden = sorted(medias, key=lambda h: medias[h])
caras = sorted(orden[-4:]); baratas = sorted(orden[:4])
print("caras:", caras, "baratas:", baratas)
print("media global:", statistics.fmean([float(r['precio_eur_mwh']) for r in rows]))
print("sha256 csv:", hashlib.sha256(open(csv_path,'rb').read()).hexdigest())

print("\n=== datasets.json precios-luz ===")
dj = json.load(open(os.path.join(base,"web","datos","datasets.json"), encoding="utf-8", errors="replace"))
entrada = [c for c in dj["conjuntos"] if c["id"]=="precios-luz"][0]
print(json.dumps(entrada, ensure_ascii=False, indent=2))
print("licencia global:", dj.get("licencia"))

print("\n=== paquetes.js P66 ===")
pk = open(os.path.join(base,"web","datos","paquetes.js"), encoding="utf-8", errors="replace").read()
i = pk.find('"P66"')
print(pk[i-10:i+220])

print("\n=== conceptos rutaAprendizaje P66: titulos en contenido ===")
for slug in ["eda-pasos","frecuencia-y-agregacion-temporal","storytelling-con-datos"]:
    hits = glob.glob(os.path.join(base,"contenido","**",slug+".md"), recursive=True)
    print(slug, hits)
    if hits:
        txt = open(hits[0], encoding="utf-8", errors="replace").read()
        print("  primeras filas:", " | ".join(txt.splitlines()[:6])[:300])

datos = {"medias_hora": medias, "caras": caras, "baratas": baratas,
         "filas": len(rows), "primeras5": rows[:5], "entrada_dataset": entrada}
open(os.path.join(outdir,"datos-p66.json"),"w",encoding="utf-8").write(json.dumps(datos, ensure_ascii=False, indent=2))
print("\nguardado datos-p66.json")
