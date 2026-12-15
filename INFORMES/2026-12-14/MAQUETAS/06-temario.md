# 06-temario — `#/temario`: la entrada única, por nivel (tres columnas)

Maqueta: [06-temario.html](06-temario.html) (un solo fichero, enlaza `tokens.css`, sin dependencias de red).
Capturas en `capturas\`: `06-temario-1280-claro.png`, `06-temario-1280-oscuro.png`,
`06-temario-390-claro.png`, `06-temario-390-oscuro.png` (viewport 1280×900 y 390×844, primeros 2000 px,
con `scroll-behavior: auto` y desplazamiento 0 al capturar).
Scripts en `herramientas\06-temario\`: `generar-datos.py` (lee las fichas, cruza con el recorrido, calcula el
estado de evidencia desde `conceptos/verificacion` y ensambla el HTML), `plantilla.html` (marco y lógica),
`datos.json` (origen compartido con 07) y `medir-y-capturas.cjs` (medición, interacción y capturas).

## Qué cambió en esta pasada (segunda revisión de Astra)

- **M-13 — 06 pasa a ser la entrada única a Temario.** En lugar de anteponer el recorrido y el acordeón de
  fases, la pantalla abre con **tres columnas por nivel** (Básico 81, Intermedio 185, Avanzado 158), apiladas
  en móvil, y dentro de Avanzado se distinguen los **40 de Experto** como bloque propio. A 390 se elige nivel
  directamente, sin atravesar ningún mapa. Las fases quedan como **vista secundaria** (un `<details>` «Ver por
  fases» plegado) y Rutas como **enlace breve** de una línea. La lista filtrable se integra como 07.
- **M-13 — salidas aprobadas, no las antiguas.** Las insignias de salida usan `Tronco común / Analista de datos /
  Ingeniería de datos / Ciencia de datos / Ingeniería de IA`, sin las etiquetas `Data engineer / Data scientist /
  Quant / IA y algoritmos`. No se inventa «Herramienta»: el filtro de salida (en 07) sale del recorrido.
- **M-13 — reconciliación sin duplicar ids.** 81 + 185 + 158 + 40 = 464, contados desde las fichas. El recorrido
  se mantiene como en 02-ruta (tronco 14 + analista 6 / ingeniería 9 / ciencia 10 / IA 8; `calidad-de-datos` suma
  en Analista e Ingeniería, una sola vez en el total). El alcance «Solo tronco y salidas» da 46.
- **M-25 — recuento, barra y foco coherentes.** Al filtrar se actualizan lista, recuento (`role="status"`) y barra
  con los mismos ids. Los botones de nivel y alcance **no se reconstruyen** (solo cambia `aria-pressed`), así que
  el foco se conserva. Con cero visibles se **oculta la barra** y aparece «Quitar filtros»; el texto de la barra es
  «N de 46» **sin porcentaje**, y quitar filtros restaura «N de 464». La demo ahora sale de un estado del perfil
  común (M-10): por ejemplo «Tronco + Ing. de datos (5)» marca 19 y «Analista completa» marca 20, con «Calidad de
  datos» contado una sola vez en el total único de 46.
- **M-33 y M-10 — un único control «Ver como» con los estados del perfil común.** El doble botón
  «Sin progreso / Con progreso de ejemplo» pasa a un solo `<select>` «Ver como» con los **siete
  estados de continuidad** del perfil común (`herramientas/perfil/secuencia.json`, inlined como
  `<!--perfil:inicio-->…<!--perfil:fin-->`), más una marca «Datos de ejemplo» junto al avance. Bajo la
  barra se añade una línea «Siguiente: … · tronco N de 14 · P %» derivada del estado
  (`window.derivarPerfil`), coherente con 01, 02 y 05. Se evita «se recorta» y «localStorage» en el
  texto principal.
- **M-20 — conceptos sin código distinguidos.** `fuentes-y-canales` y `rutas-de-aprendizaje` llevan la insignia
  «Concepto sin código» y enlazan a `#/c/{id}?variante=sin-codigo`; la tarjeta de «Fuentes, canales y datos»
  conserva la marca.
- **M-16 (solo visual).** En oscuro las casillas vacías ya no son blancas: se fija `color-scheme: dark` sobre
  `html[data-tema="oscuro"]` (y `light` por defecto) para que los controles nativos sigan el tema. No se toca la
  lógica de tema (M-16 completa queda para la pasada común).
- **Editorial — estados de evidencia desde la verificación.** `generar-datos.py` ya no cuenta bloques de código
  (un bloque escrito no prueba que se haya ejecutado): el estado «con evidencia» sale de
  `conceptos/verificacion/<id>--NN.ext` (igual que `tools/cifras.py`). Resultado: **462 con evidencia y 2 sin**
  (`fuentes-y-canales`, `rutas-de-aprendizaje`). Se conserva la notación `E[X·Y]` del concepto «Valor esperado»
  (es contenido del repo, no interfaz).

## 1. Decisiones de diseño y por qué

- **Toda cifra sale de un fichero o comando.** 464 conceptos, 13 fases, niveles 81/185/158/40, evidencia 462,
  recorrido 14+6/9/10/8. Nada se escribe a mano.
- **Las tres columnas son el filtro de nivel.** Cada columna es una tarjeta con nombre, cuenta real y una frase
  neutra; un botón «Ver …» (≥ 44 px) selecciona el nivel y abre la vista por fases con la fase 0 desplegada. Pulsar
  de nuevo deselecciona. Las cuentas se rellenan desde `nivel_cnt`.
- **Fases como vista secundaria.** El acordeón de 13 fases se mantiene dentro de un `<details>` plegado «Ver por
  fases»; cada fase es a su vez un `<details>` con render perezoso (solo al abrir), como antes. Así la pantalla
  arranca ligera y nadie se traga 464 filas de golpe.
- **Marco común idéntico.** Cabecera de una línea (Temario activo), interruptor de tema, buscador desplegable,
  «Saltar al contenido», `<main id="principal" tabindex="-1">` sin contorno, pie y barra móvil con los cuatro
  destinos.

## 2. Criterios medidos (BRIEF-COMUN)

Medidos con `medir-y-capturas.cjs` sobre Chromium local, en 1280×900 y 390×844, claro y oscuro. Contrastes por
luminancia relativa WCAG sobre colores calculados reales (todas las fases abiertas para medir las insignias).

| Criterio | Umbral | Medido | Veredicto |
|---|---|---|---|
| Contraste de texto | ≥ 4,5:1 | Mínimo 4,73:1 en claro (insignia «Ing. de datos», `--ambar` sobre panel) y 5,85:1 en oscuro. El resto entre 4,73 y 16,07:1 (claro) y 5,85–13,88:1 (oscuro) | Cumple |
| Cajas de fondo blanco fijo en oscuro | 0 | 0 en 1280-oscuro y 390-oscuro (en claro hay 8/9 por `--fondo-panel`, que es el token del producto) | Cumple |
| Cabecera una línea ≤ 64 px, sin mono | ≤ 64 px | 60 px escritorio, 56 px móvil; navegación en `--sans` | Cumple |
| Foco: contorno sobre `<main>` | 0 | `outline 0px / none` en los cuatro casos | Cumple |
| Foco: anillo en controles | visible | `:focus-visible` con `var(--foco-anillo)` en enlaces, botones, `select`, `summary`, checkbox y chips | Cumple |
| Texto de interfaz | 0 `§`, 0 cadenas con ≥ 2 `·` | Interfaz (cabecera, columnas, filtros, progreso, nota, pie): 0 `§` y 0 `·`. El `·` de `E[X·Y]` está en el resumen del concepto «Valor esperado», que es contenido del repo | Cumple (salvedad de contenido) |
| Barra móvil | mismos 4 destinos, ≥ 44×44 px | Temario, Proyectos, Rutas y Progreso: 98×60 px a 390 | Cumple |
| Desbordamiento horizontal | 0 px a 390 y 1280 | `scrollWidth == innerWidth` en las cuatro combinaciones | Cumple |
| Tamaño y red | ≤ 250 KB, 0 dependencias de red | 195 869 bytes; 0 referencias de red, solo enlaza `tokens.css` | Cumple |
| Cifras | de `tools/cifras.py`/`CIFRAS.md` | 464 conceptos, 462 con evidencia, 13 fases, niveles 81/185/158/40, recorrido 14+6/9/10/8 | Cumple |

Interacción probada (14 chequeos, 0 fallos): inicio 464/464; columnas 81/185/158/40; nivel básico → 81;
alcance «Solo tronco y salidas» → 46; estado «Tronco + Ing. de datos (5)» → «19 de 46» sin porcentaje; nivel
experto + alcance solo → 0 visibles, barra oculta y «Quitar filtros» visible; quitar filtros → «19 de 464»; los dos
conceptos sin código marcados; interruptor de tema a oscuro.

## 3. Lo que no pude resolver o dudas para David

- **La relación 06 ↔ 07 sigue siendo dos ficheros.** En el producto ambas son la misma ruta `#/temario` (06 =
  entrada por nivel, 07 = lista filtrable). En la maqueta son dos HTML separados por el marco de entrega; no hay
  enlace entre ellos porque las rutas hash (`#/temario?nivel=…`) no resuelven en `file://` y la navegación (M-07)
  queda fuera de esta pasada. Si se quiere navegar entre las dos vistas, habría que enlazar por nombre de fichero.
- **El recorrido (tronco + salidas) no está en el producto.** Las cuatro salidas nuevas no existen como etiquetas
  en `portal.js` (allí siguen `core/de/ds/quant/alg`); el recorrido sale de la maqueta 02-ruta (ids verificados,
  0 huérfanos). Es la migración pendiente que ya señala 05-progreso.
- **El estado «visto» no persiste.** Vive en memoria porque es ficticio (decisión D4); en el producto irá a
  `localStorage`, igual que el tema.
- **El buscador de cabecera es decorativo** en la maqueta (tiene etiqueta accesible pero no busca): en el producto
  enlazará a `#/buscar`.

## 4. Ficheros y fuentes

Fichas leídas: las 464 de `conceptos\f00…f12\*.md` (id, título, fase, nivel, resumen, prerequisitos). Evidencia:
`conceptos\verificacion\*--*.ext` (mismo criterio que `tools/cifras.py`). Recorrido: `TRONCO` y `SALIDAS` de la
maqueta 02-ruta. Contraste con `CIFRAS.md`. `datos.json` es el origen compartido que también consume
`07-catalogo/construir.cjs`.

Marco común aplicado (M-07, M-15, M-16): ver MARCO-COMUN.md.
