# Ofertas que nombran cada plataforma en tu ciudad (ejemplo escrito a mano).
ofertas = {"AWS": 23, "Azure": 31, "Databricks": 12, "GCP": 4, "Snowflake": 2}

for plataforma, n in ofertas.items():
    # 10 es el umbral de la ficha: por debajo, todavia no es tu certificacion.
    decision = "candidata" if n >= 10 else "todavia no"
    print(plataforma, n, "ofertas ->", decision)