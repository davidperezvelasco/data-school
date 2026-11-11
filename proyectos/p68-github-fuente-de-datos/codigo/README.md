# P68 · GitHub como fuente de datos — código ejecutable

Una ingesta real de la API REST de GitHub, con lo que hace falta para no quemarla: paginación por
`Link`, lectura de la cuota, caché condicional con `ETag`/`If-None-Match`, espera tras un `403`/`429` y
deduplicación por `id`. El resultado es un snapshot fechado y un catálogo curado con la licencia de cada
repositorio. Funciona **sin red** con las páginas de ejemplo. Es el código que acompaña a la ficha
[`../../fichas-guardados/p68-github-fuente-de-datos.md`](../../fichas-guardados/p68-github-fuente-de-datos.md).

## Requisitos

- **Python 3.10 o superior** (probado con Python 3.12.10). **Solo biblioteca estándar**: no hay nada que
  instalar para el modo sin red.
- Para el modo con red, conexión a internet y, opcionalmente, un token personal de GitHub. Sin token la
  API permite 60 peticiones/h por IP; con token, 5.000/h.

## Instalación

```powershell
cd proyectos/p68-github-fuente-de-datos/codigo
python -m pip install -r requirements.txt
```

`requirements.txt` no pide ningún paquete: el proyecto usa `urllib`, `json`, `csv` y `argparse`. El
comando termina sin instalar nada, que es justo lo que se quiere comprobar.

## Orden de ejecución

Primero, sin red (no gasta cuota y es el modo que usa la verificación):

```powershell
python ingesta.py --sin-red
```

Recorre las 3 páginas de `datos-ejemplo/`, simula un `429` con espera de 2 s, deja el snapshot, la caché
y el catálogo en `data/` y la cuota en `resultados/cuota.csv`. Si se repite, las páginas ya descargadas
se resuelven con `304` y el catálogo sale idéntico.

Después, contra la fuente real (opcional):

```powershell
$env:GITHUB_TOKEN = "tu-token-personal"   # opcional; sin él, 60 peticiones/h
python ingesta.py --org apache --paginas 3
```

Opciones útiles: `--paginas N` (tope por ejecución), `--destino CARPETA` (por defecto, esta carpeta),
`--org NOMBRE` (organización o usuario). El token también se puede poner en `.env`; el fichero no se
empaqueta en el ZIP y el script no imprime nunca su valor.

## Cómo se verifica

```powershell
python verificar.py
```

La puerta ejecuta la ingesta dos veces en una carpeta temporal, con el transporte local y sin red, y
comprueba: 3 páginas y 8 repositorios brutos, el `429` con espera de 2 s, 7 únicos tras deduplicar por
`id`, 3 en el catálogo y 4 excluidos con su motivo, la caché con 3 ETag y la segunda pasada resuelta con
`304,304,304`. Termina en `RESULTADO: VERDE` (código 0) o `RESULTADO: ROJO` (código 1). La salida real
está en [`resultados/ejemplo-salida.txt`](resultados/ejemplo-salida.txt).

## Datos de ejemplo

- `datos-ejemplo/paginas.json`: el fixture. Fecha de la captura (2026-11-06), límite de 60, URL inicial
  y, por página, el fichero, su `ETag`, el `Link` siguiente y el `429` simulado de la página 2.
- `datos-ejemplo/pagina-1.json`, `pagina-2.json`, `pagina-3.json`: **3 páginas** capturadas de la API
  (arrays de repositorios con `id`, `full_name`, `license.spdx_id`, `archived`, `fork`, `pushed_at`…),
  con **8 repositorios brutos**: uno repetido entre páginas, uno sin licencia, uno con GPL-3.0, uno
  archivado y un fork. De ahí salen 7 únicos, 3 en el catálogo y 4 excluidos.
- Son datos de ejemplo de la API, no una descarga completa de ninguna organización: sirven para
  ejecutar y entender el flujo sin red.

## Fuente real y licencia

- **`github-api` (GitHub REST)** — <https://api.github.com/>. Sin clave, **60 peticiones/h** por IP; con
  token personal gratuito, **5.000 peticiones/h**. La cabecera `X-RateLimit-Limit` lo confirma.
- El uso de la API se rige por los **GitHub Terms of Service** (sección H, API Terms): acceso permitido,
  sin abuso, sin spam y sin compartir tokens para saltar el límite.
- El **contenido de cada repositorio** tiene la licencia que declara ese repositorio. El catálogo guarda
  solo `spdx_id`, URL y fecha; no se redistribuye código ajeno.
- Las claves no van en el repositorio: variable de entorno `GITHUB_TOKEN` o `.env` local. El modo
  `--sin-red` no necesita credencial.

## Mapa paso → lección

| Paso del código | Qué se aprende | Lección del temario |
| --- | --- | --- |
| 1 · Alcance y transporte | Elegir fuente, credencial y presupuesto antes de pedir | [`APIs y peticiones HTTP`](../../../conceptos/f03/apis-y-peticiones-http.md) |
| 2 · Cuota | Leer el límite en las cabeceras y no gastarlo a ciegas | [`Rate limit y caché de API`](../../../conceptos/f03/rate-limit-y-cache-de-api.md) |
| 3 · Paginación con `Link` | Recorrer una API paginada sin adivinar el número de páginas | [`APIs REST`](../../../conceptos/f11/apis-rest.md) |
| 4 · Caché con `ETag` | Petición condicional y reutilización del cuerpo | [`Caché y Redis`](../../../conceptos/f11/cache-y-redis.md) |
| 5 · Reintento tras `403`/`429` | Espera basada en cabecera y reanudación sin duplicar | [`Idempotencia y reintentos`](../../../conceptos/f04/idempotencia-y-reintentos.md) |
| 6 · Deduplicación por `id` | Clave estable frente a nombres que cambian | [`JSON y datos anidados`](../../../conceptos/f03/json-y-datos-anidados.md) |
| 7 · Curaduría de licencias | Público no es libre; licencia y límite por ítem | [`Gobierno y privacidad`](../../../conceptos/f04/gobierno-y-privacidad.md) |
| 8 · Verificador offline | Contrato de la entrega y recuentos que cuadran | [`Contratos de datos`](../../../conceptos/f04/contratos-de-datos.md) |

## Estructura

```text
codigo/
├── ingesta.py              # paginación, caché ETag, backoff, deduplicación y curaduría
├── datos-ejemplo/          # 3 páginas JSON capturadas + el fixture de cabeceras
├── .env.example            # cómo se llama la variable del token (no se rellena en el ZIP)
├── verificar.py            # la puerta del proyecto (offline)
└── resultados/             # ejemplo-salida.txt y cuota.csv (generado)
```

## Fallos típicos

- **`403` nada más empezar**: la IP ya gastó las 60 peticiones/h; espera al `X-RateLimit-Reset` o usa un
  token. El modo `--sin-red` no tiene este problema.
- **Segunda pasada con estados `200`**: no se está enviando `If-None-Match` o la caché no tiene el
  `ETag` y el cuerpo juntos; revisa `data/cache/etag.json`.
- **Duplicados en el catálogo**: se está deduplicando por `full_name`; usa `id`.
- **Catálogo con repositorios sin licencia**: el filtro de `LICENCIAS_PERMITIDAS` no se aplicó o
  `license` llegó como `null`; el código lo trata con `(r.get("license") or {})`.
- **`URLError` en modo red**: no hay conexión o la URL no es de `api.github.com`; el modo sin red no
  toca la red y sirve para comprobar el resto del flujo.
- **`401` con token**: el token caducó o está mal copiado; bórralo de la variable de entorno y prueba
  sin token antes de rotarlo.
