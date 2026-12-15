# -*- coding: utf-8 -*-
"""Construye 09-datasets.html a partir del manifiesto de datasets del producto.

Lee F:/Proyectos/ProyectoServidor/aprender/web/datos/datasets.json (manifiesto
de 23 conjuntos), recalcula el tamaño y el SHA-256 de cada CSV real en
web/datos/datasets/<id>.csv, compara la huella con la que declara el manifiesto
y vuelca la plantilla con los datos. No inventa ninguna cifra.
"""
import hashlib
import html
import json
import os
import sys

MANIFIESTO = "F:/Proyectos/ProyectoServidor/aprender/web/datos/datasets.json"
CSV_DIR = "F:/Proyectos/ProyectoServidor/aprender/web/datos/datasets"
MAQ = "F:/Proyectos/data-school/INFORMES/2026-12-14/MAQUETAS"
PLANTILLA = os.path.join(MAQ, "herramientas", "09-datasets", "plantilla.html")
SALIDA_HTML = os.path.join(MAQ, "09-datasets.html")
SALIDA_JSON = os.path.join(MAQ, "herramientas", "09-datasets", "datasets-datos.json")


def num_es(n):
    return f"{int(n):,}".replace(",", ".")


def tamano(n_bytes):
    kb = n_bytes / 1024.0
    if kb >= 1000:
        return f"{kb / 1024.0:.1f}".replace(".", ","), "MB"
    if kb >= 100:
        return f"{round(kb)}", "KB"
    return f"{kb:.1f}".replace(".", ","), "KB"


def tamano_simple(n_bytes):
    val, uni = tamano(n_bytes)
    return f"{val} {uni}"


def procedencia_label(origen):
    return "Sintético" if origen == "sintetico" else (origen or "—")


def esc(t):
    return html.escape(str(t), quote=True)


def main():
    with open(MANIFIESTO, "r", encoding="utf-8") as f:
        manifiesto = json.load(f)

    conjuntos = manifiesto["conjuntos"]
    total = len(conjuntos)

    filas_html = []
    tarjetas_html = []
    datos = []
    total_bytes = 0
    total_filas = 0
    coinciden = 0
    sin_fichero = 0
    con_huella = 0

    for c in conjuntos:
        cid = c["id"]
        titulo = c["titulo"]
        licencia = c.get("licencia", "—")
        origen = c.get("origen", "—")
        proc = procedencia_label(origen)
        filas = int(c.get("filas", 0))
        ruta_csv = os.path.join(CSV_DIR, cid + ".csv")

        sha_real = None
        tam_bytes = None
        if os.path.exists(ruta_csv):
            with open(ruta_csv, "rb") as f:
                data = f.read()
            tam_bytes = len(data)
            sha_real = hashlib.sha256(data).hexdigest()
        else:
            sin_fichero += 1

        manifest_sha = None
        checksum = str(c.get("checksum", "") or "")
        if checksum.startswith("sha256:"):
            manifest_sha = checksum[len("sha256:"):]

        coincide = sha_real is not None and manifest_sha is not None and sha_real == manifest_sha
        if coincide:
            coinciden += 1
        if sha_real is not None:
            con_huella += 1

        total_bytes += tam_bytes or 0
        total_filas += filas

        sha_mostrar = sha_real if sha_real else "sin huella"
        tam_mostrar = tamano_simple(tam_bytes) if tam_bytes is not None else "—"

        texto_busqueda = " ".join([cid, titulo, licencia, origen, "sintetico", "sintético"])

        filas_html.append(
            f'<tr data-dataset="{esc(cid)}" data-texto="{esc(texto_busqueda)}">'
            f'<th scope="row">{esc(titulo)}<span class="id-dato">{esc(cid)}</span></th>'
            f'<td class="num">{num_es(filas)}</td>'
            f'<td>{esc(licencia)}</td>'
            f'<td>{esc(proc)}</td>'
            f'<td class="num">{esc(tam_mostrar)}</td>'
            f'<td class="hash">{esc(sha_mostrar)}</td></tr>'
        )

        tarjetas_html.append(
            f'<li class="tarjeta-dato" data-dataset="{esc(cid)}" data-texto="{esc(texto_busqueda)}">'
            f'<h3 class="tarjeta-titulo">{esc(titulo)}</h3>'
            f'<p class="tarjeta-id mono">{esc(cid)}</p>'
            f'<dl class="tarjeta-campos">'
            f'<div class="campo"><dt>Licencia</dt><dd>{esc(licencia)}</dd></div>'
            f'<div class="campo"><dt>Procedencia</dt><dd>{esc(proc)}</dd></div>'
            f'<div class="campo"><dt>Filas</dt><dd>{num_es(filas)}</dd></div>'
            f'<div class="campo"><dt>Tamaño</dt><dd>{esc(tam_mostrar)}</dd></div>'
            f'<div class="campo"><dt>Huella SHA-256</dt><dd class="mono">{esc(sha_mostrar)}</dd></div>'
            f'</dl></li>'
        )

        datos.append({
            "id": cid,
            "titulo": titulo,
            "licencia": licencia,
            "origen": origen,
            "procedencia": proc,
            "filas": filas,
            "columnas": len(c.get("columnas", [])),
            "tamano_bytes": tam_bytes,
            "tamano": tam_mostrar,
            "sha256_fichero": sha_real,
            "sha256_manifiesto": manifest_sha,
            "coincide": coincide,
        })

    if coinciden == total and sin_fichero == 0:
        nota_huella = f"{coinciden} de {total} huellas coinciden con el manifiesto"
    else:
        partes = []
        if sin_fichero:
            partes.append(f"{sin_fichero} fichero(s) no encontrados")
        if coinciden != total:
            partes.append(f"{coinciden} de {total} huellas coinciden")
        nota_huella = "; ".join(partes) if partes else f"{coinciden} de {total}"

    total_val, total_uni = tamano(total_bytes) if total_bytes else ("0", "KB")

    with open(PLANTILLA, "r", encoding="utf-8") as f:
        plantilla = f.read()

    html_out = (plantilla
                .replace("__TOTAL_CONJUNTOS__", str(total))
                .replace("__TOTAL_FILAS__", num_es(total_filas))
                .replace("__TOTAL_BYTES__", total_val)
                .replace("__TOTAL_BYTES_UNIDAD__", total_uni)
                .replace("__NOTA_HUELLA__", nota_huella)
                .replace("__FILAS__", "\n".join(filas_html))
                .replace("__TARJETAS__", "\n".join(tarjetas_html)))

    with open(SALIDA_HTML, "w", encoding="utf-8") as f:
        f.write(html_out)

    with open(SALIDA_JSON, "w", encoding="utf-8") as f:
        json.dump({
            "total_conjuntos": total,
            "total_filas": total_filas,
            "total_bytes": total_bytes,
            "coinciden_sha256": coinciden,
            "sin_fichero": sin_fichero,
            "con_huella": con_huella,
            "datasets": datos,
        }, f, ensure_ascii=False, indent=2)

    print(f"total conjuntos: {total}")
    print(f"total filas: {total_filas}")
    print(f"total bytes: {total_bytes} ({total_val} {total_uni})")
    print(f"huellas coinciden: {coinciden}/{total}; sin fichero: {sin_fichero}")
    print("escrito:", SALIDA_HTML)


if __name__ == "__main__":
    main()
