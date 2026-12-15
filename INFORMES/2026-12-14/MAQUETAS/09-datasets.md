# 09-datasets — informe de la maqueta del catálogo «Datos para practicar»

Pantalla: `#/datasets` (en el producto, «Datos para practicar»). Lista los **23 conjuntos** del portal, con nombre, licencia, procedencia, filas, tamaño y huella SHA-256, todos medidos sobre los ficheros reales.

## 1. Decisiones de diseño y por qué

**La fuente es el manifiesto del producto, no el archivo de este repo.** El brief pide «los 23 datasets del portal» y remite al manifiesto. El manifiesto real es `aprender\web\datos\datasets.json`, con **23 conjuntos** (coincide con `CIFRAS.md`: «Conjuntos que sirve el producto | 23»). El archivo local `data-school\datasets\` solo tiene 14 CSV (10 del lote original + 4 del lote nuevo), así que leer de ahí daría una lista incompleta. Se usó el manifiesto del producto y los CSV que él mismo sirve (`web\datos\datasets\<id>.csv`).

**Cada dato sale de un fichero o de un comando, nada a ojo.** El script `herramientas\09-datasets\construir.py` lee el manifiesto, abre cada CSV, calcula el tamaño en bytes y la huella SHA-256 con `hashlib`, y compara la huella con la que declara el manifiesto (prefijo `sha256:`). Resultado: **23/23 huellas coinciden**, 0 ficheros faltantes, así que en la página no aparece ningún «sin huella» ni nada marcado «ejemplo»: las 23 filas son reales. Totales calculados: 23 conjuntos, 17.700 filas, 1.022.240 bytes (998 KB) sumando los 23 CSV.

**Qué se muestra y cómo.** Se pidió nombre, licencia, procedencia, tamaño y huella SHA-256. La tabla añade también «Filas» (real, del manifiesto), porque es el dato que más rápido orienta. La «procedencia» es el campo `origen` del manifiesto (`sintetico`), traducido a «Sintético»; los 23 son sintéticos CC0-1.0, así que licencia y procedencia repiten el mismo valor en toda la tabla (es la verdad del manifiesto: no hay datasets reales entre los 23; los reales —PVPC, F1 España 2024, facylf— son *casos* fuera del manifiesto).

**Tabla en escritorio, tarjetas con rótulo en móvil.** Es la regla del encargo («la tabla en móvil debe pasar a tarjetas con rótulos»). En escritorio hay un `<table>` real con seis columnas; la huella SHA-256 (64 caracteres) va en mono con `overflow-wrap: anywhere` para que nunca desborde. En móvil (≤640 px) la tabla se oculta y se muestran 23 tarjetas, cada una con un `<dl>` cuyos `<dt>` son los rótulos (Licencia, Procedencia, Filas, Tamaño, Huella SHA-256) y los `<dd>` los valores. Ambos listados comparten `data-dataset`, de modo que la búsqueda filtra a la vez fila y tarjeta.

**Búsqueda local, sin red.** Igual que el producto (`app.js`, `datasets-busqueda`), un campo de búsqueda filtra los 23 por título, identificador, licencia o procedencia (sin acentos, sin recargar) y actualiza el contador en vivo con `role="status"`. Con una búsqueda sin resultados aparece «Ningún conjunto coincide».

**Marco común.** Cabecera de una línea a 60 px con marca, navegación en sans (Temario, Proyectos, Rutas, Progreso), buscar e interruptor de tema. En móvil la cabecera se queda con marca, buscar y tema, y aparece la barra inferior con los mismos cuatro destinos. Pie de una línea. Paleta única de `tokens.css`, sin redefinir colores. Un único `h1`.

**Sobre la pestaña activa.** «Datos» no es uno de los cuatro destinos fijos de la navegación (Temario, Proyectos, Rutas, Progreso) y en el producto vive bajo «Inicio» (miga «Inicio › Datos»). Por eso la página no marca ninguna pestaña con `aria-current` y se orienta por la miga «Inicio / Datos». Es una decisión deliberada, no un olvido.

## 2. Criterios medidos

Medidos con Playwright (Chromium sin interfaz) en claro y en oscuro, a 1280 y a 390 px. Script: `herramientas\09-datasets\capturar-y-medir.cjs`. Datos: `herramientas\09-datasets\mediciones.json`. Contrastes por luminancia relativa WCAG sobre colores computados de elementos reales (13 muestras por configuración).

| Criterio | Umbral | Medido (claro) | Medido (oscuro) | Veredicto |
|---|---|---|---|---|
| Contraste de texto | ≥ 4,5:1 | Mínimo 4,96:1 (etiqueta de KPI sobre fondo suave); cuerpo 15,40:1 | Mínimo 5,37:1 (etiqueta de KPI); cuerpo 13,88:1 | Cumple en 1280 y 390 |
| Bordes de control | ≥ 3:1 | Borde del campo de búsqueda 3,63:1 | 4,47:1 | Cumple |
| Cajas blancas fijas en oscuro | 0 | No aplica (26 paneles blancos, correctos en claro) | 0 | Cumple |
| Cabecera | Una línea, ≤ 64 px, sin mono | 60 px, una línea, navegación en sans | 60 px, una línea, sans | Cumple |
| Foco | 0 contornos en `<main>`; anillo en controles | `<main>` con outline none; botón de tema enfocado muestra el anillo de `tokens.css` | Igual | Cumple |
| Texto de interfaz | 0 `§`, 0 eyebrows, 0 cadenas con ≥2 `·` | 0, 0 y 0 (también 0 en toda la página) | 0, 0 y 0 | Cumple |
| Barra móvil | Mismos destinos, objetivos ≥ 44×44 | Cuatro destinos, cada uno 98×60 px a 390 | Igual | Cumple |
| Desbordamiento horizontal | 0 px a 390 y 1280 | 0 px | 0 px | Cumple |
| Tamaño y red | ≤ 250 KB, sin dependencias de red | 37.836 bytes, un HTML que enlaza `tokens.css` local; 0 errores de consola | Igual | Cumple |

Interacciones ejecutadas de verdad (1280, claro): el contador empieza en «23 conjuntos»; el tema alterna a oscuro (fondo computado `rgb(22, 24, 28)`); la búsqueda «fraude» deja «1 conjunto» (transacciones-fraude) y al limpiar vuelve a «23 conjuntos»; con una búsqueda sin resultados aparece el aviso de vacío. A 390 px la tabla queda oculta y las 23 tarjetas visibles, con rótulos «Licencia, Procedencia, Filas, Tamaño, Huella SHA-256». Altura de página: 2.196 px a 1280 y 11.151 px a 390.

Capturas: `capturas\09-datasets-{1280,390}-{claro,oscuro}.png` (primeros 2.000 px de alto, como permite el brief para páginas largas).

## 3. Lo que no pude resolver y dudas para David

1. **Inspección visual de los PNG.** Las comprobaciones de esta maqueta son objetivas (desborde, contraste y visibilidad medidas por Playwright), pero no pude mirar los PNG píxel a píxel: el modelo con el que se ejecutó este agente no lee imágenes. Todo el resto está medido; tú verás las capturas.
2. **«Datos» fuera de la navegación.** No marqué ninguna pestaña activa porque «Datos» no está entre los cuatro destinos. Si prefieres que la pantalla se apoye en «Proyectos» como padre (o que «Datos» sea un quinto destino), se cambia en una línea.
3. **Licencia y procedencia repetidas.** Los 23 conjuntos del manifiesto son todos sintéticos CC0-1.0, así que dos columnas de la tabla son constantes. Si quieres que el catálogo enseñe también los datasets *reales* (PVPC `precios-luz-2024`, `f1-espana-2024-*`, `facylf-goles`), no están en el manifiesto de 23: habría que decidir su admisión en la vista.
4. **Enlace «Cómo se verifica».** El pie enlaza a `#/datasets`, que en esta maqueta es la propia página (ancla sin destino real). Es un enlace de demostración; la página de verificación real no está maquetada.
5. **Tamaño mostrado en KB/MB.** La columna muestra el tamaño humanizado (ej. «229,4 KB»); los bytes exactos están en `herramientas\09-datasets\datasets-datos.json` (`tamano_bytes`). Si prefieres bytes exactos en la propia tabla, es un cambio trivial.
