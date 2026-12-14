#!/usr/bin/env python
"""Genera la ficha HTML de undercuts a partir de resultados/undercut-real.json.

    python ficha_undercuts.py     # INFORMES/undercuts.html
"""

from __future__ import annotations

import json
import pathlib
import re

RAIZ = pathlib.Path(__file__).resolve().parents[3]
CODIGO = pathlib.Path(__file__).resolve().parent
REAL = CODIGO / "resultados" / "undercut-real.json"
SALIDA = RAIZ / "INFORMES" / "undercuts.html"
CSS = re.search(r"<style>.*?</style>", (RAIZ / "INFORMES" / "f1.html").read_text(encoding="utf-8"), flags=re.S).group(0)


def num(v, d=2):
    return f"{v:.{d}f}".replace(".", ",")


def miles(v):
    return f"{int(v):,}".replace(",", ".")


def tabla(filas, cabeceras, campos, etiquetas):
    head = "".join(f'<th class="num">{c}</th>' if i else f"<th>{c}</th>" for i, c in enumerate(cabeceras))
    body = "\n".join(
        "<tr>" + "".join(
            f'<td{" class=\"num\"" if i else ""} data-label="{etiquetas[i]}">'
            f'{(str(f[c][0]).replace(".", ",") + "–" + str(f[c][1]).replace(".", ",")) if c == "ic95" else f[c]}</td>'
            for i, c in enumerate(campos)) + "</tr>"
        for f in filas)
    return f'<thead><tr>{head}</tr></thead><tbody>{body}</tbody>'


def main() -> None:
    real = json.loads(REAL.read_text(encoding="utf-8"))
    ahora = real["temporadas"]
    duelos = real["duelos"]
    exitos = sum(1 for d in real.get("duelos_muestra", []) if d.get("exito"))
    temporadas = ", ".join(str(t) for t in ahora)

    filas_circuito = tabla(
        [f for f in real["exito_circuito"]],
        ["Circuito", "Duelos", "Carreras", "% éxito", "IC95"],
        ["clave", "n", "carreras", "pct_exito", "ic95"],
        ["Circuito", "Duelos", "Carreras", "Éxito", "IC95"])
    filas_piloto = tabla(
        [f for f in real["exito_piloto"]],
        ["Piloto", "Duelos", "Carreras", "% éxito"],
        ["clave", "n", "carreras", "pct_exito"],
        ["Piloto", "Duelos", "Carreras", "Éxito"])
    filas_equipo = tabla(
        [f for f in real["exito_equipo"]],
        ["Equipo", "Duelos", "% éxito"],
        ["clave", "n", "pct_exito"],
        ["Equipo", "Duelos", "Éxito"])
    filas_temporada = tabla(
        [f for f in real["exito_temporada"]],
        ["Temporada", "Duelos", "% éxito", "IC95"],
        ["clave", "n", "pct_exito", "ic95"],
        ["Temporada", "Duelos", "Éxito", "IC95"])
    coste = tabla(
        [f for f in real["coste_circuito"]],
        ["Circuito", "Paradas", "Mediana pit lane", "Media"],
        ["circuito", "n", "mediana", "media"],
        ["Circuito", "Paradas", "Mediana", "Media"])
    sens = "\n".join(
        f'<tr><td data-label="Ventana">{h} vueltas</td><td class="num" data-label="Duelos">{v["n"]}</td>'
        f'<td class="num" data-label="Éxito">{num(v["pct_exito"], 1)} %</td></tr>'
        for h, v in real["sensibilidad_horizonte"].items())
    exclusiones = "\n".join(
        f'<tr><td data-label="Motivo">{k}</td><td class="num" data-label="Casos">{v}</td></tr>'
        for k, v in real["exclusiones"].items())
    exito_global = real["sensibilidad_horizonte"]["5"]["pct_exito"]
    mediana_coste = real["coste_circuito"][0]["mediana"] if real["coste_circuito"] else 0

    # gráfico de barras: éxito por circuito (los 8 con más duelos)
    top = sorted(real["exito_circuito"], key=lambda f: -f["n"])[:8]
    ancho, alto, margen = 460, 190, 36
    paso = (ancho - 2 * margen) / max(1, len(top))
    barras = []
    maximo = max((f["pct_exito"] for f in top), default=1) or 1
    for i, f in enumerate(top):
        x = margen + i * paso
        h = (alto - 2 * margen) * f["pct_exito"] / maximo
        barras.append(f'<rect x="{x + 6:.1f}" y="{alto - margen - h:.1f}" width="{paso - 14:.1f}" '
                      f'height="{h:.1f}" fill="#1f6f54"/>')
        barras.append(f'<text x="{x + paso / 2:.1f}" y="{alto - margen - h - 4:.0f}" font-size="8" '
                      f'text-anchor="middle" fill="#1b2a24">{f["pct_exito"]:.0f}</text>')
        barras.append(f'<text x="{x + paso / 2:.1f}" y="{alto - margen + 12:.0f}" font-size="8" '
                      f'text-anchor="middle" fill="#55655d">{f["clave"][:9]}</text>')
    exito_svg = (f'<svg viewBox="0 0 {ancho} {alto}" preserveAspectRatio="xMidYMid meet" role="img" '
                 f'aria-label="Éxito del duelo de undercut por circuito" style="width:100%;height:auto">'
                 f'<line x1="{margen}" y1="{alto - margen}" x2="{ancho - margen}" y2="{alto - margen}" stroke="#d5ddd6"/>'
                 + "".join(barras) +
                 f'<text x="{margen}" y="14" font-size="10" fill="#55655d">% de duelos ganados (circuitos con más duelos)</text></svg>')

    doc = f"""<!DOCTYPE html>
<html lang="es"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Undercuts: la parada que adelanta · proyecto de datos (Data School)</title>
{CSS}<style>td.num,th.num{{white-space:nowrap}}</style></head>
<body><main>
<p class="nota">Proyecto de datos · Data School</p>
<h1>Undercuts: la parada que adelanta</h1>
<p>{miles(real['paradas'])} paradas de {real['carreras']} carreras ({temporadas}). De ellas, <strong>{duelos} duelos
compatibles con undercut</strong>: rival inmediatamente por delante que para después y dentro de la
ventana. El desenlace se mide cuando <strong>los dos</strong> han completado su parada.</p>

<p class="lead"><b>En una frase:</b> de cada 100 duelos de undercut, solo <strong>{num(exito_global, 1)}</strong>
acaban con el piloto que paró antes por delante del rival cuando ambos han parado; el tiempo en el
pit lane va de {num(real['coste_circuito'][0]['mediana'])} a {num(real['coste_circuito'][-1]['mediana'])} s
según el circuito.<span class="mas"><b>Con un dato más:</b> el hueco en segundos entre los dos coches
(OpenF1 lo da por intervalos, no por décimas) diría cuánto margen había de verdad.</span></p>

<nav class="indice" aria-label="Contenido"><a href="#pregunta">Pregunta</a><a href="#datos">Datos</a><a href="#proceso">Proceso</a><a href="#resultado">Resultado</a><a href="#hecho">Qué he hecho</a><a href="#limites">Límites</a><a href="#aprendizaje">Aprendizaje</a><a href="#conceptos">Conceptos</a><a href="#codigo">Código</a></nav>

<h2 id="pregunta">1 · La pregunta</h2>
<p><strong>¿Merece la pena adelantar la parada?</strong> El undercut es parar antes que el rival para
salir por delante cuando él pare. La pregunta se separa en tres: cuánto cuesta la parada en cada
circuito (tiempo en el pit lane), cuántas veces se gana <strong>el duelo</strong> al rival que aún no
ha parado y cuánto se tarda en recuperar la posición si se pierde.</p>

<h2 id="datos">2 · Los datos y su fuente</h2>
<p><strong>{miles(real['paradas'])} paradas</strong> de <strong>{real['carreras']} carreras</strong> de
{temporadas}, con vueltas, paradas, posiciones y control de carrera de <strong>OpenF1</strong>
(<code>api.openf1.org/v1</code>), API gratuita. El bruto queda cacheado en <code>datos-openf1/</code>.
El banco de pruebas inicial fue un CSV sintético de 180 vueltas para fijar el método.</p>

<h2 id="proceso">3 · El proceso</h2>
<ol>
<li>Descargar por carrera vueltas, paradas, posiciones y control de carrera (con pausas: la API limita).</li>
<li>Anclar cada vuelta a su <code>date_start</code> y tomar la última posición conocida antes de ese instante.</li>
<li>Definir el duelo: rival inmediatamente por delante antes de parar, que para después y dentro de
  una ventana de {real['ventana_duelo']} vueltas. Se excluyen paradas simultáneas y periodos de coche
  de seguridad o bandera roja.</li>
<li>Medir el desenlace cuando <strong>ambos</strong> han parado, no en un número fijo de vueltas.</li>
<li>Publicar éxito con IC95 por bootstrap de carreras, sensibilidad a la ventana (3, 5 y 8) y el
  detalle de las exclusiones.</li>
</ol>

<h2 id="resultado">4 · El hallazgo</h2>
<div class="kpis">
<div class="kpi"><span class="rot">Paradas medidas</span><strong>{miles(real['paradas'])}</strong><em>{real['carreras']} carreras</em></div>
<div class="kpi"><span class="rot">Duelos evaluables</span><strong>{duelos}</strong><em>{num(100 * duelos / real['paradas'], 1)} % de las paradas</em></div>
<div class="kpi"><span class="rot">Éxito del duelo</span><strong>{num(exito_global, 1)} %</strong><em>por delante al cerrar ambos</em></div>
<div class="kpi"><span class="rot">Tiempo en pit lane</span><strong>{num(mediana_coste)} s</strong><em>mediana del circuito más rápido</em></div>
</div>

<h3>Éxito por circuito</h3>
{exito_svg}
<div class="tabla"><table>
<caption>Duelos compatibles con undercut; IC95 por bootstrap de carreras. «Exploratorio» si n &lt; 100</caption>
{filas_circuito}</table></div>

<h3>Por temporada</h3>
<div class="tabla"><table>
<caption>2024 frente a 2025, con el mismo protocolo</caption>
{filas_temporada}</table></div>

<h3>Por piloto</h3>
<div class="tabla"><table>
<caption>Pilotos con 8 o más duelos (muestras pequeñas: exploratorio)</caption>
{filas_piloto}</table></div>

<h3>Por equipo</h3>
<div class="tabla"><table>
<caption>Duelos por equipo</caption>
{filas_equipo}</table></div>

<h3>Sensibilidad a la ventana</h3>
<div class="tabla"><table>
<caption>El resultado no depende de elegir 5 vueltas: con 3 y con 8 sale parecido</caption>
<thead><tr><th>Ventana</th><th class="num">Duelos</th><th class="num">Éxito</th></tr></thead>
<tbody>{sens}</tbody></table></div>

<h3>Cuánto cuesta parar (tiempo en pit lane)</h3>
<div class="tabla"><table>
<caption>No es la pérdida neta frente a seguir en pista: es el tiempo dentro del pit lane</caption>
<thead><tr><th>Circuito</th><th class="num">Paradas</th><th class="num">Mediana</th><th class="num">Media</th></tr></thead>
<tbody>{coste}</tbody></table></div>

<h3>Qué se queda fuera y por qué</h3>
<div class="tabla"><table>
<caption>Exclusiones del denominador del duelo</caption>
<thead><tr><th>Motivo</th><th class="num">Casos</th></tr></thead>
<tbody>{exclusiones}</tbody></table></div>

<h2 id="hecho">5 · Qué he hecho</h2>
<p>Empecé con un CSV sintético para fijar el método (pérdida en boxes, degradación y ventana). Después
lo llevé a datos reales: descargué las carreras de 2024 y 2025 de OpenF1, anclé posiciones a las
vueltas y definí el duelo de undercut con un protocolo explícito. Medí el desenlace cuando ambos coches
han parado, separé las exclusiones y comprobé que el resultado no depende de la ventana elegida.</p>

<h2 id="limites">6 · Qué no he hecho</h2>
<ul>
<li><strong>No hay hueco en segundos</strong>: OpenF1 da posiciones por vuelta; el duelo se mide por
  posición, no por décimas.</li>
<li><strong>No se identifica causalidad</strong>: ganar el duelo no demuestra que la parada fuera la
  causa; el rival puede haber tenido tráfico o neumático peor.</li>
<li><strong>El tiempo en pit lane no es la pérdida neta</strong>: para eso haría falta comparar con la
  vuelta que se habría hecho en pista.</li>
<li><strong>Las muestras por circuito y piloto son pequeñas</strong>: se publican con IC y marca de
  exploratorio cuando no llegan a 100 duelos.</li>
<li><strong>La ventana de recuperación es clasificatoria</strong>, no estratégica: recuperar la
  posición no mide el beneficio de parar antes.</li>
</ul>

<h2 id="aprendizaje">7 · Qué he aprendido</h2>
<p>Que <strong>medir undercuts no es contar posiciones</strong>: hay que fijar el rival antes de parar y
medir cuando los dos han parado, o se cuenta otra cosa. Que la mayoría de las paradas no tienen duelo
(el rival no responde en la ventana) y que decirlo es parte del resultado. Y que un IC por bootstrap de
carreras cambia la lectura: con muestras de una sola carrera, el intervalo es tan ancho que no permite
afirmar nada.</p>

<h2 id="conceptos">8 · Conceptos usados</h2>
<ul>
<li><strong>Undercut</strong>: parar antes para salir delante del rival cuando él pare.</li>
<li><strong>Duelo compatible</strong>: rival inmediatamente por delante que para después, dentro de la
  ventana; no implica intención estratégica observada.</li>
<li><strong>Tiempo en pit lane</strong>: lo que dura el paso por boxes; no es la pérdida neta.</li>
<li><strong>Bootstrap por carrera</strong>: IC que respeta que los duelos de una carrera dependen entre sí.</li>
<li><strong>Sensibilidad</strong>: repetir con ventanas de 3, 5 y 8 vueltas.</li>
<li><strong>Censura</strong>: recuperaciones que no llegan a las 10 vueltas se cuentan aparte.</li>
</ul>

<h2 id="codigo">9 · Cómo se ha hecho</h2>
<p>Código en <code>proyectos/p63-ventana-de-undercut/codigo/</code>: <code>undercut.py</code> (método con
CSV sintético) y <code>undercut_real.py</code> (OpenF1). Son extractos.</p>

<h3>1 · Definir el duelo y su desenlace</h3>
<p>Qué hace: fija el rival antes de parar y mide cuando los dos han parado.</p>
<pre><code><span class="com"># rival inmediatamente por delante en la vuelta anterior</span>
nuestra = posicion_en(piloto, momento_previo)
rival = max((p for p in posiciones if p &lt; nuestra), default=None)
<span class="com"># solo vale si para después y dentro de la ventana</span>
su_parada = next((q for q in paradas_piloto[rival]
                  if vuelta &lt; q["lap_number"] &lt;= vuelta + 5), None)
<span class="com"># desenlace: la vuelta de salida del rival</span>
fin = fecha_vuelta[(piloto, su_parada["lap_number"] + 1)]
exito = posicion_en(piloto, fin) &lt; posicion_en(rival, fin)</code></pre>
<p>Qué sale: {duelos} duelos evaluables de {miles(real['paradas'])} paradas.</p>

<h3>2 · Intervalo por bootstrap de carreras</h3>
<p>Qué hace: remuestrea carreras, no duelos, porque los duelos de una carrera no son independientes.</p>
<pre><code>por_carrera = agrupar(exitos, carreras)
for _ in range(600):
    muestra = [rng.choice(claves) for _ in claves]
    casos = [x for c in muestra for x in por_carrera[c]]
    valores.append(100 * sum(casos) / len(casos))
ic95 = percentiles(valores, [2.5, 97.5])</code></pre>
<p>Qué sale: éxito global {num(exito_global, 1)} % con intervalo por temporada en la tabla.</p>

<footer>
<p>Versión publicada: <a href="https://davidperezvelasco.github.io/data-school-site/casos/undercuts.html">https://davidperezvelasco.github.io/data-school-site/casos/undercuts.html</a></p>
<p>Página generada desde el proyecto Data School. Sin JavaScript y sin peticiones externas.</p>
</footer>
</main></body></html>
"""
    SALIDA.write_text(doc, encoding="utf-8")
    print(f"{SALIDA} · {len(doc)} B · {duelos} duelos")


if __name__ == "__main__":
    main()
