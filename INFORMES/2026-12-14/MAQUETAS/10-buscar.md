# 10-buscar — pantalla de búsqueda global con estados excluyentes

Maqueta: [10-buscar.html](10-buscar.html) (un solo fichero, enlaza `tokens.css`).
Pantalla `#/buscar` con **un solo campo** y resultados agrupados por tipo, sobre el índice real de
conceptos, proyectos, casos y conjuntos de datos. Aplica M-14, M-29 y el criterio editorial 10 de la
revisión de Astra; **no** toca M-07, M-10, M-15 ni M-16 (segunda pasada común).

Scripts en [herramientas/10-buscar/](herramientas/10-buscar/):
[generar-indice.cjs](herramientas/10-buscar/generar-indice.cjs) (índice combinado),
[datos-busqueda.cjs](herramientas/10-buscar/datos-busqueda.cjs) (recuentos),
[montar-html.cjs](herramientas/10-buscar/montar-html.cjs) (inyecta el índice) y
[medicion-y-capturas.cjs](herramientas/10-buscar/medicion-y-capturas.cjs) (mide y captura).

## 1. Decisiones de diseño y por qué

- **Un solo formulario con estados excluyentes (M-14).** La pantalla tiene un único `<form>` con un
  `<input type="search">` y una zona de resultados (`#zona`) que muestra **un** estado cada vez:
  inicio neutro → carga → resultados agrupados o vacío o error. No hay tres formularios simultáneos.
  Los tres ejemplos (con resultados, sin resultados, error) quedan **solo** en la sección «Vista de
  revisión», claramente rotulada y separada al final, para comparar variantes sin tocar nada.
- **Carga del índice al enfocar (M-14 + editorial 10).** El índice no se «descarga» al abrir la
  página: se simula la carga bajo demanda al enfocar el campo (`cargarIndice`, 600 ms de espera con
  estado «Cargando el índice de búsqueda…»). La intro lo dice: «El índice se descarga al enfocar el
  campo; en esta maqueta se simula esa carga bajo demanda». En el producto el índice se extrae del
  HTML y se sirve aparte; aquí está embebido para que funcione desde `file://` sin red.
- **Resultados agrupados por tipo con recuento y enlace (M-14).** Los resultados se agrupan en
  **Conceptos**, **Proyectos**, **Casos** y **Datos para practicar**, cada grupo con su recuento y
  enlaces al destino real de cada tipo: `#/c/:id`, `#/proyectos/:id`, `#/casos?id=:id` y
  `#/datasets?id=:id`. «luz» distingue las tres naturalezas: el caso real (PVPC, chip «Caso real»),
  los proyectos (P28 y P66, chip «Proyecto») y el conjunto sintético (precios-luz, chip «Conjunto
  sintético»).
- **Alcance real declarado (M-14).** La intro dice «se busca por título, resumen o etiqueta, no en
  el cuerpo completo de las lecciones». La búsqueda examina exactamente: en conceptos, título,
  resumen, etiquetas (`tags`) e identificador; en proyectos, título, resumen, salida (`roles`) e
  identificador; en casos, título, descripción, etiqueta e identificador; en datos, título,
  procedencia e identificador.
- **Un fallo preserva la consulta y «Reintentar» recupera (M-14).** Desde la vista de revisión se
  simula el fallo («Probar el fallo en el formulario»): la zona pasa a error con la consulta
  conservada («Consulta conservada: «sql»») y el botón «Reintentar» recarga y muestra los resultados
  reales. El fallo está rotulado «Datos de ejemplo».
- **Recorte y consulta vacía (M-29).** La consulta se recorta (`trim`) antes de buscar: `sql` y
  `  sql  ` devuelven los mismos 12 conceptos. La consulta vacía vuelve al estado de inicio, sin el
  mensaje absurdo «Ningún concepto coincide con «»».
- **Normalización de tildes y resaltado que preserva el original (M-29).** La búsqueda normaliza
  acentos y mayúsculas; el resaltado usa una expresión regular por equivalencias de letra
  (`e`↔`é`, `n`↔`ñ`, …) sobre el texto original, de modo que «regresion» marca «Regresión» en el
  título sin alterarlo.
- **Campo que motivó la coincidencia oculta (M-29).** Si el título y el resumen no contienen la
  consulta pero sí una etiqueta o el identificador, cada tarjeta añade «Coincide por etiqueta …» o
  «Coincide por identificador …».
- **Sugerencias de 44 px y primer lote limitado (M-29).** Las sugerencias del estado vacío son
  botones de 44 px de alto (medido). Cada grupo muestra los primeros 5 resultados y un botón
  «Ver más (N más)» que despliega el resto; una consulta como «a» no pinta 557 tarjetas de golpe.
- **Datos reales, nada inventado.** El índice embebe 464 conceptos (de `conceptos/f00..f12/*.md`),
  63 proyectos P11–P73 (de `aprender/sitio/proyectos.js`), 7 casos (de la maqueta 08) y 23 conjuntos
  (de la maqueta 09). Los recuentos salen de `datos-busqueda.cjs`, que usa la misma lógica de
  coincidencia que el HTML.

### Recuentos reales (de `datos-busqueda.cjs`)

| Consulta | Conceptos | Proyectos | Casos | Datasets | Total |
|---|---|---|---|---|---|
| `sql` | 12 | 0 | 0 | 0 | 12 |
| ` sql ` (recortada) | 12 | 0 | 0 | 0 | 12 |
| `luz` | 0 | 2 (P28, P66) | 1 (pvpc-luz) | 1 (precios-luz) | 4 |
| `regresion` | 10 | 2 (P60, P65) | 0 | 0 | 12 |
| `pyspark` | 0 | 0 | 0 | 0 | 0 |
| `python` | 15 | 0 | 0 | 0 | 15 |
| `a` | 464 | 63 | 7 | 23 | 557 |

## 2. Criterios medidos (BRIEF-COMUN)

Medidos con [medicion-y-capturas.cjs](herramientas/10-buscar/medicion-y-capturas.cjs) sobre Chromium
local, en 1280×900 y 390×844, claro y oscuro. Contrastes por luminancia relativa WCAG.

| Criterio | Umbral | Valor medido | Veredicto |
|---|---|---|---|
| Contraste de texto | ≥ 4,5:1 | Mínimo 5,46:1 en claro (alcance/pie) y 5,85:1 en oscuro (extracto). Titular 15,40/13,88; título de resultado 16,07/12,75; botón primario 5,86/8,20 | Cumple |
| Bordes de control e iconos | ≥ 3:1 | `--borde-control` del token: 3,48:1 claro y 4,86:1 oscuro; la maqueta no define colores propios | Cumple (token) |
| Cajas blancas fijas en oscuro | 0 | 0 en 1280-oscuro y 390-oscuro | Cumple |
| Cabecera | Una línea, ≤64 px | 60 px escritorio, 56 px móvil; una línea, nav en sans | Cumple |
| Foco | 0 contornos en `<main>`; anillo en controles | `outline none`/`box-shadow none` en `<main>`; `:focus-visible` con `var(--foco-anillo)` | Cumple |
| Texto de interfaz | 0 `§`, 0 eyebrows, 0 cadenas ≥2 `·` | 0, 0 y 0 (un solo `h1`) | Cumple |
| Barra móvil | Mismos 4 destinos, ≥44×44 | Temario, Proyectos, Rutas, Progreso: 98×60 px a 390 | Cumple |
| Sugerencia | objetivo ≥44 px (M-29) | 44 px de alto | Cumple |
| Desbordamiento horizontal | 0 px a 390 y 1280 | 0 px en las cuatro combinaciones | Cumple |
| Tamaño | ≤250 KB, sin red | 197.760 bytes, un HTML que solo enlaza `tokens.css` local | Cumple |

Interacción probada por el mismo script (20 chequeos, 0 fallos): inicio neutro; `sql` → 12 agrupados;
`  sql  ` → 12 (recorte); `luz` → grupos Proyectos/Casos/Datos con «Caso real» y «Conjunto sintético»;
`regresion` → 12 y marca «Regresión»; `pyspark` → vacío con sugerencias de 44 px; borrar → inicio;
fallo simulado con consulta conservada y «Reintentar» que recupera 12; «Ver más» presente; interruptor
de tema.

Capturas: `capturas\10-buscar-{1280,390}-{claro,oscuro}.png` (primeros 2000 px, ancho 1280 y 390). El
estado de la captura es el formulario principal con la consulta real `sql` (12 conceptos) y, debajo, la
vista de revisión con los tres estados.

## 3. Lo que no se pudo resolver o dudas para David

- **Enlace de casos.** La maqueta 08 usa `#/caso/:slug`; la revisión (decisión de navegación) propone
  `#/casos?id=pvpc-luz` para el detalle. Aquí he seguido la propuesta de la revisión (`#/casos?id=`),
  igual que `#/datasets?id=`. Confirmar cuál es el formato final de integración.
- **El índice está embebido.** Para cumplir «offline sin red» el índice completo (464+63+7+23) vive
  dentro del HTML (167 KB del total). En el producto se servirá aparte y se descargará al enfocar;
  aquí esa descarga se simula con una espera de 600 ms y la nota correspondiente.
- **El resaltado por equivalencias cubre las tildes del español** (a, e, i, o, u, n) y distingue
  mayúsculas. No cubre ligaduras ni diacríticos de otros idiomas; suficiente para el alcance actual
  en español.
- **La vista de revisión es solo de maqueta.** Convive con el formulario único para que David vea las
  variantes sin interactuar; en el producto se elimina. Sus sugerencias y su botón «Reintentar» son
  estáticos salvo «Probar el fallo», que sí afecta al formulario principal.
- **M-15 y M-16 no se han aplicado aquí** (segunda pasada común): el marco y el interruptor de tema
  conservan el comportamiento de las maquetas anteriores (clave `tema-10`, sin `matchMedia`).

Marco común aplicado (M-07, M-15, M-16): ver MARCO-COMUN.md.
