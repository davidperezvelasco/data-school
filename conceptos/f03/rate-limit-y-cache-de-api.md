---
id: rate-limit-y-cache-de-api
titulo: Rate limit y caché de API
fase: 3
nivel: intermedio
rutas: [de, ds]
prerequisitos: [apis-y-peticiones-http]
tags: [http, rate-limit, cache, etag, backoff, ttl]
resumen: Respetar el límite de una API y cachear sus respuestas: token bucket para repartir las peticiones, backoff con jitter para reintentar, ETag/If-None-Match para revalidar y TTL para no servir datos caducados.
fuentes: ["RFC 9110, 'HTTP Semantics'", "RFC 9111, 'HTTP Caching'", "RFC 6585, 'Additional HTTP Status Codes' (429 Too Many Requests)"]
---

## En una frase

Respetar un límite de API es **repartir tus peticiones dentro del presupuesto** y, cuando te pasas,
esperar lo que toca; cachear es **no volver a pedir lo que ya tienes** y revalidarlo cuando caduca.

## La idea

Casi todas las APIs públicas limitan cuántas peticiones puedes hacer por ventana de tiempo, y lo
dicen en las cabeceras `X-RateLimit-Limit`, `X-RateLimit-Remaining` y `X-RateLimit-Reset`, o en un
`Retry-After` cuando ya te han bloqueado con un `429 Too Many Requests`
([[apis-y-peticiones-http|APIs y peticiones HTTP]]). Ignorar ese contrato no acelera nada: el
servidor te frena igual, pero con errores que tienes que gestionar.

**El límite se respeta en el cliente.** El patrón clásico es el **token bucket**: una cubeta con
capacidad `C` que se rellena a `r` fichas por segundo y que consume una ficha por petición. Te deja
hacer ráfagas cortas (la capacidad) sin pasar de la tasa media, que es exactamente lo que suelen
permitir las APIs. Si la cubeta está vacía, la espera es `(1 − fichas) / r` segundos; no es un
rechazo, es una cola.

**Cuando te pasas, se espera y se reintenta con cabeza.** El error `429` y los `5xx` transitorios se
reintentan; los `4xx` de tu culpa (`400`, `401`, `403`, `404`) no. La espera correcta es
**exponencial con jitter**: `1 s, 2 s, 4 s…` hasta un tope, con una parte aleatoria para que mil
clientes que fallan a la vez no vuelvan a la vez (el *thundering herd*). Si la respuesta trae
`Retry-After`, manda esa cifra.

**Y la otra mitad: cachear.** Para `GET`, el servidor puede devolver un **ETag** (una huella de la
versión del recurso) o `Last-Modified`. El cliente guarda el cuerpo con su ETag y, en la siguiente
petición, manda `If-None-Match: <etag>`; si el recurso no cambió, el servidor responde `304 Not
Modified` **sin cuerpo**, que es mucho más barato que volver a descargarlo. Encima de eso se pone un
**TTL** local: durante esos segundos no se pide nada; al caducar, se **revalida** (no se descarga a
ciegas). La caché HTTP completa (`Cache-Control`, `max-age`, `stale-while-revalidate`) es el contrato
del servidor para decidir cuánto vale cada respuesta ([[cache-y-redis|caché y Redis]]).

Tres reglas que no se negocian:

- **No caches lo que no se puede compartir.** Respuestas autenticadas, datos personales, tokens o
  claves no van a una caché común. Como mínimo, la clave de caché incluye la identidad que afecta a
  la respuesta.
- **La caché caduca.** Sin TTL o sin revalidación sirves datos viejos con apariencia de frescos, que
  es peor que ir más lento.
- **Reintentar solo lo seguro.** Un `POST` que crea un pedido no se reintenta a ciegas: la
  idempotencia la tiene que garantizar el servidor (clave de idempotencia), no la esperanza.

El resultado se mide con dos contadores: **peticiones evitadas** (servidas de caché o con `304`) y
**espera total** impuesta por los límites. Un sistema que gasta la mitad de la cuota y no se come
ningún `429` es mejor que uno que va un 10 % más rápido y salta el límite una vez al día.

## Definición formal

**Token bucket.** Con capacidad `C`, tasa de recarga `r` fichas por segundo y `n` fichas disponibles:

:::formula
n(t) = min(C, n(t_prev) + r · (t − t_prev))        espera = max(0, (1 − n) / r)
:::

- Si `n ≥ 1`, la petición sale ya y `n` baja en 1. Si no, se espera lo que falta para que la cubeta
  tenga una ficha: `(1 − n) / r`. La espera se acumula en la cola, no se pierde.

**Backoff exponencial con jitter.** Para el reintento `k = 0, 1, 2…`, con una base y un tope:

:::formula
pausa_k = min(tope, base · 2^k) · (0,5 + 0,5 · U(0, 1))
:::

- El factor aleatorio `U(0, 1)` reparte los reintentos de muchos clientes en el tiempo: sin él, todos
  vuelven en el mismo instante y vuelven a chocar. El `min` evita esperas absurdas si el servicio
  sigue caído.

**Caché con ETag y TTL.** Sea `caduca` el instante hasta el que la entrada es válida:

:::formula
hit   si t < caduca                       revalidar si t ≥ caduca
304   si ETag_guardado = ETag_servidor    200   si el recurso cambió
:::

:::parametros
| Símbolo | Qué es | Unidades | Si sube… |
| --- | --- | --- | --- |
| `C` | Capacidad de la cubeta: la ráfaga máxima | peticiones | Permite ráfagas más largas; no cambia la tasa media, que la fija `r` |
| `r` | Fichas que se reponen por segundo | peticiones/s | Sube el ritmo sostenible. Es el valor que copias del límite de la API, no el que te gustaría |
| `n` | Fichas disponibles ahora | peticiones | Por debajo de 1, la siguiente petición espera `(1 − n) / r` |
| `base`, `tope` | Primer tiempo de espera y techo del backoff | segundos | Con `base` grande se tarda más en volver; con `tope` pequeño se insiste demasiado en una caída larga |
| `k` | Número de reintento | intentos | Duplica la espera en cada intento hasta el tope |
| `TTL` | Segundos que una entrada de caché se usa sin revalidar | segundos | Más TTL es menos red y más riesgo de dato viejo |
| `ETag` | Huella de la versión del recurso | texto opaco | Si cambia, la caché deja de servir y hay que volver a descargar |
| `Retry-After` | Lo que el servidor te dice que esperes | segundos | Si viene, se obedece antes que cualquier fórmula propia |
:::

## Ejemplo

Doce peticiones que llegan a un cliente con cubeta de capacidad 5 y recarga de 2 fichas por segundo.
Las seis primeras salen sin esperar; a partir de ahí, el cliente se pone en cola:

| Llegada | Inicio real | Espera |
| ---: | ---: | ---: |
| 0,0 | 0,0 | 0,00 |
| 0,1 | 0,1 | 0,00 |
| 0,2 | 0,2 | 0,00 |
| 0,3 | 0,3 | 0,00 |
| 0,4 | 0,4 | 0,00 |
| 0,5 | 0,5 | 0,00 |
| 0,6 | 1,0 | 0,40 |
| 1,0 | 1,5 | 0,50 |
| 1,5 | 2,0 | 0,50 |
| 2,0 | 2,5 | 0,50 |
| 2,5 | 3,0 | 0,50 |
| 3,0 | 3,5 | 0,50 |

Resultado: **6 peticiones sin espera, 6 en cola y 2,90 s de espera total** (0,24 s de media por
petición). La cubeta no ha rechazado nada: ha convertido una ráfaga de 12 peticiones en 5,5 segundos
de tráfico ordenado. Sin cubeta, las seis últimas habrían chocado contra el `429`.

Caché con TTL de 1 segundo, 10 peticiones a dos recursos y ETags que cambian cuando cambia el
recurso:

| Respuesta | Peticiones | Qué ha pasado |
| --- | ---: | --- |
| Servida de caché, sin red | 3 | La entrada estaba dentro del TTL: 0 bytes de red |
| `304 Not Modified` | 2 | La entrada caducó, se revalidó con `If-None-Match` y el ETag seguía igual: sin cuerpo |
| `200 OK` | 5 | O no había entrada, o el recurso cambió: descarga completa |

Total: **5 de 10 peticiones se han evitado en cuerpo** (3 sin red y 2 con revalidación barata), un
50 % de bytes menos. Las 5 descargas son las que tocaban: el dato que se pidió había cambiado de
verdad o era la primera vez.

## Código

Primer bloque: el token bucket de verdad, con la cola incluida. Cada petición que llega cuando la
cubeta está vacía se retrasa lo justo, y el cliente no manda dos cosas a la vez.

```python verificable
class TokenBucket:
    """Cubeta de fichas: capacidad maxima y fichas que se reponen por segundo."""

    def __init__(self, capacidad, fichas_por_segundo):
        self.capacidad = capacidad
        self.recarga = fichas_por_segundo
        self.fichas = float(capacidad)
        self.ultimo = 0.0

    def pedir(self, llegada):
        # El cliente no manda antes de terminar la espera anterior: la peticion empieza en
        # max(llegada, ultimo) y desde ahi se recargan las fichas que falten.
        ahora = max(llegada, self.ultimo)
        self.fichas = min(self.capacidad, self.fichas + (ahora - self.ultimo) * self.recarga)
        self.ultimo = ahora
        if self.fichas >= 1:
            self.fichas -= 1
            return ahora, 0.0
        espera = (1 - self.fichas) / self.recarga
        self.fichas = 0.0
        self.ultimo = ahora + espera
        return self.ultimo, espera


bucket = TokenBucket(capacidad=5, fichas_por_segundo=2)
llegadas = [0.0, 0.1, 0.2, 0.3, 0.4, 0.5, 0.6, 1.0, 1.5, 2.0, 2.5, 3.0]
evitadas = 0
total_espera = 0.0
print("llegada  inicio  espera")
for t in llegadas:
    inicio, espera = bucket.pedir(t)
    if espera == 0:
        evitadas += 1
    total_espera += espera
    print(f"{t:7.1f}  {inicio:6.1f}  {espera:6.2f}")

print()
print(f"peticiones: {len(llegadas)} · sin espera: {evitadas} · con espera: {len(llegadas) - evitadas}")
print(f"espera total: {total_espera:.2f} s · espera media por peticion: {total_espera / len(llegadas):.2f} s")
```

:::claves
- `ahora = max(llegada, self.ultimo)` es la línea que convierte una lista de llegadas en una cola de verdad: si el cliente todavía está esperando la petición anterior, la nueva no puede salir antes. Sin ese `max`, la petición se colaría y las esperas saldrían negativas.
- `self.fichas = min(self.capacidad, ...)` recarga con el tiempo transcurrido pero **no acumula** por encima de la capacidad: la cubeta vacía no guarda crédito para una ráfaga futura. Esa es la diferencia entre una cubeta y un contador de ventana fija.
- `if self.fichas >= 1` consume una ficha y devuelve espera 0. `self.fichas` es un `float` para poder valer 0,7; comparar con `>= 1` y no con `> 0` evita dejar salir peticiones sin ficha entera.
- Cuando no hay ficha, `espera = (1 - self.fichas) / self.recarga` y se fija `self.ultimo = ahora + espera`: la cubeta queda en 0 exactamente en el instante en que se gasta la ficha. No se resta la ficha antes de tiempo porque no había ficha que restar.
- `self.ultimo` hace de reloj lógico. Con él, el estado de la cubeta es solo `(fichas, ultimo)`; no hace falta simular el tiempo segundo a segundo, y el resultado es idéntico.
:::

Segundo bloque: la caché con ETag y TTL. Cuenta las peticiones que se evitan y distingue entre «sin
red» y «revalidación barata», que son dos ahorros distintos.

```python verificable
# Servidor simulado: el ETag cambia cuando cambia la version del recurso.
versiones = {
    "precios": [(0.0, "v1"), (2.0, "v2"), (5.0, "v3")],
    "cartera": [(0.0, "a1"), (4.0, "a2")],
}
CUERPO_BYTES = 1000
TTL = 1.0


def etag_en(url, ahora):
    vigente = None
    for instante, etag in versiones[url]:
        if instante <= ahora:
            vigente = etag
    return vigente


cache = {}  # url -> (etag, caduca_en)
peticiones = [(0.0, "precios"), (0.3, "cartera"), (0.8, "precios"), (2.2, "precios"),
              (2.5, "cartera"), (4.1, "precios"), (5.4, "precios"), (5.6, "cartera"),
              (6.0, "precios"), (6.2, "precios")]
sin_red = revalidaciones = descargas = bytes_evitados = 0

for ahora, url in peticiones:
    etag_servidor = etag_en(url, ahora)
    if url in cache and ahora < cache[url][1]:
        sin_red += 1
        bytes_evitados += CUERPO_BYTES
        continue
    if url in cache and cache[url][0] == etag_servidor:
        revalidaciones += 1          # If-None-Match -> 304: sin cuerpo
        bytes_evitados += CUERPO_BYTES
        cache[url] = (etag_servidor, ahora + TTL)
        continue
    descargas += 1                   # 200: cuerpo completo y ETag nuevo
    cache[url] = (etag_servidor, ahora + TTL)

total = len(peticiones)
print("peticiones:", total)
print("servidas de cache sin red:", sin_red)
print("revalidaciones 304       :", revalidaciones)
print("descargas 200            :", descargas)
print(f"bytes evitados: {bytes_evitados} de {total * CUERPO_BYTES} "
      f"({bytes_evitados / (total * CUERPO_BYTES):.0%})")
```

:::claves
- `if url in cache and ahora < cache[url][1]` es el **hit** puro: dentro del TTL no se habla con el servidor. El `and` importa: sin la primera condición, una URL nueva lanzaría `KeyError`.
- `cache[url][0] == etag_servidor` es la revalidación: se manda `If-None-Match` y, si el ETag no cambió, se recibe un `304` sin cuerpo. Se cuenta como petición evitada **en bytes**, no en peticiones de red: la petición se hizo, pero no se descargó el cuerpo.
- `cache[url] = (etag_servidor, ahora + TTL)` en el caso `304` refresca el TTL: el dato sigue vigente porque el servidor confirmó que no cambió. En el caso `200` se guarda el ETag nuevo, que es lo que permite detectar el próximo cambio.
- `etag_en` recorre las versiones en orden y se queda con la última que ya ha ocurrido; si `ahora` es anterior a la primera, devuelve `None` y el cliente descargaría. Es un servidor de juguete: el real decide con la versión que tiene, no con una lista.
- `bytes_evitados / (total * CUERPO_BYTES)` da el ahorro en porcentaje, pero el ahorro real también incluye latencia y cuota: un `304` consume petición en el límite de la API y aun así ahorra cuerpo. Los dos contadores no son intercambiables.
:::

## Errores típicos

- **Reintentar el `429` inmediatamente.** Es el error más caro: el servidor ya te ha dicho que pares
  y tú insistes. Espera lo que diga `Retry-After` o aplica backoff; si no, el bloqueo dura más
  ([[resiliencia-de-servicios|resiliencia de servicios]]).
- **Backoff sin jitter.** Mil clientes con la misma fórmula vuelven en el mismo instante y repiten el
  atasco. La parte aleatoria no es decoración: es lo que reparte la carga.
- **Reintentar un `POST` no idempotente.** Un pago o un pedido reintentado puede duplicarse. Si el
  servidor no acepta clave de idempotencia, no se reintenta; se comprueba el estado.
- **Cachear sin TTL o sin revalidar.** Servir un dato viejo con apariencia de nuevo es peor que
  tardar: el usuario toma decisiones con información caducada y nadie lo nota.
- **Cachear respuestas autenticadas en una caché compartida.** La clave de caché debe incluir lo que
  cambia la respuesta (usuario, idioma, versión); si no, un usuario recibe datos de otro.
- **Confundir el límite de peticiones con el de tokens.** Las APIs de modelos limitan también
  tokens por minuto; respetar el número de peticiones y reventar el de tokens sigue dando errores
  ([[coste-y-latencia|coste y latencia]]).
- **Medir la caché por aciertos sin mirar la frescura.** Un 90 % de *hits* con TTL de una hora puede
  ser un 90 % de respuestas viejas. Mide también cuántas veces el dato había cambiado.
- **Ignorar `Cache-Control`.** El servidor puede prohibir cachear (`no-store`), exigir revalidación o
  dar un `max-age`; pisar esa cabecera con un TTL propio es saltarse el contrato.

## Comprueba que lo sabes

:::quiz
p: Una API te devuelve `429` con `Retry-After: 30`. ¿Qué haces?
o: Reintentar en bucle cada segundo hasta que pase
o: Esperar al menos 30 segundos y reintentar con backoff (y jitter si el cliente no está solo); si el `Retry-After` existe, manda sobre tu fórmula
o: Cambiar de IP y seguir pidiendo
a: 2
e: `Retry-After` es la instrucción del servidor y se obedece. Reintentar antes empeora el bloqueo, y saltarse el límite cambiando de IP incumple los términos del servicio. El backoff propio solo entra cuando no hay cabecera.
:::

:::quiz
p: ¿Qué ahorra una petición condicional con `If-None-Match` cuando el recurso no ha cambiado?
o: Ahorra la petición entera: no se manda nada al servidor
o: Ahorra el cuerpo de la respuesta: el servidor contesta `304` sin cuerpo, pero la petición se hace y cuenta para el límite
o: Ahorra el ETag del servidor
a: 2
e: El `304 Not Modified` elimina la descarga del cuerpo, no la ida y vuelta. Por eso se combina con un TTL local: dentro del TTL no se manda nada; al caducar, se revalida barato.
:::

:::quiz
p: Cubeta de capacidad 5 y recarga 2 fichas/s, llena. Llegan 8 peticiones de golpe. ¿Qué pasa?
o: Se rechazan 3 con `429`
o: Salen 5 al instante y las otras 3 esperan; la última espera 3/2 = 1,5 s desde su llegada
o: Salen las 8 al instante porque la cubeta se recarga sola
a: 2
e: La capacidad permite una ráfaga de 5 sin espera; las 3 siguientes necesitan una ficha entera cada una y la recarga es de 2 fichas por segundo, así que la tercera de la cola arranca 1,5 s después. El token bucket encola, no rechaza.
:::

:::aviso
Una caché y un rate limit se parecen en que ambos ahorran trabajo, y se diferencian en lo que
arriesgan: la caché arriesga **frescura** y el límite arriesga **bloqueo**. Declara el TTL, respeta
el `Retry-After` y mide las dos cosas (datos viejos servidos y peticiones rechazadas). Optimizar solo
la velocidad es la forma más rápida de servir datos incorrectos con mucha eficiencia.
:::
