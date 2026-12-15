# 06-temario — `#/temario`: entrar por nivel, ver el tronco y las cuatro salidas

Maqueta: [06-temario.html](06-temario.html) (un solo fichero, enlaza `tokens.css`, sin dependencias de red).
Capturas en `capturas\`: `06-temario-1280-claro.png`, `06-temario-1280-oscuro.png`,
`06-temario-390-claro.png`, `06-temario-390-oscuro.png` (viewport 1280×900 y 390×844, primeros 2000 px,
con el interruptor «Con progreso de ejemplo» activo para que la captura enseñe el estado).
Scripts propios en `herramientas\06-temario\`: `generar-datos.py` (lee las fichas, cruza con el recorrido y
ensambla el HTML), `plantilla.html` (marco y lógica), `datos.json` (datos compactos para verificar) y
`medir-y-capturas.cjs` (medición, interacción y capturas). Reutilicé el parser de frontmatter de
`extraer-conceptos.py` (intento anterior) dentro de `generar-datos.py`.

## 1. Decisiones de diseño y por qué

- **Toda cifra sale de un fichero o comando.** `generar-datos.py` lee `F:\Proyectos\data-school\conceptos\f00…f12\*.md`
  (frontmatter + cuerpo) y produce los datos embebidos en el HTML. Recuento real: **464 conceptos** (coincide con
  `CIFRAS.md`), **13 fases**, niveles **básico 81, intermedio 185, avanzado 158, experto 40**. «Con código
  ejecutado» se calcula contando los bloques ```python/```sql/```bash: **462**, y los dos sin código salen solos
  (`fuentes-y-canales`, `rutas-de-aprendizaje`), igual que en `CIFRAS.md`.
- **Un acordeón por fase para no pintar 464 filas.** 13 `<details>` (uno por fase), abierta por defecto la fase 0.
  Las filas se renderizan **solo al abrir** la fase (lazy): el resumen de cada fase muestra su cuenta y una
  mini-barra, y la lista de conceptos solo existe en el DOM cuando esa fase está abierta. Así la página arranca
  ligera y nadie se traga 464 filas de golpe.
- **El tronco común y las cuatro salidas, visibles de dos formas.** Arriba, un panel «Un tronco común y cuatro
  salidas» con las cinco filas (tronco 14, analista 6, ingeniería de datos 9, ciencia de datos 10, ingeniería de
  IA 8) y su color de ruta, enlazado a `#/rutas`. Y en cada concepto, una insignia de la salida (o salidas) a la
  que pertenece: el tronco en verde relleno, las salidas en borde de color (`--azul`, `--ambar`, `--morado`,
  `--acento`). Un concepto puede llevar dos insignias (`calidad-de-datos` está en Analista e Ingeniería de datos).
- **Filtros (nivel) + alcance.** Un grupo de nivel (Todos, Básico, Intermedio, Avanzado, Experto, con su cuenta
  real) y un grupo de alcance («Todo el temario» / «Solo tronco y salidas»). Al filtrar se ocultan las fases sin
  coincidencias y un pie de página dice «Mostrando X de 464 conceptos». El filtro de nivel responde a
  `#/temario` «entrar por nivel» de la especificación.
- **Progreso por concepto, marcado «ejemplo».** Cada fila lleva un checkbox «visto»; marcarlo sube la barra global
  y la mini-barra de su fase. Todo el avance va bajo la etiqueta «Datos de ejemplo» y un interruptor «Sin
  progreso / Con progreso de ejemplo» que precarga el mismo estado ficticio que la maqueta 02-ruta (tronco
  completo + cabezas de salida = 31 conceptos marcados). El estado vive solo en memoria: no se escribe en
  `localStorage` porque es ficticio.
- **Sin métricas huérfanas.** Las cifras (464, 462, 13, recorrido) viven dentro del párrafo de apertura, del panel
  de recorrido y de la barra de avance, nunca sueltas como tarjetas decorativas.
- **Marco común idéntico.** Cabecera de una línea (Temario activo), interruptor de tema funcional (`data-tema`,
  recordado en `localStorage` con try/catch), buscador desplegable con etiqueta, «Saltar al contenido»,
  `<main id="principal" tabindex="-1">` sin contorno, pie de una línea y barra móvil con los cuatro destinos.
  Titulares en serif, interfaz en sans, mono solo para el código de la fase (`f00`) y las cifras, no en la
  navegación.

## 2. Criterios medidos (BRIEF-COMUN)

Medidos con [medir-y-capturas.cjs](herramientas/06-temario/medir-y-capturas.cjs) sobre Chromium local, en
1280×900 y 390×844, claro y oscuro. Contrastes por luminancia relativa WCAG sobre los colores calculados de
elementos reales (con todas las fases abiertas para medir las insignias de salida).

| Criterio | Umbral | Medido | Veredicto |
|---|---|---|---|
| Contraste de texto | ≥ 4,5:1 | Mínimo 4,73:1 en claro (insignia «Ing. de datos», `--ambar` sobre panel) y 5,85:1 en oscuro (texto suave). El resto entre 5,46 y 16,07:1 (claro) y 6,36–13,88:1 (oscuro) | Cumple |
| Cajas de fondo blanco fijo en oscuro | 0 | 0 elementos con fondo `rgb(255,255,255)` en 1280-oscuro y 390-oscuro | Cumple |
| Cabecera una línea ≤ 64 px, sin mono | ≤ 64 px | 60 px en escritorio y 56 px en móvil; navegación en `--sans` (computed `-apple-system, "Segoe UI", …`) | Cumple |
| Foco: contorno sobre `<main>` | 0 | `outline 0px / none` al enfocar `#principal` en los cuatro casos | Cumple |
| Foco: anillo en controles | visible | `:focus-visible` con `box-shadow: var(--foco-anillo)` en enlaces, botones, checkbox, `summary` y campos | Cumple |
| Texto de interfaz | 0 `§`, 0 eyebrows, 0 cadenas con ≥ 2 `·` | Interfaz (cabecera, filtros, recorrido, progreso, nota, pie): 0 `§` y 0 `·`. En el contenido completo hay un único concepto real, «Valor esperado», cuyo resumen trae 2 `·` de notación matemática (`E[X·Y]`, `E[X]·E[Y]`): es contenido del repo, no interfaz | Cumple (con la salvedad de contenido) |
| Barra móvil | mismos 4 destinos, ≥ 44×44 px | Temario, Proyectos, Rutas y Progreso: 98×60 px cada uno a 390 px | Cumple |
| Desbordamiento horizontal | 0 px a 390 y 1280 | `scrollWidth == innerWidth` en las cuatro combinaciones | Cumple |
| Tamaño y red | ≤ 250 KB, 0 dependencias de red | 148 121 bytes (~144,6 KB); 0 referencias `http(s)://`, 0 `src=`, 0 `url(`; solo enlaza `tokens.css` | Cumple |
| Cifras | coinciden con `tools/cifras.py`/`CIFRAS.md` | 464 conceptos, 462 con código, 13 fases, recorrido 14+6/9/10/8, niveles 81/185/158/40 | Cumple |

Interacción probada (7 chequeos, 0 fallos): fase 0 abierta con 14 conceptos; filtro Intermedio → «Mostrando 185 de
464»; alcance «Solo tronco y salidas» → 46; «Con progreso de ejemplo» → barra a 31 con rótulo; fase 3 abierta con
insignias de salida; marcar un checkbox sube la barra en 1; interruptor de tema a oscuro.

## 3. Lo que no pude resolver o dudas para David

- **El recorrido (tronco + salidas) no está en el producto.** Las cuatro salidas nuevas no existen como etiquetas
  en `portal.js` (allí las rutas son `core`, `de`, `ds`, `quant`, `alg`); el recorrido curado sale de la maqueta
  02-ruta (ids verificados contra las fichas, 0 huérfanos). Es la misma migración pendiente que ya señala
  05-progreso: antes de construir, hay que mapear `core/de/ds/quant/alg` → tronco + cuatro salidas.
- **Qué cuenta como «código ejecutado».** Lo calculé contando bloques ```python/```sql/```bash (da 462, igual que
  `CIFRAS.md`). La definición oficial la fija la verificación del producto (`aprender\.verificacion`); si algún
  bloque `bash` no se ejecuta o algún `yaml`/`json` sí, el recuento debe salir de ahí, no de un patrón mío.
- **Los 2 `·` del contenido.** El resumen real de «Valor esperado» escribe `E[X·Y]` con punto medio matemático.
  Lo dejo tal cual (es texto del repo); si el criterio de «0 `·`» se quisiera aplicar a todo el contenido, habría
  que normalizar la notación en la ficha fuente, no en la maqueta.
- **El buscador es decorativo** en la maqueta (tiene etiqueta accesible pero no busca): en el producto enlazará a
  `#/buscar`, igual que los destinos de navegación y «Cómo se verifica» apuntan a rutas que aún no existen.
- **El estado «visto» no persiste.** Vive en memoria porque es ficticio; en el producto irá a `localStorage`
  (decisión D4), igual que el interruptor de tema.

## 4. Ficheros y fuentes

Fichas leídas: las 464 de `F:\Proyectos\data-school\conceptos\f00…f12\*.md` (id, título, fase, nivel, resumen y
presencia de bloques ejecutables). Recorrido: `TRONCO` y `SALIDAS` de la maqueta 02-ruta (documentados en
`02-ruta.md` apartado 2). Cifras de contraste con `CIFRAS.md`. Ningún título, nivel, insignia ni cifra de la
pantalla sale de otra parte.
