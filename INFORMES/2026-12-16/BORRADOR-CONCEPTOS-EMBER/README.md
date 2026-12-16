# Borrador — 3 conceptos de exposición segura (2026-12-16)

Borradores completos y verificados de los 3 conceptos ausentes del
[BACKLOG.md](../../../BACKLOG.md) (punto 11), listos para integrar. Nada de esto se ha
copiado aún a `conceptos/` ni a los índices: este paquete es la entrega para revisión.

## Fase propuesta y ubicación

**Fase 11 — Ingeniería de software** (`conceptos/f11/`), junto a `contenedores`,
`seguridad-owasp`, `secretos-y-configuracion` y `copias-de-seguridad-y-recuperacion`.
Son conceptos de despliegue y red defensiva, no de ingeniería de datos (f04): lo que
entrenan es qué se publica, cómo y qué se revisa después de publicar.

| Concepto | Nivel | Rutas | Prerrequisitos |
| --- | --- | --- | --- |
| `redes-privadas-y-vpn` | intermedio | `de`, `alg` | `contenedores` |
| `exponer-un-homelab` | avanzado | `de`, `alg` | `redes-privadas-y-vpn`, `secretos-y-configuracion`, `contenedores` |
| `dorking-y-exposicion-de-ficheros` | intermedio | `de`, `alg` | `exponer-un-homelab`, `seguridad-owasp` |

Cadena sin ciclos: `contenedores → redes-privadas-y-vpn → exponer-un-homelab →
dorking-y-exposicion-de-ficheros`. Los prerrequisitos preexistentes existen en f11
(`contenedores`, `secretos-y-configuracion`, `seguridad-owasp`); los nuevos se
referencian entre sí. Al integrarlas, la fase 11 pasa de 34 a 37 conceptos y el
temario de 464 a 467.

## Contenido del paquete

| Fichero | Qué es |
| --- | --- |
| `redes-privadas-y-vpn.md` | Dirección privada/CGNAT/NAT, VPN y subredes; simulador de cortafuegos |
| `exponer-un-homelab.md` | Qué nunca se publica, proxy inverso con TLS y cabeceras; validador de plan |
| `dorking-y-exposicion-de-ficheros.md` | Auditoría defensiva de ficheros servidos; clasificación + consulta DuckDB |
| `verificacion/*.py` (6) | Los bloques `python verificable` de las fichas, tal cual |
| `verificacion/salidas/*.txt` (6) | La salida real de cada script (UTF-8) |

### Recuento por ficha

| Concepto | Líneas | `python verificable` | Quiz | Práctica | Fórmula | Parámetros | Claves |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `redes-privadas-y-vpn` | 276 | 2 | 3 | 1 | 1 | 1 | 2 |
| `exponer-un-homelab` | 270 | 2 | 3 | 1 | 1 | 1 | 2 |
| `dorking-y-exposicion-de-ficheros` | 276 | 2 | 3 | 1 | 1 | 1 | 2 |
| **Total** | **822** | **6** | **9** | **3** | **3** | **3** | **6** |

Cada ficha lleva además `## Errores típicos` y un `:::aviso` final, como las vecinas de
f11. Sin bloque `:::figura`: 115 conceptos del temario carecen de figura y generar el SVG
queda para la integración si se quiere (no se inventa ninguna).

## Enfoque de seguridad (deliberado)

Los tres conceptos se enseñan en defensivo: configuración propia, análisis de cabeceras
sobre datos simulados locales, clasificación de un inventario propio y simulación
determinista de cortafuegos. El de dorking explica el fenómeno para auditar **tus**
ficheros expuestos; no incluye instrucciones para buscar en sistemas ajenos. Todos los
datos de ejemplo son inventados y están etiquetados como simulados en el propio código
(no hay IPs reales de nadie, secretos ni cifras de mercado).

## Verificación ejecutada

- Python 3.12.10, DuckDB 1.5.6. Los 6 scripts corren con la biblioteca estándar
  (+ DuckDB en `dorking-y-exposicion-de-ficheros--02.py`) y sin red.
- Comprobado por máquina: cada bloque `python verificable` de la ficha es **idéntico**
  a su `.py`, y al reejecutar cada `.py` su salida coincide byte a byte (salvo fin de
  línea) con el `.txt` guardado. 6/6 en verde.
- Para repetir la prueba tras integrar:

```powershell
python conceptos/verificacion/redes-privadas-y-vpn--01.py
python conceptos/verificacion/dorking-y-exposicion-de-ficheros--02.py
```

## Cómo integrarlo (cuando David dé el visto bueno)

1. Copiar los 3 `.md` a `conceptos/f11/`.
2. Copiar `verificacion/*.py` a `conceptos/verificacion/` y `verificacion/salidas/*.txt`
   a `conceptos/verificacion/salidas/`.
3. Regenerar `conceptos/INDICE.md` e `INDICE-LECTURA.md` (o añadir las 3 filas a mano y
   actualizar totales: f11 34 → 37, total 464 → 467).
4. Cerrar el punto 11 de `BACKLOG.md` y anotar la decisión en `DECISIONES.md`.
5. Sincronizar con el portal en su sesión (este paquete no toca
   `F:\Proyectos\ProyectoServidor\aprender-v2`).

## Referencias consultadas

Normativa canónica citada en el campo `fuentes` de cada ficha (RFC 1918, RFC 6598,
RFC 5737, RFC 9110, RFC 9309, OWASP). El RAG local de Inforepositorios se consultó para
contexto (homelab, WireGuard/NetBird/Tailscale, directory listing) el 2026-12-16; sus
resultados son guardados y fichas sin ejecutar, y no se citan como evidencia técnica en
las fichas.
