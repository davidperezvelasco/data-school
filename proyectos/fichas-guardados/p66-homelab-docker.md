# P66 · Homelab con Docker: tres servicios, volúmenes, proxy y copias que se restauran

| Campo | Valor |
| --- | --- |
| ID | P66 |
| Ruta | datos |
| Nivel | intermedio |
| Roles | ingeniero de datos, ingeniero de IA |
| Tiempo | 10 h |
| Dataset local | Datos propios: manifiestos `compose.yml`, registros de servicio y copias generadas por el propio proyecto; no hay CSV ni API |
| API real | Ninguna: todo corre en la máquina, en local |
| Entregable | stack con tres servicios detrás de proxy, volúmenes persistentes y una copia restaurada, con bitácora y comprobador |

## Qué demuestra

Que sabes montar servicios que sobreviven a un reinicio: distinguir el contenedor de sus datos, poner un
proxy delante para no exponer puertos sueltos, y demostrar con una prueba —no con una promesa— que la
copia de seguridad se restaura. Es el oficio que separa «lo levanté una tarde» de «esto puede quedarse
encendido».

## Enunciado

Monta un stack pequeño y real con **Docker Compose**: una base de datos, un servicio web que use esa base
y un monitor de disponibilidad, los tres detrás de un proxy inverso con TLS local. El stack tiene que
sobrevivir a `docker compose down` sin perder datos, y su copia de seguridad tiene que restaurarse en un
volumen limpio con los mismos registros. Cierra con una bitácora de decisiones y un comprobador que
devuelva 0 solo cuando todo lo anterior se cumple.

La dificultad no está en escribir el `compose.yml`: está en **los datos**. Un contenedor es efímero por
diseño; si los datos viven dentro, un `down` con volúmenes anónimos los borra. Y una copia que nunca se ha
restaurado no es una copia. El proyecto se aprueba o se suspende en esas dos pruebas.

Todo es local: no hay CSV del catálogo ni API externa, porque el dato que se maneja son los propios
servicios. Lo que se entrega es el stack, los manifiestos, la bitácora y la evidencia de las pruebas.

## Datos y preparación

- **No hay CSV ni API.** Los «datos» son los volúmenes de los servicios y los registros que generan; el
  proyecto los crea y los declara. La cabecera lo dice: sin dataset y sin API, como los de simulación.
- **Servicios mínimos:** PostgreSQL (o SQLite si el servicio lo permite) como almacén; un servicio web que
  lea y escriba en él; Uptime Kuma como monitor. Nada de imágenes gigantes: el stack tiene que arrancar
  en un portátil.
- **Volúmenes:** un volumen con nombre por cada dato que deba sobrevivir. Los volúmenes anónimos y los
  bind mounts sin ruta declarada no cuentan como persistencia demostrada.
- **Proxy:** Caddy o Nginx delante, con TLS local (`tls internal` en Caddy o certificado autofirmado).
  Un solo punto de entrada; los servicios no publican puertos al host.
- **Copias:** `pg_dump` (o el equivalente del motor) más los ficheros de configuración; la copia se
  guarda fuera del volumen de datos y se restaura en un volumen limpio.
- **Límites que se declaran:** TLS local no es un certificado público; el proxy no protege de una mala
  configuración de la aplicación; y el stack no está pensado para internet sin autenticación.
- **Licencias de las imágenes:** se anotan en la bitácora (PostgreSQL, MIT/Apache según imagen, Uptime
  Kuma MIT, Caddy Apache-2.0). Una imagen sin licencia clara no entra.

## Cómo se hace, paso a paso

**Paso 1 · Fija el inventario y las decisiones.** Antes de escribir YAML, una tabla en
`stack/DECISIONES.md`: qué tres servicios, qué puerto interno, dónde vive su dato y qué pasa si se cae.
Sin esta tabla, el compose crece sin criterio.

```text
servicio        imagen                 dato                supervivencia
db              postgres:16-alpine     volumen pgdata      sí, obligatoria
web             app propia (python)    ninguno propio      no necesita
monitor         uptime-kuma:1          volumen kuma        sí, histórico
proxy           caddy:2-alpine         Caddyfile + certs   sí, configuración
```

**Paso 2 · Levanta el esqueleto y comprueba que arranca.** Empieza con la base y el monitor; añade el
proxy después. Un stack que no arranca no se depura a la vez que se diseña.

```yaml
# compose.yml (extracto)
services:
  db:
    image: postgres:16-alpine
    environment:
      POSTGRES_PASSWORD_FILE: /run/secrets/pg_pass
    volumes: [pgdata:/var/lib/postgresql/data]
    healthcheck:
      test: ["CMD-SHELL", "pg_isready -U postgres"]
      interval: 5s
      retries: 10
volumes:
  pgdata:
```

```powershell
docker compose up -d
docker compose ps
```

Salida esperada: `db` en `healthy` (no solo `running`). Si sale `running` y el `healthcheck` falla, el
servicio está roto aunque el contenedor exista: mira `docker compose logs db`.

**Paso 3 · Demuestra la persistencia con una escritura real.** Crea una tabla, inserta una fila y comprueba
que sigue ahí después de bajar y subir el stack. Es la prueba que casi nadie hace.

```powershell
docker compose exec -T db psql -U postgres -c "create table prueba(id int); insert into prueba values (1);"
docker compose down          # sin -v: los volúmenes con nombre se conservan
docker compose up -d
docker compose exec -T db psql -U postgres -c "select count(*) from prueba;"
```

Salida esperada: `1`. **Fallo típico:** haber usado un volumen anónimo (`/var/lib/postgresql/data` sin
volumen con nombre) y ver `0` o un error de tabla inexistente. Ahí se aprende la diferencia entre
contenedor y dato; se anota en la bitácora.

**Paso 4 · Pon el proxy delante y cierra los puertos del host.** Los servicios dejan de publicar puertos
(`ports`) y pasan a estar en la red interna; solo el proxy escucha en 80/443.

```text
# Caddyfile
{
  local_certs
}
monitor.localhost {
  reverse_proxy monitor:3001
}
```

```powershell
docker compose up -d
curl.exe -k -I https://monitor.localhost
curl.exe -I http://localhost:3001   # debe fallar: el servicio ya no está expuesto
```

Salida esperada: `HTTP/1.1 200` por HTTPS y error de conexión por el puerto directo. Si el segundo
`curl` responde, el proxy es decorativo.

**Paso 5 · Escribe la copia y restáurala en limpio.** La copia se hace a un fichero fuera del volumen, y
la restauración se prueba en un volumen nuevo para no maquillar el resultado.

```powershell
docker compose exec -T db pg_dump -U postgres postgres > copias/db-2026-11-06.sql
docker compose stop db
docker compose run --rm --entrypoint sh db -c "rm -rf /var/lib/postgresql/data/*"
docker compose up -d db
Get-Content copias/db-2026-11-06.sql | docker compose exec -T db psql -U postgres -q
docker compose exec -T db psql -U postgres -c "select count(*) from prueba;"
```

Salida esperada: `1` otra vez, tras haber borrado el volumen. **Fallo típico:** restaurar sobre la misma
base sin borrarla y creer que se ha probado la restauración.

**Paso 6 · Mide y documenta.** Anota en `stack/BITACORA.md`: versión de cada imagen, tamaño de la copia,
tiempo de restauración (RTO medido, no supuesto) y qué se pierde desde la última copia (RPO). Añade el
monitor con un chequeo HTTP al proxy y prueba a parar el servicio web: el monitor tiene que ponerse en
rojo en menos de un minuto.

**Paso 7 · Cierra con un comprobador.** `comprobar.ps1` ejecuta las cuatro pruebas (estado sano,
persistencia, TLS y restauración) y devuelve 0 solo si todas pasan; imprime una línea por prueba. Es lo
que convierte el trabajo en algo repetible.

## Código y lecciones por paso

El proyecto entero está en [`p66-homelab-docker/codigo/`](../p66-homelab-docker/codigo/README.md) y se
puede descargar en un solo fichero: [`p66-homelab-docker-codigo.zip`](../p66-homelab-docker/p66-homelab-docker-codigo.zip).
Arranca con `docker compose up -d --build` y se comprueba con `python verificar.py` (rápido, sin Docker)
o `python verificar.py --docker` (arranca, inserta, baja y sube, copia y restaura). La salida real está
en [`resultados/ejemplo-salida.txt`](../p66-homelab-docker/codigo/resultados/ejemplo-salida.txt).

| Paso del código | Qué hace | Lección del temario |
| --- | --- | --- |
| 1 · Inventario | `DECISIONES.md` fija servicios, datos y supervivencia | [`contenedores`](../../conceptos/f11/contenedores.md) |
| 2 · Servicios y salud | `docker-compose.yml` con `healthcheck` real | [`docker-para-datos`](../../conceptos/f04/docker-para-datos.md) |
| 3 · Volumen persistente | `pgdata:/var/lib/postgresql/data`, prueba de escritura | [`copias-de-seguridad-y-recuperacion`](../../conceptos/f11/copias-de-seguridad-y-recuperacion.md) |
| 4 · Proxy y TLS | `Caddyfile` con `reverse_proxy` y `tls internal` | [`seguridad-owasp`](../../conceptos/f11/seguridad-owasp.md) |
| 5 · Copia y restauración | `pg_dump`, volumen borrado y `psql` de vuelta | [`copias-de-seguridad-y-recuperacion`](../../conceptos/f11/copias-de-seguridad-y-recuperacion.md) |
| 6 · Bitácora | versiones, RTO medido y RPO declarado | [`reproducibilidad-del-entrenamiento`](../../conceptos/f07/reproducibilidad-del-entrenamiento.md) |
| 7 · Comprobador | `verificar.py` con códigos de salida | [`contenedores`](../../conceptos/f11/contenedores.md) |

Requisitos: Docker con Compose v2 y 2 GB de RAM. No hace falta Python en el host: el verificador usa solo
la biblioteca estándar y los datos de ejemplo ya están en `datos-ejemplo/`.

## Roadmap de 3 fases

| Fase | Objetivo | Entregable |
| --- | --- | --- |
| 1 · Servicios | levantar base, web y monitor con volúmenes | `compose.yml` con `docker compose ps` en healthy |
| 2 · Entrada | poner el proxy y cerrar los puertos directos | HTTPS local y puertos internos cerrados |
| 3 · Copias | copiar, borrar y restaurar con evidencia | copia restaurada y bitácora con RTO/RPO |

## Hitos

| Hito | Título | Criterio de cierre |
| --- | --- | --- |
| H1 | Servicios sanos | los tres servicios quedan en `healthy`, no solo `running` |
| H2 | Persistencia demostrada | una fila escrita sobrevive a `down` + `up` sin `-v` |
| H3 | Proxy con TLS | el proxy responde por HTTPS y el puerto directo ya no escucha |
| H4 | Copia restaurada | la copia se restaura en un volumen borrado y el recuento coincide |

## Criterios de terminado

> **Criterio del catálogo (lote de guardados):** «El stack arranca con `docker compose up -d`, una
> escritura sobrevive al reinicio, el proxy responde por HTTPS y la copia se restaura en un volumen limpio
> con el mismo recuento; el comprobador devuelve 0.»

- [ ] `docker compose up -d` deja los tres servicios en `healthy` y `comprobar.ps1` lo verifica.
- [ ] Una fila escrita antes de `docker compose down` sigue existiendo después de `up`, sin usar `-v`.
- [ ] Los servicios no publican puertos al host; solo el proxy escucha en 443, y el `curl` directo falla.
- [ ] La copia se guarda fuera del volumen de datos y su restauración en un volumen borrado da el mismo
      recuento.
- [ ] La bitácora declara versiones, licencias de las imágenes, RTO medido y RPO, y distingue lo probado
      de lo supuesto.
- [ ] El monitor se pone en rojo en menos de un minuto al parar el servicio web.
- [ ] `comprobar.ps1` devuelve 0 y su salida está guardada.

## Entregables

- `stack/compose.yml`, `stack/Caddyfile`, `stack/DECISIONES.md`, `stack/BITACORA.md`.
- `stack/copias/` con la copia y su comprobación de restauración.
- `comprobar.ps1` con las cuatro pruebas y su salida (`resultados/comprobaciones.txt`).
- `README.md` con comandos, decisiones, licencias de las imágenes y límites.

## Rúbrica

| ID | Criterio | Peso | % | Cómo se comprueba |
| --- | --- | --- | --- | --- |
| R1 | levanta los servicios con volúmenes | 3 | 25 % | automático: `docker compose ps` y el comprobador exigen `healthy` en los tres |
| R2 | demuestra la persistencia | 3 | 25 % | automático: la fila escrita sobrevive a `down` + `up` y el comprobador lo repite |
| R3 | pone el proxy y cierra puertos | 2 | 17 % | automático: `curl` por HTTPS da 200 y el puerto directo falla |
| R4 | copia y restaura con evidencia | 3 | 25 % | autoevaluado: la bitácora y los ficheros muestran la restauración en volumen limpio |
| R5 | documenta decisiones y límites | 1 | 8 % | autoevaluado: `DECISIONES.md` y `BITACORA.md` explican el porqué y lo que no se ha probado |

## Riesgos típicos

- **Confundir contenedor con dato:** usar volúmenes anónimos y perder la base en el primer `down -v`.
- **Proxy decorativo:** dejar los puertos publicados «por comodidad» y creer que el proxy protege.
- **Copia no restaurada:** guardar el dump y no probar nunca la vuelta; el día que hace falta, falla.
- **TLS propio presentado como público:** un certificado local no sirve para internet ni para terceros.
- **Healthcheck ausente:** `running` no significa sano; la base acepta conexiones un rato después.
- **Secretos en el compose:** contraseñas en claro en un fichero que se comparte o se sube. Van en
  `secrets` o en un `.env` fuera del control de versiones.
- **Imagen sin licencia clara:** no entra; se anota su licencia o se busca otra.
- **Restaurar sobre la base en marcha:** prueba que no prueba nada si no se parte de un volumen limpio.

## Repositorios que te sirven para esto

Consulta documentada (RAG local de Inforepositorios, 2026-11-06):
`python F:\Inforepositorios\consultar.py "Docker Compose con volúmenes, proxy inverso y copias de seguridad" -n 5 --json` · o `node tools/sugerir-repos.mjs P66`.

- **Nethera** (<https://github.com/Nethera-io/nethera>) — despliega aplicaciones de Compose en máquinas propias con URL HTTPS y sin IP fija: sirve de contraste para la parte de proxy y TLS. Licencia MIT; límite: su agente solo soporta Linux y el control pasa por un servicio alojado, no todo es local.
- **Immich** (<https://github.com/immich-app/immich>) — ejemplo de servicio autoalojado con volumen de datos y copias; sirve para ver un compose real. Licencia AGPL-3.0; límite: es una aplicación grande, no una plantilla mínima.
- **assemblrr** (<https://github.com/soulis-1256/assemblrr>) — instalador de stacks autoalojados con Docker y WSL2: enseña el orden de montaje de servicios. Licencia GPL-3.0; límite: ejecuta un script descargado con permisos elevados, así que no se adopta, solo se lee.

Solo se pega lo que sirve; el resto de resultados de la consulta se descartó (también aparecen guardados
de David, que no son repositorios). El contrato del hueco está en
[`RAG-REPOSITORIOS.md`](../RAG-REPOSITORIOS.md).

## Enlaces

- [Código completo](../p66-homelab-docker/codigo/README.md) · [ZIP descargable](../p66-homelab-docker/p66-homelab-docker-codigo.zip)
  · [Salida real de la verificación](../p66-homelab-docker/codigo/resultados/ejemplo-salida.txt)
- [Cómo se da código a un proyecto](../COMO-DAR-CODIGO.md) — el contrato de esta entrega.
- [Ficha del proyecto hermana: P70 · modelos locales](p70-modelos-locales.md) — el mismo stack sirve para
  servir un modelo en local.
- [Contrato del RAG](../RAG-REPOSITORIOS.md) · [Necesidades del RAG](../rag-necesidades.json)
- [Clasificación de los guardados que originan este lote](../../INFORMES/guardados-clasificacion-2026-11-06.md)
- [Índice del lote](README.md)
