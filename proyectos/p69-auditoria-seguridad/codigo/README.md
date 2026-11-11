# P69 · Auditoría de seguridad de servicios autoalojados — código

Auditoría reproducible de un stack local: lee las **evidencias capturadas** de un stack
(`docker compose ps`, respuestas HTTP, handshake TLS, usuarios, permisos e historial de la
imagen), las comprueba contra una lista de mínimos y escribe `resultados/hallazgos.json` con
severidad, evidencia y recomendación. Si hay algún hallazgo **grave**, sale con código 1.

Este código acompaña a la ficha [`p69-auditoria-seguridad.md`](../../fichas-guardados/p69-auditoria-seguridad.md).
No levanta contenedores, no hace peticiones y no escanea nada: audita lo que ya has capturado,
así que se puede ejecutar en cualquier máquina y sin red.

## Requisitos

- Python **3.10 o superior** (probado con la versión del sistema).
- Solo biblioteca estándar: `argparse`, `json`, `re`, `pathlib`, `subprocess`, `sys`.
- No hace falta Docker para ejecutar el código; sí para **capturar** las evidencias de tu stack.

## Instalación

```powershell
cd proyectos\p69-auditoria-seguridad\codigo
python -m pip install -r requirements.txt
```

`requirements.txt` no instala nada: existe para dejar claro que el proyecto es stdlib pura.

## Ejecución

```powershell
# Auditar el stack de ejemplo (inseguro a propósito): sale 1 porque hay hallazgos graves
python auditar.py

# Auditar tus propias evidencias, en otra carpeta
python auditar.py --datos ..\..\mis-capturas\stack --salida resultados\mis-hallazgos.json
```

Salida esperada (resumen; la completa está en `resultados/hallazgos.json`):

```text
== Auditoría de seguridad · datos-ejemplo/stack ==
Inventario: 4 servicios, 11 hallazgos
[ALTA ] PUERTOS-5432 · El servicio «db» publica el puerto 5432 en el host
...
Resumen: 5 alta, 6 media, 0 baja
RESULTADO: GRAVES — revisa los hallazgos de severidad alta
```

El código de salida es **1 si hay severidad alta** y **0 si no**. Sobre el stack de ejemplo
sale 1 a propósito: es la prueba de que el auditor detecta lo que debe.

## Verificación

```powershell
python verificar.py
```

La puerta ejecuta el auditor dos veces, comprueba el recuento y las siete categorías, verifica
casos concretos (puerto 5432, secreto en el compose, TLSv1.1, root, permisos 644), comprueba
que el secreto no se repite en el JSON y que dos ejecuciones dan el mismo resultado. Termina
con `RESULTADO: VERDE` y exit 0.

## Datos de ejemplo

`datos-ejemplo/stack/` es un stack **inseguro a propósito** con evidencias en texto plano:

| Fichero | Contenido |
| --- | --- |
| `compose.yml` | cuatro servicios, una base publicada, un secreto en claro y una URL con credenciales |
| `docker-compose-ps.txt` | inventario que produce `docker compose ps` |
| `cabeceras/web-https.txt` | respuesta de un servicio sin cabeceras de seguridad y con versión |
| `cabeceras/monitor-https.txt` | respuesta correcta (sirve de control: no genera hallazgos) |
| `tls.txt` | handshake con TLSv1.1 y un cifrado sin AEAD |
| `inspect.txt` | usuario de cada contenedor: `web` y `proxy` como root |
| `permisos.txt` | `.env` en 644 y un secreto en 600 |
| `historial-web.txt` | capa de imagen con `ARG DB_PASSWORD` |

`COMO-SE-CAPTURO.md` tiene la orden exacta que produce cada fichero en un stack real.

## Fuente real y licencias

- **Docker / Docker Compose**: las órdenes de captura son de la CLI de Docker (Apache-2.0).
- **curl**: captura de cabeceras (`curl -sSI`), licencia tipo MIT (curl license).
- **OpenSSL**: handshake TLS (`openssl s_client`), Apache-2.0.
- **Python**: PSF-2.0.
- No hay datos de terceros ni secretos reales en el repositorio: el valor del ejemplo es
  `ejemplo-no-es-un-secreto` y el auditor lo redacta en el informe.

## Mapa paso → lección

| Paso del código | Qué hace | Lección del temario |
| --- | --- | --- |
| Paso 1 · Inventario | lee servicios, imágenes y puertos del stack | [Docker para datos](../../../conceptos/f04/docker-para-datos.md) |
| Paso 2 · Puertos | detecta servicios publicados fuera del proxy | [Docker para datos](../../../conceptos/f04/docker-para-datos.md) |
| Paso 3 · Cabeceras | comprueba HSTS, CSP, nosniff y fugas de versión | [APIs y peticiones HTTP](../../../conceptos/f03/apis-y-peticiones-http.md) |
| Paso 4 · TLS | mide protocolo y cifrado del handshake | [APIs y peticiones HTTP](../../../conceptos/f03/apis-y-peticiones-http.md) |
| Paso 5 · Secretos | busca valores en claro en compose, URL e historial | [Enmascarado y retención](../../../conceptos/f04/enmascarado-y-retencion.md) |
| Paso 6 · Usuario y permisos | comprueba root y modos de ficheros sensibles | [Identidad y permisos en la nube](../../../conceptos/f04/iam-y-permisos-cloud.md) |
| Paso 7 · Comprobador | resume hallazgos y devuelve 0/1 | [Terminal y shell](../../../conceptos/f03/terminal-y-shell.md) |

## Estructura

```text
codigo/
├── auditar.py            # auditoría sobre evidencias (7 pasos comentados)
├── verificar.py          # puerta offline: 0 solo si todo pasa
├── requirements.txt      # stdlib, sin dependencias
├── datos-ejemplo/stack/  # stack inseguro de ejemplo + cómo se captura
└── resultados/           # hallazgos.json y ejemplo-salida.txt
```

## Alcance

Solo se audita lo que es tuyo y lo que has capturado. El código no lanza exploits, no hace
fuerza bruta, no escanea redes ajenas y no envía nada a internet. Una auditoría sin permiso
sobre algo que no es tuyo no es este proyecto.
