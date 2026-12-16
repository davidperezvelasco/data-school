import ipaddress

# Rangos que conviene distinguir antes de abrir (o no abrir) un puerto.
# Se escriben a mano, por si acaso: `ipaddress` cambia el detalle de
# is_private/is_global entre versiones de Python y aqui manda la tabla.
PRIVADAS = [ipaddress.ip_network(c) for c in
            ("10.0.0.0/8", "172.16.0.0/12", "192.168.0.0/16")]          # RFC 1918
CGNAT = ipaddress.ip_network("100.64.0.0/10")                          # RFC 6598
LOOPBACK = ipaddress.ip_network("127.0.0.0/8")
ENLACE = ipaddress.ip_network("169.254.0.0/16")                        # link-local
DOCUMENTACION = [ipaddress.ip_network(c) for c in
                 ("192.0.2.0/24", "198.51.100.0/24", "203.0.113.0/24")]  # RFC 5737


def clasifica(ip):
    """Etiqueta una direccion IPv4 segun el rango al que pertenece."""
    dir_ = ipaddress.ip_address(ip)
    if dir_ in LOOPBACK:
        return "loopback (solo esta maquina)"
    if any(dir_ in red for red in PRIVADAS):
        return "privada RFC 1918 (solo tu red local/VPN)"
    if dir_ in CGNAT:
        return "CGNAT 100.64/10 (compartida por el operador)"
    if dir_ in ENLACE:
        return "link-local 169.254/16 (sin DHCP, mismo enlace)"
    if any(dir_ in red for red in DOCUMENTACION):
        return "documentacion RFC 5737 (no enrutable, para ejemplos)"
    return "publica (enrutable en Internet)"


for ip in ("192.168.1.20", "10.8.0.7", "172.16.5.4", "100.64.3.9",
           "8.8.8.8", "127.0.0.1", "169.254.1.1", "198.51.100.7"):
    print(f"{ip:>15}  {clasifica(ip)}")

# Hosts utiles de una red IPv4: el total menos red y broadcast.
for prefijo in (24, 26, 30):
    utiles = 2 ** (32 - prefijo) - 2
    print(f"/{prefijo}: {2 ** (32 - prefijo)} direcciones, {utiles} hosts utiles")
