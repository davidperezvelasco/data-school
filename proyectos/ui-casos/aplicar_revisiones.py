#!/usr/bin/env python
"""Aplica a las tres fichas los hallazgos de las revisiones de Claude y Codex (2026-11-16).

- frase de hallazgo + «con un dato más» justo bajo el titular (y fuera el bloque duplicado);
- índice completo y en orden (9 apartados);
- bloques de código reescritos: líneas cortas, comentarios con color y tildes, «qué hace/qué sale»;
- correcciones de cifras y de contradicciones señaladas en INFORMES/CLAUDE-UX.md.
"""

from __future__ import annotations

import html as H
import pathlib
import re

RAIZ = pathlib.Path(__file__).resolve().parents[2]
PAGINAS = {
    "finanzas": RAIZ / "INFORMES" / "finanzas.html",
    "f1": RAIZ / "INFORMES" / "f1.html",
    "futbol": RAIZ / "INFORMES" / "futbol.html",
}

CSS = """
.lead{border-left:3px solid var(--acento);background:#f1f5f1;padding:.7rem .95rem;border-radius:0 8px 8px 0;margin:.8rem 0 1rem;font-size:1.02rem;max-width:none}
.lead b{color:var(--tinta)}
.lead .mas{display:block;margin-top:.35rem;font-size:.95rem;color:var(--suave)}
pre{font-size:14px}
pre .com{color:#9fc3b0;font-style:italic}
"""

LEAD = {
    "finanzas": (
        "Pasar el consumo de las 20:00 a las 4:00 abarata la energía a menos de la mitad: "
        "82,22 frente a 175,31 €/MWh.",
        "con las horas de sol y de viento se podría explicar el patrón y avisar de las horas caras.",
    ),
    "f1": (
        "La mitad del movimiento de la parrilla (51,2 %) la ponen coches que no acaban: por eso "
        "se mide dos veces, con todos y solo con los que llegan.",
        "con las paradas y su duración —que la fuente de resultados no trae— se separaría el "
        "adelantamiento en pista de la estrategia.",
    ),
    "futbol": (
        "La caída de goles del final es composición: por número de jornada baja de 3,96 a 3,49, "
        "pero dentro de cada grupo se queda en 3,78 → 3,77 → 3,97.",
        "con los tiros a puerta —que la federación no publica— se separaría suerte de juego.",
    ),
}

SECCIONES = [
    ("pregunta", "Pregunta"), ("datos", "Datos"), ("proceso", "Proceso"),
    ("resultado", "Resultado"), ("hecho", "Qué he hecho"), ("limites", "Límites"),
    ("aprendizaje", "Aprendizaje"), ("conceptos", "Conceptos"), ("codigo", "Código"),
]

CODIGO = {
    "finanzas": (
        "El código que produce las cifras, en <code>proyectos/finanzas/precios.py</code>. "
        "Son extractos: las variables vienen del paso anterior.",
        [
            ("1 · Descargar y validar",
             """# Red Eléctrica: precio horario del PVPC, 1T de 2024
url = ("https://apidatos.ree.es/es/datos/mercados/"
       "precios-mercados-tiempo-real?...&time_trunc=hour")

# El trimestre son 91 días, pero el 31 de marzo tuvo
# 23 horas por el cambio de hora: la última llega
# con fecha 1 de abril.
esperado = {"2024-01": 744, "2024-02": 696,
            "2024-03": 743, "2024-04": 1}
assert dict(por_mes) == esperado   # 2.184 filas, 0 duplicados""",
             "Comprueba que no falta ni sobra ninguna hora antes de calcular nada."),
            ("2 · Calcular media, mediana y ahorro",
             """precios = [p for _, _, p in filas]
media = statistics.mean(precios)
mediana = Decimal(str(statistics.median(precios)))
mediana = mediana.quantize(Decimal("0.01"),
                           rounding=ROUND_HALF_UP)  # 109,57

barata = min(horas, key=lambda h: h[1])        # (4, 82,22)
coste_medio = 270 * media / 1000               # 30,28 €
coste_barato = 270 * barata[1] / 1000          # 22,20 €
ahorro = 100 * (1 - coste_barato / coste_medio)  # 26,7 %""",
             "Sale: media 112,14 €/MWh, hora barata 4:00 y un ahorro del 26,7 % en la simulación."),
        ],
    ),
    "f1": (
        "El código de la descarga y del cálculo, en "
        "<code>proyectos/f1-adelantamientos/descargar.py</code> y <code>analisis.py</code>. "
        "Son extractos: las variables vienen del paso anterior.",
        [
            ("1 · Descargar todas las carreras",
             """# jolpica da como máximo 100 resultados por página
offset, total = 0, None
while total is None or offset < total:
    datos = get(f"/{temporada}/results.json"
                f"?limit=100&offset={offset}")
    total = int(datos["MRData"]["total"])
    carreras += datos["MRData"]["RaceTable"]["Races"]
    offset += 100
    time.sleep(1.2)   # sin pausa, la API responde 429""",
             "Sale: 77 temporadas, 1.169 carreras y 26.313 filas piloto-carrera."),
            ("2 · Las dos medidas, en tres pasos",
             """# paso 1: parrilla completa, con el abandono incluido
bruto = parrilla - orden_meta

# paso 2: ordenar a los que llegan por salida y por meta
por_salida = sorted(llegan, key=lambda f: f["parrilla"])
por_meta = sorted(llegan, key=lambda f: f["orden_meta"])

# paso 3: restar los dos órdenes (1..k en ambos)
sale = {f["piloto_id"]: i + 1 for i, f in enumerate(por_salida)}
clasificados = [sale[f["piloto_id"]] - (i + 1)
                for i, f in enumerate(por_meta)]""",
             "Sale: 5,33 puestos de cambio con todos y 2,01 contando solo a los que llegan."),
        ],
    ),
    "futbol": (
        "Las consultas están en <code>proyectos/futbol-cyl/consultas/</code> y el cálculo en "
        "<code>analisis.py</code>, sobre la base canónica. Son extractos.",
        [
            ("1 · Goles por tercio, dentro de cada grupo",
             """-- se parte la última jornada de CADA grupo
with p as (
  select pg.id grupo, md.numero j,
         m.goles_local + m.goles_visitante g
  from core.match m
  join core.phase_group pg on pg.id = m.phase_group_id
  join core.competition_edition ce
       on ce.id = pg.competition_edition_id
  join core.matchday md on md.id = m.matchday_id
  where m.official_status = 'played'
    and ce.categoria = 'aficionados'
),
tope as (select grupo, max(j) tope from p group by 1)
select case when j <= tope / 3.0 then 'inicio'
            when j <= 2 * tope / 3.0 then 'medio'
            else 'final' end tramo,
       count(*) partidos, round(avg(g), 3) media
from p join tope using (grupo)
group by 1;""",
             "Sale: 3,78 → 3,77 → 3,97 goles por partido en aficionados."),
            ("2 · Puntos esperados y quién rinde por encima",
             """# recta con los propios datos:
# puntos/partido = a + b · (diferencia de goles/partido)
a, b = ajustar(equipos)          # 1,4443 y 0,2145
dg = gf - ga
x = dg / partidos
esperado = max(0.0, min(3.0, a + b * x))
residuo = puntos - esperado * partidos""",
             "Sale: 16.431 equipos-temporada evaluados; el C.D. Langa, 25 puntos por encima."),
        ],
    ),
}


def comentarios(texto: str) -> str:
    """Pinta de otro color las líneas que son comentario (empiezan por # o --)."""
    lineas = []
    for linea in texto.split("\n"):
        limpia = linea.strip()
        if limpia.startswith("#") or limpia.startswith("--"):
            lineas.append(f'<span class="com">{H.escape(linea)}</span>')
        else:
            lineas.append(H.escape(linea))
    return "\n".join(lineas)


def seccion_codigo(nombre: str) -> str:
    intro, bloques = CODIGO[nombre]
    salida = f'<h2 id="codigo">9 · Cómo se ha hecho</h2>\n<p>{intro}</p>\n'
    for titulo, codigo, pie in bloques:
        salida += (f"<h3>{titulo}</h3>\n<p>Qué hace: {pie}</p>\n"
                   f"<pre><code>{comentarios(codigo)}</code></pre>\n")
    return salida


def main() -> None:
    for nombre, ruta in PAGINAS.items():
        s = ruta.read_text(encoding="utf-8")

        # 1) CSS
        if ".lead{" not in s:
            s = s.replace("</style>", CSS + "</style>", 1)

        # 2) frase de hallazgo bajo el titular; se quita el bloque de conclusión duplicado
        s = re.sub(r'<p class="conclusion">.*?</p>\n\n', "", s, flags=re.S)
        frase, mas = LEAD[nombre]
        lead = (f'<p class="lead"><b>En una frase:</b> {frase}'
                f'<span class="mas"><b>Con un dato más:</b> {mas}</span></p>\n')
        if 'class="lead"' not in s:
            cierre = s.index("</h1>")
            fin_p = s.index("</p>", cierre) + 4
            s = s[:fin_p] + "\n" + lead + s[fin_p:]

        # 3) índice completo y en orden
        enlaces = "".join(f'<a href="#{ancla}">{texto}</a>' for ancla, texto in SECCIONES)
        s = re.sub(r'<nav class="indice"[^>]*>.*?</nav>',
                   f'<nav class="indice" aria-label="Contenido">{enlaces}</nav>', s, flags=re.S)

        # 4) sección 9 regenerada
        s = re.sub(r'<h2 id="codigo">.*?(?=<footer>)', seccion_codigo(nombre), s, flags=re.S)

        ruta.write_text(s, encoding="utf-8")
        print(f"{nombre}: lead, índice y código nuevos")


if __name__ == "__main__":
    main()
