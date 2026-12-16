import ipaddress

# Cortafuegos de juguete: reglas ORDENADAS, la primera que casa decide.
# Es el mismo contrato que usa casi todo cortafuegos real, y por eso el
# orden importa tanto como el contenido de cada regla.
INTERNET = ipaddress.ip_network("0.0.0.0/0")
LAN = ipaddress.ip_network("192.168.1.0/24")
VPN = ipaddress.ip_network("10.8.0.0/24")

REGLAS = [
    # (origen, destino, puerto, accion)  -- puerto None = cualquiera
    (INTERNET, LAN, 5432, "DENEGAR"),   # la base de datos nunca desde Internet
    (VPN, LAN, 443, "PERMITIR"),        # panel solo entrando por la VPN
    (LAN, LAN, None, "PERMITIR"),       # dentro de casa, trafico local
]


def decide(origen, destino, puerto):
    """Devuelve PERMITIR/DENEGAR para un paquete simulado (origen, destino, puerto)."""
    o, d = ipaddress.ip_address(origen), ipaddress.ip_address(destino)
    for red_o, red_d, p, accion in REGLAS:
        if o in red_o and d in red_d and (p is None or p == puerto):
            return accion
    return "DENEGAR"   # cierre implicito: lo no permitido queda fuera


casos = [
    ("8.8.8.8", "192.168.1.10", 5432, "Internet -> base de datos"),
    ("10.8.0.7", "192.168.1.10", 443, "VPN -> panel web"),
    ("10.8.0.7", "192.168.1.10", 5432, "VPN -> base de datos"),
    ("192.168.1.30", "192.168.1.10", 8080, "LAN -> servicio interno"),
    ("8.8.8.8", "192.168.1.10", 443, "Internet -> panel sin VPN"),
]
for origen, destino, puerto, etiqueta in casos:
    print(f"{etiqueta:34} {origen:>15} -> {destino:<15}:{puerto:<5} {decide(origen, destino, puerto)}")
