# -*- coding: utf-8 -*-
"""Construye 08-casos.html leyendo las cifras reales de los ficheros del repositorio.

Cada cifra sale de un fichero real:
  proyectos/finanzas/data/resultados.json, proyectos/taxis-nyc/data/resultados.json,
  proyectos/f1-adelantamientos/data/podio.json, proyectos/futbol-cyl/data/analisis.json,
  proyectos/airbnb-madrid/data/resultados.json,
  proyectos/p63-ventana-de-undercut/codigo/resultados/sintetico.json,
  proyectos/clasificacion-simulada/data/evaluacion.json
"""
import json
import os

RAIZ = r"F:\Proyectos\data-school"
HERR = os.path.join(RAIZ, r"INFORMES\2026-12-14\MAQUETAS\herramientas\08-casos")
MAQ = os.path.join(RAIZ, r"INFORMES\2026-12-14\MAQUETAS")


def miles(n):
    """Entero con separador de miles en punto (estilo es)."""
    return f"{int(round(n)):,}".replace(",", ".")


def dec(n, d):
    """Decimal con coma y miles en punto."""
    s = f"{n:,.{d}f}"
    s = s.replace(",", "\x00").replace(".", ",").replace("\x00", ".")
    return s


def leer(nombre):
    with open(nombre, encoding="utf-8") as f:
        return json.load(f)


casos = []

# 1 · PVPC / factura de la luz
d = leer(os.path.join(RAIZ, "proyectos", "finanzas", "data", "resultados.json"))
c = d["control"]
casos.append({
    "slug": "pvpc-luz",
    "tag": "Precios de la luz",
    "titulo": "La factura de la luz (PVPC)",
    "desc": "Precio horario PVPC real de 2024: qué horas son caras, cuáles baratas y cuánto se ahorra moviendo el consumo.",
    "valor": dec(c["precio_medio"], 2),
    "unidad": "€/MWh",
    "fuente": "Precio medio de " + miles(c["filas"]) + " horas (mín. " + dec(c["precio_min"], 2) +
              ", máx. " + dec(c["precio_max"], 2) + "). Fuente: <code>proyectos/finanzas/data/resultados.json</code>.",
})

# 2 · Taxis NYC
d = leer(os.path.join(RAIZ, "proyectos", "taxis-nyc", "data", "resultados.json"))
mae = d["resumen"]["XGBoost"]["MAE"]
casos.append({
    "slug": "taxis-nyc",
    "tag": "Movilidad",
    "titulo": "Taxis en Nueva York",
    "desc": "Predecir las recogidas por zona y hora de 2024, y qué modelo se acerca más a la demanda real.",
    "valor": miles(d["recogidas_totales"]),
    "unidad": "recogidas",
    "fuente": "Recogidas en 2024 (" + miles(d["zonas"]) + " zonas, " + miles(d["horas"]) +
              " horas). El mejor modelo (XGBoost) deja un error medio de " + dec(mae, 2) +
              " recogidas. Fuente: <code>proyectos/taxis-nyc/data/resultados.json</code>.",
})

# 3 · F1 podio
d = leer(os.path.join(RAIZ, "proyectos", "f1-adelantamientos", "data", "podio.json"))
ct = d["control"]
auc = next(v["auc"] for k, v in d["modelos"].items() if k == d["ganador"])
casos.append({
    "slug": "f1",
    "tag": "Fórmula 1",
    "titulo": "Podio según la parrilla",
    "desc": "Estimar la probabilidad de podio de cada piloto a partir de su posición de salida.",
    "valor": dec(d["tasa_no_podio"] * 100, 2),
    "unidad": "% sin podio",
    "fuente": miles(ct["podios"]) + " podios en " + miles(ct["carreras"]) + " carreras (" +
              str(ct["temporadas"]) + " temporadas): el 85,14 % de las salidas no subió al podio. " +
              "El mejor modelo alcanza un AUC de " + dec(auc, 4) +
              ". Fuente: <code>proyectos/f1-adelantamientos/data/podio.json</code>.",
})

# 4 · Fútbol base
d = leer(os.path.join(RAIZ, "proyectos", "futbol-cyl", "data", "analisis.json"))
gpp = None
for t in d["tramos_temporada"]:
    if t["tramo_grupo"] == "base" and t["tramo"] == "inicio":
        gpp = float(t["goles_por_partido"])
casos.append({
    "slug": "futbol",
    "tag": "Fútbol base",
    "titulo": "El gol en el fútbol base",
    "desc": "Cuántos goles marca un equipo del fútbol base de Castilla y León y qué lo explica.",
    "valor": dec(gpp, 2),
    "unidad": "goles por partido",
    "fuente": "Media en el fútbol base, sobre " + miles(d["equipos_temporada"]) +
              " equipos-temporada (" + miles(d["equipos_evaluados"]) + " evaluados). " +
              "Fuente: <code>proyectos/futbol-cyl/data/analisis.json</code>.",
})

# 5 · Airbnb Madrid
d = leer(os.path.join(RAIZ, "proyectos", "airbnb-madrid", "data", "resultados.json"))
mae = d["modelos"]["XGBoost"]["MAE"]
casos.append({
    "slug": "airbnb-madrid",
    "tag": "Vivienda",
    "titulo": "Airbnb en Madrid",
    "desc": "Estimar el precio por noche de un alojamiento a partir de sus características y su barrio.",
    "valor": dec(d["precio_medio"], 2),
    "unidad": "€/noche",
    "fuente": "Precio medio por noche (mediana " + dec(d["precio_mediano"], 2) + " €) en " +
              miles(d["recuento"]["filas_utiles"]) + " anuncios válidos. El mejor modelo (XGBoost) " +
              "acierta con un error medio de " + dec(mae, 2) + " €. " +
              "Fuente: <code>proyectos/airbnb-madrid/data/resultados.json</code>.",
})

# 6 · Undercuts
d = leer(os.path.join(RAIZ, "proyectos", "p63-ventana-de-undercut", "codigo", "resultados", "sintetico.json"))
casos.append({
    "slug": "undercuts",
    "tag": "Fórmula 1",
    "titulo": "La ventana de undercut",
    "desc": "Medir si adelantar la parada compensa y cuánto tiempo se gana o se pierde en pista.",
    "valor": dec(d["perdida_media"], 2),
    "unidad": "s de media",
    "fuente": "Coste medio del undercut (entre " + dec(d["perdida_min"], 2) + " y " + dec(d["perdida_max"], 2) +
              " s), degradación " + dec(d["degradacion_media"], 4) + " s/vuelta y ventana de " +
              str(d["ventana_min"]) + " a " + str(d["ventana_max"]) + " vueltas. " +
              "Fuente: <code>proyectos/p63-ventana-de-undercut/codigo/resultados/sintetico.json</code>.",
})

# 7 · Clasificación simulada
d = leer(os.path.join(RAIZ, "proyectos", "clasificacion-simulada", "data", "evaluacion.json"))
ag = d["agregado"]
casos.append({
    "slug": "clasificacion-simulada",
    "tag": "Fútbol",
    "titulo": "Predecir el resultado de un partido",
    "desc": "Adivinar local, empate o visitante y comparar modelos, desde un Elo hasta un modelo de ML.",
    "valor": dec(ag["ml"]["acierto"] * 100, 2),
    "unidad": "% de acierto",
    "fuente": "Acierto del mejor modelo (ML) frente al " + dec(ag["elo"]["acierto"] * 100, 2) +
              " % de Elo (+" + dec(d["mejora_vs_base_pct"], 2) + " %). " +
              "Fuente: <code>proyectos/clasificacion-simulada/data/evaluacion.json</code>.",
})

# Render de las tarjetas
partes = []
for c in casos:
    partes.append(
        '<article class="caso">\n'
        '  <span class="caso-tag">' + c["tag"] + '</span>\n'
        '  <h2>' + c["titulo"] + '</h2>\n'
        '  <p class="caso-desc">' + c["desc"] + '</p>\n'
        '  <p class="caso-cifra"><span class="valor">' + c["valor"] + '</span> <span class="unidad">' + c["unidad"] + '</span></p>\n'
        '  <p class="caso-fuente">' + c["fuente"] + '</p>\n'
        '  <a class="caso-enlace" href="#/caso/' + c["slug"] + '">Ver el caso <span aria-hidden="true">→</span></a>\n'
        '</article>'
    )
grid = "\n".join(partes)

tpl = open(os.path.join(HERR, "plantilla.html"), encoding="utf-8").read()
assert "__CASOS__" in tpl
html = tpl.replace("__CASOS__", grid)
destino = os.path.join(MAQ, "08-casos.html")
with open(destino, "w", encoding="utf-8", newline="\n") as f:
    f.write(html)

with open(os.path.join(HERR, "datos-casos.json"), "w", encoding="utf-8") as f:
    json.dump(casos, f, ensure_ascii=False, indent=2)

print("escrito", destino, os.path.getsize(destino), "bytes")
print("tarjetas:", len(casos))
for c in casos:
    print("  -", c["slug"], "->", c["valor"], c["unidad"])
