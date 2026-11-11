import struct


def varint(valor):
    """Codifica un entero como variable byte integer (MQTT 3.1.1 y 5.0)."""
    salida = bytearray()
    while True:
        byte = valor % 128
        valor //= 128
        if valor > 0:
            byte |= 0x80
        salida.append(byte)
        if valor == 0:
            return bytes(salida)


def leer_varint(datos, pos):
    valor, multiplicador = 0, 1
    while True:
        byte = datos[pos]
        pos += 1
        valor += (byte & 0x7F) * multiplicador
        if not byte & 0x80:
            return valor, pos
        multiplicador *= 128


def construir_connect(client_id, keepalive=30, clean_session=True):
    banderas = 0x02 if clean_session else 0x00
    variable = struct.pack("!H", 4) + b"MQTT" + struct.pack("!BBH", 4, banderas, keepalive)
    carga = struct.pack("!H", len(client_id)) + client_id.encode("ascii")
    cuerpo = variable + carga
    return b"\x10" + varint(len(cuerpo)) + cuerpo


def parsear_connect(paquete):
    tipo = paquete[0] >> 4
    flags = paquete[0] & 0x0F
    largo, pos = leer_varint(paquete, 1)
    nombre_len = struct.unpack_from("!H", paquete, pos)[0]
    pos += 2
    nombre = paquete[pos:pos + nombre_len].decode("ascii")
    pos += nombre_len
    nivel, banderas, keepalive = struct.unpack_from("!BBH", paquete, pos)
    pos += 4
    id_len = struct.unpack_from("!H", paquete, pos)[0]
    pos += 2
    client_id = paquete[pos:pos + id_len].decode("ascii")
    pos += id_len
    return tipo, flags, largo, nombre, nivel, banderas, keepalive, client_id, pos


paquete = construir_connect("sensor-17", keepalive=30)
tipo, flags, largo, nombre, nivel, banderas, keepalive, client_id, consumido = parsear_connect(paquete)
print(f"CONNECT: {len(paquete)} bytes")
print(f"  tipo {tipo} (1 = CONNECT) · flags {flags:04b} · remaining length {largo}")
print(f"  protocolo {nombre} nivel {nivel} · clean session {bool(banderas & 0x02)} · keepalive {keepalive} s")
print(f"  client id {client_id} · consumidos {consumido} de {len(paquete)} bytes")
assert consumido == len(paquete) == largo + 2, "el paquete no cuadra"


def construir_publish(tema, carga, qos, packet_id=1):
    variable = struct.pack("!H", len(tema)) + tema.encode("ascii")
    if qos > 0:
        variable += struct.pack("!H", packet_id)
    return bytes([0x30 | (qos << 1)]) + varint(len(variable) + len(carga)) + variable + carga


tema, carga = "planta/sensor/17", b"x" * 40
ACK = {0: 0, 1: 4, 2: 12}          # PUBACK = 4 bytes; QoS2: PUBREC + PUBREL + PUBCOMP
CONTROL = {0: 1, 1: 2, 2: 4}       # paquetes totales por publicacion
print("\nQoS  paquetes  bytes por 1.000  garantia")
for qos in (0, 1, 2):
    bytes_publicacion = len(construir_publish(tema, carga, qos))
    total = (bytes_publicacion + ACK[qos]) * 1000
    garantia = {0: "como mucho una vez", 1: "al menos una vez", 2: "exactamente una vez"}[qos]
    print(f"{qos}    {CONTROL[qos]}         {total:>8,}         {garantia}")


def qos_recomendado(critico, admite_duplicados):
    if not critico:
        return 0
    return 2 if not admite_duplicados else 1


for descripcion, critico, admite in [
    ("temperatura de un invernadero", False, True),
    ("orden de cerrar una valvula", True, False),
    ("lectura de un contador cada minuto", True, True),
]:
    print(f"{descripcion:36s} -> QoS {qos_recomendado(critico, admite)}")