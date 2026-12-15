# -*- coding: utf-8 -*-
"""Construye 09-datasets.html a partir del manifiesto de datasets del producto.

Lee F:/Proyectos/ProyectoServidor/aprender/web/datos/datasets.json (manifiesto
de 23 conjuntos), recalcula el tamaño en bytes y el SHA-256 de cada CSV real,
compara la huella con la del manifiesto y vuelca la plantilla. Además extrae las
primeras 5 filas de cada CSV y el diccionario (columnas del manifiesto) para las
acciones «Ver datos» y «Verificar archivo». No inventa ninguna cifra.
"""
import csv
import hashlib
import html
import json
import os

MANIFIESTO = "F:/Proyectos/ProyectoServidor/aprender/web/datos/datasets.json"
CSV_DIR = "F:/Proyectos/ProyectoServidor/aprender/web/datos/datasets"
MAQ = "F:/Proyectos/data-school/INFORMES/2026-12-14/MAQUETAS"
PLANTILLA = os.path.join(MAQ, "herramientas", "09-datasets", "plantilla.html")
SALIDA_HTML = os.path.join(MAQ, "09-datasets.html")
SALIDA_JSON = os.path.join(MAQ, "herramientas", "09-datasets", "datasets-datos.json")

MAX_COLS_PREVIEW = 8
MAX_FILAS_PREVIEW = 5


def num_es(n):
    return f"{int(n):,}".replace(",", ".")


def tamano_kib(n_bytes):
    """Tamaño binario en KiB (divisor 1024), con coma decimal."""
    kib = n_bytes / 1024.0
    if kib >= 100:
        return f"{round(kib)}", "KiB"
    return f"{kib:.1f}".replace(".", ","), "KiB"


def esc(t):
    return html.escape(str(t), quote=True)


def leer_preview(ruta_csv):
    """Devuelve (cabecera, filas) con las primeras filas del CSV."""
    try:
        with open(ruta_csv, newline="", encoding="utf-8") as f:
            reader = csv.reader(f)
            cabecera = next(reader, [])
            filas = []
            for i, fila in enumerate(reader):
                if i >= MAX_FILAS_PREVIEW:
                    break
                filas.append(fila)
        return cabecera, filas
    except Exception:
        return [], []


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

    for c in conjuntos:
        cid = c["id"]
        titulo = c["titulo"]
        filas = int(c.get("filas", 0))
        columnas = c.get("columnas", [])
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

        total_bytes += tam_bytes or 0
        total_filas += filas

        kib_val, kib_uni = tamano_kib(tam_bytes) if tam_bytes is not None else ("—", "KiB")
        bytes_exacto = num_es(tam_bytes) if tam_bytes is not None else "—"
        sha_mostrar = sha_real if sha_real else "sin huella"

        cabecera, prev = leer_preview(ruta_csv) if os.path.exists(ruta_csv) else ([], [])

        # Diccionario: columnas del manifiesto (nombre, tipo, unidad)
        dicc = []
        for col in columnas:
            nombre = col.get("nombre", "")
            tipo = col.get("tipo", "")
            unidad = col.get("unidad", "")
            dicc.append({"nombre": nombre, "tipo": tipo, "unidad": unidad})

        # Vista previa: cabecera + 5 filas, hasta MAX_COLS_PREVIEW columnas
        n_cols = len(cabecera)
        cols_mostradas = min(n_cols, MAX_COLS_PREVIEW)
        extra = n_cols - cols_mostradas
        cab_prev = cabecera[:cols_mostradas]
        if extra > 0:
            cab_prev.append("…")

        def celda_preview(cel):
            return esc(cel) if cel is not None else ""

        filas_prev = []
        for fila in prev:
            celdas = [celda_preview(fila[i]) if i < len(fila) else "" for i in range(cols_mostradas)]
            if extra > 0:
                celdas.append("…")
            filas_prev.append(celdas)

        preview_html = ""
        if cabecera:
            ths = "".join(f'<th scope="col">{esc(h)}</th>' for h in cab_prev)
            trs = "".join(
                '<tr>' + "".join(f'<td>{v}</td>' for v in fila) + '</tr>'
                for fila in filas_prev
            )
            nota_cols = (f'<p class="preview-nota">Se muestran las {cols_mostradas} primeras columnas de {n_cols}; el diccionario las lista todas.</p>'
                         if extra > 0 else '')
            preview_html = (
                f'<table class="preview"><thead><tr>{ths}</tr></thead><tbody>{trs}</tbody></table>{nota_cols}'
            )

        dicc_html = '<ul class="diccionario">' + "".join(
            f'<li><code>{esc(d["nombre"])}</code> — {esc(d["tipo"])}'
            + (f' ({esc(d["unidad"])})' if d["unidad"] else '') + '</li>'
            for d in dicc
        ) + '</ul>'

        # Bloque de acciones común a fila de tabla y a tarjeta
        acciones = (
            f'<details class="ver-datos"><summary>Ver datos</summary>'
            f'{preview_html}<h4>Diccionario</h4>{dicc_html}</details>'
            f'<a class="accion-sql" href="#/datasets?id={esc(cid)}&amp;vista=sql">Consultar en SQL</a>'
            f'<details class="verificar"><summary>Verificar archivo</summary>'
            f'<dl class="verif-campos">'
            f'<div><dt>Tamaño</dt><dd>{esc(kib_val)} {esc(kib_uni)} ({esc(bytes_exacto)} bytes)</dd></div>'
            f'<div><dt>Huella SHA-256</dt><dd class="mono"><code id="huella-{esc(cid)}">{esc(sha_mostrar)}</code></dd></div>'
            f'</dl>'
            f'<button type="button" class="copiar-huella" data-huella-id="huella-{esc(cid)}" data-huella="{esc(sha_mostrar)}">Copiar huella</button>'
            f'</details>'
        )

        texto_busqueda = " ".join([cid, titulo, "sintetico", "sintético", "CC0-1.0"])

        filas_html.append(
            f'<tr data-dataset="{esc(cid)}" data-texto="{esc(texto_busqueda)}">'
            f'<th scope="row">{esc(titulo)}<span class="id-dato">{esc(cid)}</span></th>'
            f'<td class="num">{num_es(filas)}</td>'
            f'<td class="num">{esc(kib_val)} {esc(kib_uni)}</td>'
            f'<td class="celda-acciones">{acciones}</td></tr>'
        )

        tarjetas_html.append(
            f'<li class="tarjeta-dato" data-dataset="{esc(cid)}" data-texto="{esc(texto_busqueda)}">'
            f'<h3 class="tarjeta-titulo">{esc(titulo)}</h3>'
            f'<p class="tarjeta-id mono">{esc(cid)}</p>'
            f'<dl class="tarjeta-campos">'
            f'<div class="campo"><dt>Filas</dt><dd>{num_es(filas)}</dd></div>'
            f'<div class="campo"><dt>Tamaño</dt><dd>{esc(kib_val)} {esc(kib_uni)}</dd></div>'
            f'</dl>'
            f'<div class="tarjeta-acciones">{acciones}</div>'
            f'</li>'
        )

        datos.append({
            "id": cid,
            "titulo": titulo,
            "filas": filas,
            "n_columnas": len(columnas),
            "tamano_bytes": tam_bytes,
            "tamano_kib": f"{kib_val} {kib_uni}",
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

    total_kib, total_kib_uni = tamano_kib(total_bytes) if total_bytes else ("0", "KiB")

    with open(PLANTILLA, "r", encoding="utf-8") as f:
        plantilla = f.read()

    html_out = (plantilla
                .replace("__TOTAL_CONJUNTOS__", str(total))
                .replace("__TOTAL_FILAS__", num_es(total_filas))
                .replace("__TOTAL_KIB__", total_kib)
                .replace("__TOTAL_KIB_UNIDAD__", total_kib_uni)
                .replace("__TOTAL_BYTES__", num_es(total_bytes))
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
            "total_kib": f"{total_kib} {total_kib_uni}",
            "coinciden_sha256": coinciden,
            "sin_fichero": sin_fichero,
            "datasets": datos,
        }, f, ensure_ascii=False, indent=2)

    print(f"total conjuntos: {total}")
    print(f"total filas: {total_filas}")
    print(f"total bytes: {total_bytes} ({total_kib} {total_kib_uni})")
    print(f"huellas coinciden: {coinciden}/{total}; sin fichero: {sin_fichero}")
    print("escrito:", SALIDA_HTML, os.path.getsize(SALIDA_HTML), "bytes")


if __name__ == "__main__":
    main()
