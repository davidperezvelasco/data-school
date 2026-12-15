# 01 · Portada (`#/`) — informe de la maqueta

## Cambios de esta revisión (15/12/2026)

Aplicadas las mejoras de la revisión Astra que afectan solo a esta maqueta:

- **M-04 — consulta SQL corregida.** `fecha` se registra como DATE (DuckDB 1.5.6) y la consulta visible usa `strftime(fecha,'%Y-%m') AS mes`, `GROUP BY GROUPING SETS ((mes),()) ORDER BY mes NULLS LAST`. El total sale de la propia consulta y se rotula «Total (trimestre)» en la tabla. Las dos medias se publican juntas con su periodo: 112,17 €/MWh sobre las 2.183 horas de enero a marzo, y 112,14 €/MWh sobre las 2.184 observaciones (que añaden la hora 0 del 1 de abril). `herramientas/01-portada/consulta-real.py` ahora recalcula con DuckDB y `salida-consulta.txt` guarda el resultado exacto; el HTML usa solo lo que devuelve.
- **M-11 — entrada móvil a 390 px.** Bajo el botón principal hay una miniatura con los tres valores mensuales y su unidad («El precio de la luz, mes a mes — €/MWh»: Ene 139,51 · Feb 106,64 · Mar 89,97) y el enlace «Ver consulta y tabla» hacia la tarjeta completa. La entrada se acorta a «Aprende datos e IA con SQL y Python. Practica con datos sintéticos y analiza casos reales»; la lista de las cuatro salidas ya no se repite en la entrada (está en el bloque de rutas). A 1280 se mantienen el código y la tabla completos junto a la acción.
- **M-31 — «Cómo se obtuvo».** El alias pasa a `precio_medio` (ya no cae en una línea suelta) y el encabezado del resultado lleva la unidad «Precio medio (€/MWh)». La nota de construcción es ahora un `<details>` desplegable «Cómo se obtuvo» que enlaza motor (DuckDB 1.5.6), fecha (15 de diciembre de 2026) y fuente (`precios-luz-2024.csv`, 2.184 observaciones), y los dos ficheros de evidencia.
- **Editorial.** Ingeniería de IA se describe como «Construir y evaluar aplicaciones con modelos de lenguaje y tus documentos»; el concepto sin código pasa a «Fuentes, canales y datos»; la franja de cifras ya no afirma «siete casos con datos reales» sino «7 casos de análisis: 6 con datos reales y 1 simulación». Se mantiene aire bajo la llamada en escritorio (no se añade otra tarjeta).
- **M-10 — secuencia y perfil únicos.** El «Ver como» deja de ser dos botones («Visitante nuevo» / «Con progreso») y pasa a un único `<select>` con los siete estados de continuidad del perfil común (`herramientas/perfil/secuencia.json`, inlined en 01/02/05/06 como `<!--perfil:inicio-->…<!--perfil:fin-->`). El bloque «Continúa donde lo dejaste» ya no enseña un «25 %» suelto: título, fase, numerador, denominador, porcentaje, barra y siguiente paso se **derivan** del estado elegido (`window.derivarPerfil`). Por ejemplo, el estado «Primeros 12 del tronco» muestra 12 de 14 (86 %), siguiente «SQL: agregaciones y GROUP BY» (fase 3), el mismo resultado que 02, 05 y 06 para ese estado. Ver PERFIL-COMUN.md.

**Decisión resuelta:** la media que se publica como protagonista es la de las 2.183 horas del trimestre (112,17 €/MWh), porque es la que devuelve la consulta con `WHERE fecha < DATE '2024-04-01'`; la de 2.184 (112,14 €/MWh) se explica a su lado como efecto de añadir la hora 0 del 1 de abril, sin mezclarlas.

**Pregunta abierta:** queda para la segunda pasada común la navegación (M-07, destinos del router) y el marco/tema compartidos (M-15, M-16). El perfil único de progreso ya está resuelto en esta pasada (M-10, compartido con 02, 05 y 06). El enlace «Ver consulta y tabla» de la miniatura móvil apunta a la tarjeta completa de la propia página; en el producto integrará el destino real de M-07.

## Qué se entrega

- [01-portada.html](01-portada.html) — un solo fichero, enlaza `tokens.css`, sin red.
- Capturas en `capturas/`: `01-portada-1280-claro.png`, `01-portada-1280-oscuro.png`, `01-portada-390-claro.png`, `01-portada-390-oscuro.png` (1280×900 y 390×844; página completa en escritorio, 1900 px; móvil primeros 2000 px).
- Herramientas propias en `herramientas/01-portada/`: `consulta-real.py` (DuckDB), `salida-consulta.txt`, `medir-capturas.cjs`, `mediciones.json`.

## Decisiones de diseño y por qué

1. **Una sola acción principal visible.** El titular en serif dice qué es («Aprende datos e IA ejecutando de verdad») y la entrada acortada dice qué se aprende y con qué: SQL y Python, práctica con datos sintéticos y análisis de casos reales. El botón principal es «Empezar por el tronco común» y enlaza al primer concepto real del tronco, «Cómo estudiar esto» (`#/c/como-estudiar`, fase 0, sin prerrequisitos). El secundario («Ver las rutas») baja al bloque de rutas de la misma página. No hay tercera llamada compitiendo.
2. **La prueba real ocupa la primera pantalla, a la derecha del titular.** Es la consulta `GROUP BY` sobre `precios-luz-2024.csv` del portal, ejecutada de verdad con DuckDB 1.5.6 (`consulta-real.py`). El resultado publicado es el de `salida-consulta.txt`: enero 744 horas y 139,51 €/MWh; febrero 696 y 106,64; marzo 743 y 89,97; total del trimestre 2.183 horas y 112,17 €/MWh. La tarjeta se rotula «Salida ejecutada» y el desplegable «Cómo se obtuvo» cita motor, fecha y fuente, y explica las dos medias (112,17 con 2.183 horas; 112,14 con las 2.184 observaciones).
3. **Un solo bloque de rutas, en lista, no en rejilla de tarjetas.** Cinco filas en un panel: tronco común (con fondo suave y marca «Empieza aquí») y las cuatro salidas con una línea cada una. Cada fila es un enlace completo a su ruta. La descripción de Ingeniería de IA es «Construir y evaluar aplicaciones con modelos de lenguaje y tus documentos».
4. **Cifras en franja sobria, no en tarjetas.** Una tira con borde superior e inferior y cuatro columnas (464 conceptos, 23 datasets, 63 proyectos, 7 casos), cada una enlazando a donde se ve. La etiqueta de casos dice «6 con datos reales y 1 simulación» (el caso de la ventana de undercut usa datos sintéticos). En móvil pasan a 2×2.
5. **Interruptor de demostración arriba a la derecha, fuera del marco de la app.** Un único control «Ver como» con los siete estados de continuidad del perfil común. Con un estado con progreso, el par de botones de inicio se sustituye por «Continuar donde lo dejaste», con título, fase, barra y porcentaje derivados del mismo estado (por ejemplo «Primeros 12 del tronco» → 12 de 14, 86 %, siguiente «SQL: agregaciones y GROUP BY», fase 3). Todo lo que se muestra es real salvo el avance, marcado como «Datos de ejemplo».
6. **«Cómo se verifica» corto y en la misma página.** Tres enunciados con la regla que usan la portada y las lecciones, con el título corregido «Fuentes, canales y datos».
7. **Sin navegación activa en la portada.** Ninguno de los cuatro destinos es la portada; la marca enlaza a `#/`.
8. **Rendimiento: nada que descargar al cargar.** Solo se pide `tokens.css`. Sin motor SQL en el navegador: el cálculo ya está hecho y guardado en la evidencia. El soporte `?tema=oscuro` y `?vista=progreso` existe para reproducir estados en capturas y pruebas.
9. **Las capturas de móvil se hacen con scroll en 0 y `scroll-behavior: auto`** antes de disparar, y con el viewport ampliado a 2000 px de alto solo para la foto (la barra inferior es fija). La medición se hace a 390×844 reales.

## Criterios medidos (Playwright, `herramientas/01-portada/medir-capturas.cjs`)

Medido con Chromium headless sobre `file://`, a 1280×900 y 390×844, en claro y oscuro. Los valores brutos están en `mediciones.json`.

| Criterio | Umbral | Medido | Veredicto |
|---|---|---|---|
| Contraste de texto | ≥ 4,5:1 | Mínimo 4,86:1 en claro (texto suave sobre fondo suave) y 5,05:1 en oscuro. Miniatura móvil: 5,70–16,07 claro y 5,85–12,75 oscuro | Cumple |
| Contraste de elementos de interfaz | ≥ 3:1 | Borde de control `--linea-fuerte`: 3,48:1 en claro y 4,47–4,86:1 en oscuro | Cumple |
| Cajas de fondo blanco fijo en oscuro | 0 | 0 en oscuro en los dos tamaños | Cumple |
| Cabecera una línea, ≤ 64 px | ≤ 64 px | 61 px en los cuatro casos; marca y navegación alineados; sans, sin mono | Cumple |
| Foco sin contorno en `<main>` | 0 contornos | `main` enfocado: `outline-style: none` y `box-shadow: none` | Cumple |
| Anillo de foco en controles | Visible | Botón principal con `box-shadow` de 2 px en `--fondo` y 4 px en `--acento` | Cumple |
| Texto de interfaz limpio | 0 `§`, 0 eyebrows, 0 cadenas con ≥ 2 `·` | `§`: 0; cadenas con dos `·`: 0 | Cumple |
| Barra móvil | Mismos 4 destinos, ≥ 44×44 px | Temario, Proyectos, Rutas y Progreso a 390 px: 98×56 px cada uno | Cumple |
| Desbordamiento horizontal | 0 px a 390 y 1280 | 0 en los cuatro casos | Cumple |
| Tamaño y red | ≤ 250 KB, 0 peticiones de red | 30.937 bytes (≈ 31 KB); 0 peticiones de red | Cumple |
| Miniatura móvil sobre la barra (M-11) | Visible a 390 sin desplazar | Miniatura en y = 523–659, por encima de la barra (y = 787) en claro y oscuro | Cumple |

Comprobaciones de interacción: elegir un estado con progreso en «Ver como» (p. ej. «Primeros 12 del tronco») muestra el bloque de continuar con «12 de 14 (86 %)» y su texto contiene «Datos de ejemplo»; el interruptor de tema alterna `data-tema` en ambos sentidos. La tarjeta de la prueba empieza a 156 px a 1280 (código y tabla junto a la acción) y a 782 px a 390 (detalle, tras la miniatura).

## Lo que no se pudo resolver o queda para David

- **La navegación (M-07) es de la segunda pasada común.** Los enlaces `#/temario`, `#/proyectos`, `#/rutas`, `#/casos`… son rutas del mapa de pantallas, no páginas de esta maqueta. El perfil único (M-10) ya está resuelto y compartido con 02, 05 y 06 (ver PERFIL-COMUN.md).
- **El buscador no busca.** Despliega el campo y el aviso de que el índice se cargaría al abrirlo; la búsqueda real es de otra pantalla.
- **La navegación superior no marca pestaña activa** porque la portada no es ninguno de los cuatro destinos.

Marco común aplicado (M-07, M-15, M-16): ver MARCO-COMUN.md.
