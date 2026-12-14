# 02-ruta — informe de la maqueta de Rutas (`#/rutas`)

Maqueta: `02-ruta.html` (un solo fichero, enlaza `tokens.css`, sin dependencias de red).
Capturas en `capturas\`: `02-ruta-1280-claro.png`, `02-ruta-1280-oscuro.png`, `02-ruta-390-claro.png`,
`02-ruta-390-oscuro.png` (viewport 1280×900 y 390×844, primeros 2000 px de alto, con la salida
«ingenieria-de-datos» elegida y el interruptor en «Con progreso» para que la captura enseñe el estado).
Scripts propios en `herramientas\02-ruta\`: `extraer-catalogo.py`, `buscar-candidatos.py`,
`buscar-proyectos.py`, `listar-proyectos.py`, `verificar-secuencias.py`, `verificar-v2.py`,
`comprobar-titulos.py`, `capturar-y-medir.cjs` y `mediciones.json` (salida completa de la medición).

## 1. Decisiones de diseño y por qué

- **La forma manda.** La pantalla se abre enseñando el dibujo antes que el texto: un tronco a la
  izquierda que se bifurca en cuatro ramas, con la rama elegida engrosada en su color. Quien llega
  entiende en tres segundos que hay un tramo común obligatorio y cuatro salidas. El SVG de escritorio
  usa solo tokens (`--azul`, `--ambar`, `--morado`, `--acento`, `--fondo-panel`, `--texto-suave`…),
  así que se lee igual de bien en claro y en oscuro sin una paleta paralela.
- **En móvil el esquema cambia de forma, no de contenido.** Por debajo de 640 px el SVG se oculta y
  aparece un esquema vertical: tarjeta del tronco y un `<details>` plegable por salida, con sus
  conceptos y un botón «Ver esta salida». Nada desborda: el selector pasa a una columna.
- **Un selector, un estado.** Los cuatro botones de salida escriben `#/rutas?salida=<slug>` en el
  hash. Al cargar la página se lee el hash, y `hashchange` atiende al botón atrás del navegador.
  Comprobado con Playwright: recarga con `ciencia-de-datos` abre en Ciencia de datos; clic en
  Ingeniería de IA cambia el hash; atrás vuelve a Ciencia de datos.
- **Solo se detalla la salida elegida.** Debajo del esquema van el tronco completo (14 pasos) y la
  ficha de la salida activa: para quién es, qué sabrás hacer, proyecto guiado de cierre real,
  conceptos clave, nota de «para quién no es» y su secuencia. Cambiar de salida no toca el tronco,
  que es el mensaje pedagógico central de la decisión D1 de David.
- **El estado de ejemplo es un interruptor honesto.** «Ver como: visitante nuevo / con progreso»
  mueve dos barras de avance por tramo (tronco y salida), marca con ✓ los pasos hechos en las
  secuencias y pone el botón «Continuar» en el siguiente concepto real (`#/c/<id>`). Todo va bajo
  una etiqueta visible «Datos de ejemplo» y un párrafo que dice que el avance es ficticio.
- **Sin tiempos estimados.** Las fichas no declaran duración (su índice en `portal.js` trae recuento
  de palabras, no minutos), así que no se inventa ninguno. Si David quiere tiempos, hay que
  derivarlos de un campo real o medirlos.
- **Nota de captura.** En las capturas la cabecera se fijó a `position: static` solo dentro de
  Playwright para que la captura de página completa no repita la banda fija a mitad del esquema.
  En el HTML real la cabecera es `sticky` y la barra móvil es fija, como en el resto de maquetas.

## 2. Cómo se eligió la secuencia (memoria de selección)

Método, en orden:

1. Extraje las **464 fichas** de `F:\Proyectos\ProyectoServidor\aprender\contenido\f00…f12\*.md`
   a un catálogo (`herramientas\02-ruta\catalogo.json`) con id, título, nivel, fase, rutas,
   prerrequisitos, tags y resumen de cada una. Conteo comprobado: 464 fichas (81 básicas,
   185 intermedias, 158 avanzadas, 40 expertas).
2. Busqué candidatas por tema (sql, pandas, pipeline, regresión, clasificación, validación, llm,
   rag, api, visualización, informe…) y contrasté los proyectos guiados reales del índice
   `web\datos\portal.js` (recursos `proj:P11…`, 63 con paquete verificable según CIFRAS) y los
   itinerarios de `web\datos\itinerarios.js`.
3. Monté cadenas candidata por salida y las verifiqué contra los prerrequisitos declarados en cada
   ficha (`verificar-v2.py`). Criterio aplicado: **ninguna ficha puede aparecer antes que otra
   ficha de la misma selección de la que depende**, y el tronco debía quedar cerrado (cada
   prerrequisito de un paso del tronco es un paso anterior del tronco). El resultado: tronco sin
   prerrequisitos externos; en las ramas, cero violaciones dentro de la secuencia (ver abajo los
   prerrequisitos externos que quedan fuera y se declaran en el informe, no se esconden).
4. Comprobación final automática (`comprobar-titulos.py`): los 47 pasos escritos en el HTML
   (46 conceptos únicos; «Calidad de datos» se repite a propósito en Analista e Ingeniería de datos)
   coinciden título a título y nivel a nivel con su ficha. Única diferencia: la ficha de
   `rag-arquitectura` titula con comillas simples incluidas («'RAG: arquitectura'»); en pantalla se
   muestra sin comillas decorativas. Los cuatro proyectos de cierre (P66, P47, P37, P45) existen en
   `portal.js` con esos códigos y títulos.

### Secuencias elegidas

**Tronco común (14, todos básicos y cerrados en prerrequisitos):**
Cómo estudiar esto · Entorno de Python · Tipos y estructuras de Python · Ficheros y codificaciones ·
NumPy: fundamentos · Pandas: fundamentos · Notación matemática · Axiomas de probabilidad ·
Medidas de centralidad · Medidas de dispersión · SQL: consultas y filtros · SQL: uniones ·
SQL: agregaciones y GROUP BY · Conjuntos de entrenamiento, validación y prueba.

Idea del orden: método, herramientas de trabajo (Python, ficheros, NumPy, Pandas), vocabulario
matemático y estadístico mínimo, SQL hasta agregar, y el corte entrenar/validar/probar como puerta
de salida del tronco. El SQL a fondo va en el tronco (no solo en Analista o Ingeniería de datos)
por la decisión D2 («SQL primero»): todas las salidas lo necesitan en la primera ola.

**Analista de datos (6):** SQL: subconsultas y CTE · Pandas: agrupaciones y uniones ·
Calidad de datos · Contar historias con datos · Visualización honesta · Escribir un informe técnico.
Cierre real: **P66 «La factura de la luz: dónde se va el dinero»** (pasar 60 días de precios horarios a una decisión, con agregación e informe).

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
Cierre real: **P45 «RAG sobre el propio temario»**. Nota: el orden embeddings → tokenización no es
capricho, es el que declara la ficha de tokenización (da los embeddings por prerrequisito).

### Prerrequisitos declarados que quedan FUERA de cada selección (honesto)

Las fichas declaran más prerrequisitos de los que una selección corta puede incluir. Ninguno de
estos está «saltado» en orden (no aparecen dos veces invertidos), pero quien entre en la rama los
encontrará ya pedidos por la ficha; van avisados en el «por qué» del paso cuando afecta a la lectura:

- Analista: «Contar historias con datos» pide «Métricas de clasificación» (está en Ciencia de datos).
- Ingeniería de datos: «Contratos de datos» pide «Calidad y acuerdos de nivel de servicio»;
  «OLTP frente a OLAP» y «ETL frente a ELT» piden «Ciclo de vida del dato»;
  «Orquestación y DAG» pide «Procesamiento por lotes y en flujo».
- Ciencia de datos: «Datos ausentes» pide «Población y muestra»; «Covarianza y correlación» pide
  «Valor esperado» y «Varianza y desviación»; «Validación cruzada» pide «Desbalanceo de clases» y
  «Compromiso sesgo-varianza»; «Flujos de aprendizaje automático…» pide «Escalado y transformación».
- Ingeniería de IA: «Vectores semánticos» pide producto punto, norma y distancias, PCA y
  codificación de categóricas; «Tokenización» pide procesamiento de texto clásico y limpieza con
  regex; «Cómo funciona un LLM» pide mecanismos de atención y transformers.

Si David quiere secuencias cerradas también en las ramas, el precio es alargarlas (la de IA,
con atención y transformers dentro, pasaría a ser de aprendizaje profundo y dejaría de ser una
salida aplicada). Lo dejo como decisión suya en el apartado 4.

## 3. Criterios medidos (BRIEF-COMUN)

Medidos con Playwright (Chromium headless desde `aprender\node_modules\playwright`) sobre el HTML
real, en 1280 y 390, claro y oscuro. Detalle completo en `herramientas\02-ruta\mediciones.json`.
Los contrastes se calculan por luminancia relativa WCAG sobre los colores computados de elementos
reales (h1, bajada, navegación, marca, textos de apoyo, «porque», insignia de nivel, botón
Continuar, selector, pie y título de salida).

| Criterio | Umbral | Medido | Veredicto |
|---|---|---|---|
| Contraste de texto | ≥ 4,5:1 | Mínimo 5,46:1 en claro (texto suave sobre fondo) y 5,85:1 en oscuro; el resto entre 5,70 y 16,07:1 (claro) y 6,36–13,88:1 (oscuro) | Cumple |
| Cajas de fondo blanco fijo en oscuro | 0 | 0 elementos con fondo `rgb(255,255,255)` en oscuro (en claro hay 65–66 superficies `--fondo-panel`, que es el blanco del token, no un blanco fijo) | Cumple |
| Cabecera una línea ≤ 64 px, sin mono | ≤ 64 px | 61 px de alto en los cuatro casos; navegación en `--sans` (computed `-apple-system, "Segoe UI", …`), marca en `--serif` | Cumple |
| Foco: contorno sobre `<main>` | 0 | `outline-style: none` al enfocar `#principal` en los cuatro casos | Cumple |
| Foco: anillo en controles | visible | Con foco de teclado real (Tab) hasta «Con progreso»: `box-shadow` de dos anillos del token (2 px fondo + 4 px acento) en claro y oscuro | Cumple |
| Texto de interfaz limpio | 0 `§`, 0 eyebrows, 0 cadenas con ≥ 2 `·` | 0 `§` en el texto renderizado; 0 cadenas con dos `·` (no se usa el carácter `·` en la interfaz); sin rótulos en mayúsculas pequeñas | Cumple |
| Barra móvil | mismos 4 destinos, ≥ 44×44 px | Temario, Proyectos, Rutas (con `aria-current`) y Progreso, 98×56 px cada uno a 390 px | Cumple |
| Desbordamiento horizontal | 0 px a 390 y 1280 | `scrollWidth == innerWidth` (390 y 1280) en claro y oscuro: desborde 0 px | Cumple |
| Tamaño y red | ≤ 250 KB, 0 dependencias de red | 43 978 bytes (42,9 KB); 0 referencias `http://` o `https://`; enlaza `tokens.css`; abre desde `file://` | Cumple |
| Selector con hash | recarga y atrás conservan la salida | Recarga con `?salida=ciencia-de-datos` abre esa salida; clic en IA escribe el hash; botón atrás vuelve a Ciencia de datos | Cumple |
| Orden pedagógico | sin violaciones en la selección | 0 violaciones dentro del tronco y de cada rama (script `verificar-v2.py`); prerrequisitos externos listados en el apartado 2 | Cumple, con la salvedad declarada |

## 4. Lo que no pude resolver / dudas para David

- **Prerrequisitos externos de las ramas** (apartado 2). La selección corta deja fuera fichas que
  algunas fichas piden antes. Opciones: aceptar el aviso en pantalla (como está), alargar cada rama
  hasta cerrarlas, o enlazar desde cada paso a «antes de esto, en el temario: X». Recomiendo la
  tercera si el producto final quiere cero sorpresas sin inflar la ruta.
- **IA sin transformers.** «Cómo funciona un LLM» da transformers y atención por sabidos. Es una
  salida aplicada honesta (así va declarada en su «para quién no es»), pero si David la quiere como
  salida de aprendizaje profundo, hay que rehacer el tramo con esas fichas delante.
- **Analista y su proyecto de cierre.** P66 (la factura de la luz) es el proyecto guiado real que
  mejor encaja con consultar, agregar e informar; no hay un Pxx de «informe de analista» puro con
  ese nombre. Si David prefiere otro cierre (por ejemplo P39/P67, embudos), es cambiar una línea de
  datos.
- **El botón de buscar es decorativo en la maqueta** (lleva su etiqueta accesible, pero no abre
  buscador): en el producto real enlazará a `#/buscar`. Igual para los destinos de navegación y
  «Cómo se verifica», que apuntan a sus rutas sin existir aún como pantallas.
- **El interruptor de tema** alterna `data-tema` y guarda la elección en `localStorage` con guarda
  try/catch; si el navegador lo bloquea en `file://`, la página sigue funcionando con el tema del
  sistema. Decidir en integración si conviene compartir esa clave con el resto del portal.

## 5. Fichas leídas

Las 464 del catálogo (título, nivel, prerrequisitos, resumen y tags de cada una), con lectura
completa de las cabeceras de las 46 usadas en las secuencias y revisión de resúmenes de las
candidatas descartadas por tema. Índices reales consultados: `web\datos\portal.js` (conceptos,
niveles, proyectos P11… y datasets asociados), `web\datos\itinerarios.js` (14 itinerarios y sus
entregables) y `CIFRAS.md` (464 conceptos, 63 proyectos con paquete verificable, 13 fases).
Ningún título, nivel, proyecto ni cifra de la pantalla sale de otra parte.
