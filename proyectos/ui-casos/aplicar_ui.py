#!/usr/bin/env python
"""Aplica la capa de UI común a las tres páginas de casos.

- sustituye el CSS por la versión 2 (tipografía, resumen, índice, tablas apiladas);
- envuelve cada tabla y le pone `caption` y `data-label` en cada celda (para apilar a 390);
- deja las URLs largas rompibles.

Se ejecuta una vez; los textos concretos de cada página se editan aparte.
"""

from __future__ import annotations

import pathlib
import re

RAIZ = pathlib.Path(__file__).resolve().parents[2]
PAGINAS = {
    "finanzas": RAIZ / "INFORMES" / "_revision-finanzas.html",
    "f1": RAIZ / "INFORMES" / "f1.html",
    "futbol": RAIZ / "INFORMES" / "futbol.html",
}
CAPTIONS = {
    "finanzas": [],
    "f1": ["Circuitos con más movimiento de la parrilla (mínimo 20 salidas)",
           "Circuitos con menos movimiento de la parrilla (mínimo 20 salidas)"],
    "futbol": ["Resultados por categoría: local, empate y visitante",
               "Equipos con más puntos de los que predice su diferencia de goles"],
}

CSS = """<style>
:root{--tinta:#1b2a24;--suave:#55655d;--borde:#d5ddd6;--acento:#1f6f54;--fondo:#fbfcfa;--papel:#fff}
*{box-sizing:border-box}
body{margin:0;background:var(--fondo);color:var(--tinta);font:17px/1.6 Georgia,serif}
main{max-width:44rem;margin:0 auto;padding:1.6rem 1.25rem 3rem}
h1{font-size:clamp(1.7rem,5.2vw,2.05rem);line-height:1.18;margin:.2rem 0 .5rem;letter-spacing:-.01em}
h2{font-size:1.24rem;line-height:1.3;margin:2rem 0 .6rem;border-bottom:1px solid var(--borde);padding-bottom:.3rem;scroll-margin-top:1rem}
h3{font-size:1.03rem;line-height:1.35;margin:1.4rem 0 .4rem}
p,li{max-width:66ch}
ul,ol{padding-left:1.2rem}
.nota{font-size:.92rem;color:var(--suave);max-width:66ch}
.resumen{display:grid;gap:.7rem 1rem;grid-template-columns:repeat(auto-fit,minmax(9.5rem,1fr));margin:1.1rem 0 .6rem;padding:0;list-style:none}
.resumen li{border-left:3px solid var(--acento);padding:.1rem 0 .1rem .7rem;max-width:none}
.resumen b{display:block;font-size:1.5rem;line-height:1.15;font-variant-numeric:tabular-nums}
.resumen span{display:block;font-size:.86rem;color:var(--suave);line-height:1.35}
nav.indice{display:flex;flex-wrap:wrap;gap:.35rem .9rem;font-size:.9rem;margin:.4rem 0 0;padding:.5rem .7rem;background:#f1f5f1;border:1px solid var(--borde);border-radius:8px}
nav.indice a{color:var(--acento);text-decoration:none;border-bottom:1px solid rgba(31,111,84,.35);line-height:1.5}
nav.indice a:hover,nav.indice a:focus{border-bottom-color:var(--acento)}
.kpis{display:grid;gap:.75rem;grid-template-columns:repeat(auto-fit,minmax(10rem,1fr));margin:1rem 0}
.kpi{border:1px solid var(--borde);border-radius:8px;padding:.6rem .8rem;background:var(--papel)}
.kpi .rot{font-size:.82rem;color:var(--suave);line-height:1.3;display:block}
.kpi strong{display:block;font-size:1.5rem;line-height:1.2;font-variant-numeric:tabular-nums;margin:.15rem 0}
.kpi em{font-style:normal;font-size:.86rem;color:var(--suave);line-height:1.35;display:block}
ul.barras{list-style:none;padding:0;margin:.5rem 0;display:flex;flex-direction:column;gap:.3rem}
ul.barras li{display:grid;grid-template-columns:4.4rem minmax(0,1fr) 5.2rem;align-items:center;gap:.55rem;font-size:.88rem;max-width:none}
ul.barras .b{display:block;height:10px;border-radius:3px;background:var(--acento)}
ul.barras strong{text-align:right;font-variant-numeric:tabular-nums}
.tabla{max-width:100%;margin:.6rem 0 1rem}
table{border-collapse:collapse;width:100%;font-size:.92rem}
caption{caption-side:top;text-align:left;font-size:.86rem;color:var(--suave);padding:0 0 .45rem;line-height:1.4}
th,td{border-bottom:1px solid var(--borde);padding:.42rem .45rem;text-align:left;vertical-align:top}
th{font-size:.8rem;color:var(--suave);font-weight:600;line-height:1.3}
td.num,th.num{text-align:right;font-variant-numeric:tabular-nums}
code{font-family:ui-monospace,monospace;font-size:.86em;overflow-wrap:anywhere}
details{margin:.7rem 0;font-size:.9rem;color:var(--suave);border:1px solid var(--borde);border-radius:8px;padding:.5rem .8rem;background:var(--papel)}
summary{cursor:pointer;color:var(--acento);font-weight:600}
details p{max-width:64ch}
footer{margin-top:2.6rem;border-top:1px solid var(--borde);padding-top:1rem;font-size:.86rem;color:var(--suave)}
footer a{color:var(--acento)}
@media (max-width:640px){
  main{padding:1.2rem 1rem 2.4rem}
  p,li,.nota{max-width:none}
  table,thead,tbody,tr,td,th{display:block}
  thead{display:none}
  tbody tr{border:1px solid var(--borde);border-radius:8px;margin:.55rem 0;padding:.2rem .7rem;background:var(--papel)}
  td{border:0;padding:.24rem 0}
  td::before{content:attr(data-label);display:block;font-size:.72rem;color:var(--suave);text-transform:uppercase;letter-spacing:.03em;line-height:1.4}
  td.num{text-align:left}
  ul.barras li{grid-template-columns:3.4rem minmax(0,1fr) 4.6rem;font-size:.85rem}
  .resumen{grid-template-columns:1fr 1fr;gap:.6rem .8rem}
  .resumen b{font-size:1.32rem}
}
@media print{body{background:#fff}main{max-width:none}nav.indice{display:none}}
</style>"""


def quitar_etiquetas(texto: str) -> str:
    return re.sub(r"<[^>]+>", "", texto).strip()


def preparar_tablas(html: str, captions: list[str]) -> str:
    contador = 0
    salida = []
    posicion = 0
    for coincidencia in re.finditer(r"<table>(.*?)</table>", html, flags=re.S):
        salida.append(html[posicion:coincidencia.start()])
        interior = coincidencia.group(1)
        cabeceras = [quitar_etiquetas(c) for c in re.findall(r"<th[^>]*>(.*?)</th>", interior, flags=re.S)]
        caption = captions[contador] if contador < len(captions) else ""
        contador += 1

        def etiquetar(fila: str) -> str:
            indice = 0

            def reemplazo(celda: re.Match) -> str:
                nonlocal indice
                etiqueta = cabeceras[indice] if indice < len(cabeceras) else ""
                indice += 1
                atributos = celda.group(1)
                if 'data-label' not in atributos and etiqueta:
                    atributos += f' data-label="{etiqueta}"'
                return f"<td{atributos}>"

            return re.sub(r"<td([^>]*)>", reemplazo, fila)

        interior = re.sub(r"<tr>.*?</tr>", lambda m: etiquetar(m.group(0)), interior, flags=re.S)
        caption_html = f"<caption>{caption}</caption>" if caption else ""
        salida.append(f'<div class="tabla"><table>{caption_html}{interior}</table></div>')
        posicion = coincidencia.end()
    salida.append(html[posicion:])
    return "".join(salida)


def main() -> int:
    for nombre, ruta in PAGINAS.items():
        html = ruta.read_text(encoding="utf-8")
        html = re.sub(r"<style>.*?</style>", CSS, html, count=1, flags=re.S)
        html = preparar_tablas(html, CAPTIONS[nombre])
        ruta.write_text(html, encoding="utf-8")
        print(f"{nombre}: CSS v2 y {len(CAPTIONS[nombre])} tablas preparadas")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
