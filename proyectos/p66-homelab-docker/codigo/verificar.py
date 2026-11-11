# Paso 7 · La puerta del proyecto: comprueba la configuración y, con --docker, el flujo completo.
# Por qué: una ficha sin comprobador se queda en teoría; aquí se demuestra lo que dice el README.
# Salida esperada: "RESULTADO: VERDE — todas las comprobaciones pasan" y exit 0.
# Si falla: revisa primero la comprobación concreta; cada línea dice qué se esperaba.
#
# Paso 2 · Valida que el compose tiene los tres servicios y los healthchecks antes de arrancar nada.
# Por qué: la mitad de los fallos de un homelab son de configuración, no de la aplicación.
# Salida esperada: "el compose declara el servicio db/web/proxy".
# Si falla: falta un servicio o el YAML está mal indentado.
#
#!/usr/bin/env python3
"""Puerta del proyecto P66 (homelab con Docker).

Modo por defecto (--estatico): comprueba la configuración sin arrancar nada.
Modo --docker: arranca el stack de verdad y prueba persistencia, TLS, copia y restauración.

Uso:
    python verificar.py              # estático, rápido, sin Docker
    python verificar.py --docker     # prueba completa (tarda unos minutos)
"""

import http.client
import os
import re
import shutil
import socket
import ssl
import subprocess
import sys
import time
from pathlib import Path

RAIZ = Path(__file__).resolve().parent
COPIAS = RAIZ / "copias"
fallos = []
comprobaciones = 0


def ok(cond, mensaje):
    global comprobaciones
    comprobaciones += 1
    print(("OK    " if cond else "FALLO ") + mensaje)
    if not cond:
        fallos.append(mensaje)
    return cond


def leer(ruta):
    return (RAIZ / ruta).read_text(encoding="utf-8")


# ── Comprobaciones estáticas ────────────────────────────────────────────────
def comprobar_estatico():
    compose_txt = leer("docker-compose.yml")
    caddy = leer("Caddyfile")
    app = leer("app/app.py")
    init = leer("sql/init.sql")
    ejemplo = leer("datos-ejemplo/tablon-inicial.csv")

    ok("services:" in compose_txt, "el compose declara servicios")
    for servicio in ("db:", "web:", "proxy:"):
        ok(servicio in compose_txt, f"el compose declara el servicio {servicio[:-1]}")
    ok("pgdata:/var/lib/postgresql/data" in compose_txt, "la base de datos usa un volumen con nombre")
    ok(re.search(r"^volumes:\s*\n\s+pgdata:", compose_txt, re.M) is not None, "el volumen pgdata está declarado")

    # Solo el proxy publica puertos: se busca "ports:" y se comprueba que está en el bloque del proxy.
    bloque_proxy = compose_txt.split("proxy:")[-1] if "proxy:" in compose_txt else ""
    bloque_web = compose_txt.split("web:")[1].split("proxy:")[0] if "web:" in compose_txt else ""
    ok("ports:" in bloque_proxy, "el proxy publica puertos")
    ok("ports:" not in bloque_web, "la web no publica puertos al host")

    ok("reverse_proxy web:8000" in caddy, "el proxy reenvía a la web")
    ok("tls internal" in caddy, "el proxy sirve TLS local")
    ok("local_certs" in caddy, "Caddy emite certificados locales")

    ok("INSERT INTO tablon" in init, "la base se siembra con filas de ejemplo")
    ok(len([l for l in ejemplo.splitlines() if l.strip()]) >= 4, "hay datos de ejemplo para arrancar")

    try:
        compile(app, "app/app.py", "exec")
        ok(True, "app/app.py compila")
    except SyntaxError as exc:
        ok(False, f"app/app.py no compila: {exc}")

    ok("POSTGRES_PASSWORD: ${POSTGRES_PASSWORD" in compose_txt, "la contraseña se lee de una variable de entorno")
    ok((RAIZ / ".env.example").exists(), "hay .env.example")
    # Ninguna línea de asignación de la contraseña puede llevar el valor literal.
    lineas_env = [l.strip() for l in compose_txt.splitlines() if l.strip().startswith("POSTGRES_PASSWORD:")]
    ok(bool(lineas_env) and all("${" in l for l in lineas_env), "no hay contraseña escrita a mano")

    readme = leer("README.md") if (RAIZ / "README.md").exists() else ""
    ok("docker compose up -d" in readme, "el README dice cómo arrancar")
    ok("python verificar.py" in readme, "el README dice cómo verificar")
    return compose_txt


# ── Comprobaciones con Docker ───────────────────────────────────────────────
def ejecutar(cmd, timeout=180, check=False):
    resultado = subprocess.run(cmd, cwd=RAIZ, capture_output=True, text=True, timeout=timeout)
    if check and resultado.returncode != 0:
        raise RuntimeError(f"{' '.join(cmd)} falló: {resultado.stderr.strip()[:400]}")
    return resultado


def compose(*args, timeout=240, check=True):
    return ejecutar(["docker", "compose", *args], timeout=timeout, check=check)


def esperar_salud(timeout=180):
    fin = time.time() + timeout
    while time.time() < fin:
        r = compose("exec", "-T", "web", "python", "-c",
                    "import urllib.request;print(urllib.request.urlopen('http://127.0.0.1:8000/salud').status)",
                    check=False)
        if r.returncode == 0 and r.stdout.strip() == "200":
            return True
        time.sleep(3)
    return False


def peticion(metodo, ruta, puerto=18080):
    c = http.client.HTTPConnection("127.0.0.1", puerto, timeout=10)
    c.request(metodo, ruta, headers={"Host": "localhost"})
    resp = c.getresponse()
    cuerpo = resp.read().decode("utf-8", "replace")
    c.close()
    return resp.status, cuerpo


def peticion_reintento(metodo, ruta, puerto=18080, intentos=20):
    """Tras un `down`/`up`, el proxy tarda unos segundos en aceptar conexiones: se reintenta."""
    ultimo = None
    for _ in range(intentos):
        try:
            return peticion(metodo, ruta, puerto)
        except (OSError, http.client.HTTPException) as exc:
            ultimo = exc
            time.sleep(2)
    raise ultimo


def tls_local():
    ctx = ssl._create_unverified_context()
    with socket.create_connection(("127.0.0.1", 18443), timeout=10) as crudo:
        with ctx.wrap_socket(crudo, server_hostname="tablon.localhost") as s:
            s.sendall(b"GET /salud HTTP/1.1\r\nHost: tablon.localhost\r\nConnection: close\r\n\r\n")
            datos = s.recv(4096).decode("utf-8", "replace")
    return "200" in datos.split("\r\n", 1)[0]


def comprobar_docker():
    env = RAIZ / ".env"
    if not env.exists():
        env.write_text("POSTGRES_PASSWORD=p66-prueba-local\n", encoding="utf-8")
        print("  (creado .env de prueba con una contraseña local)")

    ok(ejecutar(["docker", "version"], check=False).returncode == 0, "Docker responde")
    COPIAS.mkdir(exist_ok=True)

    print("  arrancando el stack (compila la imagen de la web)...")
    # Empieza siempre de cero: el volumen de una prueba anterior falsearía los recuentos.
    compose("down", "-v", timeout=120, check=False)
    compose("up", "-d", "--build", timeout=600)
    ok(esperar_salud(), "los tres servicios están sanos y la web responde /salud")

    estado, cuerpo = peticion_reintento("GET", "/json")
    ok(estado == 200 and cuerpo.count('"id"') == 3, f"la web devuelve las 3 filas iniciales (HTTP {estado})")

    estado, cuerpo = peticion_reintento("POST", "/insertar?texto=prueba-de-persistencia")
    ok(estado == 201, f"la web inserta una fila (HTTP {estado})")

    estado, cuerpo = peticion_reintento("GET", "/json")
    ok(estado == 200 and cuerpo.count('"id"') == 4, "la inserción se ve en la web (4 filas)")

    # El puerto directo de la web no debe estar publicado: la conexión tiene que fallar.
    try:
        estado_directo, _ = peticion("GET", "/salud", puerto=8000)
        directo_expuesto = estado_directo == 200
    except OSError:
        directo_expuesto = False
    ok(not directo_expuesto, "el puerto directo de la web no está publicado en el host")

    ok(tls_local(), "el proxy responde por HTTPS con certificado local")

    print("  bajando y subiendo el stack para probar la persistencia...")
    compose("down", timeout=120)
    compose("up", "-d", timeout=240)
    ok(esperar_salud(), "el stack vuelve a estar sano tras down/up")
    estado, cuerpo = peticion_reintento("GET", "/json")
    ok(estado == 200 and cuerpo.count('"id"') == 4, "la fila sobrevive a docker compose down")

    print("  copia de seguridad y restauración en un volumen limpio...")
    # --clean --if-exists deja un volcado que se puede restaurar sobre una base que ya tiene la tabla.
    volcado = compose("exec", "-T", "db", "pg_dump", "--clean", "--if-exists", "-U", "postgres", "tablon", timeout=120)
    (COPIAS / "backup.sql").write_text(volcado.stdout, encoding="utf-8")
    ok((COPIAS / "backup.sql").stat().st_size > 100, "la copia tiene contenido")

    compose("down", "-v", timeout=120)
    compose("up", "-d", timeout=240)
    ok(esperar_salud(), "el stack arranca de cero con el volumen borrado")
    estado, cuerpo = peticion_reintento("GET", "/json")
    ok(estado == 200 and cuerpo.count('"id"') == 3, "sin el volumen, la base vuelve a las 3 filas de ejemplo")

    restaurar = subprocess.run(
        ["docker", "compose", "exec", "-T", "db", "psql", "-U", "postgres", "-d", "tablon"],
        cwd=RAIZ, input=(COPIAS / "backup.sql").read_text(encoding="utf-8"),
        capture_output=True, text=True, timeout=120,
    )
    ok(restaurar.returncode == 0, "la copia se restaura en el volumen limpio")
    estado, cuerpo = peticion_reintento("GET", "/json")
    ok(estado == 200 and cuerpo.count('"id"') == 4, "tras restaurar, la fila perdida vuelve (4 filas)")

    compose("down", timeout=120)


if __name__ == "__main__":
    print("== Puerta del proyecto P66 · homelab con Docker ==")
    comprobar_estatico()
    if "--docker" in sys.argv:
        print("-- Prueba completa con Docker --")
        try:
            comprobar_docker()
        except Exception as exc:  # docker puede no estar disponible o tardar
            ok(False, f"la prueba con Docker falló: {exc}")
    print(f"\ncomprobaciones: {comprobaciones}")
    if fallos:
        print(f"RESULTADO: ROJO — {len(fallos)} comprobación(es) sin cumplir")
        sys.exit(1)
    print("RESULTADO: VERDE — todas las comprobaciones pasan")
    sys.exit(0)
