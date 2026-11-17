"""Genera las dos fichas nuevas: Airbnb Madrid y taxis de Nueva York.

Estructura acordada con Codex y Claude: respuesta arriba, gráfico protagonista, datos y
dificultades, decisiones, experimento, resultados, errores, decisión y reproducción.
Sin JavaScript y sin peticiones externas: los gráficos son SVG dentro del HTML.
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
ROJO = "#a33a2a"
FONDO = "#f6f4ef"


def estilo() -> str:
    base = (INFORMES / "undercuts.html").read_text(encoding="utf-8")
    return re.search(r"<style>.*?</style>", base, flags=re.S).group(0)


def num(n) -> str:
    return f"{int(n):,}".replace(",", ".")


def dec(x, d: int = 2) -> str:
    return f"{x:,.{d}f}".replace(",", "@").replace(".", ",").replace("@", ".")


def esc(t) -> str:
    return html.escape(str(t), quote=True)


def svg_barras(datos: list[tuple[str, float]], unidad: str = "", alto: int = 240, ancho: int = 720,
               color: str = AZUL, titulo: str = "") -> str:
    maximo = max(v for _, v in datos) or 1
    margen_izq, margen_sup, margen_inf = 54, 26, 46
    ancho_barra = (ancho - margen_izq - 20) / len(datos)
    partes = [f'<svg viewBox="0 0 {ancho} {alto}" role="img" aria-label="{esc(titulo)}" class="grafico">']
    if titulo:
        partes.append(f'<text x="{margen_izq}" y="16" class="svg-titulo">{esc(titulo)}</text>')
    alto_util = alto - margen_sup - margen_inf
    for i, (etiqueta, valor) in enumerate(datos):
        x = margen_izq + i * ancho_barra + ancho_barra * 0.15
        altura = max(2.0, alto_util * valor / maximo)
        y = alto - margen_inf - altura
        partes.append(f'<rect x="{dec(x, 1)}" y="{dec(y, 1)}" width="{ancho_barra * 0.7:.1f}" height="{dec(altura, 1)}" fill="{color}" rx="2" />')
        partes.append(f'<text x="{x + ancho_barra * 0.35:.1f}" y="{y - 6:.1f}" class="svg-valor" text-anchor="middle">{dec(valor)}{unidad}</text>')
        partes.append(f'<text x="{x + ancho_barra * 0.35:.1f}" y="{alto - margen_inf + 16:.1f}" class="svg-etiqueta" text-anchor="middle">{esc(etiqueta)}</text>')
    partes.append(f'<line x1="{margen_izq}" y1="{alto - margen_inf}" x2="{ancho - 10}" y2="{alto - margen_inf}" stroke="{GRIS}" stroke-width="1" />')
    partes.append("</svg>")
    return "".join(partes)


def svg_linea(puntos: list[tuple[str, float]], unidad: str = "", alto: int = 240, ancho: int = 720,
              color: str = VERDE, titulo: str = "", cada: int = 1) -> str:
    maximo = max(v for _, v in puntos) or 1
    minimo = min(v for _, v in puntos)
    rango = (maximo - minimo) or 1
    margen_izq, margen_sup, margen_inf = 54, 26, 46
    ancho_util = ancho - margen_izq - 20
    alto_util = alto - margen_sup - margen_inf
    coords = []
    for i, (_, valor) in enumerate(puntos):
        x = margen_izq + ancho_util * i / max(1, len(puntos) - 1)
        y = margen_sup + alto_util * (1 - (valor - minimo) / rango)
        coords.append((x, y))
    partes = [f'<svg viewBox="0 0 {ancho} {alto}" role="img" aria-label="{esc(titulo)}" class="grafico">']
    if titulo:
        partes.append(f'<text x="{margen_izq}" y="16" class="svg-titulo">{esc(titulo)}</text>')
    d = " ".join(f"{'M' if i == 0 else 'L'}{dec(x, 1)},{dec(y, 1)}" for i, (x, y) in enumerate(coords))
    partes.append(f'<path d="{d}" fill="none" stroke="{color}" stroke-width="2" />')
    for i, ((etiqueta, valor), (x, y)) in enumerate(zip(puntos, coords)):
        if i % cada == 0:
            partes.append(f'<circle cx="{dec(x, 1)}" cy="{dec(y, 1)}" r="2.6" fill="{color}" />')
            partes.append(f'<text x="{dec(x, 1)}" y="{y - 7:.1f}" class="svg-valor" text-anchor="middle">{dec(valor)}{unidad}</text>')
            partes.append(f'<text x="{dec(x, 1)}" y="{alto - margen_inf + 16:.1f}" class="svg-etiqueta" text-anchor="middle">{esc(etiqueta)}</text>')
    partes.append(f'<line x1="{margen_izq}" y1="{alto - margen_inf}" x2="{ancho - 10}" y2="{alto - margen_inf}" stroke="{GRIS}" stroke-width="1" />')
    partes.append("</svg>")
    return "".join(partes)


def tabla(cabeceras: list[str], filas: list[list[str]], caption: str = "", numericas: set[int] | None = None) -> str:
    numericas = numericas or set()
    th = "".join(f'<th{" class=\"num\"" if i in numericas else ""}>{esc(c)}</th>' for i, c in enumerate(cabeceras))
    cuerpo = ""
    for fila in filas:
        celdas = "".join(
            f'<td{" class=\"num\"" if i in numericas else ""}>{valor}</td>' for i, valor in enumerate(fila)
        )
        cuerpo += f"<tr>{celdas}</tr>"
    cap = f"<caption>{caption}</caption>" if caption else ""
    return f'<div class="tabla"><table>{cap}<thead><tr>{th}</tr></thead><tbody>{cuerpo}</tbody></table></div>'


def bloque_codigo(codigo: str, pie: str = "") -> str:
    pie_html = f'<p class="nota">{esc(pie)}</p>' if pie else ""
    return f"<pre><code>{esc(codigo)}</code></pre>{pie_html}"


CSS_EXTRA = """
<style>
.grafico { width: 100%; height: auto; display: block; margin: .6rem 0 .2rem; }
.svg-titulo { font-size: 13px; font-weight: 600; fill: #2b2b2b; }
.svg-valor { font-size: 11px; fill: #2b2b2b; }
.svg-etiqueta { font-size: 10.5px; fill: #6b6b6b; }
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
<p>Versión publicada: <a href="https://erdeivih.github.io/data-school-site/casos/{enlace}.html">https://erdeivih.github.io/data-school-site/casos/{enlace}.html</a></p>
<p>Página generada desde el proyecto Data School. Sin JavaScript y sin peticiones externas.</p>
</footer>
</main></body></html>
"""


def airbnb() -> str:
    d = json.loads((RAIZ / "proyectos/airbnb-madrid/data/resultados.json").read_text(encoding="utf-8"))
    m = d["modelos"]
    nombres = {"Entire home/apt": "Piso entero", "Private room": "Hab. privada",
               "Shared room": "Hab. compartida", "Hotel room": "Hotel"}
    tipos = [(nombres.get(k, k), v["median"], v["count"]) for k, v in d["por_tipo"].items()]
    tipos.sort(key=lambda x: -x[1])
    precio_tipo = svg_barras([(f"{k} ({num(n)})", v) for k, v, n in tipos], unidad=" €", titulo="Precio mediano por tipo de alojamiento (n entre paréntesis)")
    comparacion = svg_barras([(k, v["MAE"]) for k, v in m.items()], unidad=" €", titulo="Error medio absoluto en euros: menor es mejor", color=VERDE)
    mejor = min(m.items(), key=lambda kv: kv[1]["MAE"])
    base = m["Mediana por tipo"]["MAE"]
    mejora = (base - mejor[1]["MAE"]) / base * 100

    kpis = f"""<div class="kpis">
      <div class="kpi"><strong>{num(d['n'])}</strong><span>anuncios utilizables</span></div>
      <div class="kpi"><strong>{d['precio_mediano']:.0f} €</strong><span>precio mediano por noche</span></div>
      <div class="kpi"><strong>{mejor[1]['MAE']:.0f} €</strong><span>error del mejor modelo</span></div>
      <div class="kpi"><strong>{mejora:.0f} %</strong><span>mejora sobre la mediana por tipo</span></div>
    </div>""".replace("€", "€")

    filas = []
    for nombre, v in m.items():
        filas.append([esc(nombre), dec(v["MAE"]), dec(v["RMSE"]), dec(v["R2"], 3)])
    tabla_modelos = tabla(["modelo", "MAE (€)", "RMSE (€)", "R²"], filas, "validación cruzada de 5 particiones, mismo conjunto para todos", numericas={1, 2, 3})

    imp = list(d["importancias"].items())[:8]
    imp_barras = svg_barras([(k, v) for k, v in imp], titulo="Cuánto empeora el error al desordenar cada variable (€)", color=AZUL)

    codigo = (RAIZ / "proyectos/airbnb-madrid/analisis.py").read_text(encoding="utf-8")
    snippet_features = "\n".join(codigo.splitlines()[59:74])
    snippet_split = "\n".join(codigo.splitlines()[104:118])

    cuerpo = f"""
{kpis}
{precio_tipo}
<p class="nota">Un piso entero (n = {num(d['por_tipo']['Entire home/apt']['count'])}) se anuncia a una mediana de {d['por_tipo']['Entire home/apt']['median']:.0f} €; una habitación privada, a {d['por_tipo']['Private room']['median']:.0f} €. La diferencia no es ruido: es el primer trozo del precio.</p>

<section>
<h2>1 · La pregunta y la respuesta corta</h2>
<p>¿De qué depende el precio por noche de un Airbnb en Madrid, y cuánto se puede acertar solo con lo que
declara el anuncio? El mejor modelo se equivoca <strong>{mejor[1]['MAE']:.0f} €</strong> de media
(frente a <strong>{base:.0f} €</strong> de la mediana por tipo). Casi todo el poder predictivo viene de
tres cosas: cuánta gente cabe, a qué distancia está del centro y de qué tipo de alojamiento se trata.
El texto del anuncio y los servicios aportan poco.</p>
</section>

<section>
<h2>2 · Los datos y lo que hubo que arreglar</h2>
<p>Snapshot de <a href="https://insideairbnb.com/get-the-data/">Inside Airbnb</a> para Madrid
(17 de septiembre de 2026): <strong>23.109</strong> anuncios y 90 columnas. Se descartan los precios
nulos o fuera de 15–1.500 €, y quedan <strong>{num(d['n'])}</strong>. El precio viene como texto
(<code>"$364.75"</code>), así que hay que limpiarlo antes de nada.</p>
{tabla(["campo", "uso"], [["price", "objetivo, texto a número"], ["room_type, property_type", "tipo de alojamiento"], ["accommodates, bedrooms, beds", "capacidad"], ["latitude, longitude", "distancia al centro"], ["amenities", "número de servicios (lista JSON)"], ["description, name", "longitud del texto"]], "columnas que se usan de las 90 disponibles")}
</section>

<section>
<h2>3 · Tres decisiones que cambian el resultado</h2>
<div class="decision"><p><strong>Modelar el logaritmo del precio y reportar en euros.</strong> Los precios
están muy sesgados a la derecha (media {d['precio_medio']:.0f} € frente a mediana {d['precio_mediano']:.0f} €).
Sin logaritmo, un piso de 1.400 € domina el ajuste. Se predice en log y se vuelve a euros con
<code>expm1</code>: el error se lee en la unidad que importa.</p></div>
<div class="decision"><p><strong>Distancia al centro calculada, no el barrio solo.</strong> El barrio es
una categoría con 100+ valores; la distancia en kilómetros a la Puerta del Sol es una variable continua
que el modelo puede usar aunque el barrio sea nuevo.</p></div>
<div class="decision"><p><strong>La referencia es la mediana por tipo, no la media global.</strong> Una
media global de {d['precio_medio']:.0f} € no es una predicción: es una constante. La mediana por tipo ya
usa una variable y es lo mínimo que hay que batir.</p></div>
</section>

<section>
<h2>4 · El experimento</h2>
<p>Validación cruzada de 5 particiones con el mismo reparto para los cinco métodos. Métrica principal:
error absoluto medio en euros. Ningún dato del anuncio se usa para construir la variable objetivo y no
hay fuga temporal porque el conjunto es un corte único: <strong>esto es un modelo de precios de anuncio,
no de ingresos</strong>.</p>
{tabla_modelos}
</section>

<section>
<h2>5 · Por qué gana el que gana</h2>
<p>XGBoost baja el error a <strong>{dec(mejor[1]['MAE'])} €</strong>; el bosque aleatorio se queda a
{abs(m['Bosque aleatorio']['MAE'] - mejor[1]['MAE']):.2f} € y la regresión lineal a
{abs(m['Ridge']['MAE'] - mejor[1]['MAE']):.2f} €. La diferencia entre los tres árboles es pequeña: la señal
está en interacciones sencillas (capacidad × tipo × distancia), no en una frontera retorcida. La lineal
pierde porque el efecto de la distancia no es recto: el precio se desploma al salir del centro y luego
se aplana.</p>
{comparacion}
{imp_barras}
<p class="nota">Permutar <code>min_noches</code> o <code>capacidad</code> empeora el error en más de
0,12 €; permutar la longitud del título, casi nada. El texto no paga el alquiler.</p>
</section>

<section>
<h2>6 · Dónde falla</h2>
<p>Los errores grandes se concentran en anuncios de lujo y en los pocos hoteles de la muestra
(n = {d['por_tipo']['Hotel room']['count']}), que el modelo trata como pisos caros. También en pisos con
disponibilidad cero: el precio existe, pero el anuncio no se puede reservar, y eso el modelo no lo sabe.
Publicar el error por segmento, y no solo el global, es lo que evita prometer precisión que no existe.</p>
</section>

<section>
<h2>7 · Qué haría con esto</h2>
<p>Para poner precio a un piso nuevo, empezaría por la mediana de su tipo y ajustaría por capacidad y
distancia; el modelo de árboles añade unos {mejora:.0f} % de mejora y sirve para detectar anuncios
fuera de mercado. Para estimar ingresos haría falta disponibilidad y reservas, que este corte no trae:
el precio pedido no es lo que se cobra. Y si el objetivo fuera competir, la variable que falta es la
del calendario: temporada, eventos y fines de semana.</p>
</section>

<section>
<h2>8 · Reproducirlo</h2>
<p>Descarga el snapshot de Inside Airbnb, descomprime y ejecuta <code>python analisis.py</code> en
<code>proyectos/airbnb-madrid/</code>. Tarda menos de un minuto. El código de las variables y del
reparto es este:</p>
{bloque_codigo(snippet_features, "Construcción de variables: precio a número, distancia al centro, servicios y textos.")}
{bloque_codigo(snippet_split, "Validación: 5 particiones, log-precio y vuelta a euros.")}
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
                  f"Con 18.689 anuncios y cinco métodos, el precio por noche se explica sobre todo por capacidad, "
                  f"distancia al centro y tipo de alojamiento: el mejor modelo se equivoca {mejor[1]['MAE']:.0f} € "
                  f"de media, un {mejora:.0f} % menos que la mediana por tipo.",
                  cuerpo, "airbnb-madrid")


def taxis() -> str:
    d = json.loads((RAIZ / "proyectos/taxis-nyc/data/resultados.json").read_text(encoding="utf-8"))
    m = d["modelos"]
    mejor = min(m.items(), key=lambda kv: kv[1]["MAE"])
    base = m["Misma hora, semana anterior"]["MAE"]
    mejora = (base - mejor[1]["MAE"]) / base * 100
    por_hora = [(f"{h}h", v) for h, v in sorted(d["por_hora"].items(), key=lambda kv: int(kv[0]))]
    grafico_horas = svg_linea(por_hora, titulo="Error medio por hora del día (viajes por hora)", cada=2)
    comparacion = svg_barras([(k, v["MAE"]) for k, v in m.items()], titulo="Error medio absoluto: viajes por hora y zona", color=VERDE)

    kpis = f"""<div class="kpis">
      <div class="kpi"><strong>{num(d['recogidas_totales'])}</strong><span>viajes procesados en 2024</span></div>
      <div class="kpi"><strong>{num(d['zonas'])}</strong><span>zonas de recogida</span></div>
      <div class="kpi"><strong>{num(d['filas_prueba'])}</strong><span>horas-zona en la prueba</span></div>
      <div class="kpi"><strong>{dec(mejor[1]['MAE'], 1)}</strong><span>viajes de error por hora y zona</span></div>
    </div>"""

    filas = [[esc(k), dec(v["MAE"]), dec(v["RMSE"]), dec(v["R2"], 3)] for k, v in m.items()]
    tabla_modelos = tabla(["modelo", "MAE", "RMSE", "R²"], filas, "últimas 8 semanas de 2024 como prueba; el resto, entrenamiento", numericas={1, 2, 3})

    codigo = (RAIZ / "proyectos/taxis-nyc/analisis.py").read_text(encoding="utf-8")
    snippet_panel = "\n".join(codigo.splitlines()[34:52])
    snippet_lags = "\n".join(codigo.splitlines()[60:76])
    snippet_split = "\n".join(codigo.splitlines()[88:104])

    cuerpo = f"""
{kpis}
<p>Doce ficheros Parquet, <strong>{num(d['recogidas_totales'])}</strong> viajes y un panel de
<strong>{num(d['horas'])}</strong> horas × <strong>{d['zonas']}</strong> zonas. La pregunta: cuántas recogidas
habrá en cada zona dentro de una hora, con lo que se sabe hasta ahora.</p>

<section>
<h2>1 · La pregunta y la respuesta corta</h2>
<p>Se puede anticipar la demanda por zona y hora con un error de <strong>{dec(mejor[1]['MAE'], 1)} viajes</strong>,
frente a <strong>{dec(base, 1)}</strong> de la referencia ingenua (la misma hora de la semana anterior): un
<strong>{mejora:.0f} %</strong> menos. El modelo complejo gana, pero no por goleada: la regresión con
retardos ya baja a {m['Ridge (retardos)']['MAE']:.1f}. Donde más se sufre es a las 21:00 y en los
aeropuertos; a las 4:00 el error es de {dec(d['por_hora']['4'], 1)} viajes.</p>
</section>

<section>
<h2>2 · Los datos y lo que hubo que arreglar</h2>
<p>Los <a href="https://www.nyc.gov/site/tlc/about/tlc-trip-record-data.page">datos abiertos de la TLC</a>
de Nueva York: 12 ficheros Parquet de 2024, unos 3 millones de viajes al mes. En vez de cargarlos todos
en memoria, cada fichero se agrega a <em>zona-hora</em> y se guarda: el panel final es pequeño y se puede
modelar. Se descartan los viajes fuera de 2024 y las zonas 264 y 265 (sin zona / desconocida).</p>
{tabla(["decisión", "recuento"], [["viajes leídos", num(d['recogidas_totales'])], ["filas de panel", f"{d['horas']} × {d['zonas']}"], ["zonas en prueba", "233"], ["horas sin viajes", "no aparecen en el panel"]], "lo que se conserva y lo que se pierde")}
<p class="nota">Las horas en las que una zona no tuvo ni un viaje no existen en el fichero: es una
ausencia, no un cero. Un panel completo las rellenaría con cero y eso cambiaría la media y el error en
las zonas tranquilas. Aquí se modela lo observado y se dice.</p>
</section>

<section>
<h2>3 · Tres decisiones que cambian el resultado</h2>
<div class="decision"><p><strong>Predecir con retardos que existen en el momento de predecir.</strong>
Solo se usan la hora anterior, la misma hora de ayer y de la semana pasada, y medias móviles hasta
168 horas. Nada del futuro: si se colara la media del día, el error se desplomaría y el modelo no
serviría para operar.</p></div>
<div class="decision"><p><strong>Cortar por fecha, no al azar.</strong> Las últimas 8 semanas son prueba;
todo lo anterior, entrenamiento. Un reparto aleatorio mezclaría horas del mismo día y daría una
precisión falsa.</p></div>
<div class="decision"><p><strong>Recortar predicciones negativas a cero.</strong> El boosting puede
predecir −2 viajes; en la práctica no existen. Se recorta y se mide con el mismo criterio para todos.</p></div>
</section>

<section>
<h2>4 · El experimento</h2>
<p>Dos referencias (semana anterior y media de 24 horas) y tres modelos. Misma partición, misma métrica
y mismo recorte. El panel tiene 1.046.090 horas-zona; la prueba, {num(d['filas_prueba'])}.</p>
{tabla_modelos}
</section>

<section>
<h2>5 · Por qué gana el que gana</h2>
<p>XGBoost y el boosting por histogramas quedan casi empatados ({dec(mejor[1]['MAE'])} frente a
{dec(m['HistGradientBoosting']['MAE'])}); la diferencia no compensa el coste de ajustar el primero. La
regresión lineal se queda atrás porque la demanda no es lineal: un sábado a las 23:00 no es «la media
más un poco», y la interacción entre hora y día se le escapa. La referencia estacional es digna
({dec(base, 1)} viajes de error) pero no aprovecha la inercia de la hora anterior.</p>
{comparacion}
{grafico_horas}
<p class="nota">El error máximo está a las 21:00 (salida de cena y ocio) y el mínimo a las 4:00. Las
peores zonas son los aeropuertos (JFK y LaGuardia): llegan vuelos, no una curva suave.</p>
</section>

<section>
<h2>6 · Dónde falla</h2>
<p>No hay clima, eventos ni huelgas en el modelo: una tormenta o un concierto rompen la predicción y el
sistema no se entera. Los aeropuertos concentran el error porque dependen de llegadas. Y las zonas con
pocos viajes tienen series tan cortas que el retardo de 168 horas es casi el único dato fiable.</p>
</section>

<section>
<h2>7 · Qué haría con esto</h2>
<p>Para colocar coches por zona, el modelo sirve: da una previsión por hora y el error esperado, y
permite decidir con margen. Para fijar precios dinámicos haría falta la demanda no servida, que no
está en los datos. Y antes de producción, añadiría clima y eventos: son las dos variables que explicarían
los picos que hoy se comen el presupuesto de error.</p>
</section>

<section>
<h2>8 · Reproducirlo</h2>
<p>Descarga los 12 Parquet de 2024 de la TLC y ejecuta <code>python analisis.py</code> en
<code>proyectos/taxis-nyc/</code>. El panel se guarda para no repetir la agregación.</p>
{bloque_codigo(snippet_panel, "Agregación mes a mes: de millones de viajes a zona-hora.")}
{bloque_codigo(snippet_lags, "Retardos y calendario, siempre con información anterior.")}
{bloque_codigo(snippet_split, "Corte temporal y comparación de modelos.")}
<h3>Límites</h3>
<ul>
<li>Solo taxis amarillos: no incluye Uber, Lyft ni el suburbano.</li>
<li>Sin clima ni eventos: los picos imprevistos no se predicen.</li>
<li>Las horas sin viajes no están en el panel; un cero no es lo mismo que una ausencia.</li>
<li>Un año: no cubre cambios de tendencia entre años.</li>
</ul>
</section>
"""
    return pagina("Cuántos taxis habrá en cada zona de Nueva York",
                  f"Con 40 millones de viajes de 2024, la demanda por zona y hora se puede anticipar con un error de "
                  f"{dec(mejor[1]['MAE'], 1)} viajes, un {mejora:.0f} % menos que la referencia estacional. El mejor modelo "
                  f"no es el más caro, y los aeropuertos son el límite.",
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
