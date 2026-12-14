import struct

TIPO = {0: "CON", 1: "NON", 2: "ACK", 3: "RST"}
CODIGO = {1: "GET", 2: "POST", 3: "PUT", 4: "DELETE"}


def construir_coap(tipo, codigo, mid, token, ruta):
    cabecera = struct.pack("!BBH", (1 << 6) | (tipo << 4) | len(token), codigo, mid)
    datos = cabecera + token
    opciones = b""
    anterior = 0
    for parte in ruta.split("/"):
        if not parte:
            continue
        delta = 11 - anterior          # Uri-Path es la opcion 11; despues, delta 0 entre opciones
        opciones += bytes([(delta << 4) | len(parte)]) + parte.encode("ascii")
        anterior = 11
    return datos + opciones


def parsear_coap(trama):
    version = trama[0] >> 6
    tipo = (trama[0] >> 4) & 0x03
    tkl = trama[0] & 0x0F
    codigo = trama[1]
    mid = struct.unpack_from("!H", trama, 2)[0]
    pos = 4
    token = trama[pos:pos + tkl]
    pos += tkl
    opciones, numero = [], 0
    while pos < len(trama):
        byte = trama[pos]
        pos += 1
        delta, largo = byte >> 4, byte & 0x0F
        if delta == 13:
            delta = 13 + trama[pos]
            pos += 1
        elif delta == 14:
            delta = 269 + struct.unpack_from("!H", trama, pos)[0]
            pos += 2
        numero += delta
        opciones.append((numero, trama[pos:pos + largo]))
        pos += largo
    return version, tipo, tkl, codigo, mid, token, opciones, pos


trama = construir_coap(tipo=0, codigo=1, mid=0x1234, token=b"\xaa\xbb", ruta="/sensor/temp")
version, tipo, tkl, codigo, mid, token, opciones, consumido = parsear_coap(trama)
ruta = "/".join(v.decode() for n, v in opciones if n == 11)
print(f"CoAP: {len(trama)} bytes | version {version} | tipo {TIPO[tipo]} | tkl {tkl}")
print(f"  codigo {codigo} ({CODIGO.get(codigo, 'otro')}) | message id 0x{mid:04x} | token {token.hex()}")
print(f"  opciones {[(n, v.decode()) for n, v in opciones]} | ruta /{ruta}")
print(f"  consumidos {consumido} de {len(trama)} bytes")
assert consumido == len(trama), "quedan bytes sin parsear"

mqtt = 1 + 1 + 2 + len("planta/sensor/17") + 4     # PUBLISH QoS 0 con carga de 4 bytes
print(f"\noverhead de cabecera: CoAP {len(trama)} bytes | PUBLISH MQTT {mqtt} bytes | payload LoRaWAN 51 bytes (caso peor; hasta 222)")
print(f"carga de 4 bytes: {'cabe' if 4 <= 51 else 'no cabe'} en LoRaWAN EU868")
