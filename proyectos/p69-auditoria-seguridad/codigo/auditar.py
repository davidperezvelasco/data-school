#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Auditoría de seguridad de un stack autoalojado, sobre evidencias capturadas.

No levanta contenedores, no hace peticiones y no escanea nada: lee los ficheros de
`datos-ejemplo/stack/` (o los que captures de tu máquina con las órdenes de
`COMO-SE-CAPTURO.md`) y produce `hallazgos.json` con severidad y evidencia.

Uso:
    python auditar.py
    python auditar.py --datos datos-ejemplo/stack --salida resultados/hallazgos.json

Código de salida: 0 si no hay hallazgos graves (severidad alta); 1 si hay alguno.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

BASE = Path(__file__).resolve().parent

# La salida se fuerza a UTF-8: la puerta puede lanzar este script con la salida redirigida y la
# consola de Windows en cp1252, que no sabe escribir «·», «—» ni «≤».
for _flujo in (sys.stdout, sys.stderr):
    if hasattr(_flujo, "reconfigure"):
        _flujo.reconfigure(encoding="utf-8")

# Cabeceras que se esperan en toda respuesta HTTPS. Si falta una, es un hallazgo.
CABECERAS_ESPERADAS = (
    "strict-transport-security",
    "content-security-policy",
    "x-content-type-options",
    "referrer-policy",
    "permissions-policy",
)
# Cabeceras que no deberían contar la versión exacta del servidor o de la pila.
CABECERAS_FUGA = ("server", "x-powered-by", "x-aspnet-version")
# Nombres de variable que, con un valor literal, son un secreto en claro. La búsqueda
# captura el nombre completo (POSTGRES_PASSWORD, DB_TOKEN…) porque `_` no es límite de
# palabra: con \b se quedarían fuera justo las variables más comunes.
PATRON_SECRETO = re.compile(
    r"(?i)(?<![A-Za-z0-9])([A-Za-z0-9_]*(?:PASSWORD|PASSWD|TOKEN|API_KEY|SECRET|PRIVATE_KEY)"
    r"[A-Za-z0-9_]*)\s*[:=]\s*[\"']?([^\"'\s#]+)"
)
# Credenciales embebidas en una URL: postgresql://usuario:clave@host/db
PATRON_CREDENCIALES = re.compile(r"://[^:/\s]+:[^@\s]+@")
# Secreto metido en una capa de la imagen con ARG.
PATRON_ARG_SECRETO = re.compile(r"(?i)^\s*(?:STEP\s+\d+:\s*)?ARG\s+(\w*(?:PASSWORD|TOKEN|SECRET|KEY)\w*)=")
SEVERIDADES = ("alta", "media", "baja")


def leer_texto(ruta: Path) -> str:
    """Lee un fichero de evidencia en UTF-8; si falta, el error dice cuál."""
    return ruta.read_text(encoding="utf-8")


def nuevo_hallazgo(ident: str, categoria: str, severidad: str, titulo: str,
                   evidencia: str, recomendacion: str) -> dict:
    """Un hallazgo es una fila auditable: qué, dónde, cuánto pesa y qué hacer."""
    assert severidad in SEVERIDADES, severidad
    return {
        "id": ident,
        "categoria": categoria,
        "severidad": severidad,
        "titulo": titulo,
        "evidencia": evidencia,
        "recomendacion": recomendacion,
    }


# Paso 1 · Inventario: qué servicios hay, con qué imagen y con qué puertos ─────────────
# Por qué: sin el inventario real, una auditoría audita el compose que crees tener, no el stack.
# Salida esperada: cuatro servicios y sus puertos publicados, leídos de docker compose ps.
# Si falla: FileNotFoundError → ejecuta desde `codigo/` o pasa --datos con la carpeta correcta.
def leer_inventario(datos: Path) -> list[dict]:
    inventario = []
    for linea in leer_texto(datos / "docker-compose-ps.txt").splitlines():
        if not linea.strip():
            continue
        partes = [p.strip() for p in linea.split("|")]
        if len(partes) != 4:
            raise ValueError(f"línea de inventario con formato inesperado: {linea!r}")
        inventario.append({
            "servicio": partes[0],
            "imagen": partes[1],
            "estado": partes[2],
            "puertos": partes[3],
        })
    return inventario


# Paso 2 · Puertos publicados: solo el proxy debe escuchar en el host ─────────────────
# Por qué: publicar la base de datos al host la expone aunque haya un proxy delante.
# Salida esperada: un hallazgo alto por el 5432; nada por el 80 y el 443 del proxy.
# Si falla: no hay hallazgos → revisa que docker-compose-ps.txt conserve la columna de puertos.
def auditar_puertos(inventario: list[dict]) -> list[dict]:
    hallazgos = []
    for servicio in inventario:
        for coincidencia in re.finditer(r"0\.0\.0\.0:(\d+)->", servicio["puertos"]):
            puerto = int(coincidencia.group(1))
            if puerto not in (80, 443):
                hallazgos.append(nuevo_hallazgo(
                    f"PUERTOS-{puerto}", "puertos", "alta",
                    f"El servicio «{servicio['servicio']}» publica el puerto {puerto} en el host",
                    f"{servicio['servicio']}: {servicio['puertos']}",
                    "Quita `ports:` y deja el servicio en la red interna; solo el proxy publica 80/443.",
                ))
    return hallazgos


# Paso 3 · Cabeceras de seguridad y fugas de versión ─────────────────────────────────
# Por qué: una cabecera que falta no se ve en la web pero se comprueba en la respuesta completa.
# Salida esperada: un hallazgo medio por las cinco cabeceras ausentes en web y otro por la fuga.
# Si falla: no detecta cabeceras → comprueba que el fichero empieza por la línea HTTP/1.1.
def auditar_cabeceras(datos: Path) -> tuple[list[dict], list[dict]]:
    hallazgos, resumen = [], []
    for ruta in sorted((datos / "cabeceras").glob("*.txt")):
        lineas = leer_texto(ruta).splitlines()
        estado = lineas[0].strip() if lineas else ""
        cabeceras: dict[str, str] = {}
        for linea in lineas[1:]:
            if not linea.strip():
                break
            if ":" in linea:
                nombre, valor = linea.split(":", 1)
                cabeceras[nombre.strip().lower()] = valor.strip()

        faltan = [c for c in CABECERAS_ESPERADAS if c not in cabeceras]
        fugas = []
        for cabecera in CABECERAS_FUGA:
            valor = cabeceras.get(cabecera, "")
            if not valor:
                continue
            # Server: nginx/1.25.1 da versión; X-Powered-By delata la pila aunque no dé cifras.
            if cabecera == "x-powered-by" or re.search(r"\d+\.\d+", valor):
                fugas.append(f"{cabecera}: {valor}")

        resumen.append({"fichero": ruta.name, "estado": estado,
                        "faltan": faltan, "fugas": fugas})
        if faltan:
            hallazgos.append(nuevo_hallazgo(
                f"CABECERAS-{ruta.stem}", "cabeceras", "media",
                f"Faltan cabeceras de seguridad en {ruta.name}",
                "faltan: " + ", ".join(faltan),
                "Añádelas en el proxy: HSTS, CSP, nosniff, Referrer-Policy y Permissions-Policy.",
            ))
        if fugas:
            hallazgos.append(nuevo_hallazgo(
                f"VERSION-{ruta.stem}", "cabeceras", "media",
                f"La respuesta de {ruta.name} revela versión o pila",
                " | ".join(fugas),
                "Oculta `Server` y `X-Powered-By` en el proxy y no publiques la versión exacta.",
            ))
    return hallazgos, resumen


# Paso 4 · TLS: protocolo y cifrado medidos, no supuestos ─────────────────────────────
# Por qué: un certificado local es aceptable en práctica, pero TLSv1.1 no es negociable.
# Salida esperada: dos hallazgos medios (protocolo obsoleto y cifrado sin AEAD).
# Si falla: "protocolo desconocido" → tls.txt no trae la línea `Protocol:` del s_client.
def auditar_tls(datos: Path) -> tuple[list[dict], dict]:
    texto = leer_texto(datos / "tls.txt")
    protocolo = re.search(r"Protocol:\s*(TLSv[\d.]+)", texto)
    cifrado = re.search(r"Cipher:\s*(\S+)", texto)
    autofirmado = "self-signed certificate" in texto or "Verify return code: 18" in texto
    info = {
        "protocolo": protocolo.group(1) if protocolo else "desconocido",
        "cifrado": cifrado.group(1) if cifrado else "desconocido",
        "autofirmado": autofirmado,
    }
    hallazgos = []
    if info["protocolo"] in ("TLSv1", "TLSv1.1", "desconocido"):
        hallazgos.append(nuevo_hallazgo(
            "TLS-01", "tls", "media", "El servicio negocia un protocolo TLS obsoleto",
            f"Protocol: {info['protocolo']}",
            "Configura TLS 1.2 como mínimo y TLS 1.3 como preferido en el proxy.",
        ))
    if info["cifrado"] != "desconocido" and not re.search(r"GCM|CHACHA20", info["cifrado"]):
        hallazgos.append(nuevo_hallazgo(
            "TLS-02", "tls", "media", "El cifrado negociado no es AEAD",
            f"Cipher: {info['cifrado']}",
            "Deja solo suites con AES-GCM o ChaCha20-Poly1305.",
        ))
    return hallazgos, info


# Paso 5 · Secretos en el compose, en URLs y en el historial de la imagen ────────────
# Por qué: un secreto en claro en un fichero compartido es una fuga, no una comodidad.
# Salida esperada: tres hallazgos altos; ningún valor secreto se copia al JSON (se redacta).
# Si falla: no detecta nada → el compose usa ${VAR} o `*_FILE`, que es justo lo correcto.
def auditar_secretos(datos: Path) -> list[dict]:
    hallazgos = []
    for numero, linea in enumerate(leer_texto(datos / "compose.yml").splitlines(), start=1):
        if linea.lstrip().startswith("#"):
            continue
        coincidencia = PATRON_SECRETO.search(linea)
        if coincidencia:
            variable, valor = coincidencia.group(1), coincidencia.group(2)
            if not (valor.startswith("$") or valor.startswith("${")):
                hallazgos.append(nuevo_hallazgo(
                    f"SECRETOS-COMPOSE-{numero}", "secretos", "alta",
                    f"Secreto en claro en compose.yml ({variable})",
                    f"línea {numero}: {variable} con valor literal (valor redactado)",
                    "Usa `secrets:` de Docker o ${VARIABLE} desde un .env fuera del repositorio.",
                ))
        if PATRON_CREDENCIALES.search(linea):
            hallazgos.append(nuevo_hallazgo(
                f"SECRETOS-URL-{numero}", "secretos", "alta",
                "Credenciales embebidas en una URL de conexión",
                f"línea {numero}: URL con usuario:clave (valor redactado)",
                "Pasa la contraseña por variable de entorno o fichero de secretos.",
            ))
    for linea in leer_texto(datos / "historial-web.txt").splitlines():
        coincidencia = PATRON_ARG_SECRETO.search(linea)
        if coincidencia:
            hallazgos.append(nuevo_hallazgo(
                "SECRETOS-HISTORIAL-01", "historial", "alta",
                "Secreto en una capa de la imagen (ARG de build)",
                f"capa: ARG {coincidencia.group(1)} (valor redactado)",
                "Un ARG queda en el historial: pasa el secreto en ejecución, no en la build.",
            ))
    return hallazgos


# Paso 6 · Usuario de cada contenedor: root no es un valor por defecto aceptable ─────
# Por qué: root dentro del contenedor convierte un fallo de la app en un fallo del host.
# Salida esperada: un hallazgo alto (web) y uno medio (proxy); db y monitor con usuario propio.
# Si falla: todos aparecen root → inspect.txt no trae `user=` (consulta COMO-SE-CAPTURO.md).
def auditar_usuarios(datos: Path) -> list[dict]:
    hallazgos = []
    for linea in leer_texto(datos / "inspect.txt").splitlines():
        coincidencia = re.match(r"/(\w+)\s+user=(.*)$", linea.strip())
        if not coincidencia:
            continue
        servicio, usuario = coincidencia.group(1), coincidencia.group(2).strip()
        if usuario in ("", "0", "root"):
            severidad = "alta" if servicio == "web" else "media"
            hallazgos.append(nuevo_hallazgo(
                f"USUARIO-{servicio}", "usuario", severidad,
                f"El contenedor «{servicio}» corre como root",
                f"{servicio}: user={'root' if not usuario else usuario}",
                "Añade USER con un UID sin privilegios en la imagen y `read_only` si se puede.",
            ))
    return hallazgos


# Paso 7 · Permisos de los ficheros con secretos ────────────────────────────────────
# Por qué: un .env con 644 lo lee cualquier usuario de la máquina; con 600, solo su dueño.
# Salida esperada: un hallazgo medio por `.env 644`; el secreto con 600 pasa.
# Si falla: la lista sale vacía → permisos.txt no tiene el formato «ruta modo».
def auditar_permisos(datos: Path) -> list[dict]:
    hallazgos = []
    sensibles = (".env", "secret", "pass", "key", "token")
    for linea in leer_texto(datos / "permisos.txt").splitlines():
        partes = linea.split()
        if len(partes) != 2 or not re.fullmatch(r"[0-7]{3,4}", partes[1]):
            continue
        ruta, modo = partes
        es_sensible = any(p in ruta.lower() for p in sensibles)
        # Los dos últimos dígitos son los permisos de grupo y de otros: 00 = solo el dueño.
        if es_sensible and modo[-2:] != "00":
            hallazgos.append(nuevo_hallazgo(
                f"PERMISOS-{ruta}", "permisos", "media",
                f"Permisos anchos en un fichero sensible ({ruta})",
                f"{ruta} modo {modo}",
                "Deja el fichero en 600 (o 640 si lo lee un grupo de servicio).",
            ))
    return hallazgos


def cargar_todo(datos: Path) -> dict:
    """Ejecuta la batería completa y devuelve el informe que se escribe a JSON."""
    inventario = leer_inventario(datos)
    hallazgos = []
    hallazgos += auditar_puertos(inventario)
    hallazgos_cabeceras, resumen_cabeceras = auditar_cabeceras(datos)
    hallazgos += hallazgos_cabeceras
    hallazgos_tls, info_tls = auditar_tls(datos)
    hallazgos += hallazgos_tls
    hallazgos += auditar_secretos(datos)
    hallazgos += auditar_usuarios(datos)
    hallazgos += auditar_permisos(datos)

    resumen = {s: sum(1 for h in hallazgos if h["severidad"] == s) for s in SEVERIDADES}
    resumen["total"] = len(hallazgos)
    return {
        "alcance": "auditoría local de evidencias capturadas; sin red, sin exploits y sin terceros",
        "datos": str(datos),
        "inventario": inventario,
        "cabeceras": resumen_cabeceras,
        "tls": info_tls,
        "hallazgos": hallazgos,
        "resumen": resumen,
        "salida": 1 if resumen["alta"] else 0,
    }


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Audita un stack autoalojado sobre evidencias.")
    parser.add_argument("--datos", default="datos-ejemplo/stack",
                        help="carpeta con las evidencias (compose, cabeceras, tls, inspect…)")
    parser.add_argument("--salida", default="resultados/hallazgos.json",
                        help="ruta del JSON de hallazgos")
    args = parser.parse_args(argv)

    datos = Path(args.datos)
    if not datos.is_absolute():
        datos = BASE / datos
    salida = Path(args.salida)
    if not salida.is_absolute():
        salida = BASE / salida
    if not datos.is_dir():
        print(f"ERROR: no existe la carpeta de evidencias {datos}", file=sys.stderr)
        return 2

    informe = cargar_todo(datos)
    salida.parent.mkdir(parents=True, exist_ok=True)
    salida.write_text(json.dumps(informe, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

    print(f"== Auditoría de seguridad · {datos} ==")
    print(f"Inventario: {len(informe['inventario'])} servicios, "
          f"{len(informe['hallazgos'])} hallazgos")
    for hallazgo in informe["hallazgos"]:
        print(f"[{hallazgo['severidad'].upper():5}] {hallazgo['id']} · {hallazgo['titulo']}")
    print(f"Resumen: {informe['resumen']['alta']} alta, {informe['resumen']['media']} media, "
          f"{informe['resumen']['baja']} baja")
    print(f"Hallazgos: {salida.relative_to(BASE) if salida.is_relative_to(BASE) else salida}")
    print("RESULTADO: " + ("GRAVES — revisa los hallazgos de severidad alta" if informe["salida"]
                           else "SIN HALLAZGOS GRAVES"))
    return informe["salida"]


if __name__ == "__main__":
    sys.exit(main())
