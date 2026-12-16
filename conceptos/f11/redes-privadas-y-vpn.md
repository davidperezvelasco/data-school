---
id: redes-privadas-y-vpn
titulo: Redes privadas y VPN
fase: 11
nivel: intermedio
rutas: [de, alg]
prerequisitos: [contenedores]
tags: [redes, vpn, nat, subredes]
resumen: Dirección privada, CGNAT y túnel VPN: cómo dar acceso remoto a tu casa sin abrir puertos a Internet.
fuentes: ["Rekhter y otros (1996), 'Address Allocation for Private Internets', RFC 1918", "Weil y otros (2012), 'Shared Address Space', RFC 6598", "Donenfeld (2017), 'WireGuard: Fast, Simple, and Secure VPN Tunneling'"]
---

## En una frase

Una red privada es un conjunto de direcciones que solo existen dentro de tu casa (o de tu
túnel), y una VPN es la carretera cifrada que permite llegar a ella desde fuera sin abrir
ninguna puerta al resto de Internet.

## La idea

Imagina tu casa con dos tipos de direcciones. La de la calle es única: el cartero sabe llegar.
Las de las habitaciones solo tienen sentido dentro: «la cocina» no significa nada fuera.
Con las redes pasa igual:

- **Dirección pública.** Enrutable en Internet. Si tu router tiene una y abres un puerto, ese
  puerto es alcanzable desde cualquier máquina del mundo.
- **Dirección privada (RFC 1918).** `10.0.0.0/8`, `172.16.0.0/12` y `192.168.0.0/16`. No se
  enrutan en Internet: dos casas pueden usar la misma `192.168.1.0/24` sin pisarse, porque
  nunca se hablan directamente. Tu red local vive aquí.
- **CGNAT (`100.64.0.0/10`, RFC 6598).** Cuando el operador no tiene direcciones públicas
  para todos, pone a varios clientes tras una misma dirección pública. Desde fuera no puedes
  llegar a tu casa porque ni siquiera tiene una dirección propia que marcar. Es el motivo por
  el que «abrir el puerto en el router» a veces no funciona aunque esté bien hecho.
- **NAT.** El router traduce tu `192.168.1.20` a su dirección pública al salir. Es una
  traducción, no una contraseña: protege de las conexiones entrantes no solicitadas porque no
  hay traducción inversa creada, pero no cifra nada ni autentica a nadie. Confundir «está
  detrás de NAT» con «está seguro» es el error que este concepto viene a evitar.

**Qué aporta una VPN.** Un túnel cifrado entre tu dispositivo y tu casa (o entre dos sedes).
Dentro del túnel viajas con direcciones privadas y solo quien demuestra su clave entra.
Formas habituales, de más simple a más elaborada:

- **Acceso remoto.** Un usuario fuera entra a la LAN como si estuviera en el salón. Es el uso
  del homelab: ver tus servicios desde el móvil sin publicar ninguno.
- **Sitio a sitio.** Dos redes privadas unidas como una sola; nadie «entra», las dos casas se
  hablan como si fueran una.
- **Red en malla (*mesh*) sobre WireGuard®.** Cada dispositivo se conecta con los demás sin un
  servidor central que enrute todo el tráfico. Herramientas como NetBird o Tailscale (ver
  [[exponer-un-homelab]]) automatizan el intercambio de claves y la búsqueda de rutas; el
  protocolo que llevan debajo es WireGuard, publicado en 2017 por su diseño pequeño y auditable.

**La VPN no lo da todo.** Entrar por la VPN no debe significar «acceso total a todo». La base
de datos de tu casa no necesita ser alcanzable ni desde tu propio panel si nadie la consulta
así. La regla práctica es la de siempre, aplicada a la red: **mínimo necesario, por servicio y
por puerto** ([[seguridad-owasp]]). El segundo bloque de código simula exactamente eso.

**Subredes sin pisarse.** Si tu LAN usa `192.168.1.0/24` y tu VPN también promete esa red a
otro sitio, el dispositivo no sabe a qué `192.168.1.10` hablar. Cada dominio (LAN, VPN, sede
remota) necesita su propio rango, y el tamaño del rango se elige con la fórmula de abajo
antes de repartir direcciones a mano.

## Definición formal

**Hosts útiles de una subred IPv4.** Con un prefijo de longitud `p` hay `2^(32-p)`
direcciones, de las que dos están reservadas (la de red y la de difusión):

:::formula
hosts_útiles = 2^(32-p) - 2
:::

:::parametros
| Símbolo | Qué es | Unidades | Si sube... |
| --- | --- | --- | --- |
| `p` | Longitud del prefijo (los bits fijos de la red) | bits | La red se hace más pequeña: cada bit más divide entre dos el número de direcciones. `/24` da 254 hosts; `/30`, solo 2 |
| `2^(32-p)` | Direcciones totales de la subred | direcciones | Crece el doble por cada bit que quitas al prefijo: pasar de `/24` a `/16` multiplica por 256 |
| `-2` | Dirección de red y dirección de difusión | direcciones | No es negociable en IPv4 clásico: aunque no las uses, no se asignan a hosts |
| `AllowedIPs` | En WireGuard, qué rangos se enrutan por el túnel | prefijos | Al subir (meter `0.0.0.0/0`) todo tu tráfico sale por la VPN; al limitarlo a tu LAN, solo ese tráfico viaja cifrado y lo demás va directo |
:::

**Regla de decisión de un cortafuegos.** Las reglas se evalúan en orden y la primera que casa
decide; si ninguna casa, se deniega. Escrito como invariante: `permitido ⇔ existe una regla
PERMITIR que casa antes que cualquier DENEGAR aplicable`. El cierre por defecto (denegar) es
lo que convierte una lista de permisos en una frontera.

## Ejemplo

Una casa con LAN `192.168.1.0/24` (254 hosts útiles de sobra) y acceso remoto para dos
dispositivos.

- La VPN recibe su propio rango, `10.8.0.0/24`: otros 254 hosts útiles, sin solapar con la LAN
  ni con la red del café donde te conectes.
- Un enlace entre dos routers con `/30` basta: 2 hosts útiles, cero direcciones que repartir
  por error a un tercer aparato.
- Si el operador te ha puesto tras CGNAT (`100.64.x.x` en el router), el port-forward no
  llega: no hay dirección pública tuya a la que llamar. La salida defensiva no es abrir más
  puertos, es entrar por el túnel ([[exponer-un-homelab]]).

## Código

```python verificable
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
```

:::claves
- Los rangos se escriben **a mano** a propósito: `is_private` e `is_global` de `ipaddress`
  han cambiado qué incluye `100.64/10` entre versiones, y un ejemplo docente no puede depender
  de eso. La tabla RFC 1918 + RFC 6598 + RFC 5737 es la que manda.
- `198.51.100.7` no es «una pública más»: es un rango de documentación (RFC 5737) pensado para
  escribir ejemplos sin interferir con nada real. Por eso este concepto lo usa y no una
  dirección verdadera.
- `2 ** (32 - prefijo) - 2`: el `-2` son la dirección de red y la de difusión. Con `/30`
  quedan 2 hosts útiles, que es justo lo que necesita un enlace punto a punto.
:::

```python verificable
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
```

:::claves
- La primera regla que casa gana, igual que en un cortafuegos real: por eso la de denegar la
  base de datos va antes que cualquier permiso genérico. Si la pusieras después, nunca se
  ejecutaría.
- «VPN → base de datos» sale **DENEGAR** aunque la VPN esté permitida en general: no hay regla
  que la permita y el cierre por defecto deniega. Estar dentro del túnel no es tener todas
  las llaves.
- `puerto None` significa «cualquier puerto» y empareja con `(p is None or p == puerto)`; es
  la única comodidad del simulador, y conviene que en una config real quede explícita.
- `INTERNET = 0.0.0.0/0` casa con todo, incluida tu LAN: por eso el orden salva el ejemplo.
  En una lista real escribirías primero los orígenes concretos.
:::

Un esqueleto de configuración propia ilustra el mismo principio. Es texto de referencia, no
un bloque verificable:

```text
# Puerta de casa (WireGuard): solo enruta el rango de la VPN hacia la LAN
[Interface]
Address = 10.8.0.1/24
ListenPort = 51820

[Peer]  # tu portatil, con su clave publica
AllowedIPs = 10.8.0.7/32
# En el portatil, AllowedIPs = 192.168.1.0/24: solo va por el tunel lo de casa.
```

## Errores típicos

- **Creer que el NAT es una medida de seguridad.** El NAT impide conexiones entrantes no
  solicitadas porque no existe traducción inversa, pero no cifra, no autentica y desaparece en
  cuanto abres un port-forward o un servicio hace agujeros con UPnP. Si detrás hay algo que
  no debe verse desde fuera, la defensa es no publicarlo ([[exponer-un-homelab]]), no el NAT.
- **Dar acceso total a quien entra por la VPN.** «Ya que estoy dentro, que llegue a todo» es
  como entregar la llave maestra por haber enseñado el carné en la puerta. Permite por
  servicio y por puerto ([[autenticacion-y-autorizacion]]), y deniega el resto por defecto.
- **Solapar rangos.** LAN `192.168.1.0/24` y VPN `192.168.1.0/24` hacia otra red: el
  dispositivo manda el paquete a la interfaz equivocada y «la VPN no funciona» durante horas.
  Cada dominio, su rango, anotado antes de montar nada.
- **Abrir un puerto de administración «solo un rato».** Un puerto abierto un rato, con una
  contraseña débil, es un puerto abierto para siempre en cuanto alguien lo encuentra probando.
  Lo temporal se sustituye por acceso por VPN ([[secretos-y-configuracion]]).
- **Meter claves privadas en la captura de pantalla.** La config de ejemplo que enseñas con
  la clave privada real sirve para entrar en tu casa hasta que la rotes. Comparte la pública;
  la privada no sale del dispositivo.

## Comprueba que lo sabes

:::practica
enunciado: Tu LAN es 192.168.1.0/24 y montas una VPN con rango 192.168.1.0/24 hacia un piso con la misma red. Desde el portátil por VPN no llegas a un servicio de casa, aunque la clave es correcta. ¿Qué ha pasado y cómo se arregla?
pista: Piensa en qué dos redes comparten nombre y qué hace el dispositivo con dos rutas idénticas.
solucion: Hay dos dominios con el mismo rango y el sistema solo puede elegir una ruta para 192.168.1.0/24, así que manda el tráfico a la interfaz equivocada (o a la de casa, que no es el destino). Se arregla dando a la VPN su propio rango que no se solape con ninguna LAN que vayas a unir, por ejemplo 10.8.0.0/24, y reasignando las direcciones de los pares. La clave era correcta: el fallo es de direccionamiento, no de cifrado.
:::

:::quiz
p: Tu router muestra 100.64.3.9 como dirección WAN y el port-forward no funciona. ¿Cuál es la explicación correcta?
o: Estás tras CGNAT: compartes la dirección pública con otros clientes y no tienes una propia a la que llamar
o: La VPN está apagada y por eso no llega la conexión
o: El cortafuegos de Windows bloquea el puerto y hay que abrirlo allí
a: 1
e: `100.64.0.0/10` es el rango compartido RFC 6598 que usa el operador cuando no hay direcciones públicas para todos. Sin dirección pública propia no hay port-forward posible desde fuera; la salida es entrar por túnel con una red en malla o un VPS intermedio, no abrir más puertos.
:::

:::quiz
p: Un amigo entra por tu VPN y llega también a la base de datos, aunque solo necesitaba ver el panel web. ¿Qué está mal?
o: Nada: estar dentro de la VPN implica acceso a la LAN entera por definición
o: Falta mínimo privilegio en red: hay que permitir por servicio y puerto, y denegar el resto por defecto
o: La base de datos debería estar en una dirección pública para separarla
a: 2
e: La VPN acredita quién eres, no qué puedes tocar. Sin reglas por puerto, el acceso es total porque no hay cierre por defecto que lo recorte. Se arregla como en el segundo bloque: permiso expreso al panel y denegación al resto, incluida la base de datos.
:::

:::quiz
p: ¿Cuántos hosts útiles tiene una subred /26 y por qué no son 64?
o: 64: todas las direcciones del rango son asignables
o: 62: se reservan la dirección de red y la de difusión
o: 26: el número tras la barra es el número de hosts
a: 2
e: `/26` deja 6 bits de host: 2 elevado a 6 son 64 direcciones, menos la de red (todos a cero) y la de difusión (todos a uno) quedan 62 asignables. El número tras la barra es el prefijo, no el recuento de hosts.
:::

:::aviso
Una VPN protege el camino, no el destino. Si el servicio al que llegas por el túnel acepta
cualquier contraseña o guarda secretos en texto claro, el túnel solo garantiza que llegas tú
(y quien tenga tu clave) a un servicio inseguro ([[secretos-y-configuracion]]).
:::

