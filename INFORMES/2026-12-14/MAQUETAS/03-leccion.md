# 03-leccion — `#/c/:id`: leer, probar y comprobar

Maqueta: [03-leccion.html](03-leccion.html) (un solo fichero, enlaza `tokens.css`).
Lección construida con el texto real de la ficha `sql-select-y-filtros` («SQL: consultas y filtros», fase 3),
en `F:\Proyectos\ProyectoServidor\aprender\contenido\f03\sql-select-y-filtros.md`.
Scripts: [medicion-y-capturas.cjs](herramientas/03-leccion/medicion-y-capturas.cjs) y
[datos-vecinos.cjs](herramientas/03-leccion/datos-vecinos.cjs).

## 1. Decisiones de diseño y por qué

- **Lectura cómoda primero.** Columna de texto de máximo 66ch con cuerpo largo en serif
  (`--serif`, 1,125rem y 1,65 de interlineado). La interfaz va en sans (`--sans`) y la mono
  (`--mono`) queda solo para código y datos, nunca para navegación ni etiquetas.
- **Índice «En esta lección».** En escritorio es un lateral fijo (sin `h2`, para no romper el orden de
  encabezados: el único `h1` es el título de la lección). En móvil (≤900px) pasa a un desplegable
  `<details>` que se cierra al elegir apartado. Migas de pan Inicio / Temario / Fase 3 / lección.
- **SQL se ejecuta en el navegador, primero.** Dos bloques reales de la ficha (crear `pedidos`,
  filtrar con `WHERE importe > 100` y contar nulos con `count(*)` frente a `count(importe)`) con su
  botón «Ejecutar en el navegador». Como es una maqueta sin descargas, el resultado es la salida real
  precalculada de `aprender\.verificacion\salidas\sql-select-y-filtros--01.txt` y `--02.txt`,
  copiada fila a fila, y rotulada en pantalla: «Maqueta: salida ejecutada de antemano; en el producto
  se calcula en tu navegador», con enlace al fichero de salida. El tiempo que se muestra es la espera
  y medición de la propia maqueta (`performance.now()`, unos 650ms simulados), rotulado como tiempo
  de demostración: no es una cifra del producto.
- **Estados del bloque, visibles y diseñados.** Sin ejecutar («Sin ejecutar todavía…»), ejecutando
  (botón deshabilitado con «Ejecutando…» y texto «Ejecutando en el navegador…»), resultado en tabla
  con número de filas y tiempo de la maqueta, y error con mensaje útil: el botón «Ver qué pasa con
  = NULL» muestra el estado de error típico de la ficha (0 filas, porque la comparación con NULL da
  desconocido), según el texto real de «Errores típicos» y del ejemplo.
- **Sin bloque Python, sin cifra inventada.** La ficha `sql-select-y-filtros` no contiene ningún bloque
  Python, así que la pantalla no inventa uno ni un tamaño de descarga. Solo explica, en el texto de la
  lección, que cuando una lección sí trae Python, Pyodide se cargará bajo demanda al pulsar «Ejecutar»
  y la pantalla avisará antes de descargar el intérprete. Si David quiere un «~NN MB» en el botón,
  ese número tiene que salir del tamaño real del paquete Pyodide que se empaquete.
- **Evidencia sobria, sin insignia.** Una línea «Ejemplo ejecutado y comprobado» junto al título, con
  enlaces a las dos salidas guardadas de la verificación. Nada de medallas ni contadores decorativos.
- **Ejercicio derivado con rigor, sin mostrar la solución de golpe.** Parte de la tabla `pedidos` del
  ejemplo (cinco filas, texto real de la ficha): «devuelve los pedidos sin ciudad conocida, ordenados
  por fecha y por id». La ficha dice literalmente que `WHERE ciudad IS NULL` devuelve las filas 2 y 5;
  ese es el resultado esperado que se muestra solo tras acertar. El editor es un `textarea` con
  numeración de líneas y resalte básico de SQL (palabras clave, cadenas, números, NULL y comentarios)
  sincronizado al desplazar. Arranca con el error más común de la lección (`WHERE ciudad = NULL`) para
  que la primera comprobación enseñe algo: la maqueta detecta la comparación con NULL y explica que
  devuelve 0 filas; si falta el `ORDER BY`, da una pista; no revela la solución. «Ver solución» pide
  confirmación antes de sustituir el contenido del editor (probado en ambos sentidos: cancelar no
  cambia nada; aceptar pone la consulta). En esta maqueta la comprobación es por texto y así se rotula;
  en el producto deberá ejecutarse la consulta del alumno y compararse el conjunto de filas.
- **Comprobación al final con la pregunta real de la ficha.** La primera pregunta de «Comprueba que lo
  sabes» con sus tres opciones y su explicación literales. Sin selección pide elegir; con opción
  incorrecta explica sin marcar la correcta como acertada; con la correcta muestra la explicación
  completa de la ficha.
- **Completado y avance de ejemplo.** «Marcar como completado» cambia a «Completada. Pulsa para
  desmarcar», pone `aria-pressed="true"` y lleva la barra al 100%. Hay dos barras sincronizadas (lateral
  y caja final), ambas rotuladas «Datos de ejemplo»: es estado ficticio de la maqueta, no estadística.
- **Navegación entre lecciones sin `h2`.** La navegación anterior/siguiente usa solo etiquetas
  «Anterior» y «Siguiente» en texto (`<span>`, dentro de los enlaces), cero `h2`. Los títulos son los
  reales de las fichas vecinas según el orden de claves del índice generado `web\datos\fase-f03.js`:
  anterior «SQL: modelado y normalización», siguiente «SQL: subconsultas y CTE». La sección
  «Para seguir» enlaza tres fichas reales con título y resumen de su cabecera: «SQL: agregaciones y
  GROUP BY», «SQL: uniones» y «SQL: funciones de ventana».
- **Texto real, no resumen inventado.** «En una frase», «La idea», las cláusulas y la lógica de tres
  valores, el ejemplo con sus seis consultas comentadas, los dos bloques de código, los errores típicos
  y la nota de `AND`/`OR` reproducen el texto de la ficha. Lo único plegado es «Tipos y dialectos»
  (un `<details>`), para que la lista de dialectos no entierre la idea principal a mitad de lectura.
- **Móvil de verdad a 390px.** El código y las tablas se desplazan dentro de su contenedor
  (`overflow-x: auto` en el bloque y en cada tabla), nunca la página. La cabecera superior se queda con
  marca, buscar y tema, y la barra inferior lleva los mismos cuatro destinos con(icono SVG más
  etiqueta) sus objetivos táctiles.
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
| Bordes de control e iconos | ≥ 3:1 | `--borde-control` (token del producto): 3,48:1 en claro y 4,86:1 en oscuro según `tokens.css`; no se ha medido aparte porque no se define ningún color propio en la maqueta | Cumple (según token) |
| Cajas de fondo blanco fijo en oscuro | 0 | 0 elementos con fondo `rgb(255,255,255)` en 1280-oscuro y en 390-oscuro (en claro hay 21 y 23 por `--fondo-panel`, que es el token del producto) | Cumple |
| Cabecera | Una línea, ≤64px | 60px en escritorio y 56px en móvil; una sola línea | Cumple |
| Mono en navegación | 0 | La navegación se calcula en la pila sans (`-apple-system, Segoe UI, Roboto…`); la mono solo aparece en código y celdas de datos | Cumple |
| Foco en `<main>` | 0 contornos | Al enfocar: `outline 0px / none` y `box-shadow none` | Cumple |
| Anillo de foco en controles | Visible | `:focus-visible` con `box-shadow: var(--foco-anillo)` en enlaces, botones, campos, `summary`, `pre` de código y el `textarea` (anillo interior) | Cumple |
| Texto de interfaz | 0 `§`, 0 eyebrows, 0 cadenas con ≥2 `·` | `innerText` completo (incluido el contenido): 0 `§` y 0 `·`; no hay clases ni rótulos en mayúsculas pequeñas | Cumple |
| Barra móvil | Mismos 4 destinos, ≥44×44px | Temario, Proyectos, Rutas y Progreso: 98×60px cada uno a 390px | Cumple |
| Desbordamiento horizontal | 0px a 390 y a 1280 | `scrollWidth == innerWidth` en las cuatro combinaciones (desborde 0) | Cumple |
| Tamaño | ≤250KB, sin red | 57.461 bytes, un solo HTML que solo enlaza `tokens.css` en local; sin fuentes, librerías ni imágenes remotas | Cumple |
| Medida de línea (encargo) | 60–75 caracteres | A 1280px, los párrafos más largos dan 67 y 70 caracteres por línea de media (incluida la última, más corta); a 390px la media máxima es 42 por el ancho de pantalla | Cumple a 1280 |

Interacción probada por el mismo script (16 chequeos, 0 fallos): estado «ejecutando» y tabla con
200.0 y rótulo de maqueta en el bloque 1; suma 445.75 en el bloque 2; panel de error `= NULL` con
«0 filas»; ejercicio que detecta `= NULL`, da pista sin revelar la solución y acierta mostrando las
filas 2 y 5 (80.00 y 45.25); «Ver solución» con cancelar (no cambia) y aceptar (pone `IS NULL`);
quiz sin opción, incorrecta explicada y correcta; «Marcar como completado» con `aria-pressed` y barra
a 100; interruptor de tema a oscuro.

Capturas (primeros 2000px, ancho 1280 y 390, claro y oscuro):
`capturas\03-leccion-1280-claro.png`, `capturas\03-leccion-1280-oscuro.png`,
`capturas\03-leccion-390-claro.png`, `capturas\03-leccion-390-oscuro.png`.
Las capturas muestran el arranque de la lección (cabecera, índice, título, evidencia e «La idea»);
el código, el ejercicio y el quiz quedan por debajo de los 2000px y se han verificado por script, no
por captura.

## 3. Lo que no se pudo resolver o dudas para David

- **Orden de anterior/siguiente.** Se ha tomado del orden de claves del índice generado
  `fase-f03.js` (anterior: modelado y normalización; siguiente: subconsultas y CTE). Ese orden es
  alfabético dentro de la fase, no pedagógico: «SQL: agregaciones y GROUP BY» declara esta lección
  como prerequisito, así que pedagógicamente sería la siguiente. David debe confirmar qué orden usará
  el producto para anterior/siguiente; si cambia, solo hay que cambiar dos títulos y dos `href`.
- **El tiempo de ejecución no es el del producto.** En la maqueta es una espera simulada y medida.
  El criterio de la especificación (SQL en el navegador, resultado exacto, <1,5s) no se puede medir
  aquí porque descargar DuckDB-WASM estaba prohibido en este encargo. Habrá que medirlo con el motor
  real en la ola 1.
- **Tamaño de Pyodide sin dato.** La ficha no publica ningún tamaño y no se ha inventado ninguno: el
  botón de Python sin «~NN MB» queda para cuando se mida el paquete real que se vaya a servir.
- **La comprobación del ejercicio en la maqueta es por texto** (patrones sobre tu SQL), como se rotula
  en pantalla. Acepta la consulta pedida y variantes cercanas, pero en el producto debe ejecutarse la
  consulta y compararse el resultado; así se admitirán consultas equivalentes que aquí darían pista.
- **Bloques 3 a 5 de la ficha no aparecen.** Sus salidas guardadas (`--03` y `--05`) contienen solo la
  última sentencia de cada bloque (la verificación guarda la salida de la última consulta), así que
  mostrar el bloque entero con esa salida sería engañoso. Se muestran los dos bloques cuya salida
  guardada corresponde al bloque completo (`--01` y `--02`). Si se quiere el resto, hay que ajustar la
  verificación para guardar la salida de cada sentencia o partir los bloques.
- **El resaltado básico del editor** es por Regex y sin parser: no entiende alias ni tipos, y un
  comentario dentro de una cadena podría resaltar mal en casos límite. Es suficiente para la maqueta;
  en el producto conviene un resaltado ligado al motor real o una librería local pequeña.
- **Las migas y los destinos del marco común** (Temario, Proyectos, Rutas, Progreso, buscar) enlazan a
  rutas de la especificación (`#/temario`, etc.) que en esta maqueta no resuelven: son el marco común
  acordado por las cinco pantallas, no navegación real de esta entrega.
