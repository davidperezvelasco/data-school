# Cabeceras de seguridad que pone el proxy inverso, y comprobacion de
# las que trae un servidor propio ya levantado. Todo local: se compara
# un diccionario simulado, sin hacer ninguna peticion a la red.

# Valor de ejemplo, pensado para un sitio servido solo por HTTPS.
PROPIAS = {
    "strict-transport-security": "max-age=31536000; includeSubDomains",
    "x-content-type-options": "nosniff",
    "referrer-policy": "strict-origin-when-cross-origin",
    "content-security-policy": "default-src 'self'",
    "permissions-policy": "camera=(), microphone=(), geolocation=()",
}

# Lo que ha devuelto (simulado) un servidor recien instalado: solo dos.
RECIBIDAS = {
    "server": "nginx",
    "x-content-type-options": "nosniff",
    "content-security-policy": "default-src 'self'",
}

faltan = sorted(set(PROPIAS) - set(RECIBIDAS))
print("cabecera propia:", len(PROPIAS), "| recibidas del servidor:", len(RECIBIDAS))
print("faltan por poner:", faltan)
for nombre in faltan:
    print(f"  - {nombre}: {PROPIAS[nombre]}")
print("el servidor ya cumple:", not faltan)
