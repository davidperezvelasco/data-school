#!/usr/bin/env python3
"""Lakehouse local (P67): bronze -> silver -> gold con DuckDB.

Es el proyecto completo de la ficha P67. Cada capa lee de la anterior y comprueba recuentos:

    python lakehouse.py todo        # las cinco capas, en orden, con el cuadro de recuentos y la medición
    python lakehouse.py bronze      # solo la capa cruda (parquet)
    python lakehouse.py silver      # tipado y auditoría
    python lakehouse.py gold        # agregados
    python lakehouse.py recuentos   # cuadro entre capas
    python lakehouse.py medir       # EXPLAIN ANALYZE de una agregación
    python lakehouse.py limpiar     # borra lakehouse/ y deja el proyecto como recién descargado

Los datos de ejemplo son dos CSV sintéticos CC0-1.0 de `datos-ejemplo/`; no hace falta red.
"""
from __future__ import annotations

import argparse
import os
import re
import shutil
import sys
from pathlib import Path

import duckdb

RAIZ = Path(__file__).resolve().parent
LAKEHOUSE = RAIZ / "lakehouse"
DB = LAKEHOUSE / "lakehouse.duckdb"
SQL = RAIZ / "sql"
RESULTADOS = RAIZ / "resultados"


def exigir(condicion: bool, mensaje: str) -> None:
    """Aborta el paso con un mensaje legible; el runner devuelve 1 y no sigue con datos a medias."""
    if not condicion:
        raise RuntimeError(mensaje)


def conectar() -> duckdb.DuckDBPyConnection:
    # Paso 1 · Abre (o crea) la base DuckDB y prepara las carpetas del lakehouse
    # Por qué: un único fichero .duckdb guarda silver y gold; bronze son parquet independientes, así
    #          que la capa cruda se puede volver a leer con cualquier herramienta.
    # Salida esperada: "base: lakehouse/lakehouse.duckdb"
    # Si falla: ModuleNotFoundError de duckdb → `python -m pip install -r requirements.txt`.
    LAKEHOUSE.mkdir(parents=True, exist_ok=True)
    (LAKEHOUSE / "bronze").mkdir(parents=True, exist_ok=True)
    RESULTADOS.mkdir(parents=True, exist_ok=True)
    print(f"base: {DB.relative_to(RAIZ).as_posix()}")
    return duckdb.connect(str(DB))


def ejecutar_sql(con: duckdb.DuckDBPyConnection, fichero: str) -> None:
    """Ejecuta un fichero .sql entero: DuckDB admite varias sentencias separadas por punto y coma."""
    con.execute((SQL / fichero).read_text(encoding="utf-8"))


def paso_bronze(con: duckdb.DuckDBPyConnection) -> None:
    # Paso 2 · Carga bronze: los CSV entran como texto y salen a parquet, sin transformar
    # Por qué: si bronze adivina tipos, un cambio de formato en el origen se esconde y la capa cruda
    #          deja de ser una copia fiel del fichero.
    # Salida esperada: "bronze: ventas 180 filas · sensores 240 filas"
    # Si falla: FileNotFoundError → faltan los CSV de datos-ejemplo/ o no se ejecuta desde codigo/.
    ejecutar_sql(con, "01_bronze.sql")
    ventas, sensores = con.execute(
        "SELECT (SELECT count(*) FROM 'lakehouse/bronze/ventas.parquet'),"
        "       (SELECT count(*) FROM 'lakehouse/bronze/sensores.parquet')"
    ).fetchone()
    exigir((ventas, sensores) == (180, 240), f"bronze con recuentos inesperados: {ventas} y {sensores}")
    print(f"bronze: ventas {ventas} filas · sensores {sensores} filas")


def paso_silver(con: duckdb.DuckDBPyConnection) -> None:
    # Paso 3 · Tipa silver y audita las filas que no convierten
    # Por qué: primero se cuentan las filas malas y después se filtran; si no, un WHERE puede borrar
    #          filas sin que nadie lo note y los recuentos dejan de cuadrar con el origen.
    # Salida esperada: "silver: ventas 180 filas · sensores 240 filas · filas malas 0 y 0"
    # Si falla: Conversion Error → mira la vista silver.auditoria; el detalle está ahí, no en el error.
    ejecutar_sql(con, "02_silver.sql")
    malas = dict(con.execute("SELECT fuente, filas_malas FROM silver.auditoria").fetchall())
    ventas = con.execute("SELECT count(*) FROM silver.ventas").fetchone()[0]
    sensores = con.execute("SELECT count(*) FROM silver.sensores").fetchone()[0]
    exigir((ventas, sensores) == (180, 240), f"silver con recuentos inesperados: {ventas} y {sensores}")
    exigir(malas == {"ventas": 0, "sensores": 0}, f"hay filas que no convierten: {malas}")
    print(f"silver: ventas {ventas} filas · sensores {sensores} filas · filas malas {malas['ventas']} y {malas['sensores']}")


def paso_gold(con: duckdb.DuckDBPyConnection) -> None:
    # Paso 4 · Construye el gold: una tabla por pregunta, con su grano declarado
    # Por qué: gold no copia silver; agrega por tienda, por mes y por estado. Si tuviera el mismo número
    #          de filas que silver, no habría respondido ninguna pregunta.
    # Salida esperada: "gold: tiendas 3 · meses 6 · estados 3 · junio con 29 días"
    # Si falla: Binder Error → la capa silver no existe todavía; ejecuta antes el paso silver.
    ejecutar_sql(con, "03_gold.sql")
    tiendas = con.execute("SELECT count(*) FROM gold.ventas_por_tienda").fetchone()[0]
    meses = con.execute("SELECT count(*) FROM gold.ventas_por_mes").fetchone()[0]
    estados = con.execute("SELECT count(*) FROM gold.sensores_por_estado").fetchone()[0]
    dias_junio = con.execute(
        "SELECT dias FROM gold.ventas_por_mes WHERE mes = DATE '2026-06-01'"
    ).fetchone()[0]
    exigir((tiendas, meses, estados) == (3, 6, 3), f"gold con grupos inesperados: {tiendas}, {meses}, {estados}")
    exigir(dias_junio == 29, f"junio debería tener 29 días y tiene {dias_junio}")
    print(f"gold: tiendas {tiendas} · meses {meses} · estados {estados} · junio con {dias_junio} días")


def paso_recuentos(con: duckdb.DuckDBPyConnection) -> None:
    # Paso 5 · Cuadra los recuentos entre capas y las sumas de gold contra silver
    # Por qué: bronze y silver comparten recuento por fuente; gold tiene menos filas porque agrega, y
    #          lo que se compara son los grupos y las sumas. Un JOIN que duplica importes se ve aquí.
    # Salida esperada: "recuentos ventas: bronze 180 · silver 180 · gold 3 · unidades 14295=14295 ·
    #                   ingresos 192292.08=192292.08" y la línea equivalente de sensores.
    # Si falla: "no cuadra" con los dos números → vuelve a silver; hay filas perdidas o sumadas dos veces.
    ejecutar_sql(con, "04_recuentos.sql")
    filas = con.execute("SELECT * FROM gold.recuentos").fetchall()
    for fuente, bronze, silver, grupos, su, gu, si, gi in filas:
        print(
            f"recuentos {fuente}: bronze {bronze} · silver {silver} · gold {grupos}"
            + (f" · unidades {su}={gu} · ingresos {si}={gi}" if su is not None else "")
        )
        exigir(bronze == silver, f"{fuente}: bronze {bronze} != silver {silver}")
        if su is not None:
            exigir(su == gu, f"{fuente}: unidades de silver {su} != gold {gu}")
            exigir(si == gi, f"{fuente}: ingresos de silver {si} != gold {gi}")


def paso_medir(con: duckdb.DuckDBPyConnection) -> None:
    # Paso 6 · Mide una consulta con EXPLAIN ANALYZE y guarda el plan
    # Por qué: con 180 filas el tiempo es ruido; lo que se aprende es el plan (qué se escanea y dónde
    #          se agrupa). El plan se escribe a UTF-8 porque la consola cp1252 no dibuja sus cajas.
    # Salida esperada: "medicion: plan en resultados/plan.txt · operadores TABLE_SCAN, HASH_GROUP_BY ·
    #                   total 0.0… s"
    # Si falla: UnicodeEncodeError al imprimir el plan → no se imprime, se guarda en el fichero.
    plan = con.execute(
        "EXPLAIN ANALYZE SELECT tienda, sum(ingresos) FROM silver.ventas GROUP BY tienda"
    ).fetchall()[0][1]
    (RESULTADOS / "plan.txt").write_text(plan, encoding="utf-8")
    operadores = [nombre for nombre in ("TABLE_SCAN", "HASH_GROUP_BY") if nombre in plan]
    coincidencia = re.search(r"Total Time:\s*([0-9.]+)s", plan)
    total = coincidencia.group(1) if coincidencia else "?"
    exigir("HASH_GROUP_BY" in plan, "el plan no muestra la agrupación esperada")
    print(
        "medicion: plan en resultados/plan.txt · operadores "
        + ", ".join(operadores)
        + f" · total {total} s"
    )


def limpiar() -> None:
    # Paso 7 · Deja el proyecto como recién descargado: borra la base y los parquet generados
    # Por qué: el ZIP no lleva datos derivados; el lakehouse se reconstruye con `python lakehouse.py todo`.
    # Salida esperada: "limpiar: lakehouse/ borrado"
    # Si falla: PermissionError → cierra la base (algún proceso la tiene abierta) y reintenta.
    shutil.rmtree(LAKEHOUSE, ignore_errors=True)
    print("limpiar: lakehouse/ borrado")


PASOS = {
    "bronze": paso_bronze,
    "silver": paso_silver,
    "gold": paso_gold,
    "recuentos": paso_recuentos,
    "medir": paso_medir,
}


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Lakehouse local bronze/silver/gold con DuckDB (P67)")
    parser.add_argument("capa", choices=["todo", *PASOS, "limpiar"], help="capa o acción a ejecutar")
    args = parser.parse_args(argv)

    # Las rutas de los .sql son relativas a la carpeta codigo/: se fija el directorio de trabajo.
    os.chdir(RAIZ)
    if args.capa == "limpiar":
        limpiar()
        return 0

    con = conectar()
    try:
        if args.capa == "todo":
            for paso in PASOS.values():
                paso(con)
        else:
            PASOS[args.capa](con)
    except Exception as exc:  # se informa y se devuelve 1; no se sigue con una capa a medias
        print(f"FALLO: {exc}")
        return 1
    finally:
        con.close()
    return 0


if __name__ == "__main__":
    sys.exit(main())
