# P66 · Homelab con Docker — código ejecutable

Tres servicios en un `docker-compose.yml` —PostgreSQL, una web pequeña en Python y Caddy como proxy—
con los datos en un volumen con nombre, TLS local y una copia de seguridad que se prueba restaurando en
un volumen limpio. Es el código que acompaña a la ficha
[`../../fichas-guardados/p66-homelab-docker.md`](../../fichas-guardados/p66-homelab-docker.md).

## Requisitos

- **Docker** con Compose v2 (`docker compose version` responde 2.x). Probado con Docker 27.4.0.
- 2 GB de RAM libres; las imágenes son pequeñas (`postgres:16-alpine`, `python:3.12-slim`,
  `caddy:2-alpine`).
- Para el modo de verificación completa, conexión a internet la primera vez (para descargar imágenes y
  compilar la web). Después se puede trabajar sin red.
- No hace falta Python en el host: el verificador usa solo la biblioteca estándar.

## Instalación y arranque

```powershell
cd proyectos/p66-homelab-docker/codigo
Copy-Item .env.example .env        # pon una contraseña propia dentro
docker compose up -d --build
docker compose ps                  # los tres servicios tienen que quedar "healthy"
```

Comprobaciones rápidas:

```powershell
curl.exe "http://localhost:18080/json"      # las 3 filas de ejemplo
curl.exe -k "https://tablon.localhost:18443/salud"   # si tu sistema resuelve tablon.localhost
curl.exe -I "http://localhost:18080/"       # cabeceras de seguridad
```

Si `tablon.localhost` no resuelve en tu equipo, comprueba el TLS con:
`curl.exe -k --resolve tablon.localhost:18443:127.0.0.1 https://tablon.localhost:18443/salud`.

## Cómo se verifica

```powershell
python verificar.py             # sin Docker: valida compose, Caddyfile, app y datos
python verificar.py --docker    # completo: arranca, inserta, baja y sube, copia y restaura
```

El modo completo tarda unos minutos y deja la copia en `copias/backup.sql`. La salida real de una
ejecución está en [`resultados/ejemplo-salida.txt`](resultados/ejemplo-salida.txt).

## Datos de ejemplo

- `datos-ejemplo/tablon-inicial.csv`: las tres filas que documenta el proyecto.
- `sql/init.sql`: esquema y siembra inicial de PostgreSQL (solo corre con el volumen vacío).
- No hay que descargar nada para arrancar.

## Fuente real y licencia

- Imágenes: `postgres:16-alpine` (licencia PostgreSQL), `python:3.12-slim` (PSF-2.0),
  `caddy:2-alpine` (Apache-2.0). `psycopg[binary]` es LGPL con excepciones.
- El TLS es **local** (`local_certs` de Caddy): no es un certificado público y no sirve para internet.
  En un servidor real se sustituye por un dominio con ACME y un DNS que apunte a la máquina.

## Mapa paso → lección

| Paso del código | Qué se aprende | Lección del temario |
| --- | --- | --- |
| 1 · Inventario y decisiones | Qué es un contenedor y qué no es | [`contenedores`](../../../conceptos/f11/contenedores.md) |
| 2 · Servicios y healthchecks | Componer servicios y declarar su salud | [`docker-para-datos`](../../../conceptos/f04/docker-para-datos.md) |
| 3 · Persistencia | Contenedor efímero, volumen con nombre | [`copias-de-seguridad-y-recuperacion`](../../../conceptos/f11/copias-de-seguridad-y-recuperacion.md) |
| 4 · Proxy y TLS | Terminación TLS y cabeceras | [`seguridad-owasp`](../../../conceptos/f11/seguridad-owasp.md) |
| 5 · Copia y restauración | Qué significa probar una copia | [`copias-de-seguridad-y-recuperacion`](../../../conceptos/f11/copias-de-seguridad-y-recuperacion.md) |
| 6 · Bitácora y medidas | RTO y RPO medidos, no supuestos | [`reproducibilidad-del-entrenamiento`](../../../conceptos/f07/reproducibilidad-del-entrenamiento.md) |
| 7 · Comprobador | Puertas automáticas en local | [`contenedores`](../../../conceptos/f11/contenedores.md) |

## Estructura

```text
codigo/
├── docker-compose.yml      # db + web + proxy, volúmenes y healthchecks
├── Caddyfile               # proxy inverso y TLS local
├── sql/init.sql            # esquema y siembra
├── app/                    # la web (Dockerfile, app.py, requirements)
├── datos-ejemplo/          # datos para arrancar sin descargar nada
├── verificar.py            # la puerta del proyecto
└── resultados/             # salida real de la verificación
```

## Fallos típicos

- **`docker compose up` falla por `POSTGRES_PASSWORD`**: no has copiado `.env.example` a `.env`.
- **Puerto ocupado**: cambia `18080`/`18443` en el compose o para el servicio que los use.
- **El navegador no abre `tablon.localhost`**: es un certificado local; usa `-k` con `curl` o
  `--resolve`, y no lo uses desde otra máquina.
- **La fila no sobrevive**: has usado `docker compose down -v` (borra volúmenes) o un volumen anónimo.
- **`pg_isready` sano y la web con 503**: la base aún está arrancando; espera al `healthcheck` de la web.
