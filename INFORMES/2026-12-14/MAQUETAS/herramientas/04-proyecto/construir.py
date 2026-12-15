# -*- coding: utf-8 -*-
import os, sys, json, statistics, csv
sys.stdout.reconfigure(encoding="utf-8", errors="replace")

herr = r"F:\Proyectos\data-school\INFORMES\2026-12-14\MAQUETAS\herramientas\04-proyecto"
maquetas = r"F:\Proyectos\data-school\INFORMES\2026-12-14\MAQUETAS"
csv_real = r"F:\Proyectos\ProyectoServidor\aprender\web\datos\datasets\precios-luz.csv"

rows = list(csv.DictReader(open(csv_real, encoding="utf-8", errors="replace")))
medias = {}
for h in range(24):
    medias[h] = statistics.fmean([float(r["precio_eur_mwh"]) for r in rows if int(r["hora"]) == h])
caras = {19, 20, 21, 22}
baratas = {12, 13, 14, 15}
assert len(rows) == 1440, len(rows)

def es(v):
    return f"{v:.2f}".replace(".", ",")

W, H = 640, 260
ml, mr, mt, mb = 48, 8, 16, 32
pw, ph = W - ml - mr, H - mt - mb
ymax = 85.0
base_y = mt + ph
slot = pw / 24.0
bw = slot * 0.72

def y(v):
    return base_y - ph * (v / ymax)

# rangos para el nombre accesible del grafico
c_min, c_max = min(medias[h] for h in caras), max(medias[h] for h in caras)
b_min, b_max = min(medias[h] for h in baratas), max(medias[h] for h in baratas)
resto = [h for h in range(24) if h not in caras and h not in baratas]
r_min, r_max = min(medias[h] for h in resto), max(medias[h] for h in resto)
aria = (f"Gráfico de barras del precio medio por hora del día en euros por megavatio hora. "
        f"Las horas caras son de 19 a 22, con medias entre {es(c_min)} y {es(c_max)}. "
        f"Las horas baratas son de 12 a 15, con medias entre {es(b_min)} y {es(b_max)}. "
        f"El resto de horas está entre {es(r_min)} y {es(r_max)}.")

partes = []
partes.append(f'<svg viewBox="0 0 {W} {H+16}" role="img" aria-label="{aria}">')
partes.append("<title>Precio medio por hora del día (60 días, euros por MWh)</title>")
partes.append("<desc>Barras por hora calculadas desde precios-luz.csv: media de los 60 días en cada hora. Eje vertical en euros por megavatio hora, de 0 a 80. Eje horizontal con la hora del día, de 0 a 23.</desc>")
# rejilla y etiquetas Y
for tick in [0, 20, 40, 60, 80]:
    yy = y(tick)
    if tick > 0:
        partes.append(f'<line x1="{ml}" y1="{yy:.1f}" x2="{ml+pw}" y2="{yy:.1f}" stroke="var(--fig-rejilla)" stroke-width="1" stroke-dasharray="3 3"/>')
    partes.append(f'<text x="{ml-8}" y="{yy+4:.1f}" text-anchor="end" font-size="12" fill="var(--fig-texto)">{tick}</text>')
partes.append(f'<line x1="{ml}" y1="{base_y}" x2="{ml+pw}" y2="{base_y}" stroke="var(--fig-texto)" stroke-width="1.2"/>')
partes.append(f'<text x="{ml}" y="13" font-size="12" fill="var(--fig-texto)">EUR/MWh</text>')
# barras (24, todas dentro del ancho util)
for h in range(24):
    v = medias[h]
    x = ml + h * slot + (slot - bw) / 2
    color = "var(--fig-rojo)" if h in caras else ("var(--fig-verde)" if h in baratas else "var(--fig-azul)")
    partes.append(f'<rect x="{x:.1f}" y="{y(v):.1f}" width="{bw:.1f}" height="{(base_y-y(v)):.1f}" fill="{color}"><title>Hora {h}: {v:.2f} EUR/MWh</title></rect>')
# menos horas marcadas en el eje
for h in [0, 6, 12, 18]:
    partes.append(f'<text x="{ml + h*slot + slot/2:.1f}" y="{base_y+18}" text-anchor="middle" font-size="12" fill="var(--fig-texto)">{h}</text>')
partes.append(f'<text x="{ml+pw}" y="{base_y+18}" text-anchor="end" font-size="12" fill="var(--fig-texto)">23</text>')
partes.append(f'<text x="{ml+pw/2:.0f}" y="{H+10}" text-anchor="middle" font-size="12" fill="var(--fig-texto)">Hora del día</text>')
partes.append("</svg>")
figura = "\n".join(partes)

# tabla de 24 valores (alternativa tabular del grafico)
filas_tabla = ['<div class="tabla-scroll" role="region" tabindex="0" aria-label="Precio medio por hora del día, 24 filas">']
filas_tabla.append('<table class="datos">')
filas_tabla.append('<caption class="sr">Precio medio por hora del día: 24 filas, media de los 60 días</caption>')
filas_tabla.append('<thead><tr><th scope="col">Hora</th><th scope="col">Media (€/MWh)</th><th scope="col">Franja</th></tr></thead>')
filas_tabla.append('<tbody>')
for h in range(24):
    franja = "Caras (19 a 22)" if h in caras else ("Baratas (12 a 15)" if h in baratas else "Resto")
    filas_tabla.append(f'<tr><td class="mono">{h}</td><td class="mono">{es(medias[h])}</td><td>{franja}</td></tr>')
filas_tabla.append('</tbody></table></div>')
tabla_horas = "\n".join(filas_tabla)

csv_texto = open(csv_real, encoding="utf-8", errors="replace").read()
assert "</script" not in csv_texto.lower()

tpl = open(os.path.join(herr, "plantilla.html"), encoding="utf-8").read()
assert "__FIGURA__" in tpl and "__CSV__" in tpl and "__TABLA_HORAS__" in tpl
html = tpl.replace("__FIGURA__", figura).replace("__TABLA_HORAS__", tabla_horas).replace("__CSV__", csv_texto.rstrip("\n"))
destino = os.path.join(maquetas, "04-proyecto.html")
open(destino, "w", encoding="utf-8", newline="\n").write(html)
print("escrito", destino, os.path.getsize(destino), "bytes")
print("medias:", {h: round(medias[h], 2) for h in range(24)})
json.dump({"medias": medias}, open(os.path.join(herr, "medias.json"), "w", encoding="utf-8"), indent=2)
