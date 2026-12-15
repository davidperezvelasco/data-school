# 03-leccion — `#/c/:id`: leer, probar y comprobar

Maqueta: [03-leccion.html](03-leccion.html) (un solo fichero, enlaza `tokens.css`).
Lección construida con el texto real de la ficha `sql-select-y-filtros` («SQL: consultas y filtros», fase 3),
en `F:\Proyectos\ProyectoServidor\aprender\contenido\f03\sql-select-y-filtros.md`.
Scripts: [medicion-y-capturas.cjs](herramientas/03-leccion/medicion-y-capturas.cjs) y
[datos-vecinos.cjs](herramientas/03-leccion/datos-vecinos.cjs).

Esta revisión aplica la segunda pasada de Astra ([REVISION-astra-maquetas.md](../../2026-12-15/REVISION-astra-maquetas.md)): M-05, M-06, M-19, M-20, M-31 y la editorial de 03. No se aplican aquí M-07, M-10, M-15 ni M-16 (pasada común del marco).

## 1. Decisiones de diseño y por qué

- **Lectura cómoda primero.** Columna de texto de máximo 66ch con cuerpo largo en serif
  (`--serif`, 1,125rem y 1,65 de interlineado). La interfaz va en sans (`--sans`) y la mono
  (`--mono`) queda solo para código y datos, nunca para navegación ni etiquetas.
- **Índice «En esta lección».** En escritorio es un lateral fijo (sin `h2`, para no romper el orden de
  encabezados: el único `h1` es el título de la lección). En móvil (≤900px) pasa a un desplegable
  `<details>` que se cierra al elegir apartado. Migas de pan Inicio / Temario / Fase 3 / lección.
- **Entrada con lo que se aprende y dos accesos (M-19).** Bajo el título hay una frase —
  «Aprende a filtrar pedidos y a encontrar los que no tienen ciudad» — y dos enlaces con aspecto de
  botón: «Probar SQL» (`#codigo`) e «Ir al ejercicio» (`#ejercicio`). Los nombres de fichero dejan de
  ser la llamada más visible. Los `h2` llevan `scroll-margin-block-start: 84px` para no quedar bajo la
  cabecera fija, y al pulsar un enlace interno el foco se lleva al destino (`tabindex="-1"` +
  `focus({ preventScroll: true })`), de modo que Tab sigue dentro de la sección.
- **SQL se ejecuta en el navegador, primero, con cada bloque aislado (M-06).** Cada bloque crea su
  propia tabla `pedidos` (los dos usan esquemas distintos) y, al volver a ejecutarse, se reinicia desde
  cero: un bloque nunca choca con el otro ni con el ejercicio. Como es una maqueta sin descargas, el
  resultado es la salida real precalculada con DuckDB 1.5.6 (guardada en
  `aprender\.verificacion\salidas\sql-select-y-filtros--01.txt` y `--02.txt`), rotulada en pantalla:
  «Maqueta: salida ejecutada de antemano; en el producto se calcula en tu navegador». El tiempo es la
  espera y medición de la propia maqueta (`performance.now()`, ~650 ms simulados), rotulado como
  demostración, no cifra del producto.
- **«0 filas» y «error de sintaxis» son cosas distintas (M-06).** El bloque 1 ofrece dos ejemplos
  separados: «Ver qué pasa con = NULL» muestra un panel neutro (borde azul, no rojo) «Con = NULL salen
  0 filas (no es un error)» con su explicación, y «Ver un error de sintaxis» muestra un panel rojo con
  `Parser Error: syntax error at or near ";"`. Así queda claro que devolver 0 filas es un resultado
  válido y vacío, no un fallo; el fallo es el error de sintaxis, que además conserva la edición del
  alumno.
- **El alias y el orden lógico (M-06).** El orden de las cláusulas se presenta como **orden lógico de
  evaluación** (FROM → WHERE → GROUP BY → HAVING → SELECT → ORDER BY → LIMIT), no como «orden de
  ejecución». La primera consecuencia ya no dice «No puedes usar en WHERE un alias…»: ahora dice
  «El alias de SELECT aún no existe en WHERE… Para que funcione en distintos motores, filtra la
  expresión o usa una subconsulta. DuckDB permite aquí el alias».
- **Sin bloque Python, sin cifra inventada.** La ficha `sql-select-y-filtros` no contiene ningún bloque
  Python, así que la pantalla no inventa uno ni un tamaño de descarga. Solo explica que cuando una
  lección sí trae Python, Pyodide se cargará bajo demanda al pulsar «Ejecutar» y la pantalla avisará
  antes de descargar. El «~NN MB» queda para cuando se mida el paquete real.
- **Evidencia sobria, con «Cómo se obtuvo» (M-31).** Una línea «Ejemplo ejecutado y comprobado» junto al
  título y, en lugar de los nombres de fichero y las rutas al proyecto hermano como llamada principal,
  un desplegable **«Cómo se obtuvo»** que resume el método (DuckDB 1.5.6) y los dos ficheros de salida.
  Se retiran los enlaces `../../../../ProyectoServidor/...` (M-20): la maqueta ya no enlaza a la carpeta
  local del proyecto hermano.
- **Ejercicio sin veredicto por patrones (M-05).** El botón ya no se llama «Comprobar» ni evalúa el
  texto del alumno con expresiones regulares: ahora es **«Ver resultado esperado»**, que muestra el
  resultado correcto (filas 2 y 5) para que el alumno contraste su razonamiento. «Ver solución» pide
  confirmación antes de sustituir el editor (probado en ambos sentidos). **En el producto**, el
  comprobador debe ejecutar la respuesta sobre la tabla de cinco columnas y comparar **columnas, filas,
  valores, nulos y orden**; rechazar columnas omitidas y el desempate invertido; no revelar la solución
  al fallar. Con esta maqueta ya no se puede obtener «Correcto» con `AND 1=0`: no hay veredicto.
- **Datos de prueba con empate de fecha (M-05).** La fila 5 de `pedidos` pasa de `2024-01-08` a
  `2024-01-06`, de modo que las dos filas sin ciudad (2 y 5) empatan en fecha y el `ORDER BY fecha, id`
  ejercita de verdad el desempate por id. Verificado con DuckDB: `ORDER BY fecha, id` devuelve 2, 5;
  el desempate invertido (`id DESC`) devuelve 5, 2.
- **Concepto sin código como variante visible (M-20).** Al final, la sección «Concepto sin código»
  muestra la variante de lectura: un concepto sin código no tiene botón «Ejecutar» ni sello de
  «comprobado» porque no hay salida que verificar. Incluye lectura, una pregunta de aplicación,
  «Marcar como visto» y «Siguiente concepto». Se separa explícitamente la **ausencia de código** del
  **fallo de verificación**: no son lo mismo.
- **Navegación anterior/siguiente según dependencias (editorial 03).** «Siguiente» es **SQL: uniones**
  (`sql-joins`), porque en el tronco tras «consultas y filtros» viene Uniones (lo confirman los
  `prerequisitos` de las fichas: `sql-joins` depende de `sql-select-y-filtros`). «Anterior» es
  **Ficheros y codificaciones** (`ficheros-y-encoding`), el prerrequisito inmediato de la ficha en la
  ruta. Se abandona el orden alfabético anterior (modelado / subconsultas), que era incorrecto.
- **Resaltado local que respeta cadenas y comentarios (editorial 03).** El resaltado del editor y de los
  bloques es por Regex y ya trata primero comentarios (`-- …`) y cadenas (`'…'`); se amplía la cadena
  para aceptar el escape `''` de SQL, de modo que un comentario dentro de una cadena no se rompe.
- **Comprobación al final con la pregunta real de la ficha.** La primera pregunta de «Comprueba que lo
  sabes» con sus tres opciones y su explicación literales. Sin selección pide elegir; con opción
  incorrecta explica sin marcar la correcta; con la correcta muestra la explicación completa.
- **Completado y avance de ejemplo.** «Marcar como completado» cambia a «Completada. Pulsa para
  desmarcar», pone `aria-pressed="true"` y lleva la barra al 100%. Hay dos barras sincronizadas (lateral
  y caja final), ambas rotuladas «Datos de ejemplo»: estado ficticio de la maqueta, no estadística.
- **Texto real, no resumen inventado.** «En una frase», «La idea», las cláusulas y la lógica de tres
  valores, el ejemplo con sus consultas comentadas, los dos bloques de código, los errores típicos y la
  nota de `AND`/`OR` reproducen el texto de la ficha (salvo los cambios M-05/M-06 indicados arriba).
  Lo único plegado es «Tipos y dialectos» (un `<details>`).
- **Móvil de verdad a 390px.** El código y las tablas se desplazan dentro de su contenedor
  (`overflow-x: auto`), nunca la página. La cabecera superior se queda con marca, buscar y tema, y la
  barra inferior lleva los mismos cuatro destinos con objetivos táctiles.
- **Marco común.** Cabecera de una línea, interruptor de tema funcional (alterna `data-tema` y lo
  recuerda si el navegador lo permite), buscador desplegable con su etiqueta, «Saltar al contenido»,
  `<main id="principal" tabindex="-1">` sin contorno, pie de una línea con enlace a «Cómo se verifica».

## 2. Criterios medidos (BRIEF-COMUN)

Medidos con [medicion-y-capturas.cjs](herramientas/03-leccion/medicion-y-capturas.cjs) sobre Chromium
local instalado, en 1280×900 y 390×844, claro y oscuro. Contrastes calculados por luminancia relativa
WCAG sobre los colores calculados reales de cada elemento y su fondo efectivo.

| Criterio | Umbral | Valor medido | Veredicto |
|---|---|---|---|
| Contraste de texto | ≥ 4,5:1 | Mínimo entre 13 elementos medidos: 5,46:1 en claro (pie) y 5,85:1 en oscuro (texto suave). Cuerpo 15,40 y 13,88; botón primario 5,86 y 8,20; resaltado SQL entre 5,70 y 6,78 en claro y entre 5,85 y 7,40 en oscuro | Cumple |
| Bordes de control e iconos | ≥ 3:1 | `--borde-control` (token del producto): 3,48:1 en claro y 4,86:1 en oscuro según `tokens.css`; la maqueta no define colores propios | Cumple (según token) |
| Cajas de fondo blanco fijo en oscuro | 0 | 0 elementos con fondo `rgb(255,255,255)` en 1280-oscuro y en 390-oscuro (en claro hay 25 y 27 por `--fondo-panel`, token del producto) | Cumple |
| Cabecera | Una línea, ≤64px | 60px en escritorio y 56px en móvil; una sola línea | Cumple |
| Mono en navegación | 0 | La navegación se calcula en la pila sans; la mono solo aparece en código y celdas de datos | Cumple |
| Foco en `<main>` | 0 contornos | Al enfocar: `outline 0px / none` y `box-shadow none` | Cumple |
| Anillo de foco en controles | Visible | `:focus-visible` con `box-shadow: var(--foco-anillo)` en enlaces, botones, campos, `summary`, `pre` y el `textarea` | Cumple |
| Texto de interfaz | 0 `§`, 0 eyebrows, 0 cadenas con ≥2 `·` | `innerText` completo: 0 `§` y 0 `·` | Cumple |
| Barra móvil | Mismos 4 destinos, ≥44×44px | Temario, Proyectos, Rutas y Progreso: 98×60px cada uno a 390px | Cumple |
| Desbordamiento horizontal | 0px a 390 y a 1280 | `scrollWidth == innerWidth` en las cuatro combinaciones (desborde 0) | Cumple |
| Tamaño | ≤250KB, sin red | 61.130 bytes, un solo HTML que solo enlaza `tokens.css` en local; sin recursos remotos | Cumple |
| Medida de línea (encargo) | 60–75 caracteres | A 1280px los párrafos más largos dan 70 caracteres por línea; a 390px la media máxima es 42 por el ancho de pantalla | Cumple a 1280 |

Interacción probada por el mismo script (18 chequeos, 0 fallos): bloque 1 en estado «ejecutando» y tabla
con 200.0; bloque 2 con suma 445.75; panel `= NULL` con «0 filas» rotulado «no es un error»; panel de
error de sintaxis con `Parser Error`; accesos rápidos «Probar SQL» e «Ir al ejercicio» presentes;
ejercicio que muestra el resultado esperado (filas 2 y 5, empate de fecha) sin veredicto «Correcto»;
«Ver solución» con cancelar (no cambia) y aceptar (pone `IS NULL`); quiz sin opción, incorrecta y
correcta; «Marcar como completado» con `aria-pressed` y barra al 100; «Marcar como visto» de la variante
sin código; interruptor de tema a oscuro.

Capturas (parte superior, primeros 2000px, ancho 1280 y 390, claro y oscuro, con `scroll-behavior:auto`
y scroll a 0 antes de capturar):
`capturas\03-leccion-1280-claro.png`, `capturas\03-leccion-1280-oscuro.png`,
`capturas\03-leccion-390-claro.png`, `capturas\03-leccion-390-oscuro.png`.
Las capturas muestran el arranque (cabecera, índice, título, la frase de lo que se aprende, los dos
accesos, evidencia con «Cómo se obtuvo» y «La idea»); el código, el ejercicio, el quiz y la variante
«Concepto sin código» quedan por debajo de los 2000px y se han verificado por script, no por captura.

## 3. Verificación con DuckDB (M-05)

Ejecuté las consultas con **DuckDB 1.5.6** (ya instalado en el entorno; `import duckdb` en Python). Los
resultados de la maqueta salen de estos números reales:

- Bloque 1 (`WHERE importe > 100 ORDER BY importe DESC`) → filas `3, 1` (200.0 y 120.5).
- Bloque 2 → `filas=5, importes_no_nulos=4, nulos=1, suma=445.75, media_sin_nulos=111.44, media_contando_cero=89.15`.
- Ejercicio (`WHERE ciudad IS NULL ORDER BY fecha, id`, con la fila 5 en `2024-01-06`) → filas `2, 5`.
- Desempate invertido (`ORDER BY fecha, id DESC`) → filas `5, 2` (rechazable en el producto).
- `= NULL` → 0 filas. `AND 1=0` → 0 filas. Alias de tabla equivalente (`FROM pedidos p … p.ciudad IS NULL`) → filas `2, 5`.
- Error de sintaxis (`SELECT id FROM pedidos WHERE;`) → `Parser Error: syntax error at or near ";"`.

## 4. Lo que no se pudo resolver o dudas para David

- **El empate de fecha cambia la fila 5 respecto a la ficha.** La ficha fuente dice `2024-01-08` para la
  fila 5; para que el `ORDER BY fecha, id` tenga un desempate real, la maqueta la pone en `2024-01-06`
  (empata con la fila 2). Es un cambio deliberado de los **datos de prueba**, no del texto. David debe
  confirmar si lo adopta o prefiere añadir una sexta fila en lugar de mover la fecha.
- **Orden anterior/siguiente.** Tomado de los `prerequisitos` de las fichas (siguiente: `sql-joins`;
  anterior: `ficheros-y-encoding`), no del índice alfabético. Si David confirma otro orden de ruta (el
  producto debe respetar el orden de la ruta de origen), solo cambian dos títulos y dos `href`.
- **La comprobación real sigue pendiente en el producto.** La maqueta no evalúa SQL: «Ver resultado
  esperado» solo enseña el resultado de referencia. El comprobador que ejecuta y compara columnas,
  filas, valores, nulos y orden, y el desempate invertido, se construye con el motor real (DuckDB-WASM)
  en la ola 1.
- **El tiempo de ejecución no es el del producto.** En la maqueta es una espera simulada y medida; el
  criterio de la especificación (SQL en el navegador, resultado exacto, <1,5s) se medirá con el motor real.
- **Tamaño de Pyodide sin dato.** La ficha no publica ningún tamaño y no se ha inventado ninguno.
- **Bloques 3 a 5 de la ficha no aparecen.** Sus salidas guardadas (`--03` a `--05`) contienen solo la
  última sentencia de cada bloque; mostrarlos con esa salida sería engañoso. Se muestran los dos bloques
  cuya salida corresponde al bloque completo (`--01` y `--02`).
- **El resaltado del editor** es por Regex y sin parser: no entiende alias ni tipos; es suficiente para
  la maqueta. En el producto conviene un resaltado ligado al motor real o una librería local pequeña.
- **Las migas y los destinos del marco común** (Temario, Proyectos, Rutas, Progreso, buscar) enlazan a
  rutas de la especificación (`#/temario`, etc.) que en esta maqueta no resuelven: son el marco común
  acordado, no navegación real de esta entrega.

Marco común aplicado (M-07, M-15, M-16): ver MARCO-COMUN.md.

Resuelto 15/12 (D-055): el empate de fecha se queda en el ejemplo y la ficha del concepto y su verificación se actualizan antes de construir la lección.
