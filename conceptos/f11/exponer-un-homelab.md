---
id: exponer-un-homelab
titulo: Exponer un homelab
fase: 11
nivel: avanzado
rutas: [de, alg]
prerequisitos: [redes-privadas-y-vpn, secretos-y-configuracion, contenedores]
tags: [homelab, proxy-inverso, tls, exposicion]
resumen: Publicar un servicio de casa sin publicar la casa: qué nunca se expone, cuándo basta la VPN y cómo se publica lo demás.
fuentes: ["OWASP Foundation, 'HTTP Headers Cheat Sheet' (documentacion oficial)", "Fielding y otros (2022), 'HTTP Semantics', RFC 9110", "Donenfeld (2017), 'WireGuard: Fast, Simple, and Secure VPN Tunneling'"]
---

## En una frase

Exponer un homelab es decidir, servicio a servicio, qué puede ver Internet y qué solo puede ver
quien entra por tu túnel privado; la respuesta correcta para casi todo lo administrativo es
«nadie desde Internet».

## La idea

Montar un servicio en casa es fácil. El problema empieza con la pregunta siguiente: **¿quién
puede llegar a ese puerto?** Hay tres respuestas, y conviene ordenarlas de preferida a último
recurso:

1. **No exponer nada: acceso solo por red privada.** El servicio escucha en tu LAN o solo tras
   la VPN ([[redes-privadas-y-vpn]]). Desde fuera no hay puerto que escanear ni página que
   encontrar: sin túnel no hay conversación. Es la opción correcta para paneles de
   administración, bases de datos, monitores y todo lo que sea solo para ti.
2. **Publicar tras proxy inverso con TLS.** Cuando algo sí debe ser público (una web, un blog,
   una API abierta), no publicas el servicio directamente: publicas un proxy inverso
   (Caddy, Nginx o Traefik, por nombrar los habituales) que termina TLS, pone nombre por
   servicio y añade cabeceras de seguridad. El servicio interno sigue escuchando en su puerto
   de siempre, solo alcanzable por el proxy —o, mejor, solo por la red interna de contenedores
   ([[contenedores]]).
3. **Port-forward directo.** Abrir un puerto del router al servicio tal cual. Solo tiene
   sentido para protocolos que no son HTTP y que no encuentras cómo tunelizar; para web,
   casi nunca: pierdes TLS gestionado, nombre por servicio y cabeceras en un solo gesto.

**Lo que nunca se publica.** Bases de datos, paneles de administración, el socket de Docker
(montado fuera de un contenedor es, en la práctica, root en la máquina) y cualquier interfaz
sin autenticación propia. Que lleven TLS no los salva: TLS cifra el camino, no convierte un
panel en un servicio público seguro. El primer bloque clasifica un plan completo con esa regla.

**CGNAT e IP dinámica mandan sobre el plan.** Si tu router ve una `100.64.x.x` (CGNAT), no
tienes dirección pública propia y ningún port-forward llega: las opciones viables son la red
en malla VPN (el dispositivo «sale» hacia ti) o un VPS intermedio que haga de buzón. Con IP
pública dinámica sí puedes publicar, pero el DNS debe seguirla (DDNS) y asumir que la
dirección cambia: un certificado y una regla de cortafuegos pensados para «siempre esta IP»
se rompen solos.

**El proxy inverso pone cuatro cosas, no una.** Nombre por servicio (`fotos.example`, no
`192.168.1.10:2283` memorizado por la familia), TLS con renovación automática, cabeceras de
seguridad y, cuando hace falta, una puerta de autenticación delante ([[autenticacion-y-autorizacion]]).
Lo que no pone es magia: si el servicio publicado tiene un agujero, el proxy lo entrega
cifrado, pero agujereado.

**Defensa en profundidad, en tu casa.** Publicar bien es una pila: servicio en puerto interno
y solo en la red interna, proxy delante con TLS y cabeceras, cortafuegos que deniega por
defecto ([[redes-privadas-y-vpn]]), secretos fuera del contenedor
([[secretos-y-configuracion]]) y copias probadas ([[copias-de-seguridad-y-recuperacion]]).
Si una capa falla, las demás siguen ahí. Y una auditoría periódica de lo publicado (qué
ficheros sirven tus servicios) es el concepto siguiente ([[dorking-y-exposicion-de-ficheros]]).

## Definición formal

**Superficie expuesta.** Sea `P` el conjunto de servicios publicados. La superficie no es un
número de puertos, es qué se puede hacer cometiendo un error en cada uno:

:::formula
superficie = Σ daño_posible(servicio)  para cada servicio en P
:::

El sumatorio manda sobre el recuento: un servicio publicable bien puesto aporta poco; un
panel de administración publicado aporta tanto que domina la suma entera. Por eso la
clasificación del primer bloque es categórica (PUBLICAR, SOLO LAN/VPN, NO PUBLICAR) y no una
nota media.

:::parametros
| Símbolo | Qué es | Unidades | Si sube... |
| --- | --- | --- | --- |
| `P` | Servicios alcanzables desde Internet | servicios | Crece la superficie en línea recta con el daño de cada uno: publicar un blog cuesta poco, publicar un panel lo multiplica |
| TLS | Cifrado del transporte publicado | presente/ausente | Sin TLS, credenciales y contenido viajan legibles; con TLS, el camino se cifra pero el servicio sigue siendo el mismo |
| Autenticación previa | Puerta (VPN o login del proxy) delante del servicio | presente/ausente | Con puerta, un escáner anónimo no llega ni a la página de login; sin ella, llega a todo lo que el servicio enseñe |
| Escucha interna | Dónde escucha el servicio tras el proxy | `127.0.0.1`/red interna/`0.0.0.0` | En `0.0.0.0` el servicio es alcanzable esquivando el proxy por la LAN; atado a loopback o a la red interna, el proxy es el único camino |
:::

## Ejemplo

Un plan de seis servicios, el mismo que puntúa el primer bloque: una web pública, fotos
privadas, el panel del proxy, PostgreSQL, el socket de Docker y un blog viejo en HTTP.

- **Veredicto:** 1 publicable (`web-publica`), 2 solo LAN/VPN (fotos y panel) y 3 no
  publicables (base de datos, socket y blog sin TLS).
- **La lección no es el 1 de 6.** Es que dos de los tres «no» se habrían publicado alegremente
  con un port-forward distraído, y que el blog en HTTP no se arregla «poniéndolo tras el proxy
  hoy»: sin TLS no sale hasta que el certificado exista.

## Código

```python verificable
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
```

:::claves
- El orden de `veredicto` es la política: primero «nunca público» (aunque lleve TLS y aunque
  lo pidieras), después «no lo pediste público», después «es de administración». El TLS solo
  se comprueba para lo que queda como candidato a publicar.
- `publicados += decision == "PUBLICAR"` suma `True` como 1: el mismo idioma que en
  [[contenedores]]. Es cómodo y, si la cadena cambia de mayúsculas, suma cero en silencio.
- El plan es **simulado**: seis dicts escritos a mano. En tu casa, la entrada sería el
  inventario real de `docker ps` y tus reglas de cortafuegos; la regla de decisión no cambia.
:::

```python verificable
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
```

:::claves
- `set(PROPIAS) - set(RECIBIDAS)` compara **claves**: una cabecera presente pero vacía pasaría
  el corte. En una revisión real hay que mirar también el valor, empezando por la CSP, que
  con `default-src 'self'` es un punto de partida, no una política a medida.
- HSTS solo tiene sentido si **todo** el sitio va por HTTPS: con un subdominio en HTTP abierto,
  la cabecera promete más de lo que cumples. Por eso va con el resto de la pila y no suelta.
- `sorted` ordena los faltantes para que la salida sea reproducible entre ejecuciones: sin
  ordenar, el orden de un conjunto en Python no está garantizado.
- Ninguna cabecera sustituye a la autenticación: frenan tipos de ataque concretos (tipos MIME
  adivinados, filtración por referrer, permisos del navegador), no hacen público lo privado.
:::

La forma mínima del compose de casa, como referencia. Es texto, no un bloque verificable:

```text
# El servicio escucha solo en loopback; el proxy es el unico camino hacia el.
services:
  web:
    build: .
    ports:
      - "127.0.0.1:8080:80"   # atado a loopback: la LAN no llega directa
  proxy:
    image: caddy:2
    ports:
      - "443:443"
    volumes:
      - ./Caddyfile:/etc/caddy/Caddyfile:ro
```

## Errores típicos

- **Publicar el panel «para entrar desde el móvil».** El panel del proxy, de Proxmox o del
  NAS es una llave maestra con página de login: quien la encuentra puede probar contraseñas
  sin descanso. Desde el móvil se entra por VPN ([[redes-privadas-y-vpn]]), que además
  funciona tras CGNAT, donde el port-forward ni siquiera llega.
- **Publicar la base de datos porque «lleva contraseña».** Una contraseña es la única defensa
  entre Internet y todos tus datos, y se prueba millones de veces al día. La base de datos
  escucha en la red interna de contenedores y no en ningún puerto del router.
- **Montar el socket de Docker en un servicio expuesto.** Quien controla el socket controla
  el anfitrión: puede levantar contenedores con lo que quiera. Nunca a través del proxy, y
  si un panel lo necesita, que sea privado y sin publicar.
- **Dejar el servicio en `0.0.0.0` «porque el proxy ya está delante».** `:8080` sin atar
  esquiva el proxy por cualquier otro camino de la LAN y devuelve TLS y cabeceras a decoración.
  Ata a `127.0.0.1` o a la red interna y deja un solo camino.
- **Creer que el certificado arregla el servicio.** TLS cifra el trayecto; si el servicio
  público no autentica o tiene un agujero, el proxy entrega el ataque bien cifrado. La
  pregunta es «¿debe esto existir en público?», no «¿lleva candado?».
- **Olvidar el DNS.** Publicar con IP dinámica sin DDNS deja el nombre apuntando a la casa de
  otro cuando el operador reasigna. Y al revés: un nombre público que ya no usas sigue
  resolviendo a tu casa hasta que lo borras.

## Comprueba que lo sabes

:::practica
enunciado: Quieres ver tus fotos desde el móvil fuera de casa. Las fotos viven en un servicio en el puerto 2283 de un contenedor, sin usuarios públicos. Alguien te sugiere abrir el 2283 en el router «con contraseña fuerte». Diseña la publicación correcta en tres frases.
pista: Pregunta primero si debe ser público en absoluto, y después qué camino seguiría tu móvil sin túnel.
solucion: No se publica: es un servicio privado, así que el móvil entra por la red en malla VPN (o WireGuard propio) y dentro del túnel llega al servicio en su puerto interno, sin abrir nada en el router. El contenedor escucha en loopback o en la red interna, y la contraseña del servicio sigue existiendo como segunda capa, no como única puerta. Si algún día hubiera una galería pública, saldría por el proxy inverso con TLS y cabeceras como un servicio distinto y separado ([[redes-privadas-y-vpn]]).
:::

:::quiz
p: Tu operador te pone tras CGNAT (WAN 100.64.x.x). ¿Qué vía de publicación deja de funcionar y por qué?
o: El proxy inverso deja de generar certificados
o: El port-forward: no tienes dirección pública propia a la que conectarte desde fuera
o: La VPN mesh deja de funcionar porque necesita IP pública
a: 2
e: Tras CGNAT compartes una dirección pública con otros clientes del operador, así que no existe una dirección tuya a la que un port-forward pueda llegar. El proxy sobre tu IP tampoco sirve. La red en malla funciona porque el dispositivo sale hacia la red privada, no porque la red llegue a él.
:::

:::quiz
p: Un servicio lleva TLS correcto y aunque así decides no publicarlo. ¿Qué servicio es y por qué el TLS no lo salva?
o: Una web estática: el TLS es innecesario para ella
o: Ninguno: con TLS correcto todo servicio puede publicarse
o: Un panel de administración: el TLS cifra el camino, pero sigue siendo una llave maestra expuesta a prueba de contraseñas
a: 3
e: TLS protege el trayecto, no convierte un panel en seguro para Internet: la página de login queda abierta a intentos automáticos y a cualquier vulnerabilidad del propio panel. Lo administrativo se sirve solo por LAN/VPN, como clasifica el primer bloque.
:::

:::quiz
p: El servicio escucha en 0.0.0.0:8080 y el proxy inverso termina TLS en el 443. Alguien en tu LAN llega al servicio sin pasar por el proxy. ¿Cuál es el fallo?
o: Ninguno: el proxy solo sirve para nombres bonitos
o: La escucha en 0.0.0.0 esquiva el proxy: hay que atar el servicio a loopback o a la red interna
o: Falta una cabecera HSTS en el servicio
a: 2
e: Con `0.0.0.0` el servicio es alcanzable por cualquier camino de red, así que TLS y cabeceras del proxy son decoración para quien entra por otro lado. Atado a `127.0.0.1`, el único camino es el proxy, que es justo el diseño.
:::

:::aviso
Ningún nombre de producto convierte esto en seguro por sí solo. Caddy, Nginx o Traefik
terminan TLS y ordenan el tráfico, pero la decisión de qué servicios existen en público —y
cuáles jamás— es tuya y se revisa servicio a servicio
([[seguridad-owasp]]).
:::

