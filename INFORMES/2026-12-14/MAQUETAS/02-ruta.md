# 02-ruta — informe de la maqueta de Rutas (`#/rutas`)

Maqueta: `02-ruta.html` (un solo fichero, enlaza `tokens.css`, sin dependencias de red).
Capturas en `capturas\`: `02-ruta-1280-claro.png`, `02-ruta-1280-oscuro.png`, `02-ruta-390-claro.png`,
`02-ruta-390-oscuro.png` (viewport 1280×900 y 390×844, primeros 2000 px de alto, con la salida
«ingenieria-de-datos» elegida y el control «Ver como» en «Tronco + Ing. de datos (5)» para que la
captura enseñe el estado). La captura se toma con `scroll-behavior: auto` y scroll en 0.
Scripts propios en `herramientas\02-ruta\`: `extraer-catalogo.py`, `buscar-candidatos.py`,
`buscar-proyectos.py`, `listar-proyectos.py`, `verificar-secuencias.py`, `verificar-v2.py`,
`comprobar-titulos.py`, `capturar-y-medir.cjs` y `mediciones.json` (salida completa de la medición).

## 1. Decisiones de diseño y por qué

- **La forma manda.** La pantalla abre con un tronco que se bifurca en cuatro ramas, con la rama
  elegida engrosada en su color. El SVG de escritorio usa solo tokens (`--azul`, `--ambar`,
  `--morado`, `--acento`, `--fondo-panel`, `--texto-suave`…), así que se lee igual en claro y en
  oscuro sin una paleta paralela.
- **El punto de partida va antes que el mapa.** La primera sección es «Por dónde empiezas»: dos
  barras de avance (tronco y salida) y la acción «Empezar por Cómo estudiar esto» (visita nueva)
  o «Continuar: …» (con progreso). El mapa completo queda después, así el visitante llega al primer
  paso sin atravesar el dibujo ni dos listas repetidas (M-17).
- **Visita nueva = ninguna salida elegida.** Abrir el HTML sin parámetros no preselecciona
  Analista: el panel de salida muestra «Elige una salida» y la ficha queda oculta hasta elegir.
  La salida solo se fija al pulsar una opción o al llegar con `?salida=<slug>` en el hash.
- **En móvil el esquema cambia de forma, no de contenido.** Por debajo de 640 px el SVG se oculta y
  quedan una tarjeta del tronco y un `<details>` plegable por salida, cada uno con su lista de
  conceptos y un botón «Elegir esta salida» que elige esa salida, muestra su detalle y enfoca el
  título `#titulo-salida`. El selector de cuatro botones es solo de escritorio (clase
  `.solo-escritorio`), de modo que en móvil cada salida aparece **una sola vez** (M-17).
- **Un selector, un estado.** Los botones de escritorio y «Elegir esta salida» de móvil escriben
  `#/rutas?salida=<slug>` en el hash; al cargar se lee el hash y `hashchange` atiende al botón
  atrás. El control «Ver como» (los siete estados del perfil común) fija la salida del estado
  cuando esta la lleva (p. ej. «Tronco + Ing. de datos (5)» preselecciona Ingeniería de datos).
  Comprobado con Playwright: recarga con `ciencia-de-datos` abre Ciencia de datos; clic en IA cambia
  el hash; atrás vuelve a Ciencia de datos; cambiar de estado no pierde el tronco ya visto.
- **Solo se detalla la salida elegida.** Debajo del esquema van el tronco completo (14 pasos) y la
  ficha de la salida activa: para quién es, qué sabrás hacer, proyecto guiado de cierre real,
  conceptos clave, nota de «para quién no es» y su secuencia. Cambiar de salida no toca el tronco.
- **Los requisitos externos se enlazan, no se esconden (M-18).** Cada paso de rama cuya ficha pide
  un prerrequisito que está en el temario pero fuera de la ruta lleva debajo un bloque
  «Antes de empezar» con el enlace por id (`#/c/<id>`) a esa ficha. La introducción dice
  «Sigue el tronco y elige una salida. Algunos pasos enlazan conocimientos previos».
- **El estado de ejemplo se reduce a un control y una marca (M-33, M-10).** «Ver como» es un único
  `<select>` con los siete estados de continuidad del perfil común; la marca «Datos de ejemplo» va
  junto al avance. No hay párrafo largo ni se menciona «recorrido curado», «se recorta» ni
  «localStorage» en el texto. El numerador, denominador, porcentaje y siguiente paso se **derivan**
  del estado (`window.derivarPerfil`), de modo que coinciden con 01, 05 y 06. Ver PERFIL-COMUN.md.
- **Sin tiempos estimados.** Las fichas no declaran duración; no se inventa ninguno.
- **Nota de captura.** La cabecera se fija a `position: static` solo dentro de Playwright para que
  la captura de página completa no repita la banda fija. En el HTML real la cabecera es `sticky` y
  la barra móvil es fija, como en el resto de maquetas.

## 2. Cómo se eligió la secuencia (memoria de selección)

Método, en orden:

1. Extraje las **464 fichas** de `F:\Proyectos\ProyectoServidor\aprender\contenido\f00…f12\*.md`
   a un catálogo (`herramientas\02-ruta\catalogo.json`) con id, título, nivel, fase, rutas,
   prerrequisitos, tags y resumen. Conteo comprobado: 464 fichas (81 básicas, 185 intermedias,
   158 avanzadas, 40 expertas).
2. Busqué candidatas por tema y contrasté los proyectos guiados reales (`web\datos\portal.js`,
   recursos `proj:P11…`) y los itinerarios (`web\datos\itinerarios.js`).
3. Monté cadenas candidatas y las verifiqué contra los prerrequisitos declarados
   (`verificar-v2.py`). Criterio: **ninguna ficha aparece antes que otra ficha de la misma
   selección de la que depende**, y el tronco queda cerrado. Resultado: tronco sin prerrequisitos
   externos; en las ramas, cero violaciones dentro de la secuencia.
4. **Crucé de nuevo contra `F:\Proyectos\data-school\conceptos` (M-18).** `verificar-v2.py` ahora
   lee el frontmatter (`id`, `titulo`, `prerequisitos`) de las 464 fichas de `conceptos` y lista
   los prerrequisitos externos con su título, que son exactamente los que el HTML muestra en cada
   «Antes de empezar». Cero violaciones en las cinco secuencias.
5. Comprobación final (`comprobar-titulos.py`): los 47 pasos (46 únicos; «Calidad de datos» se
   repite a propósito) coinciden título a título y nivel a nivel. Los cuatro proyectos de cierre
   (P66, P47, P37, P45) existen en `portal.js`.

### Secuencias elegidas

**Tronco común (14, todos básicos y cerrados):** Cómo estudiar esto · Entorno de Python · Tipos y
estructuras de Python · Ficheros y codificaciones · NumPy: fundamentos · Pandas: fundamentos ·
Notación matemática · Axiomas de probabilidad · Medidas de centralidad · Medidas de dispersión ·
SQL: consultas y filtros · SQL: uniones · SQL: agregaciones y GROUP BY · Conjuntos de
entrenamiento, validación y prueba.

**Analista de datos (6):** SQL: subconsultas y CTE · Pandas: agrupaciones y uniones ·
Calidad de datos · Contar historias con datos · Visualización honesta · Escribir un informe técnico.
Cierre real: **P66 «La factura de la luz: dónde se va el dinero»**.

**Ingeniería de datos (9):** Calidad de datos · SQL: modelado y normalización · OLTP frente a OLAP ·
Modelado dimensional · ETL frente a ELT · Contratos de datos · Orquestación y DAG ·
APIs y peticiones HTTP · Idempotencia y reintentos.
Cierre real: **P47 «Orquestación de flujos: un DAG con reintentos y auditoría»**.

**Ciencia de datos (10):** Probabilidad condicional · Datos ausentes · Imputación de datos ·
Covarianza y correlación · Regresión lineal · Matriz de confusión · Métricas de clasificación ·
Validación cruzada · Fuga de datos · Flujos de aprendizaje automático (pipelines de machine learning).
Cierre real: **P37 «scikit-learn: un proceso que no se autoengañe»**.

**Ingeniería de IA (8):** Vectores semánticos (embeddings) · Tokenización · Cómo funciona un LLM ·
Ingeniería de prompts · Ventana de contexto · Salida estructurada · RAG: arquitectura ·
Alucinaciones y límites.
Cierre real: **P45 «RAG sobre el propio temario»**. El orden embeddings → tokenización es el que
declara la ficha de tokenización.

### Prerrequisitos declarados que quedan FUERA (y ahora se enlazan)

Estos son los que el HTML muestra con «Antes de empezar», según `verificar-v2.py` sobre `conceptos`:

- Analista: «Contar historias con datos» pide «Métricas de clasificación».
- Ingeniería de datos: «OLTP frente a OLAP» y «ETL frente a ELT» piden «Ciclo de vida del dato»;
  «Contratos de datos» pide «Calidad y acuerdos de nivel de servicio»; «Orquestación y DAG» pide
  «Procesamiento por lotes y en flujo».
- Ciencia de datos: «Datos ausentes» pide «Población y muestra»; «Covarianza y correlación» pide
  «Varianza y desviación típica» y «Valor esperado»; «Validación cruzada» pide «Desbalanceo de
  clases» y «Compromiso sesgo-varianza»; «Flujos de aprendizaje automático…» pide «Escalado y
  transformación».
- Ingeniería de IA: «Vectores semánticos» pide producto punto y similitud, normas y distancias,
  codificación de categóricas y PCA; «Tokenización» pide expresiones regulares y procesamiento de
  texto clásico; «Cómo funciona un LLM» pide mecanismos de atención y transformers.

### El cierre de Analista y P66 (M-01)

El proyecto de cierre de Analista es P66. La tarjeta **no** promete «3,13 €/mes» ni «23,9 %».
Recalculé el ahorro desde el CSV del paquete
`herramientas\04-proyecto\paquete-P66\datos-ejemplo\precios-luz.csv` con la lectura correcta del
supuesto —trasladar el **20 % de la energía de las 4 horas más caras** (19–22) a las 4 más baratas
(12–15), no el 20 % del consumo diario total—:

- consumo plano 10 kWh/día → `kwh_hora = 10/24 ≈ 0,4167`, energía en las 4 caras ≈ 1,6667 kWh,
  a mover = 0,3333 kWh (0,0833 kWh por hora);
- ahorro ≈ **0,0174 €/día** (0,01740336), ≈ **0,52 €/mes** (0,5221 en 30 días), ≈ **3,98 %**.

Esos son los valores que la ficha de Analista describe (con «≈»), y son los que corregirá el
producto. El HTML los usa solo tras este recálculo; el paquete `paquete-P66` sigue con los valores
antiguos (fuera del alcance de esta maqueta).

## 3. Criterios medidos (BRIEF-COMUN)

Medidos con Playwright (Chromium headless desde `aprender\node_modules\playwright`) sobre el HTML
real, en 1280 y 390, claro y oscuro. Detalle completo en `herramientas\02-ruta\mediciones.json`.
Contrastes por luminancia relativa WCAG sobre colores computados (h1, bajada, navegación, marca,
texto siguiente, «porque», nivel, botón Continuar, pie, selector, título de salida, etiqueta
«Ver como», marca «Datos de ejemplo» y bloque «Antes de empezar»).

| Criterio | Umbral | Medido | Veredicto |
|---|---|---|---|
| Contraste de texto | ≥ 4,5:1 | Mínimo 5,46:1 en claro y 5,85:1 en oscuro; botón Continuar 5,86:1 (claro) y 8,20:1 (oscuro) | Cumple |
| Cajas de fondo blanco fijo en oscuro | 0 | 0 en oscuro; en claro hay 70–71 superficies `--fondo-panel` (el blanco del token) | Cumple |
| Cabecera una línea ≤ 64 px, sin mono | ≤ 64 px | 61 px en los cuatro casos; navegación en `--sans`, marca en `--serif` | Cumple |
| Foco: contorno sobre `<main>` | 0 | `outline-style: none` al enfocar `#principal` en los cuatro casos | Cumple |
| Foco: anillo en controles | visible | Tab real hasta «Con progreso»: anillo del token (2 px fondo + 4 px acento) en claro y oscuro | Cumple |
| Texto de interfaz limpio | 0 `§`, 0 cadenas con ≥ 2 `·` | 0 `§`; 0 cadenas con dos `·` | Cumple |
| Barra móvil | mismos 4 destinos, ≥ 44×44 px | Temario, Proyectos, Rutas (`aria-current`) y Progreso, 98×56 px a 390 px | Cumple |
| Desbordamiento horizontal | 0 px a 390 y 1280 | `scrollWidth == innerWidth` (390 y 1280) en claro y oscuro: desborde 0 px | Cumple |
| Tamaño y red | ≤ 250 KB, 0 de red | 47.716 bytes (46,6 KB); 0 referencias `http://`/`https://`; abre desde `file://` | Cumple |
| Selector con hash | recarga y atrás conservan la salida | Recarga con `?salida=ciencia-de-datos` abre esa salida; clic en IA escribe el hash; atrás vuelve | Cumple |
| Orden pedagógico | sin violaciones | 0 violaciones en tronco y ramas (`verificar-v2.py` sobre `conceptos`); externos enlazados | Cumple |

**Medidas específicas de la revisión (M-17, M-18, M-01, M-33):**

| Comprobación | Resultado |
|---|---|
| Acción «Empezar por Cómo estudiar esto» antes del mapa (visita nueva) | `#boton-continuar` en y = 517 (1280) y 740 (390); a 390 queda por encima de la barra fija (788) | 
| Visita nueva no preselecciona salida | título «Elige una salida», ningún botón `aria-pressed="true"`, detalle oculto, acción «Empezar por Cómo estudiar esto» |
| En móvil solo cuatro desplegables, una salida cada una | selector oculto a 390; 4 `<details>` con «Elegir esta salida» |
| «Elegir esta salida» muestra detalle y enfoca título | título = «Analista de datos», hash `?salida=analista-de-datos`, foco en `#titulo-salida` |
| Previsualizar no cambia la salida guardada | el «Ver como» fija la salida solo cuando el estado la lleva; el tronco ya visto no se pierde al cambiar |
| Sin párrafo del hash en pantalla | párrafo eliminado |
| «Antes de empezar» enlaza por id | bloque renderizado; contraste 5,7:1 (claro) / 5,85:1 (oscuro) |
| P66 sin cifras viejas y con las correctas | sin «3,13» ni «23,9»; describe el 20 % de las 4 horas y cifras 0,0174 / 0,52 / 3,98 |
| Demo reducida (M-33) y perfil único (M-10) | un control «Ver como» con los 7 estados, marca «Datos de ejemplo»; numerador/denominador/porcentaje/siguiente derivados y coincidentes con 01, 05 y 06 |

## 4. Lo que no pude resolver / dudas para David

- **IA sin transformers.** «Cómo funciona un LLM» da transformers y atención por sabidos (ahora
  enlazados desde «Antes de empezar»). Es una salida aplicada honesta, pero si David la quiere como
  salida de aprendizaje profundo hay que rehacer el tramo con esas fichas delante.
- **Analista y su proyecto de cierre.** P66 es el proyecto guiado real que mejor encaja. El
  supuesto correcto y sus cifras ya están en la ficha (M-01); falta corregir el paquete, el
  verificador y la rúbrica en 04, fuera del alcance de esta maqueta.
- **El botón de buscar es decorativo en la maqueta** (lleva su etiqueta accesible, pero no abre
  buscador): en el producto enlazará a `#/buscar`. Igual para los destinos de navegación y
  «Cómo se verifica», que apuntan a sus rutas sin existir aún como pantallas.
- **El interruptor de tema** alterna `data-tema` y guarda en `localStorage` con `try/catch`; si el
  navegador lo bloquea en `file://`, la página sigue con el tema del sistema. Decidir en integración
  si se comparte esa clave con el resto del portal (M-16, segunda pasada común).

## 5. Cambios de la revisión Astra (15 de diciembre de 2026)

Aplicados en esta maqueta, con su id:

- **M-17** (P1): «Empezar por Cómo estudiar esto»/«Continuar» y avance antes del mapa; en móvil solo
  cuatro desplegables con «Elegir esta salida» que muestra el detalle y enfoca el título; quitado el
  párrafo del hash; previsualizar no cambia la salida guardada.
- **M-18** (P1): introducción «Sigue el tronco y elige una salida…»; bloques «Antes de empezar» con
  enlaces por id a los requisitos externos, cruzados contra `F:\Proyectos\data-school\conceptos`.
- **M-01** (P0, en lo que afecta a 02): el cierre de Analista (P66) ya no promete «3,13 €/mes» ni
  «23,9 %»; describe el traslado del 20 % de la energía de las 4 horas más caras a las 4 más baratas
  con ahorro ≈ 0,0174 €/día, ≈ 0,52 €/mes, ≈ 3,98 %, recalculado desde el CSV de `paquete-P66`.
- **M-33** (P2): la demo se reduce a un control «Ver como» y una marca «Datos de ejemplo» junto al
  avance; sin «recorrido curado», «se recorta» ni «localStorage» en el texto principal.
- **M-10** (P0): una única secuencia por id y un único perfil de revisión. El «Ver como» (Visitante
  nuevo / Con progreso) pasa a un `<select>` con los siete estados de continuidad del perfil común
  (`herramientas/perfil/secuencia.json`, inlined como `<!--perfil:inicio-->…<!--perfil:fin-->`); la
  salida de cada estado se deriva (`window.derivarPerfil`), y los estados «Tronco + Ing. de datos (5)»
  → «Continuar con Contratos de datos» y «Analista completa» → proyecto P66 son coherentes con 01, 05
  y 06. Ver PERFIL-COMUN.md.
- **M-31** (P2): no aplica a 02 (no hay nombres de scripts ni notas de construcción en el texto de
  pantalla).
- **Editorial:** recorrido breve y cierres P66/P47/P37/P45 conservados; abrir el HTML sin parámetros
  no preselecciona Analista (visita nueva = ninguna salida elegida).

No aplicados aquí (segunda pasada común): M-07, M-15, M-16.

## 6. Fichas leídas

Las 464 fichas de `F:\Proyectos\data-school\conceptos` (título y `prerequisitos` de cada frontmatter,
leídos por `verificar-v2.py`), más el catálogo histórico para nivel, fase, tags y resumen. Índices
reales consultados: `web\datos\portal.js`, `web\datos\itinerarios.js` y `CIFRAS.md`. El recálculo de
P66 sale de `herramientas\04-proyecto\paquete-P66\datos-ejemplo\precios-luz.csv`. Ningún título,
nivel, proyecto ni cifra de la pantalla sale de otra parte.

Marco común aplicado (M-07, M-15, M-16): ver MARCO-COMUN.md.
