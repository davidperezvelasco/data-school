# Backlog — Data School

Estado a **2026-12-15**. Este fichero se reescribe para reflejar la especificación v2 aprobada por
David el 14/12/2026 (`ESPECIFICACION-v2.md`); el backlog anterior quedaba congelado en noviembre y
sus cifras ya no son las vigentes. Lo histórico se conserva resumido en «Historial».

## Cifras vigentes

Medidas con `python -I tools/cifras.py` en esta sesión (salida idéntica a
`INFORMES/2026-12-14/CIFRAS.md`):

| Cifra | Valor | Fuente |
|---|---|---|
| Conceptos en el archivo (`conceptos/f00..f12`) | 464 | `tools/cifras.py` / `CIFRAS.md` |
| Conceptos en el producto | 464 | `tools/cifras.py` / `CIFRAS.md` |
| Con evidencia ejecutada en archivo y producto | 462 y 462 | `tools/cifras.py` / `CIFRAS.md` |
| Conceptos conceptuales sin evidencia | 2: `fuentes-y-canales`, `rutas-de-aprendizaje` | `tools/cifras.py` / `CIFRAS.md` |
| CSV en el archivo | 14 (lote original 10 + lote nuevo 4) | `tools/cifras.py` / `CIFRAS.md` |
| Datasets que sirve el portal | 23 | `tools/cifras.py` / `CIFRAS.md` |
| ZIP de proyectos en el producto | 63 | `tools/cifras.py` / `CIFRAS.md` |
| Casos con página propia en el producto | 7 (`airbnb-madrid`, `clasificacion-simulada`, `f1`, `futbol`, `pvpc-luz`, `taxis-nyc`, `undercuts`; `finanzas.html` es la redirección a `pvpc-luz.html`) | recuento de `F:\Proyectos\ProyectoServidor\aprender\web\casos` y `sitio\casos` |
| Fuentes verificadas | 32 (15 solo admiten enlace y resumen) | `README.md` y `fuentes/FUENTES.md` |

## Hecho

| # | Tarea | Resultado | Evidencia |
|---|---|---|---|
| 1 | Contenido `f00`–`f12` revisado y sincronizado | 464 conceptos en archivo y producto, 462 con evidencia ejecutada, 2 conceptuales (`fuentes-y-canales`, `rutas-de-aprendizaje`). Paridad 464/464 por hash | `INFORMES/2026-12-14/REVISION-cruzada-contenido.md`, `PAQUETES/WP-14.md`, `PAQUETES/WP-15.md`; `CIFRAS.md`; commits del producto `30b6837` y `8c8e386` |
| 2 | Revisión cruzada de contenido | Veredicto «Publicable con correcciones»; 59/59 scripts de muestra reproducidos; corregidos la figura de `datos-de-mercado` (H1) y el payload de LoRaWAN (H2) | `REVISION-cruzada-contenido.md`; commits `4bab3cf` (archivo) y `8c8e386` (producto) |
| 3 | Revisión cruzada de interfaz | Veredicto «Publicable con correcciones»; 14 hallazgos UI-01…UI-14, 0 errores de consola y 0 desbordamiento horizontal en la auditoría | `REVISION-cruzada-interfaz.md` |
| 4 | Correcciones UI-01…UI-14 | Aplicadas en el producto: commit `94c37ee` («sitio: UI-01..UI-14 de la revisión cruzada, casos con paleta v2 y resellado offline», 2026-12-14 18:31:33 +0100) | `git -C F:\Proyectos\ProyectoServidor\aprender log` |
| 5 | Cimientos v2 | `v2-cimientos/`: `tokens.css` byte-idéntico a `MAQUETAS/tokens.css`, `router.js` con las 10 rutas del ap. 4 y `vistas/` con 10 hojas CSS y `CONTRATOS.md`; 18/18 contrastes y 0 colores fijos | `INFORMES/2026-12-14/OLEADA-B.md`; `v2-cimientos/router.js`, `CONTRATOS.md` |
| 6 | Maquetas de la especificación v2 | Cinco maquetas HTML + MD + capturas (portada, ruta, lección, proyecto, progreso) | `INFORMES/2026-12-14/MAQUETAS/01-portada.html` … `05-progreso.html` |
| 7 | Puertas del producto | `test:estados` 37/37 y `test:interfaz` 21/21 en verde; `test:tipografia` 65/70 y `test:usabilidad` 119/132 con fallos previos conocidos | `OLEADA-B.md`; commit del producto `2dae1ca` |
| 8 | Despliegue de la demo | `https://davidperezvelasco.github.io/data-school-site/` con `data-school-site@e339b45`, 464 conceptos, HTTP 200 en `/`, `/casos/pvpc-luz.html` y `/casos/finanzas.html` | `OLEADA-B.md` |

## Falta

### Ola 1 (pendiente del visto bueno de David a las maquetas)

1. **Portada `#/`**: qué es, por dónde empezar y prueba real visible; hero con código o gráfico real y botón «Continuar» si hay progreso (`ESPECIFICACION-v2.md`, ap. 4 y decisión D-046).
2. **SQL en el navegador (DuckDB-WASM)**: motor SQL en la Ola 1 sobre los 23 datasets del portal; botón «Ejecutar en navegador» en los bloques SQL de `#/c/:id` y accesos desde proyecto y datasets (ap. 2 D2, ap. 4, ap. 5).
3. **Casos**: índice `#/casos` (hoy da 404 según el ap. 4) y plantilla común con modo oscuro, leyendas y ejes; el producto ya tiene 7 casos con página propia.
4. **Proyectos**: catálogo `#/proyectos` con miniatura real, filtros visibles y conservados al volver; ficha `#/proyectos/:id` con una sola pregunta, índice de 8 bloques, «Abrir datos en SQL» y rúbrica visible plegada (D-048).
5. **Rutas**: `#/rutas` con tronco común y cuatro salidas (analista, ingeniero de datos, científico de datos, ingeniero de IA; D1) con secuencia revisada a mano.
6. **Partir el monolito por vistas** (tokens → router → una vista por paquete; D3), sin reescribir desde cero.

### Ola 2

7. **Lección, temario, búsqueda, progreso, datasets, rendimiento, legal y accesibilidad** según los criterios del ap. 5.
8. **Repaso espaciado**: sencillo y local (preguntas ya hechas que reaparecen), sin cuentas (D-047).
9. **Motor Python (Pyodide)**: en la Ola 2, cargado solo al pulsar «Ejecutar» (D-052).

### Contenido y fuentes pendientes (verificado en el repo)

10. **Licencias de 4 candidatos a dataset/API de los guardados**: repositorio de leyes españolas en GitHub, FBref, DeepSeek API y NVIDIA NIM. Constan como `propuesta:` en `proyectos/guardados-clasificacion.json`; sin licencia verificada no se dan de alta (D-040).
11. **3 conceptos ausentes**: `exponer-un-homelab`, `dorking-y-exposicion-de-ficheros` y `redes-privadas-y-vpn`. No tienen ficha en `conceptos/` (comprobado en esta sesión); constan como `nuevo:` en `guardados-clasificacion.json`. Los otros dos propuestos (`deteccion-de-texto-ia` y `protocolos-iot`) ya están en el temario.
12. **1 brief por convertir en ficha** (recomendación histórica: I-03 o I-04; I-01 e I-02 necesitan claves de LLM). En `proyectos/IDEAS-GUARDADOS.md` constan **5 briefs** (I-01 a I-05; I-05 se añadió el 2026-11-07) y ninguno está convertido en ficha.

## Depende de David

1. **Aprobar las 5 maquetas** (portada, ruta de aprendizaje, lección con ejercicio, proyecto guiado y progreso) antes de construir la Ola 1 (regla del ap. 6; `OLEADA-B.md`: «Ola 1 sin construir, por contrato: pendiente de tu visto bueno a las maquetas»).
2. **Datos legales**: `titular.json` sigue vacío; no bloquea mientras el proyecto no sea de pago (D-049). Si se publica como producto de pago, lo rellena David.
3. **Visto bueno antes de empujar o desplegar** cualquier cambio (regla del ap. 6).

## Historial (resumen; detalle en `INFORMES/` y en el historial de git de este fichero)

- **2026-11-04/05**: consolidación desde la viva (459 conceptos), 16 fichas de ideas (P49–P64), 14 de portfolio (P35–P48), 4 datasets nuevos y regla dataset/API; 325 guardados capturados y clasificados.
- **2026-11-06/07**: 5 proyectos nuevos con lección ejecutable (P66–P70), 3 conceptos nuevos (`evaluacion-de-rag`, `benchmark-de-modelos-locales`, `rate-limit-y-cache-de-api`) y después 2 más (`deteccion-de-texto-ia`, `protocolos-iot`), de 459 a 464; 35 proyectos con código ejecutable y puerta de 1.346 comprobaciones; segunda captura de guardados (343 en total) y brief I-05.
- **2026-11-08/09**: ampliación de paquetes descargables del portal hasta 45 al cierre del 9/11 (según el BACKLOG anterior); los documentos de sincronización con el portal, datos legales y guardados quedan en `INFORMES/`.
- **2026-12-14**: se aprueba la `ESPECIFICACION-v2.md` (tronco común + 4 salidas, SQL en navegador primero, vistas por paquete, paleta única, solo español, portada con prueba real, repaso en Ola 2, rúbrica visible), se escriben cimientos v2 y 5 maquetas, se cierran las revisiones cruzadas de contenido e interfaz y se publica la demo `e339b45` con 464 conceptos.

## Cómo se genera trabajo cuando el backlog baja de cinco

Tres fuentes, en este orden: **huecos del catálogo** (fuentes sin resumen propio, datasets sin uso,
proyectos sin criterios), **calidad del archivo** (enlaces caídos, evidencia de ejecución desfasada,
figuras sin referencia) y **competencia** (lo que hace bien el sector y aquí falta). Toda
investigación termina en fichero con propuesta ejecutable de nivel 1 o 2; si cambia el alcance, es
nivel 3 y se anota.

### Tarea de contenido que dejó la revisión de Astra

- [x] Añadir la fila de empate de fecha a `conceptos/f03/sql-select-y-filtros.md` y a su script de verificación (`conceptos/verificacion/`), regenerar la salida y mantener la paridad con el producto (D-055). Hecho el 2026-12-16: fila 5 de `pedidos` en `2024-01-06`; ficha, scripts y copia del producto actualizados; bloques SQL verificados con DuckDB 1.5.6.
