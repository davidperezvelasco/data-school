# 07-catalogo — la lista filtrable dentro de `#/temario`

Maqueta: [07-catalogo.html](07-catalogo.html) (un solo fichero, enlaza `tokens.css`).
Los 464 conceptos salen del **mismo origen** que 06: `herramientas/06-temario/datos.json`, leído por
[construir.cjs](herramientas/07-catalogo/construir.cjs), que reutiliza total, niveles, salidas aprobadas, orden
topológico por fase y prerrequisitos y el estado de evidencia (los dos conceptos sin código). La plantilla vive en
[plantilla.html](herramientas/07-catalogo/plantilla.html) y la medición en
[medicion-y-capturas.cjs](herramientas/07-catalogo/medicion-y-capturas.cjs).

## Qué cambió en esta pasada (segunda revisión de Astra)

- **M-13 — 07 deja de ser una segunda entrada.** Ya no es «Catálogo de conceptos»: la miga es **Inicio › Temario**,
  el `h1` es **Temario** y la pestaña activa es Temario. Representa la vista de lista/filtros de Temario (la
  entrada por nivel es 06). Las categorías antiguas (`Data engineer`, `Data scientist`, `Quant`, `IA y algoritmos`)
  se sustituyen por las **salidas aprobadas**: `Tronco común (14)`, `Analista de datos (6)`,
  `Ingeniería de datos (9)`, `Ciencia de datos (10)`, `Ingeniería de IA (8)`. No se inventa «Herramienta».
- **M-13 — «Tronco común» filtra los 14 de 02.** El filtro de salida se construye sobre la pertenencia al recorrido
  (`o`), no sobre el campo `rutas` del frontmatter (que conserva las etiquetas antiguas). `calidad-de-datos` cuenta
  en Analista e Ingeniería de datos, una sola vez en el total único.
- **M-13 — orden por fase y prerrequisitos.** `generar-datos.py` calcula un **orden topológico** (un prerequisito
  precede a su dependiente, con fase ascendente y título como desempate); `construir.cjs` lo aplica a la lista.
- **M-26 — paginar sin perder el foco.** Al paginar, el encabezado de resultados (`<h2 tabindex="-1">`) recibe el
  foco, se desplaza bajo la cabecera (`scroll-margin-top`) y el rango se anuncia con `role="status"`
  («25–48 de 464»). A 390 la página 2 empieza en el resultado 25 (24 por página).
- **M-26 — estado vacío y recuperación.** Con cero resultados se **oculta el paginador** y se ofrece
  «Limpiar filtros», que restaura la lista completa.
- **M-26 — persistencia parcial.** Búsqueda, nivel, salida y página se guardan en `localStorage` y se restauran al
  volver. La posición de scroll y la tarjeta exacta a la que se volvía quedan pendientes del router del producto
  (ver dudas).
- **M-20 — conceptos sin código distinguidos.** `fuentes-y-canales` y `rutas-de-aprendizaje` muestran el chip
  «Concepto sin código» y su título enlaza a `#/c/{id}?variante=sin-codigo`; la tarjeta de «Fuentes, canales y
  datos» conserva la marca.

## 1. Decisiones de diseño y por qué

- **Un solo origen de datos.** 06 y 07 comparten `datos.json`: mismo total (464), mismos niveles (81/185/158/40),
  mismas salidas y mismo orden. Así «reconciliar 81 + 185 + 158 + 40 = 464» se cumple por construcción, sin
  duplicar ids ni divergir entre las dos vistas.
- **Búsqueda + dos filtros con chips nativos.** Campo de búsqueda sobre título, resumen e id (tildes normalizadas a
  NFD) y dos grupos de radios estilizados como chips (nivel y salida) con sus cuentas reales; accesibles con teclado
  sin JS extra.
- **Paginado de 24 por página** (464 ÷ 24 = 20 páginas), con «anterior/siguiente», números con elipsis y botones
  ≥ 44×44 px. Al filtrar o buscar se vuelve a la página 1.
- **Tarjeta compacta.** Fase con su nombre, título enlazado (`h3`), resumen recortado a 2 líneas y chips de nivel y
  salida (nombres nuevos). El nivel va con `--acento-suave`/`--acento-tinta` (contraste garantizado por token).
- **Marco común idéntico a 03-leccion.** Cabecera de una línea (60 px), Temario · Proyectos · Rutas · Progreso,
  botón de tema funcional, «Saltar al contenido», `<main id="principal" tabindex="-1">` sin contorno, pie y barra
  móvil inferior con los mismos cuatro destinos (98×60 px).

## 2. Criterios medidos (BRIEF-COMUN)

Medidos con `medicion-y-capturas.cjs` sobre Chromium local, en 1280×900 y 390×844, claro y oscuro.

| Criterio | Umbral | Valor medido | Veredicto |
|---|---|---|---|
| Contraste de texto | ≥ 4,5:1 | Mínimo 5,46:1 en claro (`--texto-suave` sobre `--fondo`) y 5,85:1 en oscuro. Titular 15,40/13,88; título de tarjeta 16,07/12,75 | Cumple |
| Bordes de control e iconos | ≥ 3:1 | `--borde-control` (token): 3,48:1 claro y 4,86:1 oscuro; sin colores propios | Cumple (según token) |
| Cajas de fondo blanco fijo en oscuro | 0 | 0 en 1280-oscuro y 390-oscuro (en claro hay 30/31 por `--fondo-panel`) | Cumple |
| Cabecera | una línea, ≤64 px | 60 px escritorio, 56 px móvil; una sola línea | Cumple |
| Mono en navegación | 0 | Navegación en la pila sans | Cumple |
| Foco en `<main>` | 0 contornos | `outline 0px / none` y `box-shadow none` al enfocar | Cumple |
| Anillo de foco en controles | visible | `:focus-visible` con `var(--foco-anillo)` en enlaces, botones, campos y chips | Cumple |
| Texto de interfaz | 0 `§`, 0 cadenas con ≥ 2 `·` | 0 `§` y 0 `·` en la interfaz; un único `h1` | Cumple |
| Barra móvil | mismos 4 destinos, ≥44×44 px | Temario, Proyectos, Rutas y Progreso: 98×60 px a 390 | Cumple |
| Desbordamiento horizontal | 0 px a 390 y 1280 | `scrollWidth == innerWidth` en las cuatro combinaciones | Cumple |
| Tamaño | ≤ 250 KB, sin red | 145 232 bytes, solo enlaza `tokens.css` local | Cumple |

Interacción probada (21 chequeos, 0 fallos): primera página 24 tarjetas y «1–24 de 464»; total real 464; miga sin
segunda entrada; salidas aprobadas presentes y etiquetas antiguas ausentes; búsqueda «sql» filtra; nivel básico →
81; salida tronco → 14; página 2 → «25–48 de 464» con foco en el encabezado; anterior → página 1; sin resultados →
«0 conceptos», vacío visible y paginador oculto; limpiar filtros → «1–24 de 464»; tema a oscuro.

## 3. Lo que no se pudo resolver o dudas para David

- **La persistencia de «tarjeta y posición» queda pendiente del router.** La búsqueda, los filtros y la página se
  guardan en `localStorage`; volver a la misma tarjeta y a la misma posición de scroll exige un router (`#/temario`
  con parámetros) que no existe en la maqueta. Es la misma limitación de M-08 que señala la revisión para
  `#/proyectos`.
- **La pantalla depende de JS.** La lista se pinta con JS a partir de los datos embebidos; sin JS no hay tarjetas
  (el HTML sí muestra búsqueda, filtros y el esqueleto). El aviso de «funciones interactivas sin JS» que pide la
  editorial queda como `<noscript>` opcional del producto; en la maqueta no se ha pre-renderizado la primera página.
- **Los enlaces de tarjeta y del marco** (`#/c/{id}`, `#/temario`, …) son rutas de la especificación que no
  resuelven en `file://`; son el marco común acordado, no navegación real de esta entrega (M-07, fuera de alcance).
- **El campo `rutas` del frontmatter sigue con las etiquetas antiguas.** Se ignora deliberadamente en favor del
  recorrido aprobado. Antes de construir hay que migrar `core/de/ds/quant/alg` → tronco + cuatro salidas (mismo
  pendiente que 05 y 06).

Marco común aplicado (M-07, M-15, M-16): ver MARCO-COMUN.md.
