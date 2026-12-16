import duckdb

# El mismo inventario, ahora como tabla: un buscador (o un curioso) solo
# ve lo que esta bajo la raiz web y sin autenticacion. La consulta caza
# justo intersectando esas dos condiciones con los patrones sensibles.
con = duckdb.connect(":memory:")
con.execute("""
    CREATE TABLE inventario (
        ruta TEXT, bytes BIGINT, en_webroot BOOLEAN, con_auth BOOLEAN
    )
""")
con.executemany("INSERT INTO inventario VALUES (?, ?, ?, ?)", [
    ("index.html", 12000, True, False),
    ("assets/app.js", 84000, True, False),
    ("assets/.env", 340, True, False),
    (".git/config", 512, True, False),
    ("copia.sql", 204800, True, False),
    ("privado/memoria.pdf.bak", 99100, True, False),
    ("clave.key", 1700, True, True),
    ("secreto-fuera.sql", 5000, False, False),
])

# Hallazgo = servible sin clave Y con patron sensible a la vista.
fila = con.execute("""
    SELECT count(*) FROM inventario
    WHERE en_webroot AND NOT con_auth AND (
        ruta LIKE '%.env' OR ruta LIKE '.git/%' OR ruta LIKE '%/.git/%'
        OR ruta LIKE '%.sql' OR ruta LIKE '%.bak' OR ruta LIKE '%.key')
""").fetchone()[0]
print("hallazgos servibles sin autenticacion:", fila)

for ruta, nbytes in con.execute("""
    SELECT ruta, bytes FROM inventario
    WHERE en_webroot AND NOT con_auth AND (
        ruta LIKE '%.env' OR ruta LIKE '.git/%' OR ruta LIKE '%/.git/%')
    ORDER BY ruta
""").fetchall():
    print(f"  SECRETO  {ruta:24} {nbytes} bytes")
