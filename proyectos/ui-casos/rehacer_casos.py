#!/usr/bin/env python
"""Reescribe las tres fichas de caso con la estructura de cuatro apartados y el código plegado.

Basado en la revisión de Codex (INFORMES/CODEX-CASOS-TONO.md): menos apartados, menos repetición,
tono de persona que cuenta lo que hizo, y los detalles técnicos en un desplegable.
"""

from __future__ import annotations

import pathlib
import re

RAIZ = pathlib.Path(__file__).resolve().parents[2]
CASOS = {
    "finanzas": RAIZ / "INFORMES" / "finanzas.html",
    "f1": RAIZ / "INFORMES" / "f1.html",
    "futbol": RAIZ / "INFORMES" / "futbol.html",
}


def extraer(html: str) -> dict:
    return {
        "css": re.search(r"<style>.*?</style>", html, flags=re.S).group(0),
        "barras": re.findall(r'<ul class="barras">.*?</ul>', html, flags=re.S),
        "tablas": re.findall(r'<div class="tabla">.*?</table></div>', html, flags=re.S),
        "pre": re.findall(r"<pre>.*?</pre>", html, flags=re.S),
        "kpis_simple": re.search(r'<div class="kpis">.*?</div>\s*</div>', html, flags=re.S).group(0),
    }


def pagina(titulo: str, entradilla: str, secciones: list[tuple[str, str]], detalles: str,
           css: str, enlace: str) -> str:
    cuerpo = "".join(f'<h2 id="{ancla}">{numero} · {titulo}</h2>\n{contenido}\n'
                     for numero, (ancla, titulo, contenido) in enumerate(secciones, start=1))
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


def finanzas() -> str:
    d = extraer(CASOS["finanzas"].read_text(encoding="utf-8"))
    horas, meses = d["barras"][0], d["barras"][1]
    secciones = [
        ("pregunta", "Qué quería averiguar",
         """<p>Si la luz cuesta distinto según la hora, ¿cuánto cambia la factura por mover el consumo?
         No quería una respuesta teórica: quería ver el precio real de cada hora y cuánto se separa la
         más barata de la más cara.</p>"""),
        ("hallazgo", "Qué encontré",
         d["kpis_simple"] +
         """<p>En el primer trimestre de 2024 el precio medio fue de 112,14 €/MWh, y la hora más barata
         (4:00) se quedó en 82,22. A las 20:00 se pagaba 175,31: más del doble. Mover 270 kWh al mes a
         la hora barata baja el coste de la energía de 30,28 a 22,20 €, un 26,7 % menos. Es una
         simulación del coste de la energía, sin potencia ni impuestos.</p>""" +
         horas +
         """<p class="nota">Precio medio por hora del día en el trimestre; 4:00 marcada en verde y
         20:00 en rojo.</p>""" +
         meses +
         """<p class="nota">Precio medio por mes. La última barra es una sola hora: el 31 de marzo tuvo
         23 horas por el cambio de horario y la hora que cierra el trimestre aparece con fecha 1 de
         abril. Por eso el conjunto son 2.184 filas y no 2.160.</p>"""),
        ("metodo", "Cómo lo comprobé",
         """<p>Descargué los 2.184 precios horarios del PVPC del primer trimestre de 2024 de la API de
         Red Eléctrica. Antes de calcular nada comprobé que el reparto por meses fuera el esperado
         (744, 696, 743 y 1), que no hubiera duplicados y que ninguna hora faltara. Después calculé la
         media y la mediana del periodo, agrupé por hora del día y por mes, y simulé una factura de
         270 kWh al mes comparando consumir a precio medio con consumir siempre a la hora más barata.
         Los datos y las gráficas van dentro de la propia página: no hay peticiones externas.</p>"""),
        ("limites", "Hasta dónde llega",
         """<ul>
         <li>El ahorro es una simulación: mover todo el consumo a las 4:00 no es realista en una casa.</li>
         <li>No incluye término de potencia, peajes ni impuestos, solo el coste de la energía.</li>
         <li>No explica <em>por qué</em> sube a esas horas: la producción solar y eólica no está en este
         conjunto de datos.</li>
         <li>No compara con una tarifa fija ni con otros mercados.</li>
         </ul>"""),
    ]
    detalles = "\n".join(d["pre"])
    return pagina("La factura de la luz",
                  "Quería comprobar cuánto cambia el coste de la electricidad según la hora a la que se "
                  "consume. Comparé los precios horarios del PVPC del primer trimestre de 2024: las "
                  "cuatro de la madrugada salieron como la hora más barata y las ocho de la tarde, "
                  "como la más cara.",
                  secciones, detalles, d["css"], "finanzas")


def f1() -> str:
    d = extraer(CASOS["f1"].read_text(encoding="utf-8"))
    barras, t1, t2 = d["barras"][0], d["tablas"][0], d["tablas"][1]
    secciones = [
        ("pregunta", "Qué quería averiguar",
         """<p>Salir delante ayuda, pero no sabía cuánto. La pregunta que se puede medir es cuánto cambia
         el orden de la parrilla entre la salida y la meta, y si eso es igual en todos los circuitos y
         en todas las épocas. Lo que no mido es la primera vuelta: la fuente no trae la posición al
         paso por la vuelta 1.</p>"""),
        ("hallazgo", "Qué encontré",
         d["kpis_simple"] +
         """<p>Si se cuenta a todos los que salen, el 51 % acaba más arriba que su posición de parrilla.
         Pero buena parte de esa subida no es adelantar: el 51,2 % del movimiento (suma de cambios en
         valor absoluto) lo producen coches que no acaban. Al repetir el cálculo solo con quienes
         terminan, el cambio medio baja a 2,01 puestos y el reparto se equilibra.</p>""" +
         barras +
         """<p class="nota">Movimiento medio en puestos, misma escala para las cuatro barras. «Todos»
         incluye abandonos; «llegan», solo clasificados reordenados entre sí.</p>""" +
         t1 + t2),
        ("metodo", "Cómo lo comprobé",
         """<p>Descargué todas las carreras desde 1950 de la API pública jolpica, paginando de 100 en
         100 y respetando los límites de la API: 26.313 filas piloto-carrera de 1.169 carreras y 77
         temporadas. Guardé el JSON en crudo con su huella y normalicé una tabla por piloto y carrera.
         Antes de analizar comprobé que no hubiera filas sin parrilla ni sin meta y aparté 89 filas de
         los años 50 en las que un piloto corrió dos coches en la misma carrera. Después calculé las dos
         medidas por separado —parrilla completa y solo los que llegan— y las agrupé por circuito y por
         tramo. La tabla de circuitos exige al menos 3 carreras y 20 salidas para que no sea una
         anécdota.</p>"""),
        ("limites", "Hasta dónde llega",
         """<ul>
         <li>No distingue un adelantamiento de un error o de una parada: solo mide cambio de posición.</li>
         <li>No corrige por coche: no dice si quien sube lo hace por pilotaje o por tener mejor material.</li>
         <li>Indianápolis incluye las 500 Millas de 1950–1960 (óvalo, 33 coches, muchas averías); sin
         ellas, el circuito con más movimiento es Phoenix.</li>
         <li>No es una predicción: describe carreras que ya han pasado.</li>
         </ul>"""),
    ]
    detalles = "\n".join(d["pre"])
    return pagina("¿Cuánto se gana adelantando?",
                  "Comparé la posición de salida y la de llegada en 1.169 carreras. El 51 % de las "
                  "salidas termina con una posición mejor, pero eso no significa que todos esos pilotos "
                  "hayan adelantado: también se ganan puestos cuando otros abandonan.",
                  secciones, detalles, d["css"], "f1")


def futbol() -> str:
    d = extraer(CASOS["futbol"].read_text(encoding="utf-8"))
    barras_cat, barras_tercios = d["barras"][0], d["barras"][1]
    t_cat, t_rank = d["tablas"][0], d["tablas"][1]
    secciones = [
        ("pregunta", "Qué quería averiguar",
         """<p>Se dice que al final de la temporada se marcan menos goles porque los equipos se juegan
         cosas. Quería comprobarlo con partidos de Castilla y León y, de paso, ver si esa caída aparece
         también al comparar dentro de cada grupo, o si es un efecto de juntar categorías muy distintas.</p>"""),
        ("hallazgo", "Qué encontré",
         d["kpis_simple"] +
         """<p>La media general es de 6,07 goles por partido, pero mezcla alevines y aficionados: no es
         una cifra comparable. Por número de jornada la media baja de 3,96 a 3,49 y parece un desplome.
         Al repetir la comparación dentro de cada grupo, en aficionados queda 3,78, 3,77 y 3,97: no baja.
         En fútbol base sí hay una caída, pero del 3,1 %, no del 12 %.</p>""" +
         barras_tercios +
         """<p class="nota">Goles por partido en tercios de temporada dentro de cada grupo
         (aficionados).</p>""" +
         barras_cat +
         """<p class="nota">Goles por partido según categoría: la diferencia entre alevines y
         aficionados es lo que hace inútil la media general.</p>""" +
         t_cat + t_rank),
        ("metodo", "Cómo lo comprobé",
         """<p>Trabajé con 321.326 partidos con marcador de la base canónica de Fondo Popular/FACYLF
         (15 temporadas). Para la caída de goles partí la última jornada de cada grupo en tercios, en
         vez de usar el número de jornada global. Para la ventaja de casa conté victorias locales,
         empates y visitantes y comparé goles de local y de visitante. Para el rendimiento por encima
         de lo esperado ajusté con los propios datos una recta de puntos por partido frente a
         diferencia de goles y me quedé solo con los equipos cuyo cómputo cuadra con la clasificación
         oficial (30.886 de 46.933). El ranking exige 20 partidos o más.</p>"""),
        ("limites", "Hasta dónde llega",
         """<ul>
         <li>La cobertura es parcial: solo el 23,8 % de las ediciones tiene todos sus grupos completos.</li>
         <li>No hay tiros ni xG: el rendimiento se mide por goles y puntos, no por juego.</li>
         <li>No uso las actas (alineaciones, tarjetas, cambios), aunque estén disponibles.</li>
         <li>Mezcla fútbol y fútbol sala: los 8.638 partidos de sala van en el total.</li>
         </ul>"""),
    ]
    detalles = "\n".join(d["pre"])
    return pagina("El gol en el fútbol de Castilla y León",
                  "Reuní 321.326 partidos de Castilla y León para estudiar cómo varían los goles durante "
                  "la temporada. La media general era de 6,07 por partido, pero juntar categorías "
                  "infantiles y adultas ocultaba diferencias importantes.",
                  secciones, detalles, d["css"], "futbol")


def main() -> None:
    for nombre, constructor in (("finanzas", finanzas), ("f1", f1), ("futbol", futbol)):
        html = constructor()
        CASOS[nombre].write_text(html, encoding="utf-8")
        texto = re.sub(r"<[^>]+>", " ", html)
        print(nombre, len(html), "B ·", len(texto.split()), "palabras")


if __name__ == "__main__":
    main()
