---
id: protocolos-iot
titulo: Protocolos IoT
fase: 4
nivel: intermedio
rutas: [de]
prerequisitos: [streaming-tiempo-real, kafka-y-colas]
tags: [iot, mqtt, coap, lorawan, qos]
resumen: Elegir protocolo IoT es elegir entre consumo, latencia y garantía de entrega: MQTT, CoAP, AMQP, LoRaWAN y Zigbee no son intercambiables.
fuentes: ["OASIS (2019), 'MQTT Version 5.0'", "RFC 7252, 'The Constrained Application Protocol (CoAP)'", "LoRa Alliance (2020), 'LoRaWAN 1.0.4 Specification'", "Zigbee Alliance, 'Zigbee Specification'"]
---

## En una frase

Elegir un protocolo IoT es elegir **el compromiso entre consumo, latencia y garantía de entrega**:
MQTT, CoAP, AMQP, LoRaWAN y Zigbee no son intercambiables, y el nivel de QoS de MQTT se paga en
bytes, en latencia y en duplicados.

## La idea

Un sensor IoT no es un portátil: puede vivir años con una pila, hablar por una radio de bajo ancho
de banda, enviar 20 bytes cada minuto y perder mensajes sin avisar. La elección del protocolo la
deciden cinco preguntas, y casi ninguna tiene que ver con la elegancia del formato:

1. ¿Cuánta energía hay? Un enlace que despierta la radio tiene un coste por mensaje que domina todo.
2. ¿Qué ancho de banda y alcance hay? No es lo mismo un gateway en la misma nave que un sensor a
   10 km con LoRa.
3. ¿Se puede perder un mensaje? Una temperatura perdida se tolera; una orden de cierre, no.
4. ¿Quién consume los datos? Un broker al que muchos se suscriben, una API HTTP, una malla local.
5. ¿Cuántos dispositivos y durante cuánto tiempo? El coste por dispositivo y el mantenimiento del
   *fleet* mandan a partir de miles de nodos.

Con eso, los protocolos habituales se reparten así:

- **MQTT** — publicación/suscripción sobre TCP con un **broker**. Temas jerárquicos
  (`planta/sensor/17`), comodines, mensajes retenidos (*retained*), testamento (*last will*) y tres
  niveles de QoS. Es el estándar de facto para telemetría con enlaces intermitentes: el sensor publica
  cuando puede y el broker reparte. Necesita un broker y una conexión TCP viva.
- **CoAP** — REST sobre **UDP**, con cabecera de 4 bytes, métodos `GET`/`POST`/`PUT`/`DELETE`,
  observación de recursos y transferencia por bloques. Pensado para dispositivos muy limitados y
  redes con pérdidas; se protege con DTLS, no con TLS. Ideal para consultar un recurso («temperatura
  actual») o para redes LPWAN.
- **AMQP** — colas con *exchanges*, enrutado flexible, confirmaciones y transacciones. Es más pesado
  que MQTT y encaja en integración de sistemas y backends empresariales, no en el sensor.
- **LoRaWAN** — capa de red sobre radio LoRa: estrella de estrellas (nodo → gateway → servidor de
  red), alcances de kilómetros, payloads de decenas de bytes y **ciclo de trabajo regulado** (a
  menudo el 1 % del tiempo). No es para tiempo real ni para descargar ficheros.
- **Zigbee** — malla local sobre IEEE 802.15.4, corto alcance, muy bajo consumo y enrutado entre
  nodos. Domótica y sensórica de edificio; no cubre un campus.

**El QoS de MQTT no es gratis.** `QoS 0` es «dispara y olvida»: un paquete, sin confirmación, se
puede perder. `QoS 1` es «al menos una vez»: el publicador espera un `PUBACK` y reintenta si no
llega, así que **puede duplicar**. `QoS 2` es «exactamente una vez»: un intercambio de cuatro
mensajes (`PUBLISH`, `PUBREC`, `PUBREL`, `PUBCOMP`) que añade latencia y tráfico. Elegir QoS 2 para
todo es el error clásico de quien no ha medido el coste en una red de sensores.

En la práctica, el dato IoT entra en la plataforma de datos por un puente: MQTT o CoAP en el borde y
un conector hacia el sistema de streaming ([[streaming-tiempo-real|streaming en tiempo real]]). Ahí
aparecen dos problemas que el protocolo no resuelve: **la hora del evento no es la de llegada** y
los mensajes pueden venir desordenados o duplicados ([[ventanas-y-watermarks|ventanas y marcas de
agua]]). El protocolo garantiza como mucho el transporte; la deduplicación, el esquema y el orden
los pone la plataforma.

Y una regla que ahorra disgustos: **un protocolo no es una política de seguridad**. MQTT sin TLS,
CoAP sin DTLS o una red Zigbee sin clave de enlace son canales abiertos. La seguridad se diseña
aparte: credenciales por dispositivo, rotación, y un broker que no acepte conexiones anónimas.

## Definición formal

Un paquete MQTT tiene tres partes: **cabecera fija** (1 byte con tipo y flags + longitud restante en
*varint*), **cabecera variable** (depende del tipo) y **carga**. La longitud restante se codifica en
base 128:

:::formula
longitud_restante = Σᵢ (byteᵢ mod 128) · 128ⁱ      (los bytes con el bit alto a 1 continúan)
:::

Un `PUBLISH` de QoS `q` ocupa, con tema `t`, identificador `id` y carga `c`:

:::formula
bytes(q) = 1 + |varint(L)| + 2 + |t| + [2 si q > 0] + |c|        L = 2 + |t| + [2 si q > 0] + |c|
:::

Y una trama CoAP tiene cabecera de 4 bytes más el token y las opciones:

:::formula
CoAP = 4 + tkl + Σ (1 + |valor_opción|) + [1 + |carga| si hay carga]
:::

:::parametros
| Símbolo | Qué es | Unidades | Si sube… |
| --- | --- | --- | --- |
| `QoS` | Nivel de entrega de MQTT: 0, 1 o 2 | nivel | Subir de 0 a 1 añade un `PUBACK`; de 1 a 2, tres mensajes más. La garantía se paga en latencia y tráfico |
| `tkl` | Longitud del token de CoAP (0–8) | bytes | Más token es más identificación de la petición y más bytes por trama |
| `delta` | Diferencia entre números de opción consecutivos de CoAP | número | Permite codificar opciones conocidas en un solo byte; un delta grande cuesta bytes extra |
| `varint` | Longitud restante de MQTT en base 128 | bytes | Un payload grande puede necesitar 2–4 bytes de longitud; el mínimo es 1 |
| `duty cycle` | Fracción de tiempo que un nodo LoRaWAN puede transmitir | porcentaje | Limita mensajes por hora; con 1 % (864 s al día) y tramas de 50 ms, el tope teórico ronda 17.280 al día y en la práctica se queda en cientos por las ventanas de recepción |
| `MTU` / payload | Tamaño máximo de la carga útil | bytes | En LoRaWAN EU868 depende de la velocidad: 51 bytes en el caso peor (DR0, SF12) y hasta 222 en el mejor (DR5, SF7); por encima hay que trocear o cambiar de red |
:::

Un detalle que decide el coste real: el **overhead** de cada mensaje. Una publicación MQTT típica
con tema corto y carga pequeña pesa entre 10 y 20 bytes de cabecera; una trama CoAP, entre 6 y 12.
En un sensor que publica cada minuto, la diferencia no importa; en 10.000 sensores cada segundo, sí.

## Ejemplo

Un `CONNECT` de MQTT construido a mano: cabecera fija `0x10`, longitud restante, protocolo `MQTT`,
nivel 4, *clean session*, keepalive 30 s y un `client id`:

| Campo | Valor |
| --- | --- |
| Tipo | 1 (`CONNECT`) |
| Longitud restante | 21 bytes |
| Protocolo y nivel | `MQTT`, nivel 4 (3.1.1) |
| Clean session | sí |
| Keepalive | 30 s |
| Client id | `sensor-17` |
| Total del paquete | 23 bytes |

Coste de los tres QoS para 1.000 publicaciones de 40 bytes con tema `planta/sensor/17`:

| QoS | Paquetes por publicación | Bytes totales | Garantía |
| ---: | ---: | ---: | --- |
| 0 | 1 | 60.000 | Como mucho una vez |
| 1 | 2 | 66.000 | Al menos una vez (puede duplicar) |
| 2 | 4 | 74.000 | Exactamente una vez |

La diferencia entre QoS 0 y QoS 2 es de **14.000 bytes por cada millar de mensajes**: un 23 % más de
tráfico en una red que quizá va con batería. Con un mensaje por minuto y 10.000 sensores, son unos
200 MB al día extra, y cada duplicado obliga además a deduplicar en el destino.

Una petición CoAP `GET /sensor/temp` confirmable, con token de 2 bytes:

| Campo | Valor |
| --- | --- |
| Cabecera | 4 bytes: versión 1, tipo CON, token length 2 |
| Código | 1 (`GET`, clase 0 detalle 1) |
| Message ID | `0x1234` |
| Token | `aabb` |
| Ruta | opciones Uri-Path `sensor`, `temp` |
| Total de la trama | 18 bytes, sin contar la carga |

Frente a un `PUBLISH` MQTT equivalente (con tema de 16 bytes y carga de 4), CoAP gasta **menos
cabecera** porque no necesita el nombre del tema en cada mensaje: la ruta va como opciones
numéricas y el identificador de mensaje son 2 bytes. La contrapartida es que CoAP es
petición/respuesta sobre UDP: no hay broker que reparta a muchos suscriptores, y la fiabilidad se
construye con reintentos y con el modo *observe*.

## Código

Primer bloque: una cabecera MQTT completa —`CONNECT` y `PUBLISH`— codificada y parseada con
`struct`, sin red. Además, el coste de cada QoS y una decisión de QoS para tres casos.

```python verificable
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
print(f"  tipo {tipo} (1 = CONNECT) | flags {flags:04b} | remaining length {largo}")
print(f"  protocolo {nombre} nivel {nivel} | clean session {bool(banderas & 0x02)} | keepalive {keepalive} s")
print(f"  client id {client_id} | consumidos {consumido} de {len(paquete)} bytes")
assert consumido == len(paquete) == largo + 2, "el paquete no cuadra"


def construir_publish(tema, carga, qos, packet_id=1):
    variable = struct.pack("!H", len(tema)) + tema.encode("ascii")
    if qos > 0:
        variable += struct.pack("!H", packet_id)
    return bytes([0x30 | (qos << 1)]) + varint(len(variable) + len(carga)) + variable + carga


tema, carga = "planta/sensor/17", b"x" * 40
ACK = {0: 0, 1: 4, 2: 12}          # PUBACK = 4 bytes; QoS2: PUBREC + PUBREL + PUBCOMP
CONTROL = {0: 1, 1: 2, 2: 4}       # paquetes totales por publicación
print("\nQoS  paquetes  bytes por 1.000  entrega")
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
    ("orden de parada remota", True, False),
    ("lectura de un contador cada minuto", True, True),
]:
    print(f"{descripcion:36s} -> QoS {qos_recomendado(critico, admite)}")
```

:::claves
- `varint` es la longitud restante de MQTT: los 7 bits bajos de cada byte son datos y el bit alto indica «continúa». Un paquete pequeño gasta 1 byte de longitud; uno de más de 127 bytes, 2.
- `struct.pack("!H", 4) + b"MQTT"` escribe el nombre del protocolo con su longitud delante. `!` fuerza orden de bytes de red (big-endian), que es el que usa el protocolo; sin él, `struct` usaría el orden nativo y el paquete no valdría.
- `struct.unpack_from("!BBH", paquete, pos)` lee tres campos seguidos (dos bytes sueltos y un entero de 2 bytes) desde una posición. Es la forma de parsear sin cortar el buffer en trozos.
- `assert consumido == len(paquete) == largo + 2` comprueba las dos únicas verdades de un paquete MQTT: el parser consume todo y la longitud declarada coincide con lo que queda. Un byte de más o de menos indica un paquete mal construido.
- En el coste, `ACK[qos]` suma los bytes de los paquetes de control: `PUBACK` son 4 bytes, y QoS 2 necesita tres paquetes de control de 4 bytes (`PUBREC`, `PUBREL`, `PUBCOMP`). Multiplicar solo el `PUBLISH` por el número de paquetes daría una cifra falsa.
- `qos_recomendado` es una **política**, no una verdad del protocolo: si el dato se pierde sin coste, QoS 0; si es crítico y no admite duplicados, QoS 2; si es crítico pero el receptor sabe deduplicar, QoS 1 suele ser el mejor compromiso.
:::

Segundo bloque: una trama CoAP construida y parseada con `struct`, con sus opciones, y la comparación
de overhead con MQTT. Sin red.

```python verificable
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
```

:::claves
- La cabecera CoAP son 4 bytes: `(1 << 6)` pone la versión 1 en los dos bits altos, `tipo << 4` el tipo (0 = CON) y `len(token)` la longitud del token. Son campos de bits, no bytes, y por eso se empaquetan todos en el primer byte.
- El código `1` es `0.01`: clase 0 y detalle 1, que el protocolo interpreta como `GET`. Métodos y códigos de respuesta comparten el mismo byte con una codificación (clase, detalle); `2` sería `POST`, `69` sería `2.05 Content`.
- Las opciones usan `delta` y `longitud` en cuatro bits cada uno: `(delta << 4) | len(parte)`. La primera opción Uri-Path (número 11) tiene delta 11 y las siguientes delta 0; un delta mayor de 12 obliga a usar bytes extendidos, y por eso el parser los maneja.
- `assert consumido == len(trama)` es la prueba de que no hay opciones ni relleno sin leer: en CoAP, una trama corta sin payload termina justo después de la última opción. Si el parser se quedara corto, el protocolo rechazaría la trama.
- La comparación de overhead es la decisión de diseño: CoAP ahorra cabecera y una conexión TCP, pero no ofrece broker ni fan-out; MQTT gasta más bytes por mensaje y a cambio desacopla publicador y suscriptores.
- El payload LoRaWAN es un límite real de la radio, no del software: en EU868 va de 51 bytes (caso peor, DR0/SF12) a 222 (DR5/SF7), y con 51 bytes un JSON con nombre de campo largo no cabe y hay que ir a binario compacto o a otro protocolo.
:::

## Errores típicos

- **Poner QoS 2 a todo.** Triplica el tráfico de control y añade ida y vuelta. En telemetría que tolera
  perder una muestra es un desperdicio; reserva QoS 2 para órdenes que no admiten duplicado ni pérdida.
- **Confundir «al menos una vez» con «una sola vez».** QoS 1 puede entregar duplicados; si el
  consumidor no deduplica por un identificador estable, la base de datos acumula moscas. La
  deduplicación es responsabilidad de la plataforma, no del protocolo.
- **Usar MQTT sin broker o sin TLS.** El protocolo no define seguridad de extremo a extremo por sí
  solo: sin TLS, sin credenciales por dispositivo y sin límites de conexión, cualquiera publica en tus
  temas ([[secretos-y-configuracion|secretos y configuración]]).
- **CoAP para cargas grandes.** UDP fragmenta mal, y CoAP añade *blockwise* para trocear; si el
  dispositivo envía imágenes o JSON de varios KB, el protocolo correcto es otro (o MQTT con
  compresión).
- **LoRaWAN para tiempo real.** El ciclo de trabajo, las ventanas de recepción y los payloads de
  decenas de bytes no permiten hablar de milisegundos. Es una red de sensores, no un bus de control.
- **Zigbee para un campus.** La malla es de corto alcance y con límite de saltos; para edificios
  grandes hacen falta varias mallas o tecnología celular/LoRa.
- **Ignorar la hora del evento.** El sensor puede tener reloj malo y el mensaje puede llegar tarde o
  desordenado; sin marca de tiempo del dispositivo y tolerancia en la ventana, la agregación miente
  ([[ventanas-y-watermarks|ventanas y marcas de agua]]).
- **No medir el coste real.** Baudios, bytes por mensaje, paquetes de control y despertadores de radio
  deciden la vida de la pila. Un QoS o un keepalive mal elegido puede reducirla a la mitad.

## Comprueba que lo sabes

:::quiz
p: Un sensor manda una orden de cierre de válvula y el receptor no puede deduplicar. ¿Qué QoS de MQTT es el adecuado?
o: QoS 0, porque el mensaje es pequeño
o: QoS 2, porque hace falta exactamente una vez y el receptor no puede descartar duplicados
o: QoS 1, porque llega al menos una vez y los duplicados no importan
a: 2
e: «Al menos una vez» puede duplicar: dos cierres pueden no ser inocuos. Si el receptor no deduplica por identificador, el único nivel que garantiza una sola entrega es QoS 2, con su coste de cuatro mensajes. Si el receptor supiera deduplicar, QoS 1 sería más barato.
:::

:::quiz
p: ¿Qué ventaja da CoAP frente a MQTT en un dispositivo muy limitado?
o: Que tiene un broker central que reparte los mensajes
o: Que cifra el tráfico por defecto, así que no necesita TLS
o: Que su cabecera es de 4 bytes, va sobre UDP y evita mantener una conexión TCP; a cambio no hay broker ni fan-out
a: 3
e: CoAP es REST sobre UDP: cabecera mínima, token y opciones compactas, ideal con pérdidas y dispositivos con poca memoria. MQTT brilla en fan-out y desacoplo con broker, pero necesita conexión TCP viva y gasta más cabecera por mensaje. Ninguno de los dos cifra por defecto: CoAP necesitaría DTLS y MQTT, TLS.
:::

:::quiz
p: ¿Qué significa el ciclo de trabajo del 1 % en LoRaWAN?
o: Que solo se puede usar el 1 % de los dispositivos de la red
o: Que un nodo solo puede transmitir el 1 % del tiempo; con tramas de 50 ms, el tope teórico ronda 17.280 mensajes al día y en la práctica son cientos por las ventanas de recepción
o: Que cada mensaje debe durar como máximo el 1 % de una hora
a: 2
e: Es una limitación regulatoria de la radio, no de la aplicación. El 1 % de un día son 864 segundos de aire; con tramas de 50 ms el tope teórico es 864 / 0,05 = 17.280 mensajes, pero las ventanas de recepción obligatorias lo dejan en cientos. Por eso LoRaWAN se usa para telemetría lenta y de bajo volumen, no para control en tiempo real.
:::

:::aviso
La plataforma de datos no hereda las garantías del protocolo. Aunque MQTT entregue «al menos una
vez», el puente puede perder, duplicar o desordenar; y aunque el sensor marque la hora, su reloj puede
estar mal. Deduplica por identificador, guarda la hora del evento y la de llegada, y cierra ventanas
con tolerancia. El protocolo es el transporte; la fiabilidad de los datos se construye en la
plataforma.
:::
