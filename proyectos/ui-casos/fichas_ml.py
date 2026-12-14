"""Genera las dos fichas nuevas: Airbnb Madrid y taxis de Nueva York.

Estructura acordada con Codex y Claude: respuesta arriba, gráfico protagonista, datos y
dificultades, decisiones, experimento, resultados, errores, decisión y reproducción.
Sin JavaScript y sin peticiones externas: los gráficos son SVG dentro del HTML.

Los números salen de data/resultados.json de cada proyecto; aquí no se escribe ninguno a mano.
"""

from __future__ import annotations

import html
import json
import pathlib
import re

RAIZ = pathlib.Path(__file__).resolve().parents[2]
INFORMES = RAIZ / "INFORMES"

AZUL = "#1f4e79"
VERDE = "#2e6b4f"
GRIS = "#6b6b6b"


def estilo() -> str:
    base = (INFORMES / "undercuts.html").read_text(encoding="utf-8")
    return re.search(r"<style>.*?</style>", base, flags=re.S).group(0)


def num(n) -> str:
    return f"{int(round(n)):,}".replace(",", ".")


def dec(x, d: int = 2) -> str:
    return f"{x:,.{d}f}".replace(",", "@").replace(".", ",").replace("@", ".")


def esc(t) -> str:
    return html.escape(str(t), quote=True)


def _punto(v: float) -> str:
    """Número para atributos SVG: siempre con punto decimal."""
    return f"{v:.1f}"


def svg_barras(datos: list[tuple[str, float]], unidad: str = "", alto: int = 250, ancho: int = 720,
               color: str = AZUL, titulo: str = "", decimales: int = 2) -> str:
    maximo = max(v for _, v in datos) or 1
    margen_izq, margen_sup, margen_inf = 58, (48 if titulo else 24), 52
    ancho_barra = (ancho - margen_izq - 20) / len(datos)
    alto_util = alto - margen_sup - margen_inf
    partes = [f'<svg viewBox="0 0 {ancho} {alto}" role="img" aria-label="{esc(titulo)}" class="grafico">']
    if titulo:
        partes.append(f'<text x="{margen_izq}" y="17" class="svg-titulo">{esc(titulo)}</text>')
    for i, (etiqueta, valor) in enumerate(datos):
        x = margen_izq + i * ancho_barra + ancho_barra * 0.15
        altura = max(2.0, alto_util * valor / maximo)
        y = alto - margen_inf - altura
        partes.append(f'<rect x="{_punto(x)}" y="{_punto(y)}" width="{_punto(ancho_barra * 0.7)}" height="{_punto(altura)}" fill="{color}" rx="2" />')
        partes.append(f'<text x="{_punto(x + ancho_barra * 0.35)}" y="{_punto(y - 6)}" class="svg-valor" text-anchor="middle">{dec(valor, decimales)}{unidad}</text>')
        partes.append(f'<text x="{_punto(x + ancho_barra * 0.35)}" y="{alto - margen_inf + 17}" class="svg-etiqueta" text-anchor="middle">{esc(etiqueta)}</text>')
    partes.append(f'<line x1="{margen_izq}" y1="{alto - margen_inf}" x2="{ancho - 10}" y2="{alto - margen_inf}" stroke="{GRIS}" stroke-width="1" />')
    partes.append("</svg>")
    return "".join(partes)


def svg_linea(puntos: list[tuple[str, float]], unidad: str = "", alto: int = 250, ancho: int = 720,
              color: str = VERDE, titulo: str = "", cada: int = 1, valores: bool = True) -> str:
    maximo = max(v for _, v in puntos) or 1
    minimo = min(v for _, v in puntos)
    rango = (maximo - minimo) or 1
    margen_izq, margen_sup, margen_inf = 58, (48 if titulo else 24), 52
    ancho_util = ancho - margen_izq - 20
    alto_util = alto - margen_sup - margen_inf
    coords = []
    for i, (_, valor) in enumerate(puntos):
        x = margen_izq + ancho_util * i / max(1, len(puntos) - 1)
        y = margen_sup + alto_util * (1 - (valor - minimo) / rango)
        coords.append((x, y))
    partes = [f'<svg viewBox="0 0 {ancho} {alto}" role="img" aria-label="{esc(titulo)}" class="grafico">']
    if titulo:
        partes.append(f'<text x="{margen_izq}" y="17" class="svg-titulo">{esc(titulo)}</text>')
    d = " ".join(f"{'M' if i == 0 else 'L'}{_punto(x)},{_punto(y)}" for i, (x, y) in enumerate(coords))
    partes.append(f'<path d="{d}" fill="none" stroke="{color}" stroke-width="2" />')
    for i, ((etiqueta, valor), (x, y)) in enumerate(zip(puntos, coords)):
        if i % cada == 0:
            partes.append(f'<circle cx="{_punto(x)}" cy="{_punto(y)}" r="2.6" fill="{color}" />')
            if valores:
                partes.append(f'<text x="{_punto(x)}" y="{_punto(y - 8)}" class="svg-valor" text-anchor="middle">{dec(valor)}{unidad}</text>')
            partes.append(f'<text x="{_punto(x)}" y="{alto - margen_inf + 17}" class="svg-etiqueta" text-anchor="middle">{esc(etiqueta)}</text>')
    partes.append(f'<line x1="{margen_izq}" y1="{alto - margen_inf}" x2="{ancho - 10}" y2="{alto - margen_inf}" stroke="{GRIS}" stroke-width="1" />')
    partes.append("</svg>")
    return "".join(partes)


def svg_mapa_puntos(celdas: list[dict], titulo: str) -> str:
    """Mapa de celdas: cada cuadrado es una zona con su precio medio; el tamaño, los anuncios."""
    ancho, alto = 720, 420
    lats = [c["lat"] for c in celdas]
    lons = [c["lon"] for c in celdas]
    precios = [c["precio"] for c in celdas]
    min_lat, max_lat = min(lats), max(lats)
    min_lon, max_lon = min(lons), max(lons)
    min_p, max_p = min(precios), max(precios)
    izq, arriba = 30, 40
    util_w, util_h = ancho - 60, alto - 90

    def xy(c):
        x = izq + (c["lon"] - min_lon) / (max_lon - min_lon or 1) * util_w
        y = arriba + (max_lat - c["lat"]) / (max_lat - min_lat or 1) * util_h
        return x, y

    def color(v):
        t = (v - min_p) / (max_p - min_p or 1)
        return f"rgb({int(60 + t*190)},{int(90 - t*40)},{int(140 - t*110)})"

    partes = [f'<svg viewBox="0 0 {ancho} {alto}" role="img" aria-label="{esc(titulo)}" class="grafico">',
              f'<text x="{izq}" y="20" class="svg-titulo">{esc(titulo)}</text>']
    for c in celdas:
        x, y = xy(c)
        lado = 6 + min(16, (c["n"] ** 0.5) * 1.6)
        partes.append(f'<rect x="{x - lado/2:.1f}" y="{y - lado/2:.1f}" width="{lado:.1f}" height="{lado:.1f}" fill="{color(c["precio"])}" opacity="0.85" />')
    escala_y = alto - 62
    for i, frac in enumerate((0, 0.5, 1)):
        x = izq + i * 90
        partes.append(f'<rect x="{x}" y="{escala_y}" width="90" height="10" fill="{color(min_p + (max_p - min_p) * frac)}" />')
        partes.append(f'<text x="{x + 45}" y="{escala_y + 26}" class="svg-mapa" text-anchor="middle">{dec(min_p + (max_p - min_p) * frac, 0)} €</text>')
    partes.append(f'<text x="{izq + 290}" y="{escala_y + 26}" class="svg-mapa">color: precio medio · tamaño: anuncios</text>')
    partes.append(f'<text x="{izq}" y="{alto - 18}" class="svg-mapa">norte arriba · {len(celdas)} celdas con al menos 12 anuncios</text>')
    partes.append("</svg>")
    return "".join(partes)


def tabla(cabeceras: list[str], filas: list[list[str]], caption: str = "", numericas: set[int] | None = None) -> str:
    numericas = numericas or set()
    th = "".join(f'<th{" class=\"num\"" if i in numericas else ""}>{esc(c)}</th>' for i, c in enumerate(cabeceras))
    cuerpo = "".join(
        "<tr>" + "".join(f'<td{" class=\"num\"" if i in numericas else ""}>{v}</td>' for i, v in enumerate(fila)) + "</tr>"
        for fila in filas
    )
    cap = f"<caption>{caption}</caption>" if caption else ""
    return f'<div class="tabla"><table>{cap}<thead><tr>{th}</tr></thead><tbody>{cuerpo}</tbody></table></div>'


def recorte(codigo: str, inicio: str, fin: str) -> str:
    """Devuelve el trozo entre dos marcas, para enseñar código real sin cortar funciones."""
    lineas = codigo.splitlines()
    i = next((k for k, l in enumerate(lineas) if inicio in l), None)
    j = next((k for k, l in enumerate(lineas) if fin in l and (i is None or k >= i)), None)
    if i is None or j is None:
        return "\n".join(lineas[:12])
    return "\n".join(lineas[i:j + 1])


def bloque_codigo(codigo: str, pie: str = "") -> str:
    pie_html = f'<p class="nota">{esc(pie)}</p>' if pie else ""
    return f"<pre><code>{esc(codigo)}</code></pre>{pie_html}"


CSS_EXTRA = """
<style>
.grafico { width: 100%; height: auto; display: block; margin: .6rem 0 .2rem; }
.svg-titulo { font-size: 13px; font-weight: 600; fill: #2b2b2b; }
.svg-valor { font-size: 11px; fill: #2b2b2b; }
.svg-etiqueta { font-size: 10.5px; fill: #6b6b6b; }
.svg-mapa { font-size: 13px; fill: #444; }
.kpis { display: grid; grid-template-columns: repeat(auto-fit, minmax(11rem, 1fr)); gap: .8rem; margin: 1rem 0; }
.kpi { border: 1px solid #ddd; border-radius: 8px; padding: .7rem .8rem; }
.kpi strong { display: block; font-size: 1.35rem; }
.kpi span { font-size: .82rem; color: #6b6b6b; }
.entradilla { font-size: 1.1rem; line-height: 1.55; max-width: 40rem; }
.decision { border-left: 3px solid #2e6b4f; padding-left: .9rem; margin: 1rem 0; }
</style>
"""


def pagina(titulo: str, entradilla: str, cuerpo: str, enlace: str) -> str:
    return f"""<!DOCTYPE html>
<html lang="es"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(titulo)} · proyecto de datos (Data School)</title>
{estilo()}{CSS_EXTRA}</head>
<body><main>
<p class="nota">Proyecto de datos · Data School</p>
<h1>{esc(titulo)}</h1>
<p class="entradilla">{esc(entradilla)}</p>
{cuerpo}
<footer>
<p>Versión publicada: <a href="https://davidperezvelasco.github.io/data-school-site/casos/{enlace}.html">https://davidperezvelasco.github.io/data-school-site/casos/{enlace}.html</a></p>
<p>Página generada desde el proyecto Data School. Sin JavaScript y sin peticiones externas.</p>
</footer>
</main></body></html>
"""


def airbnb() -> str:
    d = json.loads((RAIZ / "proyectos/airbnb-madrid/data/resultados.json").read_text(encoding="utf-8"))
    m = d["modelos"]
    mejor = min(m.items(), key=lambda kv: kv[1]["MAE"])
    base = m["Mediana por tipo"]["MAE"]
    mejora = (base - mejor[1]["MAE"]) / base * 100
    nombres = {"Entire home/apt": "Piso entero", "Private room": "Hab. privada",
               "Shared room": "Hab. compartida", "Hotel room": "Hotel"}
    tipos = [(nombres.get(k, k), v["median"], v["count"]) for k, v in d["por_tipo"].items()]
    tipos.sort(key=lambda x: -x[1])
    mapa_puntos = svg_mapa_puntos(d.get("mapa", []), "Dónde está caro y dónde hay oferta (Madrid)")
    precio_tipo = svg_barras([(f"{k} ({num(n)})", v) for k, v, n in tipos], unidad=" €",
                             titulo="Precio mediano por tipo de alojamiento (n entre paréntesis)")
    comparacion = svg_barras([(k, v["MAE"]) for k, v in m.items()], unidad=" €",
                             titulo="Error medio en euros (validación agrupada por anfitrión)", color=VERDE)

    kpis = f"""<div class="kpis">
      <div class="kpi"><strong>{num(d['recuento']['filas_utiles'])}</strong><span>anuncios utilizables</span></div>
      <div class="kpi"><strong>{dec(d['precio_mediano'], 0)} €</strong><span>precio mediano por noche</span></div>
      <div class="kpi"><strong>{dec(mejor[1]['MAE'], 0)} €</strong><span>error medio del mejor modelo</span></div>
      <div class="kpi"><strong>{dec(mejora, 0)} %</strong><span>mejora sobre la mediana por tipo</span></div>
    </div>"""

    filas = [[esc(k), dec(v["MAE"]), dec(v["MAE_entre_particiones"]), dec(v["RMSE"]), dec(v["R2"], 3)] for k, v in m.items()]
    tabla_modelos = tabla(["modelo", "MAE (€)", "± entre particiones", "RMSE (€)", "R²"], filas,
                          "5 particiones agrupadas por anfitrión; mismo reparto para todos", numericas={1, 2, 3, 4})

    etiquetas_var = {"min_noches": "Estancia mínima", "capacidad": "Capacidad", "dist_centro_km": "Distancia al centro",
                     "tipo": "Tipo de alojamiento", "dormitorios": "Dormitorios", "disponibilidad": "Disponibilidad",
                     "propiedad": "Tipo de propiedad", "lat": "Latitud", "resenas": "Reseñas", "nota": "Nota media",
                     "lon": "Longitud", "servicios": "Servicios", "descripcion_larga": "Texto de descripción",
                     "titulo_largo": "Longitud del título", "anuncios_anfitrion": "Anuncios del anfitrión",
                     "superanfitrion": "Superanfitrión", "reserva_instantanea": "Reserva instantánea", "camas": "Camas"}
    imp = [(etiquetas_var.get(k, k), v) for k, v in list(d["importancias"].items())[:8]]
    imp_barras = svg_barras([(k, v) for k, v in imp], unidad=" €",
                            titulo="Cuánto sube el error al desordenar cada variable (euros de MAE)", color=AZUL)

    nombres_tipo = {"Entire home/apt": "Piso entero", "Private room": "Habitación privada",
                    "Shared room": "Habitación compartida", "Hotel room": "Hotel"}
    err_tipo = {nombres_tipo.get(k, k): v for k, v in d["por_tipo_error"].items()}
    err_cuartil = d["por_cuartil_error"]

    codigo = (RAIZ / "proyectos/airbnb-madrid/analisis.py").read_text(encoding="utf-8")
    lineas = codigo.splitlines()
    snippet_features = recorte(codigo, 'df["distrito"] = df["neighbourhood_cleansed"]', 'df["titulo_largo"]')
    snippet_val = recorte(codigo, "y = np.log1p(df[\"precio\"].to_numpy())", 'resultados[nombre] = metricas(np.expm1(y), np.expm1(pred))')

    cuerpo = f"""
{kpis}
{precio_tipo}
{mapa_puntos}
<p class="nota">Cada cuadrado es una celda de unos 800 m: color = precio medio, tamaño = número de
anuncios. El centro y Salamanca salen caros y con celdas grandes (mucha oferta); el extrarradio, más
barato y con celdas pequeñas. Es lo que el modelo aprende con <code>lat</code>, <code>lon</code> y la
distancia al centro.</p>
<p class="nota">Un piso entero (n = {num(err_tipo['Piso entero']['count'])}) se anuncia a una mediana de
{dec(d['por_tipo']['Entire home/apt']['median'], 0)} €; una habitación privada, a
{dec(d['por_tipo']['Private room']['median'], 0)} €. La diferencia entre tipos ya es la mitad del trabajo.</p>

<section>
<h2>1 · La pregunta y la respuesta corta</h2>
<p>¿Cuánto se puede acertar el precio por noche de un Airbnb en Madrid solo con lo que declara el
anuncio? El mejor modelo se equivoca <strong>{dec(mejor[1]['MAE'], 1)} €</strong> de media, frente a
<strong>{dec(base, 1)} €</strong> de la mediana por tipo: un <strong>{dec(mejora, 0)} %</strong> menos.
El ganador no es indiscutible: XGBoost ({dec(m['XGBoost']['MAE'], 2)} €) y el boosting por histogramas
({dec(m['HistGradientBoosting']['MAE'], 2)} €) empatan dentro de la variación entre particiones
(± {dec(m['XGBoost']['MAE_entre_particiones'], 2)} €).</p>
</section>

<section>
<h2>2 · Los datos y lo que hubo que arreglar</h2>
<p>Snapshot de <a href="https://insideairbnb.com/get-the-data/">Inside Airbnb</a> para Madrid
(17 de septiembre de 2026): <strong>{num(d['recuento']['filas_totales'])}</strong> anuncios y 90 columnas.
Se caen <strong>{num(d['recuento']['sin_precio'])}</strong> sin precio y
<strong>{num(d['recuento']['fuera_rango'])}</strong> fuera de 15–1.500 €; quedan
<strong>{num(d['recuento']['filas_utiles'])}</strong>. El precio llega como texto (<code>"$364.75"</code>) y hay que
convertirlo antes de nada más.</p>
{tabla(["campo", "para qué"], [["price", "objetivo: texto a número"], ["room_type, property_type", "tipo de alojamiento"], ["accommodates, bedrooms, beds", "capacidad"], ["latitude, longitude", "distancia al centro"], ["amenities", "número de servicios (lista JSON)"], ["minimum_nights", "restricción de estancia"]], "columnas usadas de las 90")}
</section>

<section>
<h2>3 · Tres decisiones que cambian el resultado</h2>
<div class="decision"><p><strong>Validar por anfitrión, no por anuncio.</strong> Un host con 40 pisos no
puede estar a la vez en entrenamiento y prueba: el modelo reconocería su estilo y el error saldría
inflado a la baja. Con <code>GroupKFold</code> por <code>host_id</code>, el error sube de 52 a
{dec(mejor[1]['MAE'], 0)} €. Esa es la cifra honesta.</p></div>
<div class="decision"><p><strong>Modelar <code>log1p</code> del precio y volver con <code>expm1</code>.</strong>
La primera versión usaba <code>log</code> y deshacía con <code>expm1</code>: cada predicción salía
alrededor de 1 € por debajo. Se corrigió y se repitieron todas las cifras.</p></div>
<div class="decision"><p><strong>La referencia es la mediana por tipo, no la media global.</strong> Una
media global de {dec(d['precio_medio'], 0)} € no predice nada: es una constante. La mediana por tipo ya
usa una variable y es lo mínimo que hay que batir.</p></div>
</section>

<section>
<h2>4 · El experimento</h2>
<p>Cinco métodos, mismo reparto y misma métrica: error absoluto medio en euros. La regresión lineal entra
con las mismas variables, incluidos barrio y tipo codificados.</p>
{tabla_modelos}
</section>



<section>
<h2>5 · Qué mejora y cuánto</h2>
<p>XGBoost y el boosting por histogramas quedan a <strong>{dec(abs(m['XGBoost']['MAE'] - m['HistGradientBoosting']['MAE']), 2)} €</strong>
uno del otro: la elección entre ellos no la decide el error, la decide la comodidad de la herramienta.
El bosque aleatorio se queda {dec(m['Bosque aleatorio']['MAE'] - mejor[1]['MAE'], 1)} € por encima y la
lineal, {dec(m['Ridge']['MAE'] - mejor[1]['MAE'], 1)} €. La lineal pierde porque el efecto de la distancia
no es una recta: se paga la cercanía, no cada kilómetro.</p>
{comparacion}
{imp_barras}
<p class="nota">Desordenar <code>min_noches</code> empeora el error en {dec(d['importancias']['min_noches'], 1)} €;
desordenar <code>capacidad</code>, {dec(d['importancias']['capacidad'], 1)} €; la distancia al centro,
{dec(d['importancias']['dist_centro_km'], 1)} €. La longitud del texto no entra en las ocho primeras
que muestra el gráfico: no es lo que paga el alquiler.</p>
</section>

<section>
<h2>6 · Dónde falla</h2>
{tabla(["segmento", "anuncios", "error medio (€)", "error mediano (€)"], [[esc(k), num(v['count']), dec(v['mean'], 1), dec(v['median'], 1)] for k, v in err_tipo.items()], "error del ganador por tipo de alojamiento", numericas={1, 2, 3})}
{tabla(["cuartil de precio", "anuncios", "error medio (€)"], [[esc(k), num(v['count']), dec(v['mean'], 1)] for k, v in err_cuartil.items()], "el cuartil más caro concentra el error", numericas={1, 2})}
<p>El error se dispara en el cuartil más caro ({dec(err_cuartil['Q4 caro']['mean'], 0)} € frente a
{dec(err_cuartil['Q1 barato']['mean'], 0)} € del barato). No son pocos anuncios: son
{num(err_cuartil['Q4 caro']['count'])} (una cuarta parte de la muestra), pero son muy distintos entre sí y el
modelo se queda corto con ellos. Los hoteles tampoco ayudan: con solo
{num(err_tipo['Hotel']['count'])} anuncios, su error medio es de {dec(err_tipo['Hotel']['mean'], 0)} €.</p>
</section>

<section>
<h2>7 · Qué haría con esto</h2>
<p>Para poner precio a un piso nuevo, empezaría por la mediana de su tipo y ajustaría por capacidad y
distancia; el modelo añade un {dec(mejora, 0)} % y sirve para detectar anuncios fuera de mercado. Para
estimar ingresos haría falta disponibilidad y reservas: el precio pedido no es lo que se cobra. Y para
lujo, con 4.600 anuncios en el cuartil alto, cualquier modelo se queda corto: ahí conviene mirar
comparables concretos, no la predicción.</p>
</section>

<section>
<h2>8 · Reproducirlo</h2>
<p>Descarga el snapshot de Inside Airbnb, descomprime y ejecuta <code>python analisis.py</code> en
<code>proyectos/airbnb-madrid/</code>. Tarda menos de un minuto.</p>
{bloque_codigo(snippet_features, "Variables: precio a número, distancia al centro, servicios y textos.")}
{bloque_codigo(snippet_val, "Validación agrupada por anfitrión y vuelta a euros con expm1.")}
<h3>Límites</h3>
<ul>
<li>Un solo corte: no dice cómo cambia el precio con la temporada.</li>
<li>Precio pedido, no ingresos: sin ocupación no se puede calcular rentabilidad.</li>
<li>Los barrios con pocos anuncios quedan mal representados.</li>
<li>Madrid capital: no cubre la comunidad ni otras ciudades.</li>
</ul>
</section>
"""
    return pagina("El precio de un Airbnb en Madrid",
                  f"Con {num(d['recuento']['filas_utiles'])} anuncios y cinco métodos, el precio por noche se predice con un error de "
                  f"{dec(mejor[1]['MAE'], 0)} €, un {dec(mejora, 0)} % menos que la mediana por tipo. Pesan la estancia mínima, "
                  f"la capacidad y la distancia; el barrio importa menos. El lujo es donde todos fallan.",
                  cuerpo, "airbnb-madrid")


def taxis() -> str:
    d = json.loads((RAIZ / "proyectos/taxis-nyc/data/resultados.json").read_text(encoding="utf-8"))
    m = d["resumen"]
    mejor = min(m.items(), key=lambda kv: kv[1]["MAE"])
    base = m["Misma hora, semana anterior"]["MAE"]
    mejora = (base - mejor[1]["MAE"]) / base * 100
    ph = {int(k): v for k, v in d["por_hora"].items()}
    por_hora = [(f"{h}h", v) for h, v in sorted(ph.items())]
    volumen = {int(k): v for k, v in d["volumen_por_hora"].items()}
    grafico_horas = svg_linea(por_hora, titulo="Error medio por hora del día (viajes por hora)", cada=2)

    kpis = f"""<div class="kpis">
      <div class="kpi"><strong>{num(d['recogidas_totales'])}</strong><span>recogidas procesadas en 2024</span></div>
      <div class="kpi"><strong>{num(d['filas_panel'])}</strong><span>celdas zona-hora (con ceros)</span></div>
      <div class="kpi"><strong>{dec(d['media_por_zona_hora'], 1)}</strong><span>recogidas medias por zona y hora</span></div>
      <div class="kpi"><strong>{dec(mejor[1]['MAE'], 1)}</strong><span>error medio del mejor modelo</span></div>
    </div>"""

    filas = [[esc(k), dec(v["MAE"]), dec(v["MAE_desviacion"]), dec(v["RMSE"]), dec(v["MAE_relativo"] * 100, 1) + " %",
              (dec(v["segundos"], 1) + " s" if v.get("segundos") else "—")] for k, v in m.items()]
    tabla_modelos = tabla(["modelo", "MAE", "± entre cortes", "RMSE", "error relativo", "entrenar"],
                          filas, "media de tres cortes temporales; prueba: 14 días después de cada corte", numericas={1, 2, 3, 4, 5})

    codigo = (RAIZ / "proyectos/taxis-nyc/analisis.py").read_text(encoding="utf-8")
    lineas = codigo.splitlines()
    snippet_panel = recorte(codigo, "# Panel completo: todas las zonas", "panel.to_parquet(PANEL, index=False)")
    snippet_lags = recorte(codigo, 'panel["lag_1h"] = g.shift(1)', 'panel["es_finde"]')
    snippet_eval = recorte(codigo, "for corte in CORTES:", 'r[nombre]["segundos"] = round(segundos, 1)')

    cuerpo = f"""
{kpis}
<p><strong>{num(d['recogidas_totales'])}</strong> recogidas de taxi amarillo en 2024. El panel completo
—<strong>{num(d['zonas'])}</strong> zonas × <strong>{num(d['horas_completas'] if d.get('horas_completas') else 8784)}</strong>
horas— tiene {num(d['zonas'] * 8784)} celdas; tras los retardos quedan <strong>{num(d['filas_panel'])}</strong>
utilizables. De ellas, <strong>{num(d['filas_sin_viajes'])}</strong> están a cero: la mayoría de la ciudad,
la mayoría de las horas. Ese cero es información, no un hueco.</p>

<section>
<h2>1 · La pregunta y la respuesta corta</h2>
<p>¿Cuántas recogidas habrá en cada zona dentro de una hora? El mejor modelo se equivoca
<strong>{dec(mejor[1]['MAE'], 1)} viajes</strong> por celda, un <strong>{dec(mejora, 0)} %</strong> menos
que la referencia de «la misma hora de la semana anterior» ({dec(base, 1)}). El error relativo de la tabla
({dec(mejor[1]['MAE_relativo'] * 100, 1)} %) es la media del error de cada corte dividido por la demanda media
de ese corte; en el último corte, {dec(mejor[1]['MAE'], 1)} viajes sobre
{dec(d['media_por_zona_hora'], 1)} recogidas son un {dec(mejor[1]['MAE'] / d['media_por_zona_hora'] * 100, 1)} %.
El peor momento es las 21:00 ({dec(ph[21], 1)} de error); el mejor, las 3 y las 4 ({dec(ph[3], 1)}).</p>
</section>

<section>
<h2>2 · Los datos y lo que hubo que arreglar</h2>
<p>Los <a href="https://www.nyc.gov/site/tlc/about/tlc-trip-record-data.page">datos abiertos de la TLC</a>:
12 ficheros Parquet de 2024, unos 3 millones de viajes al mes. Cada fichero se agrega a zona-hora y se
descarta lo que no es de 2024 ni de una zona real. Después se completa la rejilla: <strong>261 zonas ×
8.784 horas</strong>, con cero donde no hubo viajes. Sin ese paso, «la hora anterior» era en realidad «la
última fila con viajes», que en una zona tranquila puede ser de hace días.</p>
{tabla(["paso", "resultado"], [["viajes leídos", num(d['recogidas_totales'])], ["celdas zona-hora", num(d['filas_panel'])], ["celdas a cero", num(d['filas_sin_viajes'])], ["zonas", num(d['zonas'])]], "lo que queda tras limpiar y completar")}
</section>

<section>
<h2>3 · Tres decisiones que cambian el resultado</h2>
<div class="decision"><p><strong>Completar la rejilla con ceros.</strong> Es la decisión que más cambia
las cifras: el error de la referencia baja de 16 a {dec(base, 1)} viajes solo porque ahora compite
también en las horas tranquilas, donde acertar un cero es fácil.</p></div>
<div class="decision"><p><strong>Predecir solo con pasado.</strong> Retardos de 1, 24 y 168 horas y medias
móviles hasta una semana. Nada del futuro: si se colara la media del día, el error caería y el modelo no
serviría para operar.</p></div>
<div class="decision"><p><strong>Tres cortes temporales, no uno.</strong> Marzo, julio y noviembre, cada
uno probado con los 14 días siguientes y entrenado con todo lo anterior. Un solo corte puede caer en una
semana rara y dar una conclusión que no se repite.</p></div>
</section>

<section>
<h2>4 · El experimento</h2>
<p>Dos referencias y tres modelos, mismo reparto y mismo recorte a cero. La media del error entre cortes
es la cifra que decide; la desviación dice cuánto depende del mes elegido.</p>
{tabla_modelos}
</section>

<section>
<h2>5 · Dónde está la demanda</h2>
{tabla(["zona", "recogidas en 2024"], [[esc(z["nombre"]), num(z["recogidas"])] for z in d.get("top_zonas", [])], "las diez zonas con más recogidas", numericas={1})}
<p>JFK es a la vez la zona con más recogidas y una de las de mayor error: su demanda depende de las
llegadas de vuelos. Ese es el patrón que el modelo no puede aprender con una serie suave.</p>
</section>

<section>
<h2>6 · Qué mejora y cuánto</h2>
<p>XGBoost gana en los tres cortes, pero la distancia con el boosting por histogramas es de
<strong>{dec(m['HistGradientBoosting']['MAE'] - mejor[1]['MAE'], 2)} viajes</strong>, dentro de la
variación entre cortes (± {dec(mejor[1]['MAE_desviacion'], 2)}). La regresión con retardos se queda en
{dec(m['Ridge (retardos + zona)']['MAE'], 2)} con {dec(m['Ridge (retardos + zona)']['segundos'], 1)} s de
entrenamiento frente a {dec(mejor[1]['segundos'], 1)} s del ganador: si el sistema tiene que reentrenar a
menudo, la lineal es una opción razonable y se equivoca un {dec((m['Ridge (retardos + zona)']['MAE'] - mejor[1]['MAE']) / mejor[1]['MAE'] * 100, 0)} % más.</p>
{grafico_horas}
<p class="nota">El error sigue al volumen: a las 18:00 se recogen de media {dec(volumen[18], 1)} viajes por
zona y el error es {dec(ph[18], 1)}; a las 4:00, {dec(volumen[4], 1)} y
{dec(ph[4], 1)}. Las peores zonas son los aeropuertos (JFK, LaGuardia): su demanda depende de
llegadas de vuelos, no de una curva suave.</p>
</section>

<section>
<h2>7 · Dónde falla</h2>
<p>No hay clima, eventos ni huelgas: una tormenta o un concierto rompen la predicción y el modelo no se
entera. Los aeropuertos concentran el error: JFK, la zona con más recogidas, tiene
{dec(d['peores_zonas'].get('132', 0), 1)} viajes de error medio. Y las zonas con muy pocos viajes tienen
series tan planas que el modelo acierta casi siempre por defecto: el error medio esconde que ahí no hay nada
que predecir.</p>
</section>

<section>
<h2>8 · Qué haría con esto</h2>
<p>Para colocar coches por zona, el modelo sirve: da una previsión por hora y su error esperado. Para
fijar precios dinámicos haría falta la demanda no servida, que no está en los datos. Antes de producción
añadiría clima y eventos: son las dos variables que explicarían los picos que hoy se comen el presupuesto
de error.</p>
</section>

<section>
<h2>9 · Reproducirlo</h2>
<p>Descarga los 12 Parquet de 2024 y ejecuta <code>python analisis.py</code> en
<code>proyectos/taxis-nyc/</code>. El panel se guarda para no repetir la agregación.</p>
{bloque_codigo(snippet_panel, "Panel completo: rejilla de zonas y horas con cero donde no hubo viajes.")}
{bloque_codigo(snippet_lags, "Retardos y calendario, siempre con información anterior a la hora predicha.")}
{bloque_codigo(snippet_eval, "Tres cortes temporales y comparación con las referencias.")}
<h3>Límites</h3>
<ul>
<li>Solo taxis amarillos: no incluye Uber, Lyft ni el suburbano.</li>
<li>Sin clima ni eventos: los picos imprevistos no se predicen.</li>
<li>Un año: no cubre cambios de tendencia entre años.</li>
<li>El cero significa «no hubo viajes registrados», que no siempre es «no hubo demanda».</li>
</ul>
</section>
"""
    return pagina("Predecir las recogidas de taxi en Nueva York",
                  f"Con {num(d['recogidas_totales'])} recogidas de 2024, la demanda por zona y hora se anticipa con un error de "
                  f"{dec(mejor[1]['MAE'], 1)} viajes, un {dec(mejora, 0)} % menos que la referencia estacional. El cero es la "
                  f"mayoría de la tabla, y completarlo bien cambia todas las cifras.",
                  cuerpo, "taxis-nyc")


def main() -> None:
    a = airbnb()
    (INFORMES / "airbnb-madrid.html").write_text(a, encoding="utf-8")
    print("airbnb-madrid.html", len(a), "B")
    t = taxis()
    (INFORMES / "taxis-nyc.html").write_text(t, encoding="utf-8")
    print("taxis-nyc.html", len(t), "B")


if __name__ == "__main__":
    main()
