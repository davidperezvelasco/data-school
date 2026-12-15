# 11-proyectos — `#/proyectos`: el catálogo de proyectos guiados

Maqueta: [11-proyectos.html](11-proyectos.html) (un solo fichero, enlaza `tokens.css`).
Los datos salen del producto real: [construir.cjs](herramientas/11-proyectos/construir.cjs) lee
`aprender\sitio\proyectos.js` (el array `PROYECTOS` y el mapa `PROYECTOS_EXTRA` con pregunta, destinatario
y resultado) y `aprender\web\datos\paquetes.js` (el manifiesto de los 63 ZIP), y genera el HTML inyectando
los datos. El volcado de datos queda en [proyectos.json](herramientas/11-proyectos/proyectos.json) y el
análisis de integridad en [revisar-metadatos.cjs](herramientas/11-proyectos/revisar-metadatos.cjs).
Capturas y medición con [medicion-y-capturas.cjs](herramientas/11-proyectos/medicion-y-capturas.cjs).

## 1. Decisiones de diseño y por qué

- **Datos reales, de ficheros, sin cifras a mano.** De cada proyecto se lee `titulo`, `resumen`, `nivel`,
  `roles`, `entregable`, `tiempoHoras`, `hitos`, `rubrica`, `roadmap`, `rutaAprendizaje` y `criterioTerminado`.
  La **pregunta de negocio**, el **destinatario** y el **tipo de resultado** salen de `PROYECTOS_EXTRA`
  (los mismos campos que ya usa el producto en su lista de proyectos, `app.js`). El total y los recuentos por
  filtro se pintan **desde los datos** (`PROYECTOS.length`), no como texto fijo.
- **La pantalla es «Proyectos».** Pestaña activa «Proyectos» (`aria-current="page"`) y miga «Inicio ›
  Proyectos», como pide M-08. Marco común idéntico a 07-catalogo: cabecera de una línea (60 px), barra móvil
  con los mismos cuatro destinos, pie de una línea y «Saltar al contenido».
- **La tarjeta.** Miniatura, id (mono), título (`h3`), pregunta, destinatario y horas, chips de nivel y de
  salida, «Entrega: …» (el `entregable` real, recortado a 2 líneas) y un enlace único «Ver el proyecto:
  {título}» a `#/proyectos/{id}`. Un solo enlace por tarjeta, descriptivo, para no repetir destino ni duplicar
  paradas de foco.
- **Miniatura real, derivada de datos.** Cada tarjeta lleva un SVG propio que dibuja el **tipo de resultado**
  (`resultado`: Informe, Modelo, Pipeline, Cuaderno, Panel, Tabla, Memo, Simulación) como glifo, coloreado con
  `--fig-*` según el tipo. Es «SVG propio derivado de datos reales» (la segunda opción que permite el encargo).
  No usé las figuras Matplotlib del producto porque son 30–90 KB cada una: 63 cabrían fuera del criterio de
  «un solo HTML ≤ 250 KB», y el mapeo concepto→figura exige leer el slug del `.py` fuente (no hay un índice
  limpio concepto→SVG). Queda como pregunta abierta (sección 3).
- **Filtros visibles por nivel y por salida.** Nivel: Todos, Básico, Intermedio, Avanzado (los proyectos no
  usan «experto»). Salida: las cuatro aprobadas — Analista de datos, Ingeniería de datos, Ciencia de datos e
  Ingeniería de IA —, derivadas del campo `roles` (`analista-de-datos`, `ingeniero-de-datos`,
  `cientifico-de-datos`, `ingeniero-de-ia`). Se descarta la taxonomía antigua de `ruta` (de/ds/quant), que M-13
  señala como contradictoria. Hay una búsqueda por título, pregunta, destinatario o id. Radios nativos
  estilizados como chips (accesibles por teclado), como en 07.
- **Cierres marcados.** P66 (Analista de datos), P47 (Ingeniería de datos), P37 (Ciencia de datos) y P45
  (Ingeniería de IA) llevan la insignia «Cierre de la salida — …». Es un dato del encargo (M-01 y «Decisiones»),
  no un campo del catálogo: lo aplico como constante declarada en el script.
- **«Proyecto guiado» solo si lo es de verdad.** Los 63 proyectos tienen `rubrica`, `hitos` y `roadmap`, así
  que los 63 son guiados y todos llevan la insignia «Proyecto guiado». Además, **8 proyectos (P66–P73) carecen
  de `referencia` y `erronea`** (la solución de referencia que permite demostrar la rúbrica con `evaluar()`);
  esos llevan la nota «Ficha sin solución de referencia todavía.». No se inventa ningún campo: lo que falta se
  declara.
- **Paquetes resueltos contra el manifiesto.** Los 63 ids resuelven 1:1 contra `paquetes.js` (P11–P73, sin
  huérfanos ni duplicados). El campo `paquete` solo está declarado en 13 proyectos, pero el manifiesto es la
  fuente autoritativa y cubre los 63; en los 13 en que ambos existen, coinciden byte y sha256.
- **Estado conservado al volver.** Nivel, salida, búsqueda, página y posición de scroll viven en
  `sessionStorage` y se restauran al cargar. Al pulsar «Ver el proyecto: …» el hash pasa a `#/proyectos/P66` y
  la maqueta muestra una **representación mínima y honesta** de la ficha (solo id y título, con un aviso de que
  la ficha guiada es otra pantalla) y un botón «Volver al catálogo» que restaura filtros, página y posición.
  Así el recorrido «filtrar → abrir P66 → volver» es comprobable sin inventar contenido de la ficha.
- **Sin el ahorro antiguo de P66.** La tarjeta no muestra ningún ahorro (3,13 €/mes ni ningún otro); se
  comprobó que el HTML no contiene esa cifra. El dato correcto (≈0,0174 €/día) es cosa de la ficha (M-01), no
  de este catálogo.

## 2. Criterios medidos (BRIEF-COMUN)

Medidos con [medicion-y-capturas.cjs](herramientas/11-proyectos/medicion-y-capturas.cjs) sobre Chromium local
(revisión 1193 ya instalada), en 1280×900 y 390×844, claro y oscuro. Contrastes por luminancia relativa WCAG
sobre los colores computados reales (18 muestras por configuración).

| Criterio | Umbral | Valor medido | Veredicto |
|---|---|---|---|
| Contraste de texto | ≥ 4,5:1 | Mínimo 5,46:1 claro y 5,85:1 oscuro; nota «sin referencia» 4,73:1 (ambar sobre panel) | Cumple |
| Bordes de control e iconos | ≥ 3:1 | `--borde-control` (token): 3,48:1 claro y 4,86:1 oscuro; la maqueta no define colores propios | Cumple |
| Cajas de fondo blanco fijo en oscuro | 0 | 0 en 1280-oscuro y 390-oscuro (en claro 21/22 por `--fondo-panel`, el token del producto) | Cumple |
| Cabecera | una línea, ≤64 px | 60 px escritorio, 56 px móvil; una línea; navegación en sans | Cumple |
| Foco en `<main>` | 0 contornos | `outline 0px / none` y `box-shadow none` al enfocar | Cumple |
| Texto de interfaz | 0 `§`, 0 eyebrows, 0 cadenas con ≥2 `·` | `innerText` completo: 0 `§`, 0 `·`, 1 único `h1` | Cumple |
| Barra móvil | mismos 4 destinos, ≥44×44 px | Temario, Proyectos, Rutas y Progreso: 98×60 px cada uno a 390 px | Cumple |
| Desbordamiento horizontal | 0 px a 390 y 1280 | `scrollWidth == innerWidth` en las cuatro combinaciones (desborde 0) | Cumple |
| Tamaño | ≤ 250 KB, sin red | 101.333 bytes, un solo HTML que solo enlaza `tokens.css` local; sin fuentes, librerías ni imágenes remotas | Cumple |

Interacción probada por el mismo script (19 chequeos, 0 fallos): primera página con 12 tarjetas y «1–12 de 63»;
total real 63; filtro nivel básico → 5; filtro salida Analista de datos → 8; Analista + Intermedio muestra P66
marcado «Cierre de la salida — Analista de datos»; abrir P66 muestra la ficha y «Volver al catálogo» restaura
filtros, página y P66 visible; búsqueda sin coincidencias → «0 proyectos» con «Limpiar filtros» que devuelve a
63; paginación 1/6 → 2/6 → 1/6; la última página marca los proyectos sin solución de referencia; interruptor
de tema a oscuro.

Capturas (primeros 2000 px, ancho 1280 y 390, claro y oscuro): `capturas\11-proyectos-1280-claro.png`,
`11-proyectos-1280-oscuro.png`, `11-proyectos-390-claro.png`, `11-proyectos-390-oscuro.png`. En 1280 cabe la
primera página entera (cabecera, miga, búsqueda, filtros, 12 tarjetas y paginación); en 390 se ven los filtros y
las primeras tarjetas y el resto queda por debajo de los 2000 px. Nota: el modelo que ejecuta este agente no
puede abrir PNG, así que las capturas se validan por las medidas del script, no a ojo.

## 3. Qué datos son reales y qué quedó por resolver

**Reales, leídos de ficheros:** los 63 proyectos y sus 63 paquetes (1:1, verificados contra `paquetes.js`);
títulos, resúmenes, niveles, roles, entregables, horas, hitos, rúbricas y rutas de `proyectos.js`; pregunta,
destinatario y resultado de `PROYECTOS_EXTRA`. Recuentos: 63 proyectos (5 básicos, 27 intermedios, 31
avanzados; 8 Analista, 25 Ingeniería de datos, 49 Ciencia de datos, 15 Ingeniería de IA — con solape, porque un
proyecto puede pertenecer a varias salidas). Los 4 cierres son un dato del encargo, no del catálogo.

**Preguntas abiertas / no resuelto:**

1. **Miniatura.** Usé glifos del tipo de `resultado` (datos reales), no las figuras Matplotlib del producto:
   63 figuras de 30–90 KB no caben en «un solo HTML ≤ 250 KB», y no hay un índice limpio concepto→SVG (habría
   que leer el slug de cada `.py` de `aprender\figuras\`). Si David prefiere las figuras reales, la alternativa
   es referenciarlas como ficheros locales (rompe «un solo fichero») o subir el límite de tamaño.
2. **Solape de salidas.** El campo real es `roles` (1–2 por proyecto), así que un proyecto aparece en varias
   salidas y los recuentos por salida suman 97, no 63. Es lo que dicen los datos; si se quiere una salida
   exclusiva habría que decidirlo en el producto.
3. **Marca de «sin solución de referencia».** P66–P73 no tienen `referencia`/`erronea` en `proyectos.js`. Lo
   declaro como «Ficha sin solución de referencia todavía.»; confirmar si esa etiqueta es la deseada o si se
   prefiere no mostrarla.
4. **La ficha no es esta maqueta.** `#/proyectos/P66` es la ruta de la especificación; aquí se representa con
   un aviso honesto (id + título + «Volver al catálogo»), sin contenido de ficha. La ficha guiada real es
   04-proyecto (P66). Confirmar si en la maqueta basta con esta representación mínima.
5. **Orden del catálogo.** Por id (P11→P73, el orden de `proyectos.js`), no por nivel ni por salida. Si se
   quiere otro orden (por nivel, por salida o por «cierre primero»), es una línea en el script.

Marco común aplicado (M-07, M-15, M-16): ver MARCO-COMUN.md.

Resuelto 15/12 (D-054): en el producto las miniaturas serán figuras reales (SVG locales, cargadas bajo demanda); esta maqueta conserva glifos por el límite de tamaño.
