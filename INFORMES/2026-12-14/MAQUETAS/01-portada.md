# 01 · Portada (`#/`) — informe de la maqueta

## Qué se entrega

- [01-portada.html](01-portada.html) — un solo fichero, enlaza `tokens.css`, sin red.
- Capturas en `capturas/`: `01-portada-1280-claro.png`, `01-portada-1280-oscuro.png`, `01-portada-390-claro.png`, `01-portada-390-oscuro.png` (1280×900 y 390×844; escritorio página completa, 1894 px; móvil primeros 2000 px).
- Herramientas propias en `herramientas/01-portada/`: `consulta-real.py`, `salida-consulta.txt`, `medir-capturas.cjs`, `mediciones.json`.

## Decisiones de diseño y por qué

1. **Una sola acción principal visible.** El titular en serif dice qué es («Aprende datos e IA ejecutando de verdad») y la frase siguiente dice qué se aprende y con qué: datos reales, ejemplos que se ejecutan y cuatro salidas profesionales nombradas. El botón principal es «Empezar por el tronco común» y enlaza al primer concepto real del tronco, «Cómo estudiar esto» (`#/c/como-estudiar`, fase 0, sin prerrequisitos). El secundario («Ver las rutas») baja al bloque de rutas de la misma página. No hay tercera llamada compitiendo.
2. **La prueba real ocupa la primera pantalla, a la derecha del titular.** Es la consulta `GROUP BY` sobre `precios-luz-2024.csv` del portal, ejecutada de verdad con `consulta-real.py` (SQLite en memoria, Python 3.12). El resultado publicado es el de `salida-consulta.txt`: enero 744 horas y 139,51 €/MWh; febrero 696 y 106,64; marzo 743 y 89,97; trimestre 2183 horas y 112,17 €/MWh. La media coincide con la del BRIEF-COMUN (112,17 con las 2183 filas del trimestre; la fila 2184 es la hora 0 del 1 de abril y queda excluida por el `WHERE`, dicho en la propia tarjeta). La tarjeta se rotula «Salida ejecutada» y cita el CSV y los dos ficheros de la evidencia. La misma consulta es además el primer GROUP BY que el visitante practicará en el concepto «SQL: agregaciones y GROUP BY»: la prueba y el aprendizaje son el mismo objeto.
3. **Un solo bloque de rutas, en lista, no en rejilla de tarjetas.** Cinco filas en un panel: tronco común (con fondo suave y marca «Empieza aquí» para que se lea el orden) y las cuatro salidas con una línea cada una. Cada fila es un enlace completo a su ruta.
4. **Cifras en franja sobria, no en tarjetas.** Una tira con borde superior e inferior y cuatro columnas (464 conceptos, 23 datasets, 63 proyectos, 7 casos), cada una enlazando a donde se ve (`#/temario`, `#/datasets`, `#/proyectos`, `#/casos`). Salen de `INFORMES/2026-12-14/CIFRAS.md`. En móvil pasan a 2×2.
5. **Interruptor de demostración arriba a la derecha, fuera del marco de la app.** Una barra «Ver como maqueta» con dos botones (`Visitante nuevo` y `Con progreso`, `aria-pressed`). Con progreso, el par de botones de inicio se sustituye por «Continuar donde lo dejaste», que enlaza al concepto real «SQL: agregaciones y GROUP BY» (fase 3, `contenido/f03/sql-agregaciones-y-group-by.md`), con barra de progreso al 25 % rotulada «Datos de ejemplo». El porcentaje es ficticio y está marcado como ejemplo en el `aria-label` y en el texto visible; el concepto, la fase y la ruta son reales.
6. **«Cómo se verifica» corto y en la misma página.** Tres enunciados con la regla que usan la portada y las lecciones: el código se ejecuta y su salida se guarda en `.verificacion/salidas`; 462 de 464 conceptos tienen evidencia y los dos que no (Fuentes y canales, Rutas de aprendizaje) están señalados; y esta misma portada se rige por esa regla.
7. **Sin navegación activa en la portada.** Ninguno de los cuatro destinos del menú es la portada, así que no se marca ninguno con `aria-current`. La marca «Data School» enlaza a `#/`.
8. **Rendimiento: nada que descargar al cargar.** Solo se pide `tokens.css`. Sin motor SQL, sin Pyodide y sin índice de búsqueda: el buscador es un desplegable que en el producto cargaría el índice solo al abrirse (queda dicho en su propio texto). El soporte `?tema=oscuro` y `?vista=progreso` existe para reproducir estados en capturas y pruebas.
9. **Las capturas de móvil se hacen con el viewport ampliado a 2000 px de alto** solo para la foto, porque la barra inferior es fija y Chromium la cosería a mitad de la página. La medición se hace a 390×844 reales; la foto no cambia el diseño.

## Criterios medidos (Playwright, `herramientas/01-portada/medir-capturas.cjs`)

Medido con Chromium headless sobre `file://`, a 1280×900 y 390×844, en claro y oscuro. Los valores brutos están en `mediciones.json`.

| Criterio | Umbral | Medido | Veredicto |
|---|---|---|---|
| Contraste de texto | ≥ 4,5:1 | Mínimo 4,86:1 en claro (texto suave sobre fondo suave en la fila del tronco) y 5,05:1 en oscuro. Titular 15,40 y 13,88; botón principal 5,81 y 8,20; sello «Salida ejecutada» 8,74 y 7,82 | Cumple |
| Contraste de elementos de interfaz | ≥ 3:1 | Borde de control `--linea-fuerte`: 3,48:1 en claro y 4,47–4,86:1 en oscuro (calculado sobre los hex de `tokens.css`) | Cumple |
| Cajas de fondo blanco fijo en oscuro | 0 | 0 en oscuro en los dos tamaños. En claro el fondo de panel es blanco por token (`--fondo-panel`), no fijo | Cumple |
| Cabecera una línea, ≤ 64 px | ≤ 64 px | 61 px en los cuatro casos; centros verticales de marca y navegación alineados (diferencia < 6 px); fuente de la navegación en sans, sin mono | Cumple |
| Foco sin contorno en `<main>` | 0 contornos | `main` enfocado: `outline-style: none` y `box-shadow: none` | Cumple |
| Anillo de foco en controles | Visible | Con Tab real, el botón principal muestra `box-shadow` de 2 px en `--fondo` y 4 px en `--acento` (el `var(--foco-anillo)` de los tokens) | Cumple |
| Texto de interfaz limpio | 0 `§`, 0 eyebrows, 0 cadenas con ≥ 2 `·` | `§`: 0. Cadenas con dos `·`: 0. Eyebrows: ninguno (sin rótulos en mayúsculas con tracking; las marcas van en sentence case) | Cumple |
| Barra móvil | Mismos 4 destinos, ≥ 44×44 px | Temario, Proyectos, Rutas y Progreso a 390 px: 98×56 px cada uno; en escritorio la barra está oculta y se usa la navegación superior con las mismas etiquetas | Cumple |
| Desbordamiento horizontal | 0 px a 390 y 1280 | `scrollWidth − innerWidth = 0` en los cuatro casos | Cumple |
| Tamaño y red | ≤ 250 KB, 0 peticiones de red | 28.797 bytes (≈ 29 KB). Peticiones: solo el HTML y `tokens.css` por `file://`; 0 de red en los cuatro casos | Cumple |

Comprobaciones de interacción hechas en la misma pasada: pulsar «Con progreso» muestra el bloque de continuar y oculta el de visitante, y su texto contiene «Datos de ejemplo»; pulsar el interruptor de tema alterna `data-tema` entre claro y oscuro en ambos sentidos. La tarjeta de la prueba empieza a 156 px del borde superior a 1280 px y a 702 px a 390 px, es decir, dentro de la primera pantalla en ambos tamaños.

## Lo que no se pudo resolver o queda para David

- **El SQL se parte en dos líneas al envolver.** El alias `precio_medio_eur_mwh` no cabe en la tarjeta y el `pre` envuelve con `overflow-wrap: anywhere`, lo que rompe la indentación original. La consulta sigue siendo carácter a carácter la ejecutada. Si David prefiere, se puede acortar el alias en la consulta real (por ejemplo `precio_medio`) y regenerar la salida; no lo he hecho porque la versión actual nombra la unidad.
- **La columna izquierda queda más corta que la tarjeta de la prueba en escritorio.** Hay aire bajo el botón principal. Es deliberado (la prueba manda en la primera pantalla), pero cabe añadir ahí algo solo si David lo pide; hoy está vacío a propósito.
- **El porcentaje de progreso (25 %) es inventado** y va rotulado como ejemplo. En el producto saldrá del estado local del usuario; la maqueta solo demuestra el hueco y el tono.
- **Los enlaces `#/temario`, `#/proyectos`, etc. son rutas del mapa de pantallas de la especificación**, no páginas de esta maqueta. Al pulsarlas no ocurre nada dentro del fichero; es el comportamiento esperado en una maqueta de una sola pantalla.
- **El buscador no busca.** Despliega el campo y el aviso de que el índice se cargaría al abrirlo, pero no hay índice que consultar en la maqueta. La búsqueda real es de otra pantalla.
- **La navegación superior no marca pestaña activa** porque la portada no es ninguno de los cuatro destinos. Si David prefiere que la marca lleve también un estado, es un cambio de una línea.
