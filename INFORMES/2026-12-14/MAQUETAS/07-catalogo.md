# 07-catalogo — `#/temario`: buscar, filtrar y recorrer los conceptos

Maqueta: [07-catalogo.html](07-catalogo.html) (un solo fichero, enlaza `tokens.css`).
Los 464 conceptos salen de los ficheros reales `conceptos\f00 … f12\*.md`, leídos con
[construir.cjs](herramientas/07-catalogo/construir.cjs), que extrae el frontmatter YAML de cada
concepto y genera el HTML inyectando los datos. La plantilla de diseño vive en
[plantilla.html](herramientas/07-catalogo/plantilla.html) y el volcado de datos queda en
[datos.json](herramientas/07-catalogo/datos.json). Capturas y medición con
[medicion-y-capturas.cjs](herramientas/07-catalogo/medicion-y-capturas.cjs).

## 1. Decisiones de diseño y por qué

- **Datos reales, de ficheros, sin cifras a mano.** De cada fichero de `conceptos\fNN\*.md` se lee
  el frontmatter: `id`, `titulo`, `fase`, `nivel`, `rutas` y `resumen`. El script cuenta **464
  conceptos** (81 básicos, 185 intermedios, 158 avanzados, 40 expertos), igual que `CIFRAS.md`. El
  total y el número de fases se pintan en pantalla **desde los datos** (`CONCEPTOS.length` y
  `FASES.length`), no como texto fijo. Los nombres de las 13 fases salen de `conceptos\INDICE.md`.
- **La pantalla es el «Temario».** Catálogo = lista completa de conceptos. La pestaña activa es
  «Temario» (`aria-current="page"`) y las migas son Inicio / Temario / Catálogo de conceptos.
- **Búsqueda y dos filtros.** Un campo de búsqueda sobre título, resumen e id (sin distinguir
  tildes: se normaliza a NFD y se pasa a minúsculas). Dos filtros de selección única, uno por
  **nivel** (Todos, básico, intermedio, avanzado, experto) y otro por **ruta** (Todas, Común, Data
  engineer, Data scientist, Quant, IA y algoritmos), implementados como radios nativos estilizados
  como chips: accesibles con teclado sin JS extra (`input` oculto + `label` chip, `:checked` y
  `:focus-visible` con anillo).
- **Paginado de 24 por página.** 464 ÷ 24 = 20 páginas (19 llenas de 24 y la última con 8). La
  primera página se muestra al cargar con datos reales y un resumen en vivo «Mostrando 1–24 de 464
  conceptos». Paginación con «anterior», «siguiente» y números de página en una ventana con elipsis
  (`…`) alrededor de la página actual; botones ≥ 44×44 px. Al filtrar o buscar, la paginación vuelve
  a la página 1 y el contador se actualiza.
- **Tarjeta compacta, sin jerarquía de importancia rota.** Cada tarjeta: fase con su nombre
  («Fase 3 — Python, SQL y herramientas»), título (`h3` enlazado a `#/c/{id}`), resumen recortado a
  2 líneas (`-webkit-line-clamp`) y chips de nivel y rutas. El nivel va en chip con relleno
  `--acento-suave` y texto `--acento-tinta` (contraste garantizado por token, medido 8,74:1 en claro
  y 7,82:1 en oscuro), sin el azul oscuro sobre negro que fallaba antes.
- **El botón «buscar» de la cabecera lleva al campo del catálogo** (foco + scroll) en lugar de abrir
  un segundo buscador: hay un único campo de búsqueda y el marco común no se duplica.
- **Marco común idéntico a 03-leccion.** Cabecera de una línea (60 px), marca, Temario · Proyectos ·
  Rutas · Progreso, botón de tema funcional (alterna `data-tema` y lo recuerda si el navegador lo
  permite), «Saltar al contenido», `<main id="principal" tabindex="-1">` sin contorno, pie de una
  línea y barra móvil inferior con los mismos cuatro destinos (icono SVG + etiqueta, 98×60 px).
  Todo con `var(--…)`, sin colores propios ni fuentes externas: abre desde `file://`.

## 2. Criterios medidos (BRIEF-COMUN)

Medidos con [medicion-y-capturas.cjs](herramientas/07-catalogo/medicion-y-capturas.cjs) sobre
Chromium local (revisión 1193 ya instalada), en 1280×900 y 390×844, claro y oscuro. Contrastes por
luminancia relativa WCAG sobre los colores calculados reales de cada elemento y su fondo efectivo.

| Criterio | Umbral | Valor medido | Veredicto |
|---|---|---|---|
| Contraste de texto | ≥ 4,5:1 | Mínimo entre 14 elementos medidos: 5,46:1 en claro y 5,85:1 en oscuro. Titular 15,40/13,88; título de tarjeta 16,07/12,75; resumen 5,70/5,85 | Cumple |
| Bordes de control e iconos | ≥ 3:1 | `--borde-control` (token): 3,48:1 claro y 4,86:1 oscuro; la maqueta no define colores propios | Cumple (según token) |
| Cajas de fondo blanco fijo en oscuro | 0 | 0 en 1280-oscuro y 390-oscuro (en claro hay 30/31 por `--fondo-panel`, que es el token del producto) | Cumple |
| Cabecera | una línea, ≤64 px | 60 px escritorio, 56 px móvil; una sola línea | Cumple |
| Mono en navegación | 0 | Navegación en la pila sans (`-apple-system, Segoe UI, Roboto…`); la mono no aparece en navegación ni etiquetas | Cumple |
| Foco en `<main>` | 0 contornos | `outline 0px / none` y `box-shadow none` al enfocar | Cumple |
| Anillo de foco en controles | Visible | `:focus-visible` con `var(--foco-anillo)` en enlaces, botones, campos y chips (`input:focus-visible + label`) | Cumple |
| Texto de interfaz | 0 `§`, 0 eyebrows, 0 cadenas con ≥2 `·` | `innerText` completo: 0 `§` y 0 `·`; 1 único `h1` | Cumple |
| Barra móvil | mismos 4 destinos, ≥44×44 px | Temario, Proyectos, Rutas y Progreso: 98×60 px cada uno a 390 px | Cumple |
| Desbordamiento horizontal | 0 px a 390 y 1280 | `scrollWidth == innerWidth` en las cuatro combinaciones (desborde 0) | Cumple |
| Tamaño | ≤ 250 KB, sin red | 140 486 bytes, un solo HTML que solo enlaza `tokens.css` local; sin fuentes, librerías ni imágenes remotas | Cumple |

Interacción probada por el mismo script (11 chequeos, 0 fallos): primera página con 24 tarjetas y
«1–24 de 464»; total real 464; búsqueda «sql» filtra; filtro nivel básico → 81; filtro ruta quant →
116; búsqueda sin coincidencias → «0 conceptos»; paginación página 1 de 20 → siguiente página 2 →
anterior página 1; interruptor de tema a oscuro.

Capturas (primeros 2000 px, ancho 1280 y 390, claro y oscuro): `capturas\07-catalogo-1280-claro.png`,
`07-catalogo-1280-oscuro.png`, `07-catalogo-390-claro.png`, `07-catalogo-390-oscuro.png`. En 1280
cabe la primera página entera (cabecera, búsqueda, filtros, 24 tarjetas y paginación); en 390 se ven
los filtros y las primeras tarjetas, y el resto queda por debajo de los 2000 px (verificado por
script, no por captura). Nota: el modelo que ejecuta este agente no puede abrir PNG, así que las
capturas se validan por las medidas del script, no a ojo.

## 3. Lo que no se pudo resolver o dudas para David

- **«Herramienta» no existe como campo real.** El brief pide filtrar por «nivel y herramienta», pero
  el frontmatter de los conceptos no tiene campo `herramientas`: los campos reales son `nivel` y
  `rutas` (core, de, ds, quant, alg, las cuatro rutas de aprendizaje más el tronco común). He mapeado
  «herramienta» → `rutas` y lo he rotulado «Ruta» (Común, Data engineer, Data scientist, Quant, IA y
  algoritmos) para no inventar una taxonomía. Si David quería filtrar por tecnología (Python, SQL,
  Pandas, Spark…), habría que derivarla de `tags` o crear el campo; hoy `tags` mezcla temas y
  herramientas sin vocabulario controlado.
- **La pantalla depende de JS.** El catálogo se pinta con JS a partir de los datos embebidos; sin JS
  no hay tarjetas (el HTML sí muestra la estructura de búsqueda, filtros y el esqueleto). Es el mismo
  enfoque que 03-leccion. Si se quiere un arranque renderizado sin JS, habría que pre-renderizar la
  primera página en el HTML generado.
- **Orden del catálogo.** Es fase ascendente y, dentro de cada fase, título alfabético (como
  `INDICE.md`). No es un orden pedagógico por prerequisitos; David debe confirmar si el temario
  quiere otro orden (el índice generado `fase-fNN.js` del producto ya impone un orden de claves).
- **Los enlaces de tarjeta y del marco común** (`#/c/{id}`, `#/temario`, …) son rutas de la
  especificación que en esta maqueta no resuelven: son el marco común acordado, no navegación real de
  esta entrega.
