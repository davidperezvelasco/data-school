# Maqueta 05 — Progreso (`#/progreso`)

Fichero: `05-progreso.html` (un solo HTML que enlaza `tokens.css`, sin red). Capturas en `capturas\05-progreso-{1280,390}-{claro,oscuro}.png`. Herramientas y resultados en `herramientas\05-progreso\` (`medir-y-probar.cjs`, `resultados.json`, más los JSON de prueba: el exportado, el de revisión, el malo y los perfiles).

## 1. Decisiones de diseño

**Qué enseña, en orden.** La pantalla responde tres preguntas sin obligar a leerlo todo: qué toca ahora (un único «Siguiente paso recomendado»), cómo vas (barras por tronco y por salida), y qué repasar hoy. Debajo, la actividad por semana y, por último, guardar y recuperar. Sin rachas, sin insignias, sin fecha de examen y sin restos de otros proyectos: no hay «oposición», «examen» ni «racha» en la interfaz (comprobado por búsqueda, 0 apariciones).

**Demo separada del perfil (M-12) y perfil único (M-10).** Al abrir sin clave la vista es **«Mi progreso»** y muestra el estado vacío, no la demo. Los datos de ejemplo viven solo en memoria: no se guardan en el perfil ni en la copia normal. Se activan con un único control «Ver como» que lista los **siete estados de continuidad** del perfil común (`herramientas/perfil/secuencia.json`, inlined como `<!--perfil:inicio-->…<!--perfil:fin-->`) y quedan marcados con «Datos de ejemplo» (M-33). El numerador, denominador, porcentaje y siguiente paso se **derivan** del estado (`window.derivarPerfil`), coincidiendo con 01, 02 y 06. Hay una **copia de revisión** descargable, identificada con `demo: true`; al importarla se abre solo como datos de ejemplo y no toca el perfil. Borrar y recargar **no** reactiva la demo: vuelve al estado vacío.

**Copia de seguridad de verdad (M-12).** «Exportar progreso» descarga `data-school-progreso.json` con `{aplicacion, version, pantalla, exportado, progreso, repaso, actividad}`. «Importar progreso» es un **botón real** (M-23) que abre el selector de fichero y devuelve el foco. Antes de sustituir valida la marca, la versión, los tipos y cada registro completo; una copia vacía (`{}`) o con un registro de tipo inválido (`{"visto":"sí"}`) se rechaza entera, nunca «éxito con 0 conceptos». Muestra un resumen y pide confirmación; comprueba que el guardado se ha hecho antes de anunciar éxito y, si el almacenamiento está bloqueado o falla, conserva el estado anterior. «Borrar datos de este navegador» pide confirmación en dos pasos y, al cancelar, devuelve el foco al botón de origen (M-23).

**Repaso espaciado de verdad (M-24).** Cada pregunta guarda aciertos seguidos (`racha`) y una **fecha de vencimiento local** (`venc`). La cola de hoy se construye con las preguntas ya trabajadas y vencidas (`venc ≤ hoy`); si fallas, la pregunta se reinserta al final de la sesión. Sin vencidas se muestra «Al día» y la próxima fecha. Los intervalos son 1, 3, 7 y 14 días. Un control «Día simulado» permite fijar la fecha para demostrar que la pregunta vuelve el día debido. El repaso usa **radios nativos** agrupados en un `fieldset` con `legend` (M-23), da el foco a la pregunta nueva y anuncia el resultado con una región `aria-live`.

**Totales MM sin inventar (M-10).** Las barras miden el recorrido de Rutas: tronco común de **14** conceptos y salidas de **6, 9, 10 y 8** (los denominadores de 02), con ids y títulos reales. «Calidad de datos» suma en Analista e Ingeniería de datos y **una sola vez** en el total único (46); cambiar de salida conserva el tronco. El «siguiente paso» ya no vuelve a recomendar el último del tronco: con el tronco completo y sin salida dice «Elegir salida», y con una salida a medias «Continuar con …» el paso real. La nota del avance usa «Visto» y «Dominado» como define el informe: «Visto» incrementa la barra y «Dominado» cuenta como visto además de aparecer contado aparte. El estado de primera visita ofrece «Importar una copia» además de empezar.

## 2. Criterios medidos

Medido con Playwright (Chromium headless; script `herramientas\05-progreso\medir-y-probar.cjs`, salida en `resultados.json`). Contrastes por luminancia relativa WCAG.

| Criterio | Umbral | Medido | Veredicto |
|---|---|---|---|
| Contraste de texto | ≥ 4,5:1 | Claro: mínimo 4,96:1 (`.nota`/etiqueta de campo sobre `--fondo-suave`); oscuro: mínimo 5,37:1 | Cumple |
| Elementos de interfaz ≥ 3:1 | ≥ 3:1 | `--borde-control` 3,48:1 en claro y 4,86:1 en oscuro; barras `--acento`/`--azul` sobre `--fondo-suave` | Cumple |
| Cajas blancas fijas en oscuro | 0 | 0 elementos con fondo `rgb(255,255,255)` en oscuro (1280 y 390) | Cumple |
| Cabecera una línea ≤ 64 px | ≤ 64 px | 57 px en los 4 tamaños/temas; 4 destinos, «Progreso» con `aria-current` | Cumple |
| Foco | 0 contornos en `<main>`, anillo visible | `<main>` sin contorno; botón con anillo `0 0 0 2px fondo, 0 0 0 4px acento` | Cumple |
| Objetivos ≥ 44 px (móvil) | ≥ 44 px | 0 objetivos por debajo de 44 px en los 4 tamaños (incluye `select`, `input date` y opciones de repaso) | Cumple |
| Desbordamiento horizontal | 0 px | 0 px en las 4 combinaciones | Cumple |
| Tamaño y sin red | ≤ 250 KB, 0 dependencias | 51.885 bytes; sin recursos externos; abre desde `file://` | Cumple |
| Barras accesibles | `role=progressbar`, «NN de MM» | 5 barras (tronco + 4 salidas) con `aria-valuemin/max/now/text`; el numerador/denominador sale del estado del perfil común | Cumple |
| Repaso nativo | radios nativos + leyenda | 3 `input[type=radio]` dentro de `fieldset` con `legend` en los 4 tamaños | Cumple |
| Tab en guardar/recuperar | Exportar → Importar → Borrar | Foco recorre `boton-exportar` → `boton-importar` → `boton-borrar`; cancelar borrado devuelve el foco a «Borrar» | Cumple |
| Demo separada del perfil | abre vacío, no se guarda | Abrir sin clave muestra el vacío (no la demo); recargar y borrar+recargar no reactivan la demo | Cumple |
| Importar valida y confirma | rechaza inválidos, conserva estado | `{}`, `{"visto":"sí"}`, JSON roto y almacenamiento bloqueado se rechazan sin tocar el perfil; resumen + confirmación antes de sustituir | Cumple |
| Ciclo exportar → borrar → importar | restaura lo mismo | Exporta 19 conceptos; borra (clave a `null`, vacío); reimportar restaura 19 conceptos, repaso con `racha` y `venc` idénticos | Cumple |
| Repaso por fecha | vuelve el día debido | Acierto sube `racha` y mueve `venc`; día +6 muestra «Al día», día +7 la pregunta vence y vuelve; fallo reinserta al final de la sesión | Cumple |

Capturas: 1280×2000 y 390×2000 (página completa recortada a 2.000 px, como permite el brief), en claro y oscuro. La captura del marco muestra el estado de primera visita («Mi progreso», vacío); los siete estados del perfil común se eligen con «Ver como» (M-10). `scroll-behavior: auto` y desplazamiento 0.

## 3. Lo que no pude resolver o dudas para David

- **Los totales de las salidas nuevas los debe fijar la pantalla de Rutas.** Esta maqueta mide el recorrido (14 + 6/9/10/8). Si David aprueba otro recorrido, cambian los MM de las barras y el siguiente paso recomendado. En `portal.js` los conceptos llevan todavía las rutas antiguas (`core/de/ds/quant/alg`), así que el avance por salida del producto real necesitará esa migración antes de construir la versión definitiva.
- **La primera pregunta entra al repaso desde fuera.** En el producto, las preguntas se trabajan al completar lecciones y entran con su fecha de vencimiento; esta maqueta solo muestra la cola y el vencimiento, y la demo las siembra ya vencidas. El engranaje con la lección no está aquí.
- **El botón de buscar es solo cabecera.** Está con su etiqueta accesible, como en el resto de pantallas, pero no abre buscador. Si David prefiere que lleve a `#/buscar`, es un cambio de una línea.
- **«Hecho» no aparece en 05.** El informe reserva «Hecho» para los bloques de proyecto (04); aquí solo se muestran «Visto» y «Dominado», que es lo que incrementa las barras.

Sin nada más sin resolver dentro del alcance pedido: no se tocó nada fuera de `05-progreso.html`, `05-progreso.md`, `capturas\05-progreso-*.png` y `herramientas\05-progreso\`.

Marco común aplicado (M-07, M-15, M-16): ver MARCO-COMUN.md.
