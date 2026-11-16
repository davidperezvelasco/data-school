#!/usr/bin/env python
"""Da estructura semántica a las tablas de las páginas: thead para la cabecera, tbody para el resto.

Sin `thead`, la regla móvil que oculta la cabecera no se aplica y la tabla apilada enseña una
tarjeta de encabezados suelta. Idempotente: si ya está, no toca nada.
"""

from __future__ import annotations

import pathlib
import re

RAIZ = pathlib.Path(__file__).resolve().parents[2]
PAGINAS = [RAIZ / "INFORMES" / nombre for nombre in ("_revision-finanzas.html", "f1.html", "futbol.html")]


def estructurar(interior: str) -> str:
    if "<thead>" in interior:
        return interior
    filas = re.findall(r"<tr>.*?</tr>", interior, flags=re.S)
    if not filas:
        return interior
    caption = re.search(r"<caption>.*?</caption>", interior, flags=re.S)
    cabecera = filas[0]
    cuerpo = "".join(filas[1:])
    partes = []
    if caption:
        partes.append(caption.group(0))
    partes.append(f"<thead>{cabecera}</thead><tbody>{cuerpo}</tbody>")
    return "".join(partes)


for ruta in PAGINAS:
    html = ruta.read_text(encoding="utf-8")
    nuevo = re.sub(r"<table>(.*?)</table>",
                   lambda m: "<table>" + estructurar(m.group(1)) + "</table>",
                   html, flags=re.S)
    if nuevo != html:
        ruta.write_text(nuevo, encoding="utf-8")
        print(f"{ruta.name}: tablas estructuradas")
    else:
        print(f"{ruta.name}: sin cambios")
