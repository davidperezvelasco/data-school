# 10-buscar — pantalla de búsqueda con sus tres estados

Maqueta: [10-buscar.html](10-buscar.html) (un solo fichero, enlaza `tokens.css`).
Pantalla de búsqueda de conceptos construida con el índice real de `F:\Proyectos\data-school\conceptos\f00..f12\*.md`
(464 conceptos, cifra reconciliada en `CIFRAS.md`).
Scripts: [datos-busqueda.cjs](herramientas/10-buscar/datos-busqueda.cjs) (consulta y recuento),
[generar-indice.cjs](herramientas/10-buscar/generar-indice.cjs) (índice embebido),
[montar-html.cjs](herramientas/10-buscar/montar-html.cjs) (inyecta el índice en el HTML) y
[medicion-y-capturas.cjs](herramientas/10-buscar/medicion-y-capturas.cjs) (mide y captura).

## 1. Decisiones de diseño y por qué

- **Tres estados visibles en la misma página.** La pantalla muestra, juntas y con su propio encabezado,
  las tres situaciones del resultado de búsqueda: «Con resultados» (consulta real `sql`), «Sin resultados»
  (consulta real `pyspark`) y «Error de carga» (con botón «Reintentar»). Es una maqueta de revisión, así que
  los tres estados conviven para que David los vea sin tocar nada; en el producto es un único resultado que
  cambia de estado.
- **Datos reales, nada inventado.** El HTML embebe el índice completo de 464 conceptos (`id`, `título`,
  `fase`, `nivel`, `resumen`, `tags`) generado por `generar-indice.cjs` leyendo el frontmatter de cada `.md`.
  Las cifras salen del comando `datos-busqueda.cjs`: `sql` da **12** resultados, `pyspark` da **0** (no existe
  como concepto ni como tag), y el total es **464**. La búsqueda es real e interactiva: escribe en cualquier
  campo y filtra por título, resumen, `id` o `tags` (normalizando acentos y mayúsculas).
- **El estado «sin resultados» usa un término real sin coincidencias.** `pyspark` no está en el índice
  (0 resultados, comprobado). No se inventa un término raro: se elige uno plausible que de verdad no existe,
  y el mensaje sugiere `sql` (12), `pandas` (10) y `numpy` (5), cifras también del comando.
- **El estado de error es explícitamente de ejemplo.** El fallo de carga es simulado (rotulado
  «Datos de ejemplo» en pantalla). El botón «Reintentar» simula la recarga y recupera «Índice cargado. 464
  conceptos disponibles para buscar», también rotulado como simulación. En el producto ese error aparece
  cuando el índice no se ha descargado.
- **Resultados en tarjetas con título, fase, nivel y extracto.** Cada resultado es un enlace `#/c/:id`
  (misma ruta que la lección 03) con el título en serif (`--serif`), los chips «Fase N» y «nivel» en sans
  sobre `--fondo-suave`, y el extracto (el `resumen` real) en sans con el término buscado resaltado.
- **Dos columnas en escritorio.** A ≥760 px la lista pasa a dos columnas para que los tres estados quepan
  juntos sin un desplazamiento eterno (los 12 resultados en 2 columnas dejan todo dentro de ~2000 px). En
  móvil, una columna.
- **Marco común copiado de 03.** Cabecera de una línea (60 px escritorio, 56 px móvil), marca, navegación
  Temario · Proyectos · Rutas · Progreso, botón de buscar (activo en esta pantalla, sin `aria-current` porque
  no es pestaña), interruptor de tema funcional (clave `tema-10`), «Saltar al contenido»,
  `<main id="principal" tabindex="-1">` sin contorno, pie de una línea y barra inferior móvil con los mismos
  cuatro destinos. El botón de buscar de la cabecera lleva la clase `activo` (fondo acento-suave y borde
  acento) para indicar que estás en la pantalla de búsqueda.
- **Sin cifras huérfanas.** El «464» de la intro y de la meta de resultados sale de `INDICE.total`; el
  número de resultados sale de `buscar(q).length`. Nada está a mano.

## 2. Criterios medidos (BRIEF-COMUN)

Medidos con [medicion-y-capturas.cjs](herramientas/10-buscar/medicion-y-capturas.cjs) sobre Chromium local,
en 1280×900 y 390×844, claro y oscuro. Contrastes por luminancia relativa WCAG sobre los colores calculados.

| Criterio | Umbral | Valor medido | Veredicto |
|---|---|---|---|
| Contraste de texto | ≥ 4,5:1 | Mínimo entre 13 elementos: 5,46:1 en claro (titulares de estado y pie) y 5,85:1 en oscuro (extracto). Titular 15,40/13,88; título de resultado 16,07/12,75; botón primario 5,86/8,20 | Cumple |
| Bordes de control e iconos | ≥ 3:1 | `--borde-control` del token: 3,48:1 en claro y 4,86:1 en oscuro; la maqueta no define ningún color propio | Cumple (según token) |
| Cajas de fondo blanco fijo en oscuro | 0 | 0 elementos con fondo `rgb(255,255,255)` en 1280-oscuro y 390-oscuro (en claro hay 17 y 18 por `--fondo-panel`, token del producto) | Cumple |
| Cabecera | Una línea, ≤64px | 60 px en escritorio y 56 px en móvil; una sola línea | Cumple |
| Mono en navegación | 0 | Navegación en la pila sans (`-apple-system, Segoe UI, Roboto…`); mono solo en `code` | Cumple |
| Foco en `<main>` | 0 contornos | Al enfocar: `outline 0px / none`, `box-shadow none` | Cumple |
| Anillo de foco en controles | Visible | `:focus-visible` con `box-shadow: var(--foco-anillo)` en enlaces, botones y campos | Cumple |
| Texto de interfaz | 0 `§`, 0 eyebrows, 0 cadenas con ≥2 `·` | `innerText` completo: 0 `§` y 0 `·`; 0 clases/etiquetas en mayúsculas pequeñas | Cumple |
| Barra móvil | Mismos 4 destinos, ≥44×44px | Temario, Proyectos, Rutas, Progreso: 98×60 px cada uno a 390 px | Cumple |
| Desbordamiento horizontal | 0px a 390 y a 1280 | `scrollWidth == innerWidth` en las cuatro combinaciones (desborde 0) | Cumple |
| Tamaño | ≤250KB, sin red | 165.704 bytes, un solo HTML que solo enlaza `tokens.css` local; sin fuentes, librerías ni imágenes remotas | Cumple |

Interacción probada por el mismo script (8 chequeos, 0 fallos): 12 resultados para `sql` y «464» visibles en
el estado 1; 0 resultados y sugerencias para `pyspark` en el estado 2; búsqueda interactiva `python` → 15;
«Reintentar» muestra «Reintentando…» y luego «Índice cargado» con 464; interruptor de tema a oscuro.

Capturas (primeros 2000 px, ancho 1280 y 390, claro y oscuro):
`capturas\10-buscar-1280-claro.png`, `capturas\10-buscar-1280-oscuro.png`,
`capturas\10-buscar-390-claro.png`, `capturas\10-buscar-390-oscuro.png`.
A 1280 px los tres estados entran en los primeros 2000 px (el estado «Error de carga» empieza en ~1622 px).
A 390 px la página mide 3825 px, así que la captura muestra el arranque (intro y primeros resultados); los
estados «Sin resultados» y «Error de carga» quedan por debajo y se han verificado por script, no por captura.

## 3. Lo que no se pudo resolver o dudas para David

- **El marco común no define pestaña activa para «Buscar».** Buscar es un botón de la cabecera, no una de las
  cuatro pestañas, así que ninguna lleva `aria-current="page"`. Se ha marcado el botón de buscar con una clase
  `activo` (fondo acento-suave y borde acento). Confirmar si en el producto el buscador es una pantalla con
  URL propia (`#/buscar`) o un panel desplegable como en la lección 03; aquí se ha hecho pantalla propia.
- **El resaltado del término es por subcadena simple.** Resalta el texto literal buscado (sin acentos)
  sobre el título y el extracto ya escapados; no resalta variantes con tildes (p. ej. buscar «sql» resalta
  «SQL», pero «basico» no resaltaría «básico»). La búsqueda sí normaliza acentos; el resaltado no. Suficiente
  para la maqueta; en el producto conviene resaltar sobre la coincidencia normalizada.
- **El índice embebido pesa 144 KB.** Incluye `id`, `título`, `fase`, `nivel`, `resumen` y `tags` de los 464
  conceptos para que la búsqueda sea real y funcione desde `file://` sin red. Si en el producto se sirve el
  índice aparte (un JSON descargado), este HTML adelgazaría hasta ~20 KB.
- **El estado de error es una simulación.** No hay un fallo real que provocar en la maqueta; está rotulado
  «Datos de ejemplo». El texto y el comportamiento de «Reintentar» (espera de 700 ms y recuperación) son de
  la maqueta, no del producto.
- **Las migas y los destinos del marco común** (`#/temario`, etc.) enlazan a rutas de la especificación que
  en esta maqueta no resuelven, igual que en las otras cinco pantallas.
