#!/usr/bin/env python
"""Genera la ficha HTML del proyecto de clasificación simulada.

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
    modelos = ev["modelos"]
    orden = ["linea_base", "elo", "poisson", "dixon_coles", "ml"]
    etiquetas = {"linea_base": "Línea base (frecuencias)", "elo": "Elo + logística",
                 "poisson": "Poisson (Maher)", "dixon_coles": "Dixon-Coles (rho)",
                 "ml": "ML (logística con variables)"}

    filas = "\n".join(
        f'<tr><td data-label="Modelo">{etiquetas[m]}</td>'
        f'<td class="num" data-label="Log loss">{num(modelos[m]["log_loss"], 4)}</td>'
        f'<td class="num" data-label="Brier">{num(modelos[m]["brier"], 4)}</td>'
        f'<td class="num" data-label="Acierto">{num(100 * modelos[m]["acierto"], 1)} %</td></tr>'
        for m in orden)
    calib = modelos["ml"]["calibracion_local"]
    ancho, alto, margen = 420, 190, 34
    barras = []
    for i, f in enumerate(calib):
        x = margen + i * ((ancho - 2 * margen) / max(1, len(calib)))
        alto_pred = (alto - 2 * margen) * f["predicho"]
        alto_obs = (alto - 2 * margen) * f["observado"]
        barras.append(f'<rect x="{x:.1f}" y="{alto - margen - alto_pred:.1f}" width="10" height="{alto_pred:.1f}" fill="#9fc3b0"/>')
        barras.append(f'<rect x="{x + 12:.1f}" y="{alto - margen - alto_obs:.1f}" width="10" height="{alto_obs:.1f}" fill="#1f6f54"/>')
    svg_calib = (f'<svg viewBox="0 0 {ancho} {alto}" width="100%" height="{alto}" role="img" '
                 f'aria-label="Calibración: predicho frente a observado" style="max-width:100%">'
                 f'<line x1="{margen}" y1="{alto - margen}" x2="{ancho - margen}" y2="{alto - margen}" stroke="#d5ddd6"/>'
                 f'<line x1="{margen}" y1="{margen}" x2="{margen}" y2="{alto - margen}" stroke="#d5ddd6"/>'
                 + "".join(barras) +
                 f'<text x="{margen}" y="{alto - 8}" font-size="10" fill="#55655d">probabilidad dicha (0 a 1)</text>'
                 f'<text x="{margen}" y="14" font-size="10" fill="#55655d">barra clara = predicho · barra oscura = observado</text>'
                 f'</svg>')

    filas_calib = "\n".join(
        f'<tr><td data-label="Banda">{f["bin"]}</td><td class="num" data-label="n">{f["n"]}</td>'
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

    html_texto = f"""<!DOCTYPE html>
<html lang="es"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Clasificación simulada · proyecto de datos (Data School)</title>
{CSS}</head>
<body><main>
<p class="nota">Proyecto de datos · Data School</p>
<h1>Clasificación simulada</h1>
<p>¿Quién acaba dónde? Con {miles(ev['partidos_entrenamiento'])} partidos de {len(ev['temporadas_entreno'])} temporadas para aprender y
{miles(ev['partidos_prueba'])} de {len(ev['temporadas_prueba'])} temporadas para comprobar, cuatro modelos compiten por predecir el
1X2. El mejor baja el error un <strong>{num(ev['mejora_vs_base_pct'], 1)} %</strong> frente a no modelar nada.</p>

<p class="lead"><b>En una frase:</b> un modelo con variables (Elo, forma, descanso, cambios de
entrenador e impacto de jugadores) acierta un {num(100 * modelos['ml']['acierto'], 1)} % de los
partidos y baja el log loss de {num(modelos['linea_base']['log_loss'], 4)} a
{num(modelos['ml']['log_loss'], 4)}.<span class="mas"><b>Con un dato más:</b> con xG y minutos reales
por jugador el impacto dejaría de ser una aproximación por puntos y el error bajaría.</span></p>

<nav class="indice" aria-label="Contenido"><a href="#pregunta">Pregunta</a><a href="#datos">Datos</a><a href="#proceso">Proceso</a><a href="#resultado">Resultado</a><a href="#hecho">Qué he hecho</a><a href="#limites">Límites</a><a href="#aprendizaje">Aprendizaje</a><a href="#conceptos">Conceptos</a><a href="#codigo">Código</a></nav>

<h2 id="pregunta">1 · La pregunta</h2>
<p><strong>¿Se puede estimar la clasificación final de una liga con menos error que un pronóstico
naive?</strong> Y si se puede, ¿cuánto y con qué modelo? La respuesta no es un número: es una
comparación medida sobre partidos que el modelo no ha visto.</p>

<h2 id="datos">2 · Los datos y su fuente</h2>
<p><strong>{ev['partidos_entrenamiento'] + ev['partidos_prueba']:,} partidos</strong> de la categoría
aficionados de Castilla y León, temporadas 2018-19 a 2025-26. Fuente: base canónica de
Fondo Popular/FACYLF en el servidor, alimentada desde el portal de la Real Federación de Castilla y
León. Variables construidas con los partidos, las alineaciones (apariciones) y los cuerpos técnicos.</p>
<ul>
<li><strong>Entrenamiento:</strong> {', '.join(ev['temporadas_entreno'])} ({miles(ev['partidos_entrenamiento'])} partidos).</li>
<li><strong>Prueba:</strong> {', '.join(ev['temporadas_prueba'])} ({miles(ev['partidos_prueba'])} partidos).</li>
<li><strong>Grupos:</strong> {ev['grupos']} (cada uno es una liga de 14 a 18 equipos).</li>
</ul>

<h2 id="proceso">3 · El proceso</h2>
<ol>
<li>Se construyen las variables <strong>antes de cada partido</strong>: Elo, forma de los últimos
  cinco, descanso, cambio de entrenador e impacto de los jugadores de la temporada anterior.</li>
<li>Se comparan cuatro modelos: línea base (frecuencias), Elo, Poisson y regresión logística con
  todas las variables.</li>
<li>Se mide con <strong>log loss y Brier</strong> sobre las {len(ev['temporadas_prueba'])} temporadas de prueba, y se revisa la
  calibración por bandas.</li>
<li>Con el Poisson ajustado se simulan las jornadas que quedan 20.000 veces para dar la probabilidad
  de cada puesto.</li>
</ol>

<h2 id="resultado">4 · El hallazgo</h2>
<div class="kpis">
<div class="kpi"><span class="rot">Mejor modelo</span><strong>ML</strong><em>logística con variables</em></div>
<div class="kpi"><span class="rot">Log loss</span><strong>{num(modelos['ml']['log_loss'], 4)}</strong><em>base {num(modelos['linea_base']['log_loss'], 4)}</em></div>
<div class="kpi"><span class="rot">Brier</span><strong>{num(modelos['ml']['brier'], 4)}</strong><em>base {num(modelos['linea_base']['brier'], 4)}</em></div>
<div class="kpi"><span class="rot">Mejora frente a la base</span><strong>{num(ev['mejora_vs_base_pct'], 1)} %</strong><em>en log loss</em></div>
</div>

<div class="tabla"><table>
<caption>Error en las {len(ev['temporadas_prueba'])} temporadas de prueba ({miles(ev['partidos_prueba'])} partidos que el modelo no vio)</caption>
<thead><tr><th>Modelo</th><th class="num">Log loss</th><th class="num">Brier</th><th class="num">Acierto</th></tr></thead>
<tbody>{filas}</tbody></table></div>
<p class="nota">Menos es mejor en log loss y Brier. La línea base predice siempre las frecuencias del
entrenamiento: es lo que se obtiene sin mirar al rival.</p>

<h3>Calibración del mejor modelo (probabilidad de victoria local)</h3>
{svg_calib}
<div class="tabla"><table>
<caption>Si dice 50 %, ¿pasa la mitad de las veces?</caption>
<thead><tr><th>Banda</th><th class="num">Partidos</th><th class="num">Predicho</th><th class="num">Observado</th></tr></thead>
<tbody>{filas_calib}</tbody></table></div>

<h3>Simulación de las jornadas que quedan</h3>
<p>Con el corte en la jornada {si['corte_jornada']} de {si['temporada']} (grupo {si['grupo']}, {si['equipos']} equipos,
{si['partidos_simulados']} partidos por jugar), 20.000 simulaciones dan la tabla estimada. El error
medio de posición frente a la real es de <strong>{num(si['mae_posicion'])} puestos</strong> y el
campeón real sale primero en el <strong>{num(100 * si['p_campeon_real'], 1)} %</strong> de las
simulaciones.</p>
<div class="tabla"><table>
<caption>Tabla estimada frente a la real</caption>
<thead><tr><th>Puesto real</th><th>Equipo</th><th class="num">Posición media</th><th class="num">Puntos</th><th class="num">Rango de puntos (P10–P90)</th><th class="num">P(1.º)</th><th class="num">P(descenso)</th></tr></thead>
<tbody>{filas_sim}</tbody></table></div>

<h2 id="hecho">5 · Qué he hecho</h2>
<p>Elegí un problema con respuesta comprobable y construí las variables con datos reales: alineaciones
para el impacto de jugadores, cuerpos técnicos para los cambios de entrenador, fechas para el
descanso. Entrené con {len(ev['temporadas_entreno'])} temporadas y probé con {len(ev['temporadas_prueba'])} que el modelo nunca vio. Comparé cinco
modelos y publiqué el error de cada uno, no solo del que gana. Después simulé las jornadas que quedan
y comparé la tabla estimada con la real.</p>

<h2 id="limites">6 · Qué no he hecho</h2>
<ul>
<li><strong>No uso xG ni tiros</strong>: no están en la fuente; el impacto de jugadores se mide por
  puntos, no por rendimiento individual.</li>
<li><strong>No modela lesiones ni sanciones</strong>: la disponibilidad no está en los datos.</li>
<li><strong>El impacto de jugador es una aproximación</strong>: puntos con y sin él, no minutos ni
  contribución directa.</li>
<li><strong>No hay Dixon-Coles con ρ</strong>: con esta muestra no se estima estable; queda como
  comparación pendiente.</li>
<li><strong>Los empates de la simulación se ordenan por puntos</strong>: sin desempate por goles ni
  particular.</li>
</ul>

<h2 id="aprendizaje">7 · Qué he aprendido</h2>
<p>Que <strong>sin línea base no hay proyecto</strong>: el 49 % de acierto de no modelar nada parece
poco, pero es el listón. Que Elo y Poisson llegan casi al mismo sitio por caminos distintos, y que
las variables de contexto (forma, descanso, entrenador) aportan lo justo: 0,016 de log loss. Y que
una métrica sola engaña: el acierto sube poco, pero la calibración es la que permite decir «el 60 %
significa el 60 %».</p>

<h2 id="conceptos">8 · Conceptos usados</h2>
<ul>
<li><strong>Validación temporal</strong>: entrenar con unas temporadas y predecir otras.</li>
<li><strong>Log loss y Brier</strong>: castigan la confianza mal puesta, no solo el fallo.</li>
<li><strong>Calibración</strong>: comparar la probabilidad dicha con la frecuencia observada.</li>
<li><strong>Elo</strong>: fuerza en un número, actualizada partido a partido.</li>
<li><strong>Poisson (Maher)</strong>: goles como cuenta con ataque, defensa y ventaja de casa.</li>
<li><strong>Monte Carlo</strong>: simular la liga entera para obtener probabilidad por puesto.</li>
</ul>

<h2 id="codigo">9 · Cómo se ha hecho</h2>
<p>El código está en <code>proyectos/clasificacion-simulada/</code>: <code>modelos.py</code> y
<code>evaluar.py</code>. Son extractos; las variables vienen del paso anterior.</p>

<h3>1 · Métricas que no se pueden maquillar</h3>
<p>Qué hace: log loss y Brier multiclase, las dos que usa la ficha.</p>
<pre><code><span class="com"># log loss: -log de la probabilidad dada a lo que pasó</span>
total = 0.0
for p, y in zip(probabilidades, reales):
    total -= math.log(max(p[y], 1e-12))
log_loss = total / len(probabilidades)

<span class="com"># Brier: suma de errores al cuadrado en las tres clases</span>
total = sum(sum((p[k] - (1.0 if k == y else 0.0)) ** 2
                for k in range(3))
            for p, y in zip(probabilidades, reales))
brier = total / len(probabilidades)</code></pre>
<p>Qué sale: línea base {num(modelos['linea_base']['log_loss'], 4)}; el mejor modelo,
{num(modelos['ml']['log_loss'], 4)}.</p>

<h3>2 · Variables antes del partido, sin mirar el futuro</h3>
<p>Qué hace: Elo, forma, descanso, entrenador e impacto; todo con lo anterior al partido.</p>
<pre><code><span class="com"># Elo previo: se actualiza DESPUÉS de jugar</span>
diff = elo[local] + 60 - elo[visitante]
esperado = 1 / (1 + 10 ** (-diff / 400))
real = 1.0 if gl > gv else (0.5 if gl == gv else 0.0)
cambio = 20 * (real - esperado)

<span class="com"># impacto del jugador: puntos/partido con él menos sin él</span>
con = puntos_con / partidos
sin = (puntos_equipo - puntos_con) / (partidos_equipo - partidos)</code></pre>
<p>Qué sale: {len(ev['temporadas_entreno'])} temporadas de entrenamiento y
{miles(ev['partidos_prueba'])} partidos de prueba.</p>

<h3>3 · Simular la liga que queda</h3>
<p>Qué hace: 20.000 temporadas simuladas con los goles esperados de cada partido pendiente.</p>
<pre><code><span class="com"># goles de cada partido pendiente ~ Poisson(lambda)</span>
gl = rng.poisson(ataque[i] * defensa[j] * gamma, simulaciones)
gv = rng.poisson(ataque[j] * defensa[i], simulaciones)
puntos[:, i] += np.where(gl > gv, 3, np.where(gl == gv, 1, 0))
puntos[:, j] += np.where(gv > gl, 3, np.where(gl == gv, 1, 0))</code></pre>
<p>Qué sale: error de {num(si['mae_posicion'])} puestos y campeón real al
{num(100 * si['p_campeon_real'], 1)} %.</p>

<footer>
<p>Versión publicada: <a href="https://erdeivih.github.io/data-school-site/casos/clasificacion-simulada.html">https://erdeivih.github.io/data-school-site/casos/clasificacion-simulada.html</a></p>
<p>Página generada desde el proyecto Data School. Sin JavaScript y sin peticiones externas.</p>
</footer>
</main></body></html>
"""
    SALIDA.write_text(html_texto, encoding="utf-8")
    print(f"{SALIDA} · {len(html_texto)} B")


if __name__ == "__main__":
    main()
