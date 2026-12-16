# Ola 2 v2: temario, lección, datasets, progreso, búsqueda, Python diferido y D-055

Fecha: 2026-12-16.
Repositorio del producto: `F:\Proyectos\ProyectoServidor\aprender-v2` (worktree de `aprender`, rama `v2/ola-1`).
Commit del producto: `73aac16` (sobre `ff3112e`, GO de Astra para la Ola 1).

## Qué se hizo

- **Temario v2 (`#/temario`).** Tres columnas por nivel (Básico 81, Intermedio 185, Avanzado 158 + 40 de nivel experto), árbol de fases como vista secundaria y catálogo filtrable por texto, nivel y salida, con paginación de 24 conceptos y aviso en los conceptos sin código.
- **Lección v2 (`#/c/:id`).** Cabecera con título, resumen, nivel y `Detalles ▾`; índice `En esta página` construido con los `h2`; acciones para marcar visto/dominado; navegación anterior/siguiente; quiz que registra intentos y programa la tarjeta de repaso espaciado (`aprender.v1.srs`); panel de material sin conexión; error recuperable con `#contenido-error`; bloque Python con «Ejecutar en navegador».
- **Datasets v2 (`#/datasets` y `#/datasets/:id`).** Catálogo de los 23 conjuntos, detalle con descarga CSV, diccionario de columnas, vista previa de 5 filas, bloque `Consultar en SQL` y proyectos relacionados. El bloque SQL se mejora con el componente existente de Ola 1.
- **Progreso v2 (`#/progreso`).** Avance real por tronco común y por las cuatro salidas, con porcentajes, últimos intentos y acceso al repaso; exportación JSON e importación restringida a claves `aprender.v1.*` y `aprender.perfil`.
- **Buscar v2 (`#/buscar`).** Índice `datos/busqueda.js` cargado solo al enfocar el campo; resultados agrupados en Conceptos, Laboratorios y Proyectos; enlace a la ficha o recurso correspondiente y estado vacío.
- **Python diferido.** `sitio/v2/python/bloque-python.js` y `python-worker.js`: Pyodide se pide a `cdn.jsdelivr.net` únicamente al pulsar «Ejecutar», en un Worker, con aviso previo, tiempo máximo y error reintentable si no hay conexión. Probado con `print(2 + 2)` → `4` y sin errores JS. Requiere conexión para la primera descarga; el resto de la lección sigue funcionando sin red.
- **Repaso.** La lección v2 escribe intentos y tarjetas SM-2 con el mismo formato que el monolito, de modo que `#/repaso` sigue funcionando y propone preguntas respondidas desde las fichas v2. En `#/progreso` hay enlace directo a `#/repaso`.
- **D-055 (contenido).** Fila 5 de `pedidos` en `2024-01-06` (empate de fecha con la fila 2) en `conceptos/f03/sql-select-y-filtros.md`, su copia en `contenido/f03/`, los cinco scripts SQL de verificación del archivo y los del producto. Los cinco bloques se ejecutaron con DuckDB 1.5.6 sin errores.
- **Compatibilidad y puertas.** `sitio/v2/ruteo.js` activa las diez vistas v2; `sitio/app.js` expone `cargarBloqueSql` en `DataSchoolUI`; `scripts/comprobar-v2.mjs` y `scripts/comprobar-ola1-regresiones.mjs` se adaptaron a las rutas activas; `scripts/comprobar-ola2.mjs` añade 40 comprobaciones; `scripts/generar-offline.mjs` incluye el componente Python en la lista base (sin descargar Pyodide).

## Puertas finales (después de `npm run build`)

| Puerta | Resultado |
|---|---|
| `npm test` | 142 comprobaciones, 0 fallos |
| `npm run test:tipografia` | 69/69 |
| `npm run test:usabilidad` | 131/131 |
| `npm run test:interfaz` | 21/21 |
| `npm run test:estados` | 38/38 |
| `npm run test:offline` | 100 comprobaciones (`OFFLINE CORRECTO`) |
| `npm run test:v2` | 34/34 |
| `npm run test:ola1` | 23/23 |
| `npm run test:ola2` | 40/40 |
| `npm run test:sql` | 24/24 |

Notas: `docs/revision-ui/estados-2026-11-13.json` se restaura tras `test:estados` (fecha y puerto de prueba). El panel Python con CDN se comprobó además en navegador real con una ejecución `print(2 + 2)` → `4`.

## Límites y pendientes

- **Pyodide no está vendorizado.** La ejecución Python necesita red la primera vez (CDN de Pyodide); no funciona sin conexión. No se publica tamaño de descarga porque no se ha medido en este entorno.
- **Contenido pendiente:** licencias por revisar, tres conceptos propuestos y briefs; no forman parte de este commit.
- **No medible con estas herramientas:** lector de pantalla, Safari/Firefox en todos los recorridos y redes reales.
- **Publicación:** `73aac16` subido a `origin/v2/ola-1`; `scripts/publicar-github-pages.ps1` desplegó el sitio en `data-school-site` commit `6db90a7` y GitHub Pages terminó en `success` (`https://davidperezvelasco.github.io/data-school-site/`). El script sigue mostrando el aviso inocuo `fatal: unable to stat 'README.md'`.
