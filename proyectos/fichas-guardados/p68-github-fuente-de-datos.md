# P68 · GitHub como fuente de datos: ingesta con rate limit, caché y curaduría

| Campo | Valor |
| --- | --- |
| ID | P68 |
| Ruta | datos |
| Nivel | intermedio |
| Roles | ingeniero de datos, científico de datos |
| Tiempo | 8 h |
| Dataset local | Datos propios: snapshot JSON fechado de la API, caché de ETag y catálogo curado; no hay CSV |
| API real | `github-api` — GitHub REST, sin clave 60 peticiones/h por IP y con token personal gratuito 5.000 peticiones/h; uso bajo los GitHub Terms of Service y contenido según la licencia de cada repositorio |
| Entregable | repo con la ingesta paginada, la caché con ETag, la reanudación y el catálogo curado de repositorios |

## Qué demuestra

Que usas una API real sin quemarla: paginas con la cabecera `Link`, lees la cuota antes de gastar y
guardas el estado para reanudar. Que la caché condicional con `ETag` evita volver a descargar lo que no
ha cambiado, y que un `403` o un `429` se espera con criterio, no con un bucle caliente. Y que un
snapshot se convierte en un catálogo curado —con licencia y límite por repositorio— en vez en un volcado
de JSON.

## Enunciado

Toma una organización o un usuario de GitHub con más de una página de repositorios (por ejemplo,
`apache`) y construye un **snapshot** paginado de sus repositorios con la API REST: unos 100 por página
(`per_page=100`), sin pasar del presupuesto de peticiones de la hora. Guarda el snapshot con su fecha,
una caché de `ETag` por URL y un estado de reanudación. De ahí sale un **catálogo curado**: repositorios
deduplicados por `id`, sin forks ni archivados, y solo con licencias que permitan reutilizar con
atribución; cada fila anota licencia, URL y fecha de consulta.

La dificultad no está en pedir una página: está en el **límite**. Sin token, la API da 60 peticiones por
hora y por IP; con un token personal gratuito, 5.000. Una ingesta que reintenta en bucle o que pagina sin
mirar `Link` gasta cuota de más y se queda a mitad. La cabecera `X-RateLimit-Remaining` se lee antes y
después de cada bloque, el `ETag` se guarda para no repetir descargas, y el `403` o el `429` se esperan
hasta `X-RateLimit-Reset` o lo que diga `Retry-After`.

La tercera dificultad es la **curaduría**. Que un repositorio sea público no significa que su licencia
permita reutilizarlo: hay repos sin licencia, con licencias no permisivas o con licencias que caducan.
El catálogo excluye esos casos con su motivo, no los cuela en la tabla. Y el snapshot es una foto: las
estrellas y el `pushed_at` cambian, así que la fecha de la consulta es parte del dato.

Aquí el dato es real y externo: repositorios de GitHub por API. El catálogo local guarda el snapshot y
la caché, no el código de los repositorios. No hay CSV: los datos propios los genera la propia ingesta.

## Datos y preparación

- **No hay CSV.** Los datos propios son tres cosas: `data/snapshot/<fecha>/repos-pNNN.json` (una página
  por fichero, respuesta tal cual), `data/cache/etag.json` (ETag y cuerpo por URL) y `data/catalogo.csv`
  (repositorios curados). El README declara la fecha y el alcance del snapshot.
- **API real — `github-api` (GitHub REST):** <https://api.github.com/>. Sin clave, 60 peticiones/h por
  IP; con token personal gratuito, 5.000 peticiones/h. El uso de la API se rige por los GitHub Terms of
  Service (sección H, API Terms) y el contenido de cada repositorio por su propia licencia; las claves
  no se guardan en el repositorio.
- **Endpoints que se usan:** `GET /rate_limit` (424 B, cuota), `GET /orgs/{org}/repos` o
  `GET /users/{login}/repos` (con `per_page=100` y `page`), y `GET /repos/{owner}/{repo}` para el
  detalle de un repositorio concreto. No se piden contenidos, commits ni issues: solo metadatos.
- **Campos del snapshot:** `id`, `full_name`, `html_url`, `description`, `license.spdx_id`,
  `archived`, `fork`, `stargazers_count`, `pushed_at`, `language`. El `id` es la clave estable; el
  `full_name` cambia si el repositorio se renombra.
- **Cabeceras que deciden el trabajo:** `X-RateLimit-Limit`, `X-RateLimit-Remaining` y
  `X-RateLimit-Reset` (época en segundos) en cada respuesta; `Link` con `rel="next"` para la paginación;
  `ETag` en la respuesta y `If-None-Match` en la petición condicional; `Retry-After` cuando el servidor
  lo manda en un `429`.
- **Errores que hay que distinguir:** `403` por límite primario agotado (con
  `X-RateLimit-Remaining: 0`) y `429` por límite secundario o ráfaga. El código de espera se saca de la
  cabecera, no de una constante de 60 segundos.
- **Lo que no hay:** contenido de los ficheros, historial de commits, issues, pull requests ni
  descargas. Tampoco garantía de licencia: `license` puede ser `null` o `NOASSERTION`.
- **Límite declarado:** un snapshot es una foto fechada, no un histórico; las estrellas y `pushed_at`
  cambian, y sin fecha de consulta el catálogo no se puede reproducir.

## Cómo se hace, paso a paso

**Paso 1 · Fija el alcance, el contrato y el presupuesto.** Antes de la primera petición, una tabla en
`DECISIONES.md`: organización, endpoints, campos, cuántas páginas se van a pedir y cuántas peticiones
quedan para verificar. El presupuesto se calcula, no se descubre a mitad.

```text
alcance        apache (organización con más de una página de repositorios)
endpoint       GET /orgs/apache/repos?per_page=100&page=N
campos         id, full_name, html_url, license.spdx_id, archived, fork, stargazers_count, pushed_at
presupuesto    60 peticiones/h sin token; el snapshot se corta en 5 páginas y deja margen
salida         data/snapshot/2026-11-06/repos-pNNN.json + data/cache/etag.json
```

```powershell
if ($env:GITHUB_TOKEN) { "token presente: 5.000 peticiones/h" } else { "sin token: 60 peticiones/h" }
```

Salida esperada: `token presente: 5.000 peticiones/h` o `sin token: 60 peticiones/h`. **Fallo típico:**
pegar el token en el README o en el script; se lee de la variable de entorno y no se imprime nunca.

**Paso 2 · Lee la cuota antes de gastar.** `GET /rate_limit` no consume cuota y devuelve el estado; las
cabeceras de cualquier respuesta lo confirman. Se mira la cabecera, no solo el JSON.

```powershell
curl.exe -sS -D cabeceras.txt -o NUL https://api.github.com/rate_limit
Select-String -Path cabeceras.txt -Pattern "x-ratelimit-(limit|remaining|reset)"
```

Salida esperada: `X-RateLimit-Limit: 60`, `X-RateLimit-Remaining: 60` (el endpoint de cuota no consume
cuota) y `X-RateLimit-Reset` en época (segundos). **Fallo típico:** confundir el límite del recurso
`search` con el de `core`, o gastar una petición real para «comprobar» la cuota antes de cada página.

**Paso 3 · Pagina con `Link`, no con un contador a ciegas.** La cabecera `Link` trae la URL de la página
siguiente con `rel="next"`; cuando no está, se ha llegado a la última. El bucle no adivina el número de
páginas.

```python
import requests

BASE = "https://api.github.com"
sesion = requests.Session()
sesion.headers.update({
    "Accept": "application/vnd.github+json",
    "X-GitHub-Api-Version": "2022-11-28",
    "User-Agent": "data-school-p67",
})

def paginas(url, sesion):
    while url:
        r = sesion.get(url, timeout=30)
        r.raise_for_status()
        yield r
        url = r.links.get("next", {}).get("url")
```

Salida esperada: la primera página con 100 repositorios y `next` presente; el bucle termina en la página
cuyo `next` no existe. La prueba del 2026-11-06 sobre `apache` devolvió 100 repositorios en la página 1 y
un `Link` con `rel="next"` a la página 2 y `rel="last"` a la 32. **Fallo típico:** paginar con
`page += 1` hasta una página vacía: gasta una petición de más y, si hay huecos, se salta repositorios. La
fuente de verdad es `Link`.

**Paso 4 · Cachea con `ETag` e `If-None-Match`.** Se guarda el `ETag` y el cuerpo de cada URL; en la
siguiente ejecución se manda `If-None-Match` y, si nada cambió, la API responde `304` y se reutiliza el
cuerpo guardado.

```python
def obtener(url, sesion, cache):
    etag = cache.get(url, {}).get("etag")
    headers = {"If-None-Match": etag} if etag else {}
    r = sesion.get(url, headers=headers, timeout=30)
    if r.status_code == 304:
        return cache[url]["cuerpo"]
    r.raise_for_status()
    cache[url] = {"etag": r.headers["ETag"], "cuerpo": r.json()}
    return r.json()
```

Salida esperada en la segunda ejecución: `304` en las páginas ya descargadas y el mismo cuerpo servido
desde `data/cache/etag.json`. La prueba del 2026-11-06 midió también la cuota: el `304` bajó
`X-RateLimit-Remaining` de 57 a 56, así que la caché ahorra cuerpo y ancho de banda, no cuota. Se vuelve
a medir en la ejecución propia y se anota en la bitácora; no se supone. **Fallo típico:** guardar el
`ETag` sin el cuerpo —el `304` deja la variable vacía— o cachear por número de página, de forma que un
cambio de URL invalida la caché sin motivo.

**Paso 5 · Reanuda después de un `403` o un `429`.** Cuando la cuota se agota o la ráfaga es demasiado
alta, se espera lo que diga la cabecera y se continúa desde el checkpoint. La espera sale de
`Retry-After` o de `X-RateLimit-Reset`, no de un número fijo.

```python
import json, os, time

def esperar(r):
    if r.status_code not in (403, 429):
        return
    if "Retry-After" in r.headers:
        espera = int(r.headers["Retry-After"])
    else:
        espera = max(1, int(r.headers.get("X-RateLimit-Reset", "0")) - int(time.time()))
    time.sleep(min(espera, 3600))

def guardar_checkpoint(estado, ruta="data/checkpoint.json"):
    temporal = ruta + ".tmp"
    with open(temporal, "w", encoding="utf-8") as f:
        json.dump(estado, f)
    os.replace(temporal, ruta)  # escritura atómica
```

Salida esperada: `remaining: 0`, un `reset` con su hora, la espera calculada y la reanudación desde la
última página guardada sin repetirla. **Fallo típico:** reintentar en bucle inmediato, que es justo lo
que agrava el límite secundario; o dormir 60 segundos fijos cuando el `reset` está a cinco minutos.

**Paso 6 · Deduplica por `id`, no por nombre.** Un repositorio renombrado cambia de `full_name` y sigue
siendo el mismo; el `id` es la clave. Si dos páginas se solapan por un reintento, gana la foto más
reciente.

```python
vistos = {}
for repo in repositorios:
    previo = vistos.get(repo["id"])
    if previo is None or repo["pushed_at"] > previo["pushed_at"]:
        vistos[repo["id"]] = repo
```

Salida esperada: `vistos` con el número de repositorios únicos y 0 duplicados; una consulta al snapshot
confirma que la suma de páginas y el total deduplicado coinciden. **Fallo típico:** deduplicar por
`full_name` o por `html_url`; un renombrado se cuela dos veces y el catálogo infla el recuento.

**Paso 7 · Cura licencias y límites.** El catálogo no es el snapshot: se excluyen forks y archivados, y
solo entran licencias permisivas declaradas. Cada fila lleva su licencia y su fecha de consulta.

```python
PERMITIDAS = {"MIT", "Apache-2.0", "BSD-3-Clause", "BSD-2-Clause", "ISC", "MPL-2.0"}
catalogo = [
    r for r in vistos.values()
    if not r["fork"] and not r["archived"]
    and (r.get("license") or {}).get("spdx_id") in PERMITIDAS
]
```

Salida esperada: `data/catalogo.csv` con `id, full_name, html_url, spdx_id, stars, pushed_at,
consultado` y un recuento de excluidos con motivo (`sin licencia`, `archivado`, `fork`, `licencia no
permitida`). **Fallo típico:** tratar «público» como «libre» e incluir repos sin licencia; el contenido
tiene los derechos de su autor y no se redistribuye.

**Paso 8 · Verifica y documenta.** `verificar.py` comprueba el snapshot, el catálogo, los excluidos y la
cuota usada, y devuelve 0 solo si todo cuadra. La verificación no llama a la API: trabaja sobre los
ficheros guardados.

```powershell
python verificar.py
```

Salida esperada: `snapshot: N repositorios · catálogo: M · excluidos: N-M`, `peticiones usadas: 5 ·
304: 2`, `OK` y código de salida 0. **Fallo típico:** verificar contra la API en vivo, que gasta cuota y
hace que la comprobación no sea reproducible; o no guardar la fecha y no poder repetir el snapshot.

## Código y lecciones por paso

El proyecto completo está en
[`p68-github-fuente-de-datos/codigo/`](../p68-github-fuente-de-datos/codigo/README.md) y se descarga
entero en
[`p68-github-fuente-de-datos-codigo.zip`](../p68-github-fuente-de-datos/p68-github-fuente-de-datos-codigo.zip).
El modo `python ingesta.py --sin-red` funciona con las 3 páginas de `datos-ejemplo/`; `python verificar.py`
deja 19 comprobaciones en verde y la salida real está en `resultados/ejemplo-salida.txt`.

| Paso del código | Qué hace | Lección del temario |
| --- | --- | --- |
| 1 · Alcance y transporte | Elige modo sin red o API real y declara el presupuesto | [APIs y peticiones HTTP](../../conceptos/f03/apis-y-peticiones-http.md) |
| 2 · Cuota | Lee `X-RateLimit-*` antes de gastar | [Rate limit y caché de API](../../conceptos/f03/rate-limit-y-cache-de-api.md) |
| 3 · Paginación con `Link` | Recorre páginas sin adivinar cuántas hay | [APIs REST](../../conceptos/f11/apis-rest.md) |
| 4 · Caché con `ETag` | `If-None-Match`, 304 y reutilización del cuerpo | [Caché y Redis](../../conceptos/f11/cache-y-redis.md) |
| 5 · Reintento tras 403/429 | Espera de la cabecera y reintento sin duplicar | [Idempotencia y reintentos](../../conceptos/f04/idempotencia-y-reintentos.md) |
| 6 · Deduplicación por `id` | Clave estable y foto más reciente | [JSON y datos anidados](../../conceptos/f03/json-y-datos-anidados.md) |
| 7 · Curaduría | Excluye sin licencia, fork y archivado con motivo | [Gobierno y privacidad](../../conceptos/f04/gobierno-y-privacidad.md) |
| 8 · Verificador offline | Comprueba caché, 304 y catálogo sin red | [Contratos de datos](../../conceptos/f04/contratos-de-datos.md) |

## Roadmap de 3 fases

| Fase | Objetivo | Entregable |
| --- | --- | --- |
| 1 · Cuota y paginación | leer la cuota y recorrer todas las páginas con `Link` | snapshot completo con su fecha y sus páginas |
| 2 · Caché y reanudación | cachear con ETag y reanudar tras 403/429 | segunda ejecución sin descargas repetidas y checkpoint |
| 3 · Catálogo curado | deduplicar, filtrar licencias y documentar | catálogo con licencia, límite y recuento de excluidos |

## Hitos

| Hito | Título | Criterio de cierre |
| --- | --- | --- |
| H1 | Contrato y presupuesto | endpoints, campos, páginas y cuota por ejecución están declarados |
| H2 | Paginación con `Link` | recorre todas las páginas y termina cuando `next` no existe |
| H3 | Caché con ETag | la segunda ejecución recibe `304` y reutiliza el cuerpo guardado |
| H4 | Reanudación tras el límite | tras `403`/`429` espera lo indicado y continúa desde el checkpoint sin duplicar |
| H5 | Catálogo curado | deduplicado por `id`, con licencia y fecha, y excluidos contados con motivo |

## Criterios de terminado

> **Criterio del catálogo (lote de guardados):** «La ingesta pagina con `Link`, lee y respeta el rate
> limit, cachea con `ETag` y se reanuda desde un checkpoint; el catálogo está deduplicado por `id`, con
> licencia y fecha de consulta, y la verificación devuelve 0.»

- [ ] El snapshot guarda todas las páginas con su fecha y su recuento; el número de páginas coincide con
      el que anuncia `Link`, no con un contador adivinado.
- [ ] Cada ejecución lee `X-RateLimit-Remaining` antes y después y la bitácora anota la cuota gastada;
      el presupuesto está escrito en `DECISIONES.md`.
- [ ] La segunda ejecución usa `If-None-Match`, recibe `304` en las páginas sin cambios y reutiliza el
      cuerpo; se mide y se anota si el `304` descuenta cuota.
- [ ] Un `403` o un `429` simulado se espera según `Retry-After` o `X-RateLimit-Reset` y la ingesta
      continúa desde el checkpoint; el recuento final no se duplica.
- [ ] El catálogo deduplica por `id`, excluye `fork` y `archived`, y solo incluye licencias permisivas;
      cada fila lleva `spdx_id`, URL y fecha de consulta.
- [ ] Los excluidos se cuentan con su motivo y la suma `catálogo + excluidos` cuadra con el snapshot
      deduplicado.
- [ ] El token no aparece en ningún fichero versionado; se lee de la variable de entorno.
- [ ] `verificar.py` devuelve 0 sin llamar a la API y `README.md` reproduce la ingesta con comandos.

## Entregables

- `ingesta.py` con `paginas()`, `obtener()` con caché ETag, `esperar()` y `guardar_checkpoint()`.
- `data/snapshot/<fecha>/repos-pNNN.json` y `data/cache/etag.json`.
- `data/catalogo.csv` con licencia, URL y fecha de consulta; `data/excluidos.csv` con el motivo.
- `resultados/cuota.csv` con la cuota antes y después de cada ejecución y los `304` recibidos.
- `DECISIONES.md` con alcance, endpoints y presupuesto; `verificar.py` y `README.md`.

## Rúbrica

| ID | Criterio | Peso | % | Cómo se comprueba |
| --- | --- | --- | --- | --- |
| R1 | pagina con el `Link` | 3 | 23 % | autoevaluado: el snapshot guarda todas las páginas y termina cuando `next` no existe |
| R2 | cachea con `ETag` | 3 | 23 % | autoevaluado: la segunda ejecución recibe `304` y reutiliza el cuerpo guardado |
| R3 | respeta y reanuda el rate limit | 3 | 23 % | autoevaluado: la cuota se lee, el `403`/`429` se espera y el checkpoint continúa sin duplicar |
| R4 | deduplica el snapshot | 2 | 16 % | automático: el verificador comprueba que el catálogo no repite `id` y que la suma cuadra |
| R5 | cura licencias y límites | 2 | 15 % | autoevaluado: cada fila lleva `spdx_id`, URL y fecha, y los excluidos tienen motivo |

## Riesgos típicos

- **Token en el repositorio:** pegarlo en el README o en el script lo publica; va en una variable de
  entorno y se rota si se filtra.
- **Paginar con un contador:** `page += 1` hasta una página vacía gasta una petición de más y puede
  saltarse repositorios; el `Link` es la fuente de verdad.
- **Ignorar la cuota:** descubrir el límite a mitad de la ingesta deja un snapshot incompleto sin
  saberlo.
- **Reintentar en caliente:** un bucle inmediato tras `403` agrava el límite secundario y alarga el
  bloqueo; se espera lo que diga la cabecera.
- **Caché sin cuerpo:** guardar el `ETag` y no el JSON hace que el `304` devuelva vacío y el snapshot se
  quede a medias.
- **Deduplicar por nombre:** un repositorio renombrado entra dos veces; la clave estable es `id`.
- **Confundir público con libre:** incluir repos sin licencia o redistribuir su código no es curaduría;
  cada fila necesita su licencia.
- **Snapshot sin fecha:** las estrellas y el `pushed_at` cambian; sin fecha de consulta el catálogo no se
  reproduce ni se puede comparar.

## Repositorios que te sirven para esto

Consulta al RAG local de Inforepositorios (2026-11-06):
`python F:\Inforepositorios\consultar.py "ingesta paginada de la API de GitHub con rate limit y caché" -n 5 --json` · o `node tools/sugerir-repos.mjs P68`.

La consulta no devolvió repositorios que sirvan para esta lección. Los cinco candidatos fueron un cliente
TUI de APIs (MIT), un sistema de autenticación sin contraseña (Apache-2.0), un framework full-stack
(MIT), una librería de compresión (BUSL-1.1) y un guardado de TikTok sobre cache deception que no es un
repositorio. Ninguno enseña a paginar GitHub con `Link`, respetar su cuota y cachear con `ETag`; para eso
sirve la documentación de la API de GitHub sobre paginación, límites y peticiones condicionales, que no es
un repositorio. El contrato del hueco está en [`RAG-REPOSITORIOS.md`](../RAG-REPOSITORIOS.md).

## Enlaces

- [P67 · Lakehouse local: bronze, silver y gold con DuckDB](p67-lakehouse-duckdb.md) — qué hacer con el
  snapshot una vez descargado: capa bronze y catálogo.
- [Contrato del RAG](../RAG-REPOSITORIOS.md) · [Necesidades del RAG](../rag-necesidades.json)
- [Código y lecciones del proyecto](../p68-github-fuente-de-datos/codigo/README.md) ·
  [ZIP para descargar](../p68-github-fuente-de-datos/p68-github-fuente-de-datos-codigo.zip)
- [Índice del lote](README.md)
