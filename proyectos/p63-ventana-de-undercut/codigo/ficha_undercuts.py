#!/usr/bin/env python
"""Genera la ficha HTML del proyecto de undercuts.

    python ficha_undercuts.py     # INFORMES/undercuts.html
"""

from __future__ import annotations

import json
import pathlib
import re

RAIZ = pathlib.Path(__file__).resolve().parents[3]  # raíz del repo
CODIGO = pathlib.Path(__file__).resolve().parent
REAL = CODIGO / "resultados" / "undercut-real.json"
SINTETICO = CODIGO / "resultados" / "sintetico.json"
SALIDA = RAIZ / "INFORMES" / "undercuts.html"
CSS = re.search(r"<style>.*?</style>", (RAIZ / "INFORMES" / "f1.html").read_text(encoding="utf-8"), flags=re.S).group(0)


def num(v, d=2):
    return f"{v:.{d}f}".replace(".", ",")


def main() -> None:
    real = json.loads(REAL.read_text(encoding="utf-8"))
    sintetico = json.loads(SINTETICO.read_text(encoding="utf-8")) if SINTETICO.exists() else None

    filas_circuito = "\n".join(
        f'<tr><td data-label="Circuito">{c["circuito"]}</td>'
        f'<td class="num" data-label="Paradas">{c["paradas_medidas"]}</td>'
        f'<td class="num" data-label="Pérdida media">{num(c["perdida_media"])} s</td>'
        f'<td class="num" data-label="Mínima">{num(c["perdida_min"])} s</td>'
        f'<td class="num" data-label="Máxima">{num(c["perdida_max"])} s</td></tr>'
        for c in real["circuitos"])
    filas_equipo = "\n".join(
        f'<tr><td data-label="Equipo">{e["equipo"]}</td>'
        f'<td class="num" data-label="Paradas">{e["paradas"]}</td>'
        f'<td class="num" data-label="Pérdida media">{num(e["perdida_media"])} s</td></tr>'
        for e in real["equipos"][:10])
    filas_eficacia = "\n".join(
        f'<tr><td data-label="Circuito">{c["circuito"]}</td>'
        f'<td class="num" data-label="Paradas">{c["paradas"]}</td>'
        f'<td class="num" data-label="Puestos ganados">{num(c["ganadas_media"])}</td>'
        f'<td class="num" data-label="% que gana">{num(c["pct_gana"], 1)} %</td></tr>'
        for c in real["eficacia_circuito"][:6])
    filas_exito = "\n".join(
        f'<tr><td data-label="Circuito">{c["clave"]}</td>'
        f'<td class="num" data-label="Paradas">{c["paradas"]}</td>'
        f'<td class="num" data-label="% de éxito">{num(c["pct_exito"], 1)} %</td></tr>'
        for c in real["exito_circuito"][:8])
    filas_epoca = "\n".join(
        f'<tr><td data-label="Temporada">{c["clave"]}</td>'
        f'<td class="num" data-label="Paradas">{c["paradas"]}</td>'
        f'<td class="num" data-label="% de éxito">{num(c["pct_exito"], 1)} %</td></tr>'
        for c in real["exito_temporada"])
    filas_ventana = "\n".join(
        f'<tr><td data-label="Circuito">{c["circuito"]}</td>'
        f'<td class="num" data-label="Casos">{c["paradas"]}</td>'
        f'<td class="num" data-label="Vueltas de mediana">{num(c["vueltas_mediana"], 1)}</td></tr>'
        for c in real["ventana_circuito"][:8])
    filas_pilotos = "\n".join(
        f'<tr><td data-label="Piloto">{p["piloto"]}</td>'
        f'<td class="num" data-label="Paradas">{p["paradas"]}</td>'
        f'<td class="num" data-label="Puestos ganados">{num(p["ganadas_media"])}</td></tr>'
        for p in real["pilotos"][:8])

    medios = sorted(c["perdida_media"] for c in real["circuitos"])
    mediana = medios[len(medios) // 2] if medios else 0.0
    sint = ""
    if sintetico:
        sint = (f"<p>El banco de pruebas sintético (180 vueltas, 3 carreras, 6 grupos) dio una pérdida "
                f"de <strong>{num(sintetico['perdida_media'])} s</strong> (mediana), degradación de "
                f"<strong>{num(sintetico['degradacion_media'], 4)}</strong> s/vuelta en el compuesto medio y "
                f"<strong>{num(sintetico['degradacion_duro'], 4)}</strong> en el duro, y una ventana de "
                f"<strong>{sintetico['ventana_min']}–{sintetico['ventana_max']} vueltas</strong> con una "
                f"diferencia inicial de 1,0 s.</p>")

    doc = f"""<!DOCTYPE html>
<html lang="es"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Undercuts: la parada que adelanta · proyecto de datos (Data School)</title>
{CSS}</head>
<body><main>
<p class="nota">Proyecto de datos · Data School</p>
<h1>Undercuts: la parada que adelanta</h1>
<p>{real['paradas_totales']} paradas reales de {real['carreras']} carreras de 2024 y 2025. Cuánto cuesta entrar a boxes en cada circuito,
cuánto se gana al hacerlo antes que el rival y qué condiciones lo hacen funcionar.</p>

<p class="lead"><b>En una frase:</b> la parada cuesta entre {num(min(medios))} y {num(max(medios))} s
de pit lane según el circuito (mediana {num(mediana)} s), y en las cinco vueltas siguientes se
<strong>pierden</strong> de media entre {num(abs(real['eficacia_circuito'][0]['ganadas_media']))} y
{num(abs(real['eficacia_circuito'][-1]['ganadas_media']))} puestos: parar no sale gratis.<span class="mas">
<b>Con un dato más:</b> el hueco exacto entre coches segundo a segundo (OpenF1 lo da por vueltas, no por
décimas) convertiría la horquilla en una respuesta cerrada.</span></p>

<nav class="indice" aria-label="Contenido"><a href="#pregunta">Pregunta</a><a href="#datos">Datos</a><a href="#proceso">Proceso</a><a href="#resultado">Resultado</a><a href="#hecho">Qué he hecho</a><a href="#limites">Límites</a><a href="#aprendizaje">Aprendizaje</a><a href="#conceptos">Conceptos</a><a href="#codigo">Código</a></nav>

<h2 id="pregunta">1 · La pregunta</h2>
<p><strong>¿Merece la pena adelantar la parada?</strong> El undercut es entrar a boxes una vuelta antes
que el rival para salir delante cuando él pare. La pregunta tiene tres partes medibles: cuánto cuesta
la parada en cada circuito, cuántas veces se gana la posición tras parar y qué condiciones (circuito,
época, compuesto) lo hacen funcionar.</p>

<h2 id="datos">2 · Los datos y su fuente</h2>
<p><strong>{real['paradas_totales']} paradas</strong> de <strong>{real['carreras']} carreras</strong>
de las temporadas 2024 y 2025, con vueltas, paradas y posiciones de <strong>OpenF1</strong>
(<code>api.openf1.org/v1</code>), API gratuita y sin clave. El bruto queda cacheado en
<code>datos-openf1/</code>. El banco de pruebas inicial usó un CSV sintético de 180 vueltas para
validar el método antes de tocar datos reales.</p>

<h2 id="proceso">3 · El proceso</h2>
<ol>
<li>Descargar por carrera las vueltas, las paradas y las posiciones (con pausas: la API limita).</li>
<li>Calcular la pérdida en boxes como (vuelta de entrada + vuelta de salida) − 2 × vuelta verde
  mediana del piloto.</li>
<li>Medir la eficacia: posición antes de la parada frente a la posición cinco vueltas después.</li>
<li>Agrupar por circuito, equipo y piloto, y quedarse solo con grupos con muestra suficiente.</li>
</ol>

<h2 id="resultado">4 · El hallazgo</h2>
<div class="kpis">
<div class="kpi"><span class="rot">Paradas medidas</span><strong>{real['paradas_totales']}</strong><em>{real['carreras']} carreras de 2024</em></div>
<div class="kpi"><span class="rot">Pérdida mediana</span><strong>{num(mediana)} s</strong><em>de {num(min(medios))} a {num(max(medios))} s</em></div>
<div class="kpi"><span class="rot">Paradas con posición</span><strong>{real['paradas_con_posicion']}</strong><em>seguidas 5 vueltas</em></div>
<div class="kpi"><span class="rot">Éxito al parar</span><strong>{num(real['exito_temporada'][0]['pct_exito'], 1)} %</strong><em>{real['exito_temporada'][-1]['clave']}: {num(real['exito_temporada'][-1]['pct_exito'], 1)} %</em></div>
</div>
{sint}

<h3>Pérdida en boxes por circuito</h3>
<div class="tabla"><table>
<caption>Segundos perdidos al pasar por boxes (vuelta de entrada + salida − 2 vueltas verdes)</caption>
<thead><tr><th>Circuito</th><th class="num">Paradas</th><th class="num">Media</th><th class="num">Mínima</th><th class="num">Máxima</th></tr></thead>
<tbody>{filas_circuito}</tbody></table></div>

<h3>Posición antes y cinco vueltas después</h3>
<div class="tabla"><table>
<caption>Puestos netos tras la parada (negativo = se pierde posición); es el coste de parar, no el duelo de undercut</caption>
<thead><tr><th>Circuito</th><th class="num">Paradas</th><th class="num">Puestos</th><th class="num">% que gana</th></tr></thead>
<tbody>{filas_eficacia}</tbody></table></div>

<h3>¿Se gana la posición? Éxito por circuito</h3>
<div class="tabla"><table>
<caption>Porcentaje de paradas en las que el piloto está más arriba cinco vueltas después</caption>
<thead><tr><th>Circuito</th><th class="num">Paradas</th><th class="num">% de éxito</th></tr></thead>
<tbody>{filas_exito}</tbody></table></div>

<h3>Por época</h3>
<div class="tabla"><table>
<caption>Misma métrica separada por temporada</caption>
<thead><tr><th>Temporada</th><th class="num">Paradas</th><th class="num">% de éxito</th></tr></thead>
<tbody>{filas_epoca}</tbody></table></div>

<h3>Vueltas hasta recuperar la posición</h3>
<div class="tabla"><table>
<caption>En las paradas en que se pierde posición, cuántas vueltas se tarda en recuperarla (máximo 10)</caption>
<thead><tr><th>Circuito</th><th class="num">Casos</th><th class="num">Vueltas (mediana)</th></tr></thead>
<tbody>{filas_ventana}</tbody></table></div>

<h3>Por piloto</h3>
<div class="tabla"><table>
<caption>Pilotos con 8 o más paradas medidas (2024)</caption>
<thead><tr><th>Piloto</th><th class="num">Paradas</th><th class="num">Puestos ganados</th></tr></thead>
<tbody>{filas_pilotos}</tbody></table></div>

<h3>Por equipo</h3>
<div class="tabla"><table>
<caption>Pérdida media en boxes por equipo (10 paradas o más)</caption>
<thead><tr><th>Equipo</th><th class="num">Paradas</th><th class="num">Pérdida media</th></tr></thead>
<tbody>{filas_equipo}</tbody></table></div>

<h2 id="hecho">5 · Qué he hecho</h2>
<p>Empecé con un CSV sintético para fijar el método: pérdida en boxes, degradación y ventana. Después
lo llevé a datos reales: descargué las 48 carreras de 2024 y 2025 de OpenF1, calculé la pérdida de cada
parada con las vueltas de entrada y salida, y medí cuántas posiciones se ganan cinco vueltas después.
Agrupé por circuito, equipo y piloto y me quedé solo con los grupos con muestra suficiente.</p>

<h2 id="limites">6 · Qué no he hecho</h2>
<ul>
<li><strong>No tengo el hueco segundo a segundo</strong>: OpenF1 da posiciones por vuelta, no la
  diferencia exacta entre dos coches; el undercut se mide por posición, no por décimas.</li>
<li><strong>No separo coche de seguridad ni banderas</strong>: las paradas bajo neutralización no se
  distinguen de las normales.</li>
<li><strong>No modelo la degradación real por compuesto</strong> con estas vueltas: el compuesto
  cambia en la misma vuelta que la parada y no se separa del efecto del combustible.</li>
<li><strong>La muestra por circuito es desigual</strong>: los circuitos con menos paradas medidas
  tienen estimaciones más frágiles.</li>
</ul>

<h2 id="aprendizaje">7 · Qué he aprendido</h2>
<p>Que <strong>el coste de parar no es una constante</strong>: cambia varios segundos entre circuitos, y
sin medirlo por circuito cualquier cálculo de ventana falla. Que <strong>ganar posición tras parar no
es ganar la posición</strong>: muchas veces se mantiene; el undercut de verdad exige comparar con el
rival que aún no ha parado. Y que la API gratuita impone su ritmo: sin pausas y reintentos, la mitad
de las peticiones se quedan por el camino.</p>

<h2 id="conceptos">8 · Conceptos usados</h2>
<ul>
<li><strong>Pérdida en boxes</strong>: tiempo que cuesta la parada frente a seguir en pista.</li>
<li><strong>Undercut</strong>: parar antes para salir delante del rival cuando él pare.</li>
<li><strong>Ventana de undercut</strong>: vueltas en las que la degradación compensa el coste de parar.</li>
<li><strong>Degradación</strong>: segundos que se pierden por vuelta con el neumático usado.</li>
<li><strong>Muestra mínima</strong>: no se publica un circuito con menos de 10 paradas medidas.</li>
</ul>

<h2 id="codigo">9 · Cómo se ha hecho</h2>
<p>El código está en <code>proyectos/p63-ventana-de-undercut/codigo/</code>:
<code>undercut.py</code> (método con el CSV sintético) y <code>undercut_real.py</code> (OpenF1).</p>

<h3>1 · Pérdida en boxes de una parada</h3>
<p>Qué hace: resta la vuelta de entrada y la de salida a dos vueltas verdes medianas.</p>
<pre><code><span class="com"># vueltas verdes: sin parada y sin salida de boxes</span>
media = statistics.median(verdes[piloto])
entrada = por_vuelta[(piloto, vuelta)]
salida = por_vuelta[(piloto, vuelta + 1)]
perdida = entrada + salida - 2 * media</code></pre>
<p>Qué sale: de {num(min(medios))} a {num(max(medios))} s según el circuito.</p>

<h3>2 · Eficacia: posición antes y cinco vueltas después</h3>
<p>Qué hace: compara la posición del piloto al entrar y cinco muestras después.</p>
<pre><code><span class="com"># posiciones ordenadas por fecha; se busca la previa y la quinta posterior</span>
previas = [x for x in muestras if x[0] &lt;= fecha_parada]
antes = previas[-1][1]
posteriores = [x for x in muestras if x[0] &gt; fecha_parada]
despues = posteriores[5][1]
ganadas = antes - despues</code></pre>
<p>Qué sale: {real['paradas_con_posicion']} paradas con posición medida.</p>

<footer>
<p>Versión publicada: <a href="https://erdeivih.github.io/data-school-site/casos/undercuts.html">https://erdeivih.github.io/data-school-site/casos/undercuts.html</a></p>
<p>Página generada desde el proyecto Data School. Sin JavaScript y sin peticiones externas.</p>
</footer>
</main></body></html>
"""
    SALIDA.write_text(doc, encoding="utf-8")
    print(f"{SALIDA} · {len(doc)} B")


if __name__ == "__main__":
    main()
