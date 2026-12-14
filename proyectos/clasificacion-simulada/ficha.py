#!/usr/bin/env python
"""Genera la ficha HTML del proyecto de clasificación simulada (validación en cascada).

    python ficha.py     # INFORMES/clasificacion-simulada.html
"""

from __future__ import annotations

import html
import json
import pathlib
import re

RAIZ = pathlib.Path(__file__).resolve().parents[2]
DATOS = pathlib.Path(__file__).resolve().parent / "data"
SALIDA = RAIZ / "INFORMES" / "clasificacion-simulada.html"
CSS = re.search(r"<style>.*?</style>", (RAIZ / "INFORMES" / "f1.html").read_text(encoding="utf-8"), flags=re.S).group(0)


def num(v: float, d: int = 2) -> str:
    return f"{v:.{d}f}".replace(".", ",")


def miles(v: int) -> str:
    return f"{v:,}".replace(",", ".")


def main() -> None:
    ev = json.loads((DATOS / "evaluacion.json").read_text(encoding="utf-8"))
    si = json.loads((DATOS / "simulacion.json").read_text(encoding="utf-8"))
    agregado = ev["agregado"]
    etiquetas = {
        "siempre_local": "Siempre gana el local (suavizada)",
        "frecuencias": "Frecuencias de la liga",
        "elo": "Elo + logística",
        "poisson": "Poisson (Maher)",
        "dixon_coles": "Dixon-Coles (rho)",
        "ml": "ML (logística con variables)",
    }
    orden = ["siempre_local", "frecuencias", "elo", "poisson", "dixon_coles", "ml"]
    filas = "\n".join(
        f'<tr><td data-label="Modelo">{etiquetas[m]}</td>'
        f'<td class="num" data-label="Log loss">{num(agregado[m]["log_loss"], 4)}</td>'
        f'<td class="num" data-label="Brier">{num(agregado[m]["brier"], 4)}</td>'
        f'<td class="num" data-label="Acierto">{num(100 * agregado[m]["acierto"], 1)} %</td></tr>'
        for m in orden)
    temporadas_cascada = list(ev["cascada"].keys())
    cabecera_modelos = "".join(f'<th class="num">{T}</th>' for T in temporadas_cascada)
    filas_cascada = "\n".join(
        f'<tr><td data-label="Modelo">{etiquetas[m]}</td>'
        + "".join(f'<td class="num" data-label="{T}">{num(ev["cascada"][T]["metricas"][m]["log_loss"], 4)}</td>'
                  for T in temporadas_cascada)
        + f'<td class="num" data-label="Agregado">{num(agregado[m]["log_loss"], 4)}</td></tr>'
        for m in orden)

    calib = ev["calibracion_ml"]
    ancho, alto, margen = 420, 190, 34
    barras = []
    for i, f in enumerate(calib):
        x = margen + i * ((ancho - 2 * margen) / max(1, len(calib)))
        ap = (alto - 2 * margen) * f["predicho"]
        ao = (alto - 2 * margen) * f["observado"]
        barras.append(f'<rect x="{x:.1f}" y="{alto - margen - ap:.1f}" width="10" height="{ap:.1f}" fill="#9fc3b0"/>')
        barras.append(f'<rect x="{x + 12:.1f}" y="{alto - margen - ao:.1f}" width="10" height="{ao:.1f}" fill="#1f6f54"/>')
    svg = (f'<svg viewBox="0 0 {ancho} {alto}" width="100%" height="{alto}" role="img" '
           f'aria-label="Calibración del modelo ML" style="max-width:100%">'
           f'<line x1="{margen}" y1="{alto - margen}" x2="{ancho - margen}" y2="{alto - margen}" stroke="#d5ddd6"/>'
           f'<line x1="{margen}" y1="{margen}" x2="{margen}" y2="{alto - margen}" stroke="#d5ddd6"/>'
           + "".join(barras) +
           f'<text x="{margen}" y="{alto - 8}" font-size="10" fill="#55655d">probabilidad dicha (0 a 1)</text>'
           f'<text x="{margen}" y="14" font-size="10" fill="#55655d">claro = predicho · oscuro = observado</text></svg>')
    filas_calib = "\n".join(
        f'<tr><td data-label="Banda">{f["bin"]}</td><td class="num" data-label="Partidos">{miles(f["n"])}</td>'
        f'<td class="num" data-label="Predicho">{num(100 * f["predicho"], 1)} %</td>'
        f'<td class="num" data-label="Observado">{num(100 * f["observado"], 1)} %</td></tr>'
        for f in calib)
    filas_sim = "\n".join(
        f'<tr><td data-label="Puesto real">{f["puesto_real"]}</td>'
        f'<td data-label="Equipo">{html.escape(f["equipo"])}</td>'
        f'<td class="num" data-label="Posición media">{num(f["posicion_media"])}</td>'
        f'<td class="num" data-label="Puntos">{num(f["puntos_esperados"], 1)}</td>'
        f'<td class="num" data-label="Rango de puntos">{f["puntos_p10"]}–{f["puntos_p90"]}</td>'
        f'<td class="num" data-label="P(1.º)">{num(100 * f["p_champion"], 1)} %</td>'
        f'<td class="num" data-label="P(descenso)">{num(100 * f["p_descenso"], 1)} %</td></tr>'
        for f in si["tabla"])

    total = sum(r["partidos"] for r in ev["cascada"].values())
    doc = f"""<!DOCTYPE html>
<html lang="es"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Clasificación simulada · proyecto de datos (Data School)</title>
{CSS}<style>caption{{display:table-caption}}</style></head>
<body><main>
<p class="nota">Proyecto de datos · Data School</p>
<h1>Clasificación simulada</h1>
<p>Cuatro temporadas enteras como examen, una detrás de otra: para predecir cada una se entrena solo
con las anteriores. {miles(total)} partidos que el modelo no ha visto y <strong>tres líneas base</strong>
obligatorias. El mejor modelo baja el log loss un <strong>{num(ev['mejora_vs_base_pct'], 1)} %</strong>
frente a la mejor base, con intervalo que no toca el cero.</p>

<p class="lead"><b>En una frase:</b> el modelo con variables (Elo, forma, descanso, cambio de
entrenador e impacto de jugadores) da <strong>{num(agregado['ml']['log_loss'], 4)}</strong> de log loss
frente a {num(agregado[ev['mejor_base']]['log_loss'], 4)} de la mejor línea base
({etiquetas[ev['mejor_base']].lower()}).<span class="mas"><b>Con un dato más:</b> minutos por jugador
y goles con minuto (que la base no trae completos) convertirían el impacto en una medida real y no en
un diferencial por puntos.</span></p>

<nav class="indice" aria-label="Contenido"><a href="#pregunta">Pregunta</a><a href="#datos">Datos</a><a href="#proceso">Proceso</a><a href="#resultado">Resultado</a><a href="#hecho">Qué he hecho</a><a href="#limites">Límites</a><a href="#aprendizaje">Aprendizaje</a><a href="#conceptos">Conceptos</a><a href="#codigo">Código</a></nav>

<h2 id="pregunta">1 · La pregunta</h2>
<p><strong>¿Se puede predecir el 1X2 de una liga con menos error que tres líneas base y, con eso,
estimar la clasificación final?</strong> La respuesta se mide sobre temporadas que el modelo no ha
visto, una por una y en cascada.</p>

<h2 id="datos">2 · Los datos y su fuente</h2>
<p><strong>49.500 partidos</strong> de la categoría aficionados de Castilla y León (2012-13 a 2026-27),
con marcador, alineaciones, cuerpos técnicos y fechas. Fuente: base canónica de Fondo Popular/FACYLF
en el servidor, alimentada desde el portal de la Real Federación de Castilla y León.</p>
<ul>
<li><strong>Entrenamiento:</strong> todas las temporadas anteriores a la de prueba (hasta 46.000 partidos).</li>
<li><strong>Prueba en cascada:</strong> {', '.join(ev['prueba'])}, {miles(total)} partidos.</li>
<li><strong>Contrato de disponibilidad:</strong> cada feature usa solo partidos anteriores; 2.957
  partidos sin fecha quedan fuera y se declaran.</li>
</ul>

<h2 id="proceso">3 · El proceso</h2>
<ol>
<li><strong>Corte temporal (<code>as_of</code>):</strong> Elo previo, forma de los últimos cinco,
  descanso, cambio de entrenador e impacto de jugadores de la temporada anterior. Auditoría: se
  recalcula con el dataset truncado en varios cortes y las features deben coincidir.</li>
<li><strong>Decaimiento:</strong> dos semividas (entre temporadas y dentro de temporada) elegidas por
  validación interna con la temporada anterior, no con la de prueba. Se incluye «sin decaimiento» como
  control.</li>
<li><strong>Prior de jugadores:</strong> impacto contraído a cero con w = n/(n+5), más
  <code>confianza</code> e indicador de jugador sin historial.</li>
<li><strong>Cascada:</strong> para cada temporada T se entrena con todas las anteriores, se valida con
  T-1 y se prueba una sola vez en T.</li>
<li><strong>Tres líneas base:</strong> siempre local (suavizada 0,98/0,01/0,01), frecuencias de la
  liga y Elo con empate explícito.</li>
</ol>

<h2 id="resultado">4 · El hallazgo</h2>
<div class="kpis">
<div class="kpi"><span class="rot">Mejor modelo</span><strong>ML</strong><em>logística con variables</em></div>
<div class="kpi"><span class="rot">Log loss</span><strong>{num(agregado['ml']['log_loss'], 4)}</strong><em>mejor base {num(agregado[ev['mejor_base']]['log_loss'], 4)}</em></div>
<div class="kpi"><span class="rot">Mejora frente a la mejor base</span><strong>{num(ev['mejora_vs_base_pct'], 1)} %</strong><em>IC95 dif. {num(ev['intervalo_diferencia_ml_base'][0], 4)} a {num(ev['intervalo_diferencia_ml_base'][1], 4)}</em></div>
<div class="kpi"><span class="rot">Decaimiento elegido</span><strong>sin decaimiento</strong><em>la rejilla con «∞» ganó en las 4</em></div>
</div>

<div class="tabla"><table>
<caption>Error agregado sobre {miles(total)} partidos de prueba (cascada completa)</caption>
<thead><tr><th>Modelo</th><th class="num">Log loss</th><th class="num">Brier</th><th class="num">Acierto</th></tr></thead>
<tbody>{filas}</tbody></table></div>
<p class="nota">La línea «siempre local» usa 0,98/0,01/0,01 para poder tener log loss finito: su valor
2,34 no es comparable como probabilidad, solo como referencia de acierto (49,4 %).</p>

<h3>Temporada a temporada</h3>
<div class="tabla"><table>
<caption>Log loss por temporada de prueba: cada columna es una prueba independiente, entrenada solo con lo anterior</caption>
<thead><tr><th>Modelo</th>{cabecera_modelos}<th class="num">Agregado</th></tr></thead>
<tbody>{filas_cascada}</tbody></table></div>
<p class="nota">Semivida elegida en las cuatro: sin decaimiento (la rejilla incluía 4, 6, 8, 12 jornadas y ∞).</p>

<h3>Calibración del ML (victoria local)</h3>
{svg}
<div class="tabla"><table>
<caption>Si dice 55 %, ¿pasa el 55 % de las veces?</caption>
<thead><tr><th>Banda</th><th class="num">Partidos</th><th class="num">Predicho</th><th class="num">Observado</th></tr></thead>
<tbody>{filas_calib}</tbody></table></div>

<h3>Simulación de las jornadas que quedan</h3>
<p>Corte en la jornada {si['corte_jornada']} de {si['temporada']} (grupo {si['grupo']},
{si['equipos']} equipos, {si['partidos_simulados']} partidos por jugar): 20.000 simulaciones dan la
tabla esperada con rango. Error medio de posición: <strong>{num(si['mae_posicion'])} puestos</strong>;
el campeón real sale primero en el <strong>{num(100 * si['p_campeon_real'], 1)} %</strong>.</p>
<div class="tabla"><table>
<caption>Tabla estimada frente a la real, con rango P10–P90 de puntos</caption>
<thead><tr><th>Puesto real</th><th>Equipo</th><th class="num">Posición media</th><th class="num">Puntos</th><th class="num">Rango</th><th class="num">P(1.º)</th><th class="num">P(descenso)</th></tr></thead>
<tbody>{filas_sim}</tbody></table></div>

<h2 id="hecho">5 · Qué he hecho</h2>
<p>Construí las variables con corte temporal y las audité truncando el dataset. Comparé cinco modelos
contra tres líneas base en cuatro temporadas de prueba, entrenando siempre con lo anterior y
eligiendo la semivida del decaimiento con la temporada previa, no con la de examen. Añadí el prior de
jugadores para que un recién llegado no se castigue, y midí la diferencia frente a la mejor base con
un intervalo por bloques. Después simulé las jornadas restantes para dar probabilidad por puesto.</p>

<h2 id="limites">6 · Qué no he hecho</h2>
<ul>
<li><strong>Sin minutos por jugador</strong>: la tabla de apariciones no los trae; el impacto se mide
  por partidos jugados y se declara.</li>
<li><strong>Sin árbitro, sinergia de parejas ni remontadas</strong>: requieren actas normalizadas que no
  están para todas las temporadas.</li>
<li><strong>El decaimiento no mejoró</strong>: la rejilla con «sin decaimiento» ganó; se publica el
  resultado, no el que se esperaba.</li>
<li><strong>Elo no es un modelo de goles</strong>: se usa como línea base 1X2, no para simular.</li>
<li><strong>La temporada 2026-27 está en curso</strong>: se prueba pero se avisa.</li>
</ul>

<h2 id="aprendizaje">7 · Qué he aprendido</h2>
<p>Que <strong>la línea base más dura no es la frecuencia, es Elo</strong>: bajar de 1,018 a 0,958 es
fácil; de 0,958 a 0,898 ya cuesta y hay que demostrarlo con intervalo. Que <strong>el decaimiento que
parecía obligatorio no aporta</strong> en estos datos y que incluirlo como control evita publicar una
mejora imaginaria. Y que la calibración es la que permite decir «el 55 % significa el 55 %».</p>

<h2 id="conceptos">8 · Conceptos usados</h2>
<ul>
<li><strong>Corte temporal (as_of)</strong>: toda feature usa solo lo anterior al partido.</li>
<li><strong>Validación en cascada</strong>: entrenar hasta T-2, validar en T-1, probar en T.</li>
<li><strong>Semivida</strong>: vueltas o temporadas para que un dato pese la mitad.</li>
<li><strong>Contracción bayesiana</strong>: mezclar el dato propio con la media cuando hay poco.</li>
<li><strong>Log loss y Brier</strong>: castigan la confianza mal puesta.</li>
<li><strong>Bootstrap por bloques</strong>: intervalo de la diferencia sin suponer independencia.</li>
<li><strong>Monte Carlo</strong>: simular la liga para obtener probabilidad por puesto.</li>
</ul>

<h2 id="codigo">9 · Cómo se ha hecho</h2>
<p>Código en <code>proyectos/clasificacion-simulada/</code>: <code>modelos.py</code>,
<code>evaluar.py</code> y <code>simular.py</code>. Son extractos.</p>

<h3>1 · Prior del jugador contraído a cero</h3>
<p>Qué hace: mezcla el diferencial propio con cero según los partidos jugados.</p>
<pre><code><span class="com"># con = puntos/partido con el jugador; sin = del equipo sin él</span>
dif = con - sin
w = n / (n + 5)            <span class="com"># 5 partidos: mitad de peso</span>
impacto = w * dif          <span class="com"># contraído hacia cero</span>
confianza = w              <span class="com"># el modelo sabe cuándo adivina</span></code></pre>
<p>Qué sale: impacto y confianza por equipo-temporada; los jugadores sin historial entran con 0.</p>

<h3>2 · Cascada con selección interna</h3>
<p>Qué hace: elige la semivida con la temporada anterior y prueba una sola vez en T.</p>
<pre><code>for T in ["2023-24", "2024-25", "2025-26", "2026-27"]:
    entreno = partidos[temporada &lt; T]
    valido = partidos[temporada == T-1]
    prueba = partidos[temporada == T]
    semivida = elegir(entreno, valido)   <span class="com"># nunca mira prueba</span>
    modelo = ajustar(entreno, semivida)
    error = evaluar(modelo, prueba)</code></pre>
<p>Qué sale: {len(ev['cascada'])} pruebas independientes y el agregado de {miles(total)} partidos.</p>

<h3>3 · Intervalo de la diferencia por bloques</h3>
<p>Qué hace: remuestrea grupos temporada-grupo, no partidos sueltos.</p>
<pre><code>por_bloque = agrupar(pierde_ml - pierde_base, bloque)
for _ in range(400):
    elegidos = rng.choice(bloques, len(bloques), replace=True)
    dif.append(media([v for i in elegidos for v in por_bloque[i]]))
ic95 = percentiles(dif, [2.5, 97.5])</code></pre>
<p>Qué sale: IC95 {num(ev['intervalo_diferencia_ml_base'][0], 4)} a {num(ev['intervalo_diferencia_ml_base'][1], 4)} a favor del ML.</p>

<footer>
<p>Versión publicada: <a href="https://davidperezvelasco.github.io/data-school-site/casos/clasificacion-simulada.html">https://davidperezvelasco.github.io/data-school-site/casos/clasificacion-simulada.html</a></p>
<p>Página generada desde el proyecto Data School. Sin JavaScript y sin peticiones externas.</p>
</footer>
</main></body></html>
"""
    SALIDA.write_text(doc, encoding="utf-8")
    print(f"{SALIDA} · {len(doc)} B")


if __name__ == "__main__":
    main()
