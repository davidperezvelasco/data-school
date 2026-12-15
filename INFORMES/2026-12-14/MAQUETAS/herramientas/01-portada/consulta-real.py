"""Ejecuta la consulta de la portada sobre el dataset real del portal, con DuckDB.

Dataset: aprender/web/datos/datasets/precios-luz-2024.csv (2184 observaciones horarias).
Motor: DuckDB 1.5.6. `fecha` se tipa como DATE y el total sale de GROUPING SETS.
Salida: salida-consulta.txt junto a este script (resultado exacto, sin redondear a mano).
"""
import pathlib
import duckdb

CSV = pathlib.Path(r"F:\Proyectos\ProyectoServidor\aprender\web\datos\datasets\precios-luz-2024.csv")
SALIDA = pathlib.Path(__file__).with_name("salida-consulta.txt")

SQL = """SELECT strftime(fecha, '%Y-%m') AS mes,
       COUNT(*) AS horas,
       ROUND(AVG(precio_eur_mwh), 2) AS precio_medio
FROM precios_luz_2024
WHERE fecha < DATE '2024-04-01'
GROUP BY GROUPING SETS ((mes), ())
ORDER BY mes NULLS LAST"""

con = duckdb.connect()
con.execute(
    "CREATE TABLE precios_luz_2024 AS "
    "SELECT CAST(fecha AS DATE) AS fecha, CAST(hora AS INTEGER) AS hora, "
    "CAST(precio_eur_mwh AS DOUBLE) AS precio_eur_mwh "
    f"FROM read_csv_auto('{CSV.as_posix()}')"
)

filas = con.execute(SQL).fetchall()
total = con.execute("SELECT COUNT(*) FROM precios_luz_2024").fetchone()[0]
media_trimestre = con.execute(
    "SELECT ROUND(AVG(precio_eur_mwh), 2) FROM precios_luz_2024 WHERE fecha < DATE '2024-04-01'"
).fetchone()[0]
media_2184 = con.execute(
    "SELECT ROUND(AVG(precio_eur_mwh), 2) FROM precios_luz_2024"
).fetchone()[0]
motor = duckdb.__version__

lineas = [
    f"Motor: DuckDB {motor}",
    f"Filas en precios-luz-2024.csv: {total} (2183 hasta el 31 de marzo; la última es la hora 0 del 1 de abril)",
    f"Media enero-marzo 2024 (2183 horas): {media_trimestre} EUR/MWh",
    f"Media con las 2184 observaciones (incluye la hora 0 del 1 de abril): {media_2184} EUR/MWh",
    "",
    SQL,
    "",
]
for mes, horas, precio in filas:
    rotulo = "Total (trimestre)" if mes is None else mes
    lineas.append(f"{rotulo} | {horas} | {precio:.2f}")

SALIDA.write_text("\n".join(lineas) + "\n", encoding="utf-8")
print("\n".join(lineas))
