#!/usr/bin/env python3
"""Puerta del proyecto P67 (lakehouse local bronze/silver/gold con DuckDB).

Reconstruye el lakehouse desde cero con los datos de ejemplo, ejecuta las cinco capas y comprueba el
resultado de verdad: recuentos, tipos, grupos, totales y plan de una consulta. No usa red.

Uso:
    python verificar.py      # 0 si todo cuadra; 1 si algo falla

La salida real de una ejecución está en resultados/ejemplo-salida.txt.
"""
from __future__ import annotations

import os
import sys
from decimal import Decimal
from pathlib import Path

import lakehouse

fallos: list[str] = []
comprobaciones = 0


def ok(condicion: bool, mensaje: str) -> bool:
    global comprobaciones
    comprobaciones += 1
    print(("OK    " if condicion else "FALLO ") + mensaje)
    if not condicion:
        fallos.append(mensaje)
    return condicion


def contar_csv(ruta: Path) -> int:
    """Cuenta filas de un CSV sin dependencias: cabecera fuera y líneas no vacías."""
    lineas = [linea for linea in ruta.read_text(encoding="utf-8").splitlines() if linea.strip()]
    return max(0, len(lineas) - 1)


def main() -> int:
    print("== Puerta del proyecto P67 · lakehouse local con DuckDB ==")
    os.chdir(lakehouse.RAIZ)

    # Paso 1 · Comprueba los datos de ejemplo antes de construir nada
    # Por qué: si el origen no tiene las filas que dice el README, cualquier recuento posterior es ruido.
    # Salida esperada: "datos-ejemplo: ventas 180 filas · sensores 240 filas"
    # Si falla: FileNotFoundError → faltan los CSV de datos-ejemplo/; el ZIP los trae.
    ventas_csv = contar_csv(lakehouse.RAIZ / "datos-ejemplo" / "ventas-mensuales.csv")
    sensores_csv = contar_csv(lakehouse.RAIZ / "datos-ejemplo" / "sensores-planta.csv")
    ok((ventas_csv, sensores_csv) == (180, 240),
       f"datos-ejemplo: ventas {ventas_csv} filas · sensores {sensores_csv} filas")

    # Paso 2 · Limpia y reconstruye el lakehouse desde cero
    # Por qué: la puerta no valida restos de una ejecución anterior; si no se limpia, un bronze viejo
    #          puede hacer pasar la comprobación sin haber cargado nada.
    # Salida esperada: las líneas de base, bronze, silver, gold, recuentos y medición del runner.
    # Si falla: el error del runner (por ejemplo, falta duckdb) se convierte en un FALLO más abajo.
    try:
        lakehouse.limpiar()
        con = lakehouse.conectar()
        lakehouse.paso_bronze(con)
        lakehouse.paso_silver(con)
        lakehouse.paso_gold(con)
        lakehouse.paso_recuentos(con)
        lakehouse.paso_medir(con)
        construido = True
    except Exception as exc:  # se informa como comprobación, no como traza
        ok(False, f"el lakehouse no se construye: {exc}")
        construido = False
        con = None

    if construido and con is not None:
        # Paso 3 · Comprueba las capas con consultas independientes a las del runner
        # Por qué: el runner ya verificó mientras construía; la puerta vuelve a preguntar a la base para
        #          no depender de que el runner no se equivoque.
        # Salida esperada: recuentos 180/240, gold 3/6/3 y tipos VARCHAR en bronze.
        # Si falla: alguna capa no tiene las filas o los tipos prometidos.
        bronze = dict(con.execute(
            "SELECT 'ventas', count(*) FROM 'lakehouse/bronze/ventas.parquet'"
            " UNION ALL SELECT 'sensores', count(*) FROM 'lakehouse/bronze/sensores.parquet'"
        ).fetchall())
        ok(bronze == {"ventas": 180, "sensores": 240}, f"bronze: {bronze}")

        tipos_bronze = [fila[1] for fila in con.execute(
            "DESCRIBE SELECT * FROM 'lakehouse/bronze/ventas.parquet'"
        ).fetchall()]
        ok(all(tipo == "VARCHAR" for tipo in tipos_bronze),
           f"bronze guarda todas las columnas como texto: {tipos_bronze}")

        silver = dict(con.execute(
            "SELECT 'ventas', count(*) FROM silver.ventas"
            " UNION ALL SELECT 'sensores', count(*) FROM silver.sensores"
        ).fetchall())
        ok(silver == {"ventas": 180, "sensores": 240}, f"silver: {silver}")

        malas = dict(con.execute("SELECT fuente, filas_malas FROM silver.auditoria").fetchall())
        ok(malas == {"ventas": 0, "sensores": 0}, f"auditoría de tipos: {malas}")

        grupos = con.execute(
            "SELECT (SELECT count(*) FROM gold.ventas_por_tienda),"
            "       (SELECT count(*) FROM gold.ventas_por_mes),"
            "       (SELECT count(*) FROM gold.sensores_por_estado)"
        ).fetchone()
        ok(grupos == (3, 6, 3), f"gold: tiendas/meses/estados {grupos}")

        dias_junio = con.execute(
            "SELECT dias FROM gold.ventas_por_mes WHERE mes = DATE '2026-06-01'"
        ).fetchone()[0]
        ok(dias_junio == 29, f"gold: junio tiene {dias_junio} días (debe ser 29, mes incompleto)")

        totales = con.execute(
            "SELECT (SELECT sum(unidades) FROM silver.ventas),"
            "       (SELECT sum(unidades) FROM gold.ventas_por_tienda),"
            "       (SELECT sum(ingresos) FROM silver.ventas),"
            "       (SELECT sum(ingresos) FROM gold.ventas_por_tienda)"
        ).fetchone()
        ok(totales[0] == totales[1] == 14295 and totales[2] == totales[3] == Decimal("192292.08"),
           f"sumas silver=gold: {totales[0]}={totales[1]} unidades y {totales[2]}={totales[3]} EUR")

        centro = con.execute(
            "SELECT unidades, ingresos FROM gold.ventas_por_tienda WHERE tienda = 'centro'"
        ).fetchone()
        ok(centro == (4892, Decimal("65279.56")), f"gold: centro {centro}")

        averia = con.execute(
            "SELECT horas, temperatura_media FROM gold.sensores_por_estado WHERE estado = 'averia'"
        ).fetchone()
        ok(averia[0] == 18 and abs(float(averia[1]) - 91.15) < 1e-9, f"gold: avería {averia}")

        # Paso 4 · Comprueba que el cuadro de recuentos es estable al repetirlo
        # Por qué: un lakehouse que cambia de recuento entre dos lecturas no es reproducible.
        # Salida esperada: la misma tabla de recuentos las dos veces.
        # Si falla: alguna capa se está reconstruyendo con estado de la ejecución anterior.
        lakehouse.paso_recuentos(con)
        repetido = con.execute(
            "SELECT fuente, bronze, silver, grupos_gold FROM gold.recuentos ORDER BY fuente"
        ).fetchall()
        esperado = [("sensores", 240, 240, 3), ("ventas", 180, 180, 3)]
        ok(repetido == esperado, f"recuentos reproducibles: {repetido}")

        # Paso 5 · Comprueba el plan de la consulta medida
        # Por qué: el criterio de la ficha pide medir con plan, no una cifra suelta de tiempo.
        # Salida esperada: resultados/plan.txt con TABLE_SCAN y HASH_GROUP_BY.
        # Si falla: plan.txt no existe → el paso medir no llegó a ejecutarse.
        plan = (lakehouse.RESULTADOS / "plan.txt")
        texto_plan = plan.read_text(encoding="utf-8") if plan.exists() else ""
        ok("TABLE_SCAN" in texto_plan and "HASH_GROUP_BY" in texto_plan,
           "plan.txt contiene TABLE_SCAN y HASH_GROUP_BY")

        con.close()

    # Paso 6 · Comprueba que el código es offline y que no hay secretos en la entrega
    # Por qué: la puerta se ejecuta sin red y el ZIP se comparte; una URL de API o un token escondido
    #          rompería esa promesa.
    # Salida esperada: "código offline, sin claves" y "no hay enlaces de red".
    # Si falla: aparece un http(s) en el código o un patrón de token → quítalo antes de empaquetar.
    fuentes = [lakehouse.RAIZ / "lakehouse.py", *sorted((lakehouse.RAIZ / "sql").glob("*.sql"))]
    textos = "\n".join(ruta.read_text(encoding="utf-8") for ruta in fuentes)
    ok("http://" not in textos and "https://" not in textos, "el código no hace peticiones de red")
    ok(not any(patron in textos for patron in ("ghp_", "github_pat_", "Authorization:")),
       "el código no contiene claves ni cabeceras de autorización")

    print(f"\ncomprobaciones: {comprobaciones}")
    if fallos:
        print(f"RESULTADO: ROJO — {len(fallos)} comprobación(es) sin cumplir")
        return 1
    print("RESULTADO: VERDE — todas las comprobaciones pasan")
    return 0


if __name__ == "__main__":
    sys.exit(main())
