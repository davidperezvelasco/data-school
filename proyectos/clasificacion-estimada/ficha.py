#!/usr/bin/env python
"""Genera la ficha HTML del cuarto proyecto a partir de data/resultado.json.

    python ficha.py     # escribe INFORMES/clasificacion.html
"""

from __future__ import annotations

import html
import json
import pathlib
import re

RAIZ = pathlib.Path(__file__).resolve().parents[2]
DATOS = pathlib.Path(__file__).resolve().parent / "data" / "resultado.json"
PLANTILLA = RAIZ / "INFORMES" / "f1.html"
SALIDA = RAIZ / "INFORMES" / "clasificacion.html"


def css() -> str:
    return re.search(r"<style>.*?</style>", PLANTILLA.read_text(encoding="utf-8"), flags=re.S).group(0)


def num(valor: float, decimales: int = 2) -> str:
    """Número con coma decimal, como el resto de la página."""
    return f"{valor:.{decimales}f}".replace(".", ",")


def main() -> None:
    r = json.loads(DATOS.read_text(encoding="utf-8"))
    r["mae_posicion_txt"] = num(r["mae_posicion"], 2)
    r["mae_puntos_txt"] = num(r["mae_puntos"], 2)
    r["gamma_txt"] = num(r["gamma"], 3)
    r["ventaja_txt"] = num(100 * (r["gamma"] - 1), 1)
    tabla = sorted(r["tabla"], key=lambda f: f["puesto_real"])
    filas = "\n".join(
        f'<tr><td data-label="Puesto real">{f["puesto_real"]}</td>'
        f'<td data-label="Equipo">{html.escape(f["equipo"])}</td>'
        f'<td class="num" data-label="Posición media">{num(f["posicion_media"])}</td>'
        f'<td class="num" data-label="Puntos estimados">{num(f["puntos_estimados"], 1)}</td>'
        f'<td class="num" data-label="P(1.º)">{num(100 * f["p_champion"], 1)} %</td>'
        f'<td class="num" data-label="P(descenso)">{num(100 * f["p_descenso"], 1)} %</td></tr>'
        for f in tabla
    )

    documentos = f"""<!DOCTYPE html>
<html lang="es"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Clasificación final estimada · proyecto de datos (Data School)</title>
{css()}</head>
<body><main>
<p class="nota">Proyecto de datos · Data School</p>
<h1>Clasificación final estimada</h1>
<p>306 partidos reales de un grupo de Tercera Federación. Con las 12 primeras jornadas se simulan
las 22 que quedan <strong>50.000 veces</strong> y se estima dónde acaba cada equipo, con su
probabilidad. El backtest dice cuánto se equivoca: <strong>{r['mae_posicion_txt']} puestos</strong> de media.</p>

<p class="lead"><b>En una frase:</b> a doce jornadas del final, el modelo ya ordena la tabla con
{r['mae_posicion_txt']} puestos de error medio y acierta el campeón en el {100 * r['p_campeon_real']:.0f} %
de las simulaciones.<span class="mas"><b>Con un dato más:</b> con xG o tiros (que la federación no
publica) se separaría el mérito del resultado y bajaría el error en los equipos con suerte.</span></p>

<nav class="indice" aria-label="Contenido"><a href="#pregunta">Pregunta</a><a href="#datos">Datos</a><a href="#proceso">Proceso</a><a href="#resultado">Resultado</a><a href="#hecho">Qué he hecho</a><a href="#limites">Límites</a><a href="#aprendizaje">Aprendizaje</a><a href="#conceptos">Conceptos</a><a href="#codigo">Código</a></nav>

<h2 id="pregunta">1 · La pregunta</h2>
<p><strong>Con media temporada jugada, ¿quién acaba dónde?</strong> No un pronóstico con una sola
respuesta, sino la distribución de puestos de cada equipo: probabilidad de ser campeón, de acabar
entre los cinco primeros y de bajar. La pregunta se puede contestar y, sobre todo, se puede
comprobar: se corta la temporada en la jornada 12, se simula el resto y se compara con lo que pasó.</p>

<h2 id="datos">2 · Los datos y su fuente</h2>
<p><strong>306 partidos</strong> (18 equipos × 34 jornadas) del grupo 43 de Tercera Federación,
temporada 2025-26, en Castilla y León. Fuente: base canónica de <strong>Fondo Popular/FACYLF</strong>
en el servidor, alimentada desde el portal de la Real Federación de Castilla y León de Fútbol. La
consulta está en <code>proyectos/clasificacion-estimada/data/exportar.sql</code> y el CSV exportado en
<code>data/partidos-2025-26-g43.csv</code>.</p>
<ul>
<li><strong>Corte:</strong> jornada 12 (108 partidos jugados); se simulan 198.</li>
<li><strong>Equipos:</strong> 18; <strong>simulaciones:</strong> 50.000 (10 remuestreos × 5.000).</li>
<li><strong>Licencia:</strong> datos públicos de la federación; se citan y no se modifican.</li>
</ul>

<h2 id="proceso">3 · El proceso</h2>
<ol>
<li>Se ajusta un modelo de Poisson por partido: goles del local ~ Poisson(ataque·defensa·γ) y del
  visitante ~ Poisson(ataque·defensa).</li>
<li>Los parámetros se estiman por máxima verosimilitud con <strong>pesos por recencia</strong>
  (los partidos recientes pesan más) y una <strong>penalización ridge</strong> que evita que un
  equipo con pocos partidos se dispare.</li>
<li>Las 22 jornadas que quedan se simulan 50.000 veces. En cada remuestreo se reajustan los
  parámetros con partidos resampleados: la incertidumbre entra en el resultado.</li>
<li>Se compara con la tabla real: error medio de posición, de puntos y probabilidad asignada al
  campeón.</li>
</ol>

<h2 id="resultado">4 · El hallazgo</h2>
<div class="kpis">
<div class="kpi"><span class="rot">Error medio de posición</span><strong>{r['mae_posicion_txt']} puestos</strong><em>18 equipos</em></div>
<div class="kpi"><span class="rot">Error medio de puntos</span><strong>{r['mae_puntos_txt']} puntos</strong><em>frente a la tabla real</em></div>
<div class="kpi"><span class="rot">Probabilidad del campeón real</span><strong>{100 * r['p_campeon_real']:.0f} %</strong><em>{html.escape(r['campeon_real'])}</em></div>
<div class="kpi"><span class="rot">Ventaja de casa estimada</span><strong>{r['gamma_txt']}</strong><em>1 = ninguna</em></div>
</div>
<p>El modelo no adivina la tabla exacta, pero <strong>ordena bien</strong>: con un tercio de la
temporada jugada, el error medio es de {r['mae_posicion_txt']} puestos y el campeón real sale primero en
media. Los equipos de arriba se separan con claridad; en mitad de tabla el orden es intercambiable,
que es exactamente lo que dicen las probabilidades.</p>
<div class="tabla"><table>
<caption>Estimación con las 12 primeras jornadas frente a la tabla real (18 equipos)</caption>
<thead><tr><th>Puesto real</th><th>Equipo</th><th class="num">Posición media</th><th class="num">Puntos estimados</th><th class="num">P(1.º)</th><th class="num">P(descenso)</th></tr></thead>
<tbody>
{filas}
</tbody></table></div>
<p class="nota">«Posición media» es el promedio de las 50.000 simulaciones; «P(1.º)» y «P(descenso)»
son frecuencias. Los empates se ordenan por puntos (sin desempate por goles): es una aproximación.</p>

<h2 id="hecho">5 · Qué he hecho</h2>
<p>Elegí un grupo con la temporada completa, corté en la jornada 12 y construí el modelo que
simula el resto. Escribí el ajuste por máxima verosimilitud, la simulación con remuestreo y el
backtest, con pruebas que comprueban la ventaja de casa, la reproducibilidad con semilla fija y el
reparto de puntos. No me quedé en el pronóstico: lo comparé con la tabla real y publiqué el error.</p>

<h2 id="limites">6 · Qué no he hecho</h2>
<ul>
<li><strong>No uso xG ni tiros</strong>: no están en la fuente. Solo goles.</li>
<li><strong>No modelo lesiones, sanciones ni fichajes</strong>: las fuerzas se congelan en el corte.</li>
<li><strong>Una sola temporada</strong>: el backtest es descriptivo; no demuestra que el modelo sea
  mejor que otro en general.</li>
<li><strong>No uso el reglamento de desempate</strong>: ordeno por puntos y, en el backtest, comparo
  posiciones con la tabla oficial.</li>
<li><strong>No corrijo la cobertura</strong>: si faltara algún partido del corte, las fuerzas
  cambiarían.</li>
</ul>

<h2 id="aprendizaje">7 · Qué he aprendido</h2>
<p>Que <strong>simular no es adivinar</strong>: el valor está en la distribución y en el error medido,
no en acertar el campeón. Que la incertidumbre de los parámetros se puede meter en la simulación
reajustando con remuestreos, y que sin ese paso las probabilidades salen demasiado confiadas. Y que
un backtest honesto empieza por elegir el corte antes de mirar el resultado.</p>

<h2 id="conceptos">8 · Conceptos usados</h2>
<ul>
<li><strong>Poisson por partido</strong>: los goles como cuenta con media ataque × defensa × casa.</li>
<li><strong>Ventaja de casa (γ)</strong>: multiplicador de los goles del local; aquí {r['gamma_txt']}.</li>
<li><strong>Máxima verosimilitud con ridge</strong>: ajustar sin que los equipos con pocos datos se disparen.</li>
<li><strong>Pesos por recencia</strong>: lo reciente pesa más (forma).</li>
<li><strong>Monte Carlo</strong>: 50.000 temporadas simuladas para obtener probabilidades por puesto.</li>
<li><strong>Backtest temporal</strong>: cortar antes del final y comparar con la realidad.</li>
</ul>

<h2 id="codigo">9 · Cómo se ha hecho</h2>
<p>El código está en <code>proyectos/clasificacion-estimada/modelo.py</code>. Son extractos: las
variables vienen del paso anterior.</p>

<h3>1 · Ajustar fuerzas y ventaja de casa</h3>
<p>Qué hace: estima ataque, defensa y γ con los partidos jugados.</p>
<pre><code><span class="com"># goles del local ~ Poisson(ataque_local * defensa_visitante * gamma)</span>
<span class="com"># goles del visitante ~ Poisson(ataque_visitante * defensa_local)</span>
def negativo(theta):
    ataque = np.exp(theta[:n])
    defensa = np.exp(theta[n:2 * n])
    gamma = np.exp(theta[-1])
    total = 0.0
    for p, w in zip(jugados, pesos):
        i, j = indice[p["local"]], indice[p["visitante"]]
        lh = ataque[i] * defensa[j] * gamma
        la = ataque[j] * defensa[i]
        total -= w * (p["gl"] * np.log(lh) - lh
                      + p["gv"] * np.log(la) - la)
    return total + 0.02 * n * float(np.sum(theta ** 2))</code></pre>
<p>Qué sale: γ = {r['gamma_txt']} (el local marca un {r['ventaja_txt']} % más).</p>

<h3>2 · Simular las jornadas que quedan</h3>
<p>Qué hace: juega 50.000 veces los 198 partidos pendientes y ordena la tabla.</p>
<pre><code><span class="com"># en cada remuestreo se reajusta el modelo y se simula</span>
for b in range(remuestreos):
    muestra = [previos[i] for i in
               rng.integers(0, len(previos), len(previos))]
    ajuste = ajustar(muestra, hasta_jornada)
    r = simular(ajuste, pendientes, equipos, por_remuestreo)</code></pre>
<p>Qué sale: 50.000 temporadas simuladas en total (10 remuestreos × 5.000).</p>

<footer>
<p>Versión publicada: <a href="https://davidperezvelasco.github.io/data-school-site/casos/clasificacion.html">https://davidperezvelasco.github.io/data-school-site/casos/clasificacion.html</a></p>
<p>Página generada desde el proyecto Data School. Sin JavaScript y sin peticiones externas.</p>
</footer>
</main></body></html>
"""
    SALIDA.write_text(documentos, encoding="utf-8")
    print(f"{SALIDA} · {len(documentos)} B · {len(tabla)} equipos")


if __name__ == "__main__":
    main()
