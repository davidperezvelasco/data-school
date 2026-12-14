"""Cifras publicables de Data School, calculadas desde los ficheros.

Uso:  python -I tools/cifras.py [ruta-del-producto] > INFORMES/2026-12-14/CIFRAS.md

Compara el archivo (este repositorio) con el producto que lo publica (Muestra,
carpeta `aprender`). Toda cifra que se publique en la demo o en el portfolio
debe salir de aqui; si no sale, no se publica.
"""
import json
import pathlib
import re
import sys

ARCHIVO = pathlib.Path(__file__).resolve().parent.parent
PRODUCTO = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else r"F:\Proyectos\ProyectoServidor\aprender")


def conceptos(raiz):
    return {p.stem for p in raiz.glob("f[0-9][0-9]/*.md")}


def evidencias():
    carpeta = ARCHIVO / "conceptos" / "verificacion"
    return {re.sub(r"--\d+\..*$", "", p.name) for p in carpeta.glob("*--*.*")}


def conjuntos(ruta):
    return [c["id"] for c in json.loads(ruta.read_text(encoding="utf-8"))["conjuntos"]]


def lista(ids):
    return ", ".join(f"`{i}`" for i in sorted(ids)) or "ninguno"


arch = conceptos(ARCHIVO / "conceptos")
prod = conceptos(PRODUCTO / "contenido")
ev = evidencias()
sin_ev_arch = arch - ev
sin_ev_prod = prod - ev

lote1 = conjuntos(ARCHIVO / "datasets" / "datasets.json")
lote2 = conjuntos(ARCHIVO / "datasets" / "datasets-nuevos-2026-11-05.json")
csv_arch = sorted(p.stem for p in (ARCHIVO / "datasets" / "csv").glob("*.csv"))
web = conjuntos(PRODUCTO / "web" / "datos" / "datasets.json")
zips = list((PRODUCTO / "recursos").rglob("*.zip"))

print("# Cifras reconciliadas de Data School\n")
print("Generado por `tools/cifras.py`. Cada cifra sale de un recuento de ficheros.\n")
print("## Conceptos\n")
print("| Medida | Valor |\n|---|---|")
print(f"| Conceptos en el archivo (`conceptos/f00..f12`) | {len(arch)} |")
print(f"| Conceptos en el producto (`aprender/contenido`) | {len(prod)} |")
print(f"| Con evidencia ejecutada, en el archivo | {len(arch & ev)} |")
print(f"| Con evidencia ejecutada, en el producto | {len(prod & ev)} |")
print(f"\n- Solo en el archivo (sin llevar al producto): {lista(arch - prod)}")
print(f"- Solo en el producto: {lista(prod - arch)}")
print(f"- Sin evidencia ejecutada: {lista(sin_ev_arch)}")
print(f"- De esos, presentes en el producto: {lista(sin_ev_prod)}")
print("\n## Datasets\n")
print("| Medida | Valor |\n|---|---|")
print(f"| Lote original del archivo | {len(lote1)} |")
print(f"| Lote nuevo del archivo | {len(lote2)} |")
print(f"| CSV en el archivo | {len(csv_arch)} |")
print(f"| Conjuntos que sirve el producto | {len(web)} |")
print(f"\n- En el producto y no en el archivo: {lista(set(web) - set(csv_arch))}")
print(f"- En el archivo y no en el producto: {lista(set(csv_arch) - set(web))}")
print("\n## Paquetes\n")
print(f"- ZIP de proyectos en el producto: {len(zips)}")
