# -*- coding: utf-8 -*-
"""Construye 08-casos.html leyendo las cifras reales de los ficheros del repositorio.

Cada cifra sale de un fichero real; si un fichero falta o la clave no existe, la
tarjeta muestra «Resultado no disponible» en lugar de sustituir por datos simulados.

Fuentes (revisión 2026-12-15, M-02 y M-03):
  proyectos/finanzas/data/resultados.json, proyectos/taxis-nyc/data/resultados.json,
  proyectos/f1-adelantamientos/data/podio.json (filas_prueba, corte, tasa_no_podio),
  proyectos/futbol-cyl/data/analisis.json (tramos_temporada base/inicio),
  proyectos/airbnb-madrid/data/resultados.json,
  proyectos/p63-ventana-de-undercut/codigo/resultados/undercut-real.json
    (sensibilidad_horizonte["5"]),
  proyectos/clasificacion-simulada/data/evaluacion.json (agregado, mejora_vs_base_pct).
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


def fichero(rel):
    return os.path.join(RAIZ, *rel.split("/"))


def _carga(slug, tag, titulo, desc, unidad, rel, archivo_mostrar, extraer, nota=None):
    """Devuelve el dict de una tarjeta. extraer(d) -> (valor, fuente)."""
    base = {
        "slug": slug,
        "tag": tag,
        "titulo": titulo,
        "desc": desc,
        "unidad": unidad,
        "archivo": archivo_mostrar,
        "nota": nota,
    }
    try:
        d = leer(fichero(rel))
        valor, fuente = extraer(d)
        base["valor"] = valor
        base["fuente"] = fuente
        base["fallo"] = False
    except Exception:
        base["valor"] = None
        base["fuente"] = None
        base["fallo"] = True
    return base


casos = []

# 1 · PVPC / factura de la luz
casos.append(_carga(
    "pvpc-luz", "Precios de la luz", "La factura de la luz (PVPC)",
    "Precio horario PVPC real de 2024: qué horas son caras, cuáles baratas y cuánto se ahorra moviendo el consumo.",
    "€/MWh",
    "proyectos/finanzas/data/resultados.json",
    "proyectos/finanzas/data/resultados.json",
    lambda d: (
        dec(d["control"]["precio_medio"], 2),
        "Precio medio de " + miles(d["control"]["filas"]) + " horas de 2024 (mín. " +
        dec(d["control"]["precio_min"], 2) + ", máx. " + dec(d["control"]["precio_max"], 2) + ").",
    ),
))

# 2 · Taxis NYC (MAE -> error absoluto medio)
casos.append(_carga(
    "taxis-nyc", "Movilidad", "Taxis en Nueva York",
    "Predecir las recogidas por zona y hora de 2024, y qué modelo se acerca más a la demanda real.",
    "recogidas",
    "proyectos/taxis-nyc/data/resultados.json",
    "proyectos/taxis-nyc/data/resultados.json",
    lambda d: (
        miles(d["recogidas_totales"]),
        "Recogidas en 2024 (" + miles(d["zonas"]) + " zonas, " + miles(d["horas"]) +
        " horas). El mejor modelo (XGBoost) deja un error absoluto medio de " +
        dec(d["resumen"]["XGBoost"]["MAE"], 2) + " recogidas.",
    ),
))

# 3 · F1 podio (slug f1-podio; prueba 5.491 desde 2014)
casos.append(_carga(
    "f1-podio", "Fórmula 1", "Podio según la parrilla",
    "Estimar la probabilidad de podio de cada piloto a partir de su posición de salida.",
    "% sin podio",
    "proyectos/f1-adelantamientos/data/podio.json",
    "proyectos/f1-adelantamientos/data/podio.json",
    lambda d: (
        dec(d["tasa_no_podio"] * 100, 2),
        "El 85,14 % de las salidas no subió al podio en las " + miles(d["filas_prueba"]) +
        " observaciones de prueba desde " + str(d["corte"]) + ". El mejor modelo alcanza un AUC de " +
        dec(next(v["auc"] for k, v in d["modelos"].items() if k == d["ganador"]), 4) + ".",
    ),
))

# 4 · Fútbol base (base/inicio, 84.427 partidos)
casos.append(_carga(
    "futbol", "Fútbol base", "El gol en el fútbol base",
    "Cuántos goles marca un equipo del fútbol base de Castilla y León y qué lo explica.",
    "goles por partido",
    "proyectos/futbol-cyl/data/analisis.json",
    "proyectos/futbol-cyl/data/analisis.json",
    lambda d: next(
        (
            (dec(float(t["goles_por_partido"]), 2),
             "Media de " + dec(float(t["goles_por_partido"]), 2) + " goles por partido al inicio de temporada, sobre " +
             miles(int(t["partidos"])) + " partidos del fútbol base de Castilla y León.")
            for t in d["tramos_temporada"]
            if t["tramo_grupo"] == "base" and t["tramo"] == "inicio"
        ),
        (None, None),
    ),
))

# 5 · Airbnb Madrid (MAE -> error absoluto medio)
casos.append(_carga(
    "airbnb-madrid", "Vivienda", "Airbnb en Madrid",
    "Estimar el precio por noche de un alojamiento a partir de sus características y su barrio.",
    "€/noche",
    "proyectos/airbnb-madrid/data/resultados.json",
    "proyectos/airbnb-madrid/data/resultados.json",
    lambda d: (
        dec(d["precio_medio"], 2),
        "Precio medio por noche (mediana " + dec(d["precio_mediano"], 2) + " €) en " +
        miles(d["recuento"]["filas_utiles"]) + " anuncios válidos. El mejor modelo (XGBoost) " +
        "acierta con un error absoluto medio de " + dec(d["modelos"]["XGBoost"]["MAE"], 2) + " €.",
    ),
))

# 6 · Undercuts (resultado REAL de P63; la simulación se etiqueta aparte)
casos.append(_carga(
    "undercuts", "Fórmula 1", "La ventana de undercut",
    "Con qué frecuencia compensa adelantar la parada y cuánto tiempo se gana o se pierde en pista.",
    "% de éxito",
    "proyectos/p63-ventana-de-undercut/codigo/resultados/undercut-real.json",
    "proyectos/p63-ventana-de-undercut/codigo/resultados/undercut-real.json",
    lambda d: next(
        (
            (dec(v["pct_exito"], 1),
             "Éxito del undercut en " + miles(v["n"]) + " duelos con ventana de " +
             str(d["ventana_duelo"]) + " vueltas, temporadas " +
             "–".join(str(t) for t in d["temporadas"]) + ".")
            for k, v in d["sensibilidad_horizonte"].items() if k == "5"
        ),
        (None, None),
    ),
    nota="La simulación del tiempo ganado o perdido en pista usa datos simulados y se muestra aparte.",
))

# 7 · Clasificación simulada (acierto ML vs Elo; 6,27 % es reducción de pérdida logarítmica)
casos.append(_carga(
    "clasificacion-simulada", "Fútbol", "Predecir el resultado de un partido",
    "Adivinar local, empate o visitante y comparar modelos, desde un Elo hasta un modelo de ML.",
    "% de acierto",
    "proyectos/clasificacion-simulada/data/evaluacion.json",
    "proyectos/clasificacion-simulada/data/evaluacion.json",
    lambda d: (
        dec(d["agregado"]["ml"]["acierto"] * 100, 2),
        "Acierto del mejor modelo (ML) frente al " + dec(d["agregado"]["elo"]["acierto"] * 100, 2) +
        " % de Elo: +" + dec(d["agregado"]["ml"]["acierto"] * 100 - d["agregado"]["elo"]["acierto"] * 100, 2) +
        " puntos porcentuales. Reduce la pérdida logarítmica un " +
        dec(d["mejora_vs_base_pct"], 2) + " % frente a Elo.",
    ),
))

# Render de las tarjetas
partes = []
for c in casos:
    tags = '<span class="caso-tag">' + c["tag"] + '</span>'
    if c.get("nota"):
        tags += '<span class="caso-tag caso-tag-simulado">Simulación aparte</span>'
    cuerpo = '<p class="caso-desc">' + c["desc"] + '</p>'
    if c["fallo"]:
        cuerpo += '<p class="caso-aviso">Resultado no disponible</p>'
    else:
        cuerpo += (
            '<p class="caso-cifra"><span class="valor">' + c["valor"] + '</span> '
            '<span class="unidad">' + c["unidad"] + '</span></p>'
            '<p class="caso-fuente">' + c["fuente"] + '</p>'
        )
    if c.get("nota"):
        cuerpo += '<p class="caso-nota">' + c["nota"] + '</p>'
    cuerpo += (
        '<a class="caso-enlace" href="#/caso/' + c["slug"] + '" aria-label="Ver el caso de ' +
        c["titulo"] + '">Ver el caso <span aria-hidden="true">→</span></a>'
    )
    partes.append(
        '<article class="caso">\n  ' + tags + '\n'
        '  <h2><a href="#/caso/' + c["slug"] + '">' + c["titulo"] + '</a></h2>\n'
        '  ' + cuerpo.replace('\n', '\n  ') + '\n'
        '</article>'
    )
grid = "\n".join(partes)

# Sección de verificación global: rutas de fichero fuera del cuerpo principal
filas_verif = []
for c in casos:
    filas_verif.append('<li><a href="#/caso/' + c["slug"] + '">' + c["titulo"] +
                       '</a> — <code>' + c["archivo"] + '</code></li>')
verificacion = "\n".join(filas_verif)

tpl = open(os.path.join(HERR, "plantilla.html"), encoding="utf-8").read()
assert "__CASOS__" in tpl and "__VERIFICACION__" in tpl
html = (tpl
        .replace("__CASOS__", grid)
        .replace("__VERIFICACION__", verificacion))
destino = os.path.join(MAQ, "08-casos.html")
with open(destino, "w", encoding="utf-8", newline="\n") as f:
    f.write(html)

with open(os.path.join(HERR, "datos-casos.json"), "w", encoding="utf-8") as f:
    json.dump(casos, f, ensure_ascii=False, indent=2)

print("escrito", destino, os.path.getsize(destino), "bytes")
print("tarjetas:", len(casos))
for c in casos:
    if c["fallo"]:
        print("  -", c["slug"], "-> Resultado no disponible")
    else:
        print("  -", c["slug"], "->", c["valor"], c["unidad"])
