#!/usr/bin/env python
"""Reescribe las fichas de clasificación simulada y undercuts con la estructura de cuatro apartados.

Mismo criterio que en las fichas de caso: menos apartados, tono de persona, código plegado.
"""

from __future__ import annotations

import pathlib
import re

RAIZ = pathlib.Path(__file__).resolve().parents[2]


def extraer(ruta: pathlib.Path) -> dict:
    html = ruta.read_text(encoding="utf-8")
    return {
        "css": re.search(r"<style>.*?</style>", html, flags=re.S).group(0),
        "kpis": re.search(r'<div class="kpis">.*?</div>\s*</div>', html, flags=re.S).group(0),
        "tablas": re.findall(r'<div class="tabla">.*?</table></div>', html, flags=re.S),
        "svg": re.findall(r"<svg.*?</svg>", html, flags=re.S),
        "pre": re.findall(r"<pre>.*?</pre>", html, flags=re.S),
    }


def pagina(titulo: str, entradilla: str, secciones: list[tuple[str, str, str]], detalles: str,
           css: str, enlace: str) -> str:
    cuerpo = "".join(f'<h2 id="{ancla}">{i} · {titulo_sec}</h2>\n{contenido}\n'
                     for i, (ancla, titulo_sec, contenido) in enumerate(secciones, start=1))
    return f"""<!DOCTYPE html>
<html lang="es"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{titulo} · proyecto de datos (Data School)</title>
{css}<style>.entradilla{{font-size:1.08rem;line-height:1.55;max-width:37rem}}
@media (max-width:640px){{.kpi strong{{font-size:1.2rem}}}}</style></head>
<body><main>
<p class="nota">Proyecto de datos · Data School</p>
<h1>{titulo}</h1>
<p class="entradilla">{entradilla}</p>

{cuerpo}
<details><summary>El código, si quieres repetirlo</summary>
{detalles}
</details>

<footer>
<p>Versión publicada: <a href="https://davidperezvelasco.github.io/data-school-site/casos/{enlace}.html">https://davidperezvelasco.github.io/data-school-site/casos/{enlace}.html</a></p>
<p>Página generada desde el proyecto Data School. Sin JavaScript y sin peticiones externas.</p>
</footer>
</main></body></html>
"""


def clasificacion() -> str:
    d = extraer(RAIZ / "INFORMES" / "clasificacion-simulada.html")
    metricas, cascada, calib_tabla, simulacion = d["tablas"][0], d["tablas"][1], d["tablas"][2], d["tablas"][3]
    svg = d["svg"][0] if d["svg"] else ""
    secciones = [
        ("pregunta", "Qué quería averiguar",
         """<p>Si una liga lleva media temporada jugada, ¿se puede estimar cómo acaba con menos error
         que no modelar nada? Y si se puede, ¿con qué modelo y con cuánta diferencia? El plan de
         predicción de Fondo Popular pone las reglas: cada dato se calcula con corte temporal
         (<em>as_of</em>), dos decaimientos por antigüedad, prior para jugadores sin historial,
         validación en cascada y tres líneas base obligatorias. Esto es lo que he implementado de ese
         plan y lo que no.</p>"""),
        ("hallazgo", "Qué encontré",
         d["kpis"] +
         """<p>El modelo con variables (Elo, forma, descanso, cambio de entrenador e impacto de
         jugadores) da un log loss de 0,8975 frente a 0,9579 de Elo, que es la base más dura. La mejora
         es del 6,31 % y el intervalo de la diferencia, calculado remuestreando temporadas y grupos, no
         toca el cero. La frecuencia de resultados se queda en 1,0180: sin mirar al rival se acierta
         menos que con Elo.</p>""" +
         metricas +
         cascada +
         """<p class="nota">Cada columna es una prueba independiente: se entrena con todas las
         temporadas anteriores y se prueba una sola vez. La semivida elegida fue «sin decaimiento» en
         las cuatro: el decaimiento del plan no mejoró el error y se publica tal cual.</p>""" +
         svg + calib_tabla +
         """<p class="nota">Calibración de la probabilidad de victoria local: si el modelo dice 55 %,
         pasa el 56,3 % de las veces.</p>""" +
         simulacion),
        ("metodo", "Cómo lo comprobé",
         """<p>Usé 49.500 partidos de la categoría aficionados de Castilla y León, de 2012-13 a
         2026-27. Para cada partido las variables se calculan solo con lo anterior: Elo previo, forma
         de los últimos cinco, días de descanso, cambio de entrenador en los últimos 30 días e impacto
         de los jugadores de la temporada anterior. El impacto se contrae a cero con
         <code>n/(n+5)</code> para no castigar a quien no tiene historial, y se acompaña de una
         confianza explícita.</p>
         <p>La validación es en cascada: para cada temporada T se elige la semivida con T-1, se
         reentrena con todo lo anterior y se prueba una sola vez en T. Nada de mirar la temporada de
         examen para elegir hiperparámetros. Comparo cinco modelos contra tres líneas base —siempre
         local, frecuencias y Elo— y remuestreo bloques temporada-grupo para el intervalo, porque los
         partidos de un mismo grupo no son independientes.</p>
         <p>Con el modelo ajustado hasta la jornada 12 simulo 20.000 veces las jornadas restantes de un
         grupo de 18 equipos y publico la probabilidad de cada puesto, los puntos esperados y el rango
         P10–P90.</p>"""),
        ("limites", "Hasta dónde llega",
         """<ul>
         <li>No hay minutos por jugador: el impacto se mide por partidos jugados, no por rendimiento real.</li>
         <li>No hay árbitro, sinergia de parejas ni remontadas: faltan actas normalizadas para todas las temporadas.</li>
         <li>El decaimiento no mejoró; se dice en vez de esconderlo.</li>
         <li>La temporada 2026-27 está en curso y se prueba con aviso.</li>
         <li>La simulación no incorpora incertidumbre paramétrica completa: usa los parámetros del corte.</li>
         </ul>"""),
    ]
    detalles = "\n".join(d["pre"])
    return pagina("Clasificación simulada",
                  "Quería saber si se puede estimar cómo acaba una liga con menos error que no modelar "
                  "nada. Comparé cinco modelos contra tres líneas base en cuatro temporadas que el "
                  "modelo no había visto, entrenando siempre con lo anterior.",
                  secciones, detalles, d["css"], "clasificacion-simulada")


def undercuts() -> str:
    d = extraer(RAIZ / "INFORMES" / "undercuts.html")
    tablas = d["tablas"]
    svg = d["svg"][0] if d["svg"] else ""
    secciones = [
        ("pregunta", "Qué quería averiguar",
         """<p>Un undercut es parar antes que el rival para salir por delante cuando él pare. Quería
         separar tres cosas que suelen ir juntas: cuánto cuesta la parada en cada circuito, cuántas
         veces se gana de verdad el duelo al rival que aún no ha parado, y cuánto se tarda en
         recuperar la posición si se pierde.</p>"""),
        ("hallazgo", "Qué encontré",
         d["kpis"] +
         """<p>De 1.646 paradas salen 407 duelos compatibles con undercut; el resto no tiene rival que
         responda en la ventana, cae en coche de seguridad o no tiene vuelta anterior con posición. De
         esos duelos se gana el 7,4 %: 8,5 % en 2024 y 6,1 % en 2025. El tiempo en el pit lane va de
         17,70 a 29,92 s según circuito. El resultado no depende de la ventana elegida: con 3, 5 y 8
         vueltas sale 7,8, 7,4 y 7,4.</p>""" +
         svg + tablas[0] + tablas[1] + tablas[2] + tablas[3] + tablas[4] + tablas[5] + tablas[6]),
        ("metodo", "Cómo lo comprobé",
         """<p>Descargué las 48 carreras de 2024 y 2025 de OpenF1: vueltas, paradas, posiciones y
         control de carrera. Anclé cada vuelta a su hora de inicio y tomé la última posición conocida
         antes de ese instante, para no usar información futura. El rival se fija antes de parar: el
         inmediatamente por delante en la vuelta anterior. Solo cuenta si para después y dentro de la
         ventana; el desenlace se mide cuando los dos han completado su parada, no a un número fijo de
         vueltas. Excluyo paradas simultáneas y periodos de coche de seguridad o bandera roja, y
         publico cuántos casos quedan fuera y por qué.</p>
         <p>El intervalo se calcula remuestreando carreras, no duelos: los duelos de una misma carrera
         comparten condiciones y no son independientes. La ventana de recuperación se publica como
         proporción que vuelve a la posición en 10 vueltas, no como una mediana que favorezca a los
         que recuperan rápido.</p>"""),
        ("limites", "Hasta dónde llega",
         """<ul>
         <li>No hay hueco en segundos entre coches: el duelo se mide por posición, no por décimas.</li>
         <li>Ganar el duelo no demuestra que la parada fuera la causa: puede haber tráfico o neumático distinto.</li>
         <li>El tiempo en el pit lane no es la pérdida neta frente a seguir en pista.</li>
         <li>Las muestras por circuito y piloto son pequeñas: se publican con intervalo y marca de exploratorio.</li>
         </ul>"""),
    ]
    detalles = "\n".join(d["pre"])
    return pagina("Undercuts: la parada que adelanta",
                  "Medí 1.646 paradas de 48 carreras para ver cuántas veces se gana de verdad la "
                  "posición al parar antes que el rival, cuánto cuesta la parada en cada circuito y "
                  "cuánto se tarda en recuperar la posición si se pierde.",
                  secciones, detalles, d["css"], "undercuts")


def main() -> None:
    for nombre, constructor in (("clasificacion-simulada", clasificacion), ("undercuts", undercuts)):
        html = constructor()
        (RAIZ / "INFORMES" / f"{nombre}.html").write_text(html, encoding="utf-8")
        texto = re.sub(r"<[^>]+>", " ", html)
        print(nombre, len(html), "B ·", len(texto.split()), "palabras")


if __name__ == "__main__":
    main()
