# Validador de un plan de publicacion: decide, servicio a servicio,
# si puede salir a Internet, si debe llegar solo por VPN o si no debe
# publicarse nunca. Nunca publico = base de datos, paneles de admin
# y el socket de Docker, con independencia de que lleven TLS.

NUNCA_PUBLICOS = {"base-datos", "admin", "docker-socket"}


def veredicto(s):
    """Devuelve (decision, motivo) para un servicio del plan."""
    if s["tipo"] in NUNCA_PUBLICOS:
        return "NO PUBLICAR", f"{s['nombre']}: un {s['tipo']} no se publica nunca"
    if not s["publico"]:
        return "SOLO LAN/VPN", f"{s['nombre']}: queda dentro, sin puerto abierto"
    if s["tipo"] == "admin-o-interno":
        return "SOLO LAN/VPN", f"{s['nombre']}: detras de VPN, con 2FA si la tiene"
    if not s["tls"]:
        return "NO PUBLICAR", f"{s['nombre']}: publico sin TLS deja el trafico legible"
    return "PUBLICAR", f"{s['nombre']}: tras proxy inverso con TLS y cabeceras"


plan = [
    {"nombre": "web-publica", "tipo": "web", "publico": True, "tls": True},
    {"nombre": "fotos-privadas", "tipo": "web", "publico": False, "tls": False},
    {"nombre": "panel-proxy", "tipo": "admin-o-interno", "publico": True, "tls": True},
    {"nombre": "postgres", "tipo": "base-datos", "publico": True, "tls": True},
    {"nombre": "socket-docker", "tipo": "docker-socket", "publico": False, "tls": False},
    {"nombre": "blog-viejo-http", "tipo": "web", "publico": True, "tls": False},
]

publicados = 0
for servicio in plan:
    decision, motivo = veredicto(servicio)
    publicados += decision == "PUBLICAR"
    print(f"{decision:12} {motivo}")
print("servicios que saldrian a Internet:", publicados, "de", len(plan))
