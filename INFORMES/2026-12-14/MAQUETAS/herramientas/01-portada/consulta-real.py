"""Ejecuta la consulta de la portada sobre el dataset real del portal.

Dataset: aprender/web/datos/datasets/precios-luz-2024.csv (2184 filas de datos)
Consulta: precic medio horario PVPC por mes, primer trimestre de 2024.
Salida: salida-consulta.txt junto a este script (resultado exacto, sin redondear a mano).
"""
import csv
import sqlite3
import pathlib

CSV = pathlib.Path(r"F:\Proyectos\ProyectoServidor\aprender\web\datos\datasets\precios-luz-2024.csv")
SALIDA = pathlib.Path(__file__).with_name("salida-consulta.txt")

SQL = """SELECT substr(fecha, 1, 7) AS mes,
       COUNT(*) AS horas,
       ROUND(AVG(precio_eur_mwh), 2) AS precio_medio_eur_mwh
FROM precios_luz_2024
WHERE fecha < '2024-04-01'
GROUP BY mes
ORDER BY mes"""

con = sqlite3.connect(":memory:")
con.execute("CREATE TABLE precios_luz_2024 (fecha TEXT, hora INTEGER, precio_eur_mwh REAL)")
with CSV.open(encoding="utf-8", newline="") as f:
    con.executemany(
        "INSERT INTO precios_luz_2024 VALUES (?, ?, ?)",
        [(r["fecha"], int(r["hora"]), float(r["precio_eur_mwh"])) for r in csv.DictReader(f)],
    )

filas = con.execute(SQL).fetchall()
n = con.execute("SELECT COUNT(*) FROM precios_luz_2024").fetchone()[0]
media = con.execute(
    "SELECT ROUND(AVG(precio_eur_mwh), 2) FROM precios_luz_2024 WHERE fecha < '2024-04-01'"
).fetchone()[0]

lineas = [
    f"Filas en precios-luz-2024.csv: {n} (2183 hasta el 31 de marzo; la última es la hora 0 del 1 de abril)",
    f"Media enero-marzo 2024 (2183 filas): {media} EUR/MWh",
    "",
    SQL,
    "",
]
lineas += [" | ".join([str(filas[0][0]), str(filas[0][1]), f"{filas[0][2]:.2f}"])]
lineas += [f"{m} | {h} | {p:.2f}" for m, h, p in filas[1:]]
SALIDA.write_text("\n".join(lineas) + "\n", encoding="utf-8")
print("\n".join(lineas))
