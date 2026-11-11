# Paso 3 · Lee y escribe en PostgreSQL: el dato vive en el volumen, no en el contenedor.
# Por qué: si la web guardara en memoria o en un fichero del contenedor, un `down` borraría el dato.
# Salida esperada: `INSERT INTO tablon ... RETURNING id` devuelve un id nuevo por cada POST.
# Si falla: "connection refused" → la base aún no está sana; espera al healthcheck de la web.
#
# Paso 4 · Sirve la web detrás del proxy, sin publicar su puerto al host.
# Por qué: un solo punto de entrada (Caddy) termina TLS y las cabeceras de seguridad se aplican ahí.
# Salida esperada: `GET /` devuelve HTML con el número de filas; `GET /salud` devuelve "ok".
# Si falla: 502 en el proxy → la web no está escuchando en la red interna; mira `docker compose logs web`.
#
# Aplicación mínima del tablón: una tabla en PostgreSQL y tres endpoints HTTP.
# Sin framework: la lección es el stack, no el framework.
import json
import os
import urllib.parse
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

import psycopg

DATABASE_URL = os.environ.get("DATABASE_URL", "postgresql://postgres:postgres@db:5432/tablon")


def conectar():
    """Abre una conexión nueva por petición: es un servicio pequeño y así no hay estado roto."""
    return psycopg.connect(DATABASE_URL, autocommit=True)


class Manejador(BaseHTTPRequestHandler):
    def _responder(self, codigo, cuerpo, tipo="text/plain; charset=utf-8"):
        datos = cuerpo.encode("utf-8")
        self.send_response(codigo)
        self.send_header("Content-Type", tipo)
        self.send_header("Content-Length", str(len(datos)))
        # Cabeceras mínimas de seguridad: se pueden comprobar con curl -I.
        self.send_header("X-Content-Type-Options", "nosniff")
        self.send_header("X-Frame-Options", "DENY")
        self.end_headers()
        self.wfile.write(datos)

    def do_GET(self):
        ruta = urllib.parse.urlparse(self.path).path

        if ruta == "/salud":
            try:
                with conectar() as con, con.cursor() as cur:
                    cur.execute("SELECT 1")
                self._responder(200, "ok")
            except Exception as exc:  # la base caída se ve aquí y el healthcheck falla
                self._responder(503, f"db: {exc}")
            return

        if ruta == "/":
            try:
                with conectar() as con, con.cursor() as cur:
                    cur.execute("SELECT id, texto, creado FROM tablon ORDER BY id")
                    filas = cur.fetchall()
            except Exception as exc:
                self._responder(503, f"db: {exc}")
                return
            cuerpo = ["<h1>Tablon del homelab</h1>", f"<p>{len(filas)} filas</p>", "<ul>"]
            for fila in filas:
                cuerpo.append(f"<li>{fila[0]} · {fila[1]} · {fila[2]:%Y-%m-%d %H:%M}</li>")
            cuerpo.append("</ul>")
            self._responder(200, "\n".join(cuerpo), "text/html; charset=utf-8")
            return

        if ruta == "/json":
            with conectar() as con, con.cursor() as cur:
                cur.execute("SELECT id, texto FROM tablon ORDER BY id")
                filas = [{"id": f[0], "texto": f[1]} for f in cur.fetchall()]
            self._responder(200, json.dumps(filas, ensure_ascii=False), "application/json; charset=utf-8")
            return

        self._responder(404, "no encontrado")

    def do_POST(self):
        ruta = urllib.parse.urlparse(self.path)
        if ruta.path != "/insertar":
            self._responder(404, "no encontrado")
            return
        parametros = urllib.parse.parse_qs(ruta.query)
        texto = (parametros.get("texto") or [""])[0].strip()
        if not texto:
            self._responder(400, "falta el parametro texto")
            return
        with conectar() as con, con.cursor() as cur:
            cur.execute("INSERT INTO tablon (texto) VALUES (%s) RETURNING id", (texto,))
            nuevo = cur.fetchone()[0]
        self._responder(201, json.dumps({"id": nuevo, "texto": texto}), "application/json; charset=utf-8")


if __name__ == "__main__":
    print("tablon escuchando en 0.0.0.0:8000", flush=True)
    ThreadingHTTPServer(("0.0.0.0", 8000), Manejador).serve_forever()
