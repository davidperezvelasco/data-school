import re

# Auditoria de tu propio arbol: clasifica cada ruta simulada segun lo
# que revelaria si acabara servida por la web. No toca la red ni lee
# ningun disco: trabaja sobre la lista, como haria un inventario previo.

REGLAS = [
    (re.compile(r"(^|/)\.env$"), "SECRETO",
     "configuracion con credenciales: fuera de la raiz web"),
    (re.compile(r"(^|/)\.git(/|$)"), "SECRETO",
     "historial completo del repo (incluye secretos borrados)"),
    (re.compile(r"\.(sql|dump)$"), "SENSIBLE",
     "volcado de base de datos: datos y estructura"),
    (re.compile(r"\.(bak|old|orig|swp)$"), "SENSIBLE",
     "copia de trabajo olvidada junto al fichero bueno"),
    (re.compile(r"\.(key|pem|p12)$"), "SECRETO",
     "clave privada: rotarla es lo primero si se publico"),
]

rutas = [
    "index.html",
    "assets/app.js",
    "assets/.env",
    ".git/config",
    "copia-seguridad.sql",
    "informes/memoria.pdf.bak",
    "certificados-locales/clave.key",
    "foto-vacaciones.jpg",
    ".env.example",
]


def riesgo(ruta):
    """(nivel, motivo): PUBLICABLE si ninguna regla casa con la ruta."""
    for patron, nivel, motivo in REGLAS:
        if patron.search(ruta):
            return nivel, motivo
    return "PUBLICABLE", "sin patron sensible"


orden = {"SECRETO": 0, "SENSIBLE": 1, "PUBLICABLE": 2}
for ruta in sorted(rutas, key=lambda r: orden[riesgo(r)[0]]):
    nivel, motivo = riesgo(ruta)
    print(f"{nivel:10} {ruta:32} {motivo}")

hallazgos = sum(riesgo(r)[0] != "PUBLICABLE" for r in rutas)
print("rutas a mover o proteger:", hallazgos, "de", len(rutas))
