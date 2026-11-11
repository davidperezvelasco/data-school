# Cómo se capturó este stack de ejemplo

Estos ficheros son **evidencias de ejemplo**, no un stack levantado ahora. Sirven para que
`auditar.py` funcione sin Docker, sin red y sin tocar ningún servicio. Cada uno tiene la orden que lo
produce en un stack real; así se pasa de la práctica a tu máquina.

| Fichero | Qué es | Cómo se captura en un stack real |
| --- | --- | --- |
| `compose.yml` | el compose del ejemplo, inseguro a propósito | tu `compose.yml` real |
| `docker-compose-ps.txt` | inventario: servicio, imagen, estado y puertos | `docker compose ps --format "{{.Name}}|{{.Image}}|{{.State}}|{{.Ports}}"` |
| `cabeceras/*.txt` | respuesta HTTP completa de cada endpoint | `curl -sSI https://web.localhost > cabeceras/web-https.txt` |
| `tls.txt` | handshake TLS resumido | `"Q" \| openssl s_client -connect localhost:443 -servername monitor.localhost 2>&1 > tls.txt` |
| `inspect.txt` | usuario de cada contenedor | `docker compose ps -q \| % { docker inspect --format "{{.Name}} user={{.Config.User}}" $_ }` |
| `permisos.txt` | modo de los ficheros con secretos | `stat -c "%n %a" .env secrets/* 2>$null` (Linux) o `icacls .env` |
| `historial-web.txt` | capas de la imagen | `docker image history --no-trunc <imagen>` |

Los artefactos se guardan en texto plano para que la auditoría sea reproducible y se pueda revisar
con `git diff`. No se capturan cuerpos de respuesta ni datos personales: solo cabeceras y metadatos.

Si tu stack no es Docker, el auditor sigue sirviendo: cambia el inventario por el que uses, deja las
evidencias con el mismo formato y conserva el resto de comprobaciones.
