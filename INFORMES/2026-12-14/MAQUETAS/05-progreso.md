# Maqueta 05 — Progreso (`#/progreso`)

Fichero: `05-progreso.html` (un solo HTML que enlaza `tokens.css`, sin red). Capturas en `capturas\05-progreso-{1280,390}-{claro,oscuro}.png`. Herramientas y resultados en `herramientas\05-progreso\` (`medir-y-probar.cjs`, `resultados.json`, más el JSON exportado y el fichero malo de la prueba).

## 1. Decisiones de diseño

**Qué enseña, en orden.** La pantalla responde tres preguntas sin obligar a leerlo todo: qué toca ahora (un único «Siguiente paso recomendado»), cómo vas (barras por tronco y por salida), y qué repasar hoy. Debajo, la actividad por semana y, por último, guardar y recuperar. Sin rachas, sin insignias, sin fecha de examen y sin restos de otros proyectos: no hay «oposición», «examen» ni «racha» en la interfaz (comprobado por búsqueda, 0 apariciones).

**De dónde sale el avance.** Hoy `aprender\sitio\app.js` guarda en `localStorage` las claves `aprender.v1.progreso` (id → `{visto, dominado, ts}`), `srs`, `dias`, `ultimo`, `intentos`, `pref` y, aparte, favoritos y notas; `resumenProgreso()` cuenta vistos y dominados sobre `P.conceptos`, y la vista `#/progreso` actual mezcla huecos, abandonado, riesgo, Anki e informes en una página muy larga. Esta maqueta no copia esa estructura: muestra solo lo que el encargo pide y reutiliza dos ideas del producto que sí hay que respetar: que el estado se calcula de hechos (`visto`/`dominado`) y que lo exportado, lo borrado y lo importado son la misma lista (`estadoGuardado()` / `cargarEstadoGuardado()` en `app.js`, líneas 498-532 aprox. en la numeración local).

**Totales MM sin inventar.** Las cuatro salidas nuevas (analista, ingeniería de datos, ciencia de datos, ingeniería de IA) aún no existen como etiquetas en `portal.js` (allí las rutas son `core`, `de`, `ds`, `quant`, `alg`). Para no publicar cifras falsas, las barras miden el **recorrido curado de Rutas**: tronco común de 14 conceptos y salidas de 6, 9, 10 y 8, con ids y títulos reales verificados contra `portal.js` (464 conceptos en el temario completo; 462 con código ejecutado, según `CIFRAS.md`). La pantalla lo dice en una nota, para que nadie confunda el recorrido con el temario entero. El «siguiente paso» es el primer concepto del tronco no visto con sus prerrequisitos ya hechos en la secuencia: `train-val-test` («Conjuntos de entrenamiento, validación y prueba»).

**Datos de ejemplo, marcados.** Un interruptor `role="switch"` («Datos de ejemplo») alterna la demostración ficticia (19 conceptos distintos vistos, 5 dominados) con la primera visita real. Con la demostración encendida hay una etiqueta «Datos de ejemplo, no es tu avance real» y un aviso permanente; ningún número de ejemplo se presenta como estadística real. La actividad por semana suma 19, los mismos conceptos de la demostración, para que el gráfico y las barras cuadren entre sí.

**Repaso espaciado sencillo y local.** Tres preguntas reales, la primera de la sección «Comprueba que lo sabes» de cada ficha: `medidas-de-centralidad.md`, `sql-select-y-filtros.md` y `probabilidad-axiomas.md` en `aprender\contenido\`, con enunciado, opciones, respuesta correcta y explicación de la ficha. La regla se ve en una línea: acierto → vuelve en 1, 3, 7 o 14 días según aciertos seguidos; fallo → vuelve hoy al final de la sesión. Esto sustituye, a propósito, al SRS completo del producto (`reps`/`venc` con vencimientos por fecha): en la maqueta basta con contar aciertos seguidos y re-encolar el fallo, guardado en `localStorage` propio (`ds05.estado.v1`). La sesión es usable con teclado (grupo `radiogroup` y botón «Comprobar respuesta») y el «Siguiente pregunta» recibe el foco al responder.

**Copia de seguridad de verdad.** «Exportar progreso» descarga `data-school-progreso.json` con `{aplicacion, pantalla, version, exportado, progreso, repaso, actividad}`. «Importar progreso» lee el fichero con un `input file`, valida la marca, la versión y la forma del bloque de progreso, y sustituye lo que hay; si falla, muestra un mensaje claro («no es una copia de progreso válida…») y no toca nada. «Borrar datos de este navegador» pide confirmación en dos pasos en la propia página (sin `confirm()`), borra la clave y vuelve al estado vacío.

**Estado vacío.** Sin datos no hay cifras en 0: se explica qué se guarda (vistos, dominados, repaso y último concepto), dónde (solo el `localStorage` de este navegador, sin cuentas ni servidor) y un botón «Empezar por el tronco común». La actividad de ejemplo solo aparece con la demostración encendida; el gráfico SVG lleva ejes, rejilla, etiquetas por semana, valor sobre cada barra y una tabla equivalente («Ver estos datos en tabla»).

## 2. Criterios medidos

Medido con Playwright (Chromium headless ya instalado; script `herramientas\05-progreso\medir-y-probar.cjs`, salida en `resultados.json`). Contrastes calculados por luminancia relativa WCAG sobre los colores computados de elementos reales.

| Criterio | Umbral | Medido | Veredicto |
|---|---|---|---|
| Contraste de texto | ≥ 4,5:1 | Claro: mínimo 4,86:1 (`.nota` sobre fondo); oscuro: mínimo 5,05:1. Resto entre 5,46:1 y 15,40:1 en claro y 5,85:1 y 13,88:1 en oscuro | Cumple |
| Elementos de interfaz ≥ 3:1 | ≥ 3:1 | `--borde-control` vale 3,48:1 en claro y 4,86:1 en oscuro según `tokens.css`; las barras usan `--acento`/`--azul` sobre `--fondo-suave` | Cumple |
| Cajas de fondo blanco fijo en oscuro | 0 | 0 elementos con fondo `rgb(255,255,255)` en oscuro (1280 y 390) | Cumple |
| Cabecera una línea ≤ 64 px, sin mono | ≤ 64 px | 57 px en los 4 tamaños/temas; 0 enlaces de navegación con fuente mono; 4 destinos, «Progreso» con `aria-current` | Cumple |
| Foco: 0 contornos en `<main>`, anillo visible | 0 / visible | `<main>` enfocado: `outlineStyle none`; botón enfocado: sombra `0 0 0 2px …fondo, 0 0 0 4px …acento` | Cumple |
| Texto de interfaz limpio | 0 `§`, 0 eyebrows, 0 cadenas con ≥ 2 `·` | 0 `§`, 0 cadenas con dos `·`, sin etiquetas en mayúsculas pequeñas | Cumple |
| Barra móvil: mismos 4 destinos, ≥ 44×44 | ≥ 44 px | 4 destinos (Temario, Proyectos, Rutas, Progreso) a 390 px; 0 objetivos interactivos por debajo de 44 px en ningún tamaño | Cumple |
| Desbordamiento horizontal | 0 px a 390 y 1280 | 0 px en las 4 combinaciones (`scrollWidth - innerWidth = 0`) | Cumple |
| Tamaño y sin red | ≤ 250 KB, 0 dependencias | 44.272 bytes; sin fuentes, imágenes ni librerías externas; abre desde `file://` | Cumple |
| Barras accesibles | `role=progressbar`, «NN de MM» | 5 barras: 13 de 14, 2 de 6, 2 de 9, 3 de 10, 0 de 8 conceptos, con `aria-valuemin/max/now/text` | Cumple |
| Progreso: exportar → borrar → importar | Restaura lo mismo | Probado con Playwright: exporta 19 conceptos, borra (clave a `null`, vuelve el vacío) e importa → mismos 19 y mismo repaso (`medidas` reps 3, `sql-select` reps 2, `probabilidad-axiomas` reps 1 con 1 fallo). Importar un JSON roto avisa y no altera el estado | Cumple |

Capturas: 1280×2000 y 390×2000 (página completa recortada a los primeros 2.000 px, como permite el brief), en claro con datos de ejemplo encendidos.

## 3. Lo que no pude resolver o dudas para David

- **Los totales de las salidas nuevas los debe fijar la pantalla de Rutas.** Esta maqueta mide el recorrido curado (14 + 6/9/10/8). Si David aprueba otro recorrido, cambian los MM de las barras y el siguiente paso recomendado. Relacionado: en `portal.js` los conceptos llevan todavía las rutas antiguas (`core/de/ds/quant/alg`), así que el avance por salida del producto real necesitará esa migración antes de construir la versión definitiva.
- **El repaso de la maqueta no usa fechas de vencimiento.** Guarda aciertos seguidos e intervalos (1, 3, 7, 14 días) en una línea, pero «volverá en 7 días» no se traduce en una fecha visible ni en una cola por día al recargar: al volver, las 3 preguntas se ofrecen de nuevo. Para el producto real conviene decidir si basta esta regla visible o si se quiere el vencimiento por fecha de `app.js` (`srs` con `venc`).
- **El botón de buscar es solo cabecera.** Está presente con su etiqueta accesible, como pide el marco común, pero no abre buscador: la búsqueda es otra pantalla. Si David prefiere que en esta maqueta lleve a `#/buscar`, es un cambio de una línea.
- **La demostración es el estado por defecto al abrir la maqueta** (sin clave guardada), para que se vean las barras en las capturas. En el producto real la primera visita debe abrir en el estado vacío; aquí se ve apagando el interruptor.

Sin nada más sin resolver dentro del alcance pedido: no se tocó nada fuera de `05-progreso.html`, `05-progreso.md`, `capturas\05-progreso-*.png` y `herramientas\05-progreso\`.
