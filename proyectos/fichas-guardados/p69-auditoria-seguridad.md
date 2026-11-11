# P69 · Auditoría de seguridad de tus servicios autoalojados

| Campo | Valor |
| --- | --- |
| ID | P69 |
| Ruta | datos |
| Nivel | intermedio |
| Roles | ingeniero de datos, ingeniero de IA |
| Tiempo | 8 h |
| Dataset local | Datos propios: inventario, cabeceras, configuración y registros del propio stack; no hay CSV ni dataset del catálogo |
| API real | Ninguna: todo se audita en la máquina, en local |
| Entregable | auditoría reproducible de un stack local con hallazgos priorizados y un comprobador |

## Qué demuestra

Que sabes auditar tu propio stack con evidencia y sin humo: inventarias los servicios que corren,
mides sus cabeceras y su TLS, compruebas qué puertos escuchan, buscas secretos en la configuración y
verificas que ningún contenedor corre como root. Que conviertes cada comprobación en un PASS/FAIL con su
comando y su salida, priorizas lo que está expuesto y cierras con un comprobador que devuelve 0 o 1. Y
que distingues una auditoría local de un escaneo a terceros: aquí no hay exploits.

## Enunciado

Toma el stack que ya tienes en la máquina —el de P66 o uno montado para practicar— y audítalo de
principio a fin. Primero un **inventario** real de lo que está corriendo: servicios, imágenes, puertos
publicados, redes y volúmenes. Después una batería de **comprobaciones** con su evidencia: cabeceras de
seguridad por `curl -I`, versión y cifrados de TLS, puertos que no deberían escuchar, secretos en claro
en el compose o en el `.env`, usuario de cada contenedor y permisos de los ficheros con secretos. Cierra
con un **informe de hallazgos priorizados** y un **comprobador** que repita la batería y devuelva 0 solo
si todo pasa.

La dificultad no está en lanzar un comando: está en el alcance y en la evidencia. Un stack con TLS y un
proxy delante parece seguro aunque el servicio siga publicando el 5432, aunque el contenedor corra como
root y aunque la contraseña esté en claro en un `compose.yml` que se comparte. La auditoría vale si cada
afirmación lleva su comando y su salida guardada, y si los hallazgos se ordenan por exposición: primero
lo que está publicado, después lo que solo es una mala práctica.

Todo es local: no hay CSV del catálogo ni API externa, porque el dato es tu propia configuración. El
alcance se declara en la primera línea del informe: solo tu máquina y tus servicios; **nada de escanear
redes ajenas, ni exploits, ni fuerza bruta, ni pruebas de carga**. Una auditoría sin permiso sobre algo
que no es tuyo no es este proyecto.

## Datos y preparación

- **No hay CSV ni API.** Los «datos» son los manifiestos, las respuestas HTTP y TLS, los registros y los
  permisos del propio stack. La cabecera lo dice: datos propios, sin dataset del catálogo.
- **Inventario mínimo:** servicios del compose (tres o cuatro), imágenes con su etiqueta, puertos
  publicados, redes internas y volúmenes con nombre. Se obtiene del propio Docker, no se copia del
  `compose.yml` a mano.
- **Cabeceras que se esperan como mínimo:** `Strict-Transport-Security` en HTTPS, `Content-Security-Policy`
  (o una política declarada que la sustituya), `X-Content-Type-Options: nosniff`, `Referrer-Policy` y
  `Permissions-Policy`. Si una no está, es un hallazgo, no un empate.
- **Fugas de versión:** `Server`, `X-Powered-By` y `X-AspNet-Version` no deberían dar la versión exacta.
  La versión pública de un servicio es información para quien busca un CVE de esa versión.
- **Puertos:** solo el proxy escucha en 80/443. Cualquier servicio con `ports:` en el compose publica en
  el host y se audita como exposición, aunque el firewall de la máquina lo tape.
- **Secretos:** contraseñas, tokens y claves van por `secrets` de Docker o por variables de entorno en un
  `.env` fuera del control de versiones, nunca en claro en el compose. El `.env` se comprueba también en
  los permisos del sistema de ficheros.
- **Usuario:** el proceso dentro del contenedor no debe ser root. Se comprueba el `User` de la imagen y
  el `id` real del proceso; un `Dockerfile` sin `USER` deja root.
- **Límites que se declaran:** la ausencia de un hallazgo no demuestra que no haya problemas; un TLS
  local no es confianza pública; las cabeceras no arreglan una aplicación vulnerable; y el comprobador
  solo prueba lo que comprueba, no la seguridad entera.
- **Herramientas:** `curl`, `openssl`, `docker` y Python o PowerShell de serie; ninguna herramienta de
  pago ni escáner externo hace falta. Sus licencias se anotan en el README (curl, OpenSSL, Docker).

## Cómo se hace, paso a paso

**Paso 1 · Inventaria lo que corre, no lo que crees que corre.** Antes de auditar, una foto real del
stack: servicios, imágenes, estado y puertos. El compose puede tener un override que no recordabas y
puede haber contenedores sueltos con `docker run`.

```powershell
docker compose config --services
docker compose ps --format "table {{.Name}}\t{{.Image}}\t{{.State}}\t{{.Ports}}"
docker ps --format "table {{.Names}}\t{{.Ports}}"
```

Salida esperada: la lista de servicios del compose y, como mucho, el proxy con puertos publicados; el
resto sin `0.0.0.0` en la columna de puertos. **Fallo típico:** auditar el `compose.yml` y no el stack
que está corriendo; el override o un `docker run` añaden un puerto que el fichero no enseña.

**Paso 2 · Comprueba qué escucha en el host.** Docker publica puertos por encima de muchas reglas: si
`ports:` está en el compose, el puerto escucha. Se mira en Docker y en el sistema operativo, y se
apunta la diferencia.

```powershell
docker ps --format "{{.Names}} | {{.Ports}}"
Get-NetTCPConnection -State Listen | Where-Object LocalPort -in 80,443,5432,3001,8080 |
  Select-Object LocalAddress,LocalPort,OwningProcess
```

Salida esperada: solo 80/443 a la escucha del proxy; los puertos internos sin listener en el host. Si
aparece `0.0.0.0:5432->5432/tcp`, es un hallazgo de exposición. **Fallo típico:** dar por cerrado un
puerto porque el firewall de la máquina lo bloquea; el servicio sigue publicado y el firewall es otra capa.

**Paso 3 · Mide las cabeceras de seguridad con `curl -I`.** Una cabecera no se supone: se pide y se
guarda la respuesta completa en `resultados/cabeceras/`.

```powershell
curl.exe -sSI https://monitor.localhost | Tee-Object resultados\cabeceras\monitor-https.txt
curl.exe -sSI https://web.localhost | Tee-Object resultados\cabeceras\web-https.txt
```

Salida esperada: `HTTP/1.1 200` o un `301` al HTTPS, y entre las cabeceras `strict-transport-security`,
`x-content-type-options: nosniff`, `referrer-policy` y una `content-security-policy`. **Fallo típico:**
quedarse con el código 200 y no leer las cabeceras; o mirar solo la home y no las respuestas de la API
o del panel, que suelen ser las que peor configuradas están.

**Paso 4 · Audita TLS: versión, cifrado y fechas.** Un certificado local es válido para practicar, pero
el protocolo y las fechas se miden igual que en producción.

```powershell
$r = "Q" | openssl s_client -connect localhost:443 -servername monitor.localhost 2>&1
$r | Select-String "Protocol|Cipher|Verification|notBefore|notAfter"
```

Salida esperada: `Protocol: TLSv1.3` (o TLSv1.2 como mínimo), un cifrado moderno y unas fechas vigentes.
**Fallo típico:** aceptar TLSv1.0/1.1 porque «es local»; o presentar un certificado autofirmado como si
fuera público, que no lo es. El límite se escribe en el informe.

**Paso 5 · Busca secretos en claro.** Se revisa el compose resuelto, el `.env` y las variables de los
contenedores. Un secreto en el compose o en la imagen es un hallazgo de severidad alta si el fichero se
comparte o se sube.

```powershell
docker compose config | Select-String -Pattern "PASSWORD|PASSWD|TOKEN|API_KEY|SECRET|PRIVATE" -CaseSensitive:$false
Select-String -Path compose.yml,.env -Pattern "PASSWORD|TOKEN|API_KEY|SECRET" -CaseSensitive:$false
$img = docker compose images -q web
docker image history --no-trunc $img | Select-String -Pattern "PASSWORD|TOKEN|SECRET"
```

Salida esperada: solo referencias a ficheros (`*_FILE`) o variables (`${VAR}`), y un `.env` que no está
en el repositorio. **Fallo típico:** encontrar la contraseña en claro en el compose y llamarlo «entorno
de pruebas»; o tener el secreto en un `ARG` de la imagen y no mirar el historial.

**Paso 6 · Comprueba usuario y permisos.** Un contenedor que corre como root convierte cualquier fallo de
la aplicación en un fallo del host. Los ficheros con secretos se leen solo por su dueño.

```powershell
docker compose ps -q | ForEach-Object { docker inspect --format "{{.Name}} user={{.Config.User}}" $_ }
docker compose exec -T web id
icacls .env
```

Salida esperada: `user=` con un usuario o UID distinto de 0 y `id` con `uid=1000` o similar; en `icacls`,
solo tu usuario y el sistema, sin `Everyone:(R)`. **Fallo típico:** ver `user=` vacío y no concluir nada:
vacío significa root. En Linux, `stat -c "%a %U:%G" .env` debe dar 600 o 640.

**Paso 7 · Cierra con un comprobador que devuelva 0 o 1.** El informe no se escribe a mano: lo genera el
comprobador a partir de las comprobaciones, y devuelve 0 solo si todas pasan. Así se puede repetir tras
cada cambio.

```python
# comprobar.py (esqueleto)
import json, subprocess, sys

def check(nombre, ok, evidencia):
    return {"nombre": nombre, "ok": bool(ok), "evidencia": evidencia}

def main():
    salida = subprocess.run(
        ["docker", "ps", "--format", "{{.Names}}|{{.Ports}}"],
        capture_output=True, text=True, check=True).stdout
    lineas = [l for l in salida.splitlines() if l.strip()]
    expuestos = [l for l in lineas if "0.0.0.0:" in l and "443" not in l]
    hallazgos = [check("sin puertos directos", not expuestos, expuestos)]
    print(json.dumps(hallazgos, ensure_ascii=False, indent=2))
    sys.exit(0 if all(h["ok"] for h in hallazgos) else 1)

if __name__ == "__main__":
    main()
```

Salida esperada: un JSON con una entrada por comprobación y código de salida 0; con un puerto expuesto,
código 1 y el puerto en la evidencia. **Fallo típico:** un comprobador que imprime «todo bien» sin mirar
nada, o que devuelve siempre 0; entonces no sirve para repetir la auditoría.

### Prioriza los hallazgos

No todo fallo pesa igual. La tabla del informe se ordena por exposición, no por lo fácil que sea
arreglarlo:

| Severidad | Qué entra | Ejemplo |
| --- | --- | --- |
| Alta | servicio publicado fuera del proxy, secreto en claro, contenedor root con puerto abierto | `5432:5432` y contraseña en el compose |
| Media | cabecera de seguridad ausente, versión exacta en `Server`, TLS 1.2 sin HSTS | `Server: nginx/1.25.1` |
| Baja | permiso ancho de un fichero sin secretos, cifrado preferido mejorable | `.env` con 644 |

Cada fila lleva el comando que la demuestra y el fichero de evidencia; una fila sin evidencia no entra.

## Código y lecciones por paso

El proyecto completo está en
[`proyectos/p69-auditoria-seguridad/codigo/`](../p69-auditoria-seguridad/codigo/README.md): datos
de ejemplo, `auditar.py` comentado paso a paso, `verificar.py` offline y la salida real de la
verificación en `resultados/ejemplo-salida.txt`. Descarga directa:
[`p69-auditoria-seguridad-codigo.zip`](../p69-auditoria-seguridad/p69-auditoria-seguridad-codigo.zip).
Se comprueba con `python codigo/verificar.py` (termina en `RESULTADO: VERDE`) o con
`node tools/verificar-codigo-proyectos.mjs --ejecutar`.

| Paso del código | Qué hace | Lección del temario |
| --- | --- | --- |
| 1 · Inventario | lee servicios, imágenes y puertos del stack | [Docker para datos](../../conceptos/f04/docker-para-datos.md) |
| 2 · Puertos | detecta servicios publicados fuera del proxy | [Docker para datos](../../conceptos/f04/docker-para-datos.md) |
| 3 · Cabeceras | comprueba HSTS, CSP, nosniff y fugas de versión | [APIs y peticiones HTTP](../../conceptos/f03/apis-y-peticiones-http.md) |
| 4 · TLS | mide protocolo y cifrado del handshake | [APIs y peticiones HTTP](../../conceptos/f03/apis-y-peticiones-http.md) |
| 5 · Secretos | busca valores en claro en compose, URL e historial | [Enmascarado y retención](../../conceptos/f04/enmascarado-y-retencion.md) |
| 6 · Usuario y permisos | comprueba root y modos de ficheros sensibles | [Identidad y permisos en la nube](../../conceptos/f04/iam-y-permisos-cloud.md) |
| 7 · Comprobador | resume hallazgos y devuelve 0/1 | [Terminal y shell](../../conceptos/f03/terminal-y-shell.md) |

El código solo lee las evidencias que has capturado: no lanza exploits, no escanea redes ajenas
y no envía nada a internet. Sobre el stack de ejemplo sale con código 1 porque tiene hallazgos
graves a propósito; ese 1 es la prueba de que la auditoría funciona.

## Roadmap de 3 fases

| Fase | Objetivo | Entregable |
| --- | --- | --- |
| 1 · Inventario | levantar el mapa del stack con evidencia | inventario de servicios, puertos, redes y volúmenes |
| 2 · Comprobaciones | medir cabeceras, TLS, secretos, usuario y permisos | tabla de hallazgos con PASS/FAIL y su salida |
| 3 · Cierre | priorizar, corregir y automatizar el comprobador | informe con hallazgos priorizados y comprobador 0/1 |

## Hitos

| Hito | Título | Criterio de cierre |
| --- | --- | --- |
| H1 | Inventario completo | enumera servicios, imágenes, puertos, redes y volúmenes desde Docker, no del compose a mano |
| H2 | Cabeceras medidas | cada cabecera esperada tiene su PASS/FAIL con la respuesta HTTP guardada |
| H3 | TLS y puertos | el protocolo y el certificado están medidos y ningún servicio publica puerto directo |
| H4 | Secretos y usuario | no hay secretos en claro en compose, entorno ni historial, y ningún contenedor corre como root |
| H5 | Comprobador | repite las comprobaciones y devuelve 0 solo con todo en PASS |

## Criterios de terminado

> **Criterio del proyecto (lote de guardados):** «El comprobador devuelve 0 solo si el inventario cuadra,
> las cabeceras de seguridad están puestas, ningún puerto directo escucha, no quedan secretos en claro y
> ningún contenedor corre como root; cada hallazgo queda priorizado con su evidencia.»

- [ ] El inventario sale de Docker y coincide con lo que está corriendo; no hay servicios ni puertos sin
      auditar.
- [ ] Las cinco cabeceras esperadas tienen su comprobación con la respuesta completa guardada y un
      PASS/FAIL por cabecera.
- [ ] El protocolo TLS, el cifrado y las fechas del certificado están medidos, y el límite del
      certificado local está escrito.
- [ ] Ningún servicio publica puerto al host salvo el proxy; el puerto directo se prueba y falla.
- [ ] La búsqueda de secretos cubre compose, `.env` e historial de la imagen; el resultado está en la
      evidencia y el `.env` no está en el repositorio.
- [ ] Todos los contenedores tienen usuario distinto de root o el hallazgo está declarado con su
      severidad; los permisos del `.env` están medidos.
- [ ] `comprobar.py` se ejecuta de principio a fin, devuelve 0 o 1 y su salida cierra el informe.
- [ ] El README fija el alcance (solo tu máquina, sin exploits ni escaneo de terceros) y cita las
      herramientas con su licencia.

## Entregables

- `auditoria/inventario.md` con servicios, imágenes, puertos, redes y volúmenes, cada uno con su comando.
- `auditoria/comprobaciones.csv` con comprobación, resultado, severidad y evidencia; y
  `resultados/cabeceras/` con las respuestas HTTP y TLS guardadas.
- `comprobar.py` con la batería, su política de salida y `resultados/comprobaciones.txt` de la última
  ejecución.
- `informe.md` con los hallazgos priorizados, la corrección propuesta y lo que no se ha probado.
- `README.md` con alcance, comandos, versiones de las herramientas, licencias y límites de la auditoría.

## Rúbrica

| ID | Criterio | Peso | % | Cómo se comprueba |
| --- | --- | --- | --- | --- |
| R1 | inventaría el stack con evidencia | 3 | 25 % | automático: `docker compose config --services` y `docker ps` coinciden con `inventario.md` |
| R2 | mide cabeceras y TLS | 3 | 25 % | automático: `comprobar.py` repite `curl -I` y `openssl` y compara con la tabla |
| R3 | detecta puertos y secretos | 2 | 17 % | autoevaluado: la evidencia enseña el puerto expuesto y la búsqueda de secretos ejecutada |
| R4 | comprueba usuario y permisos | 3 | 25 % | autoevaluado: `id` por contenedor y permisos del `.env` con su resultado |
| R5 | cierra con comprobador e informe | 1 | 8 % | autoevaluado: el comprobador devuelve 0/1 y el informe ordena los hallazgos por severidad |

## Riesgos típicos

- **Auditar el fichero, no el stack:** el `compose.yml` no enseña overrides ni contenedores sueltos; el
  inventario se saca de Docker y se contrasta con lo que escucha.
- **Confiar en el proxy:** si el servicio sigue publicando su puerto, el proxy es decorativo y el
  hallazgo se pierde por mirar solo el 443.
- **Cabecera ausente leída como empate:** una cabecera que falta es un hallazgo con severidad, no un
  detalle; se comprueba en la home y en las respuestas de API.
- **Certificado local presentado como público:** una práctica se entrega diciendo que el certificado es
  autofirmado y que no sirve para internet.
- **Secretos en la imagen:** se revisa el compose y no el historial de la imagen; un `ARG` deja el secreto
  en una capa que no desaparece.
- **Root silencioso:** `Config.User` vacío significa root; no se interpreta al revés.
- **Comprobador de escaparate:** devuelve 0 siempre o imprime «todo bien» sin ejecutar las comprobaciones;
  es peor que no tenerlo.
- **Salirse del alcance:** escanear una red ajena, lanzar exploits o probar fuerza bruta. Este proyecto
  audita solo tu máquina y no ataca nada.

## Repositorios que te sirven para esto

Consulta documentada (RAG local de Inforepositorios, 2026-11-06):
`python F:\Inforepositorios\consultar.py "auditoría de seguridad de servicios autoalojados y cabeceras" -n 5 --json` · o `node tools/sugerir-repos.mjs P69`.

- **security-audit-skill** (<https://github.com/cloudflare/security-audit-skill>) — convierte a un agente
  en auditor con seis fases (reconocimiento, caza guiada, validación, salida estructurada, verificación e
  informe) y hallazgos en JSON: sirve como método para estructurar y verificar hallazgos. Licencia MIT;
  límite: no impone una arena con red desactivada y los indicios quedan pendientes de validación, así que
  no sustituye la comprobación local ni decide la severidad por ti.

Solo se pega lo que sirve; el resto de la consulta se descartó. `WebSSH` y `Uptime Kuma` son servicios
autoalojados, no auditores; `iFixAi` audita agentes de IA, no despliegues; y el cuarto resultado es un
guardado de TikTok sin licencia ni análisis. El contrato del hueco está en
[`RAG-REPOSITORIOS.md`](../RAG-REPOSITORIOS.md).

## Enlaces

- [P66 · Homelab con Docker](p66-homelab-docker.md) — el stack que esta ficha audita.
- [P70 · Modelos locales](p70-modelos-locales.md) — qué medir cuando el servicio es un modelo.
- [Código del proyecto](../p69-auditoria-seguridad/codigo/README.md) ·
  [ZIP de descarga](../p69-auditoria-seguridad/p69-auditoria-seguridad-codigo.zip)
- [Contrato del RAG](../RAG-REPOSITORIOS.md) · [Necesidades del RAG](../rag-necesidades.json)
- [Plantilla de las fichas](../fichas-ideas/PLANTILLA.md) · [Índice del lote](README.md)
