# Revisión sénior y plan de rehacer — Data School

- **Fecha de auditoría:** 2026-12-14
- **Alcance inspeccionado (solo lectura):**
  - Sitio publicado en producción: `https://erdeivih.github.io/data-school-site/` (18 rutas y 7 casos HTML medidos en Edge/Chromium headless a **1280×900** y **390×844**, tema claro y oscuro)
  - Portfolio publicado y código fuente: `https://erdeivih.github.io/`, `https://erdeivih.github.io/proyectos/opofuente/`, `https://erdeivih.github.io/proyectos/data-school/`, `F:\Proyectos\portfolio\web\src\content\projects\data-school\`, `F:\Proyectos\portfolio\web\src\content\datos\data-school-01..03\`, `F:\Proyectos\portfolio\web\src\data\enMarcha.ts`
  - Código fuente de **Muestra** (aplicación que genera y publica Data School): `F:\Proyectos\ProyectoServidor\aprender\` (`sitio/`, `generar.mjs`, `contenido/`, `itinerarios.json`, `scripts/`, `plataforma/legal/`) y artefacto desplegado `ErDeivih/data-school-site`
  - Archivo y catálogo canónico: `F:\Proyectos\data-school\` (`README.md`, `ESPECIFICACION.md`, `BACKLOG.md`, `DECISIONES.md`, `designs/`, `conceptos/`, `datasets/`, `fuentes/`, `proyectos/`)
  - Criterios de interfaz aplicados: `F:\Inforepositorios\indice\GUIA-UI.md` y `F:\Inforepositorios\indice\RECETAS-UI.md`
- **Evidencia gráfica:** 38 capturas en [`capturas/`](capturas/) (1280 px, 390 px, página completa y modo oscuro).

---

## 1. Veredicto honesto

**Resumen ejecutivo:** Data School tiene **un contenido técnico y una disciplina de verificación muy por encima de la media de un proyecto personal** (459 fichas en producción —464 en el archivo— con código Python/SQL ejecutado y salidas reales, 63 paquetes ZIP descargables con verificador propio, 32 fuentes auditadas con licencia explícita, 23 datasets sintéticos CC0-1.0 y casos de datos reales con análisis honesto de límites). **Sin embargo, el producto web publicado hoy NO transmite ese nivel a un reclutador técnico**: se ve y se comporta como una wiki estática parcheada encima de un monolito heredado, con fallos visibles en la primera pantalla, modo oscuro roto en componentes clave, incoherencias graves entre el portfolio y el portal, y **cero ejecución interactiva en el navegador**.

Si OpoFuente (véase [`14-portfolio-opofuente-1280.png`](capturas/14-portfolio-opofuente-1280.png) y `opofuente/evidencia.mdx`) fija el listón del portfolio de David en **«producto real con rigor medible, UX limpia de aplicación y análisis honesto de sus propios cuellos de botella»**, Data School hoy está **dos peldaños por debajo** en presentación, arquitectura frontend, coherencia de datos y evidencia pública.

### Qué está genuinamente bien (conservar y potenciar)

1. **Sustancia técnica y honestidad intelectual:** Las fichas de conceptos (p. ej., `calidad-de-datos.md`, `como-funciona-un-llm.md`) explican por qué fallan las cosas en producción, no definiciones de diccionario; y los análisis reales (PVPC, F1, fútbol CyL) incluyen sección explícita de *«Qué no puedo afirmar»* e intervalos por bootstrap de bloques/carreras.
2. **Regla de verificación de código y licencias:** 454 de 459 conceptos en `aprender/contenido/` llevan bloques verificables ejecutados con evidencia en `.verificacion/`, los 63 paquetes ZIP existen tanto en local como en `ErDeivih/data-school-site/paquetes/` (63/63) y las 32 fuentes externas documentan licencia y estado real (descartando incluso *Papers with Code* por caída 302).
3. **Estabilidad básica de carga:** En la auditoría real en producción se registraron **0 errores de consola**, **0 errores de JS no capturados**, **0 peticiones HTTP 4xx/5xx**, **0 imágenes rotas** y **0 px de desbordamiento horizontal (`overflowX = 0`)** en las 18 rutas a 1280 y 390 px.
4. **Resistencia al «slop» comercial:** Sin promesas vacías de empleo, sin fotos de stock, sin humo de certificados falsos y con un enfoque transparente de almacenamiento local sin cuentas fingidas.

### Qué NO está al nivel (y por qué frena a un reclutador técnico)

1. **Aspecto de wiki/prototipo, no de plataforma moderna de datos:**
   - Mezcla incoherente de **tres tipografías en la UI**: serif en titulares, sans en cuerpo y **monoespaciada (`Cascadia Mono`/`Consolas`) en toda la barra de navegación, notas, contadores, botones secundarios (`Tu cuaderno`) y metadatos** ([`01-portada-1280.png`](capturas/01-portada-1280.png)).
   - El logotipo `DS Data School` **se parte en dos líneas** en la cabecera de escritorio a 1280 px (`DS Data` / `School`).
   - El adorno `§` verde sigue delante de casi todos los `h2` (`§ Por dónde entrar`, `§ Cómo funciona`, `§ Básico`, `§ 1 · El encargo`, `§ Fecha del examen`) pese a que la revisión interna de noviembre lo declaró «signo de interfaz generada por IA».
   - **Borde verde permanente alrededor de todo `<main>`** al navegar a cualquier ruta hash ([`02-temario-1280.png`](capturas/02-temario-1280.png), [`03-proyectos-1280.png`](capturas/03-proyectos-1280.png), [`04-proyecto-p20-1280.png`](capturas/04-proyecto-p20-1280.png), [`20-proyectos-oscuro-1280.png`](capturas/20-proyectos-oscuro-1280.png)): el router hace `main.focus()` y dispara `:where(..., [tabindex]):focus-visible`, dibujando un recuadro verde grueso alrededor de toda la pantalla.
2. **Modo oscuro literalmente roto (texto invisible):**
   - En la portada ([`19-portada-oscuro-1280.png`](capturas/19-portada-oscuro-1280.png)), las tres tarjetas de *«Cómo funciona»* (`1 Aprende`, `2 Practica`, `3 Demuestra`) pintan fondo blanco fijo (`rgb(255, 255, 255)`) con texto claro (`rgb(230, 227, 221)`): **contraste ~1,25:1, ilegible**.
   - Exactamente el mismo fallo ocurre en los nodos del diagrama en estrella de P20 (`.bi-nodo.bi-dim`, `.bi-nodo.bi-hecho`): `rgb(255, 255, 255)` de fondo con `rgb(230, 227, 221)` de texto.
   - En `#/proyectos` modo oscuro ([`20-proyectos-oscuro-1280.png`](capturas/20-proyectos-oscuro-1280.png)), la píldora activa `Todos (63)` usa texto blanco sobre verde menta (`#57c39b`): **contraste ~2,2:1 (suspende WCAG AA 4,5:1)**.
   - Los 7 casos HTML (`casos/*.html`) ignoran el modo oscuro por completo.
3. **Cero interactividad real de código en el navegador:**
   - La portada promete *«Aprende datos e IA con el código a la vista»*, pero sobre el pliegue no hay ni una línea de código ni un gráfico real, y para ejecutar un solo `SELECT` o `df.groupby()` el alumno tiene que descargar un ZIP y montar Python en local. Frente a Kaggle Learn, DataCamp, Dataquest o Mode SQL Tutorial (todos con ejecución directa en navegador), esto rebaja la percepción a «apuntes estáticos».
4. **Pedagogía de itinerarios rota por ordenación mecánica:**
   - `F:\Proyectos\ProyectoServidor\aprender\itinerarios.json` se generó automáticamente por orden topológico + desempate alfabético. Resultado real en `core-entrada` (*«Fundamentos para empezar de cero»*): el tema nº 2 es `busqueda-binaria`, el nº 4 es `train-val-test` (antes de `entorno-python` y `notacion-matematica`), el nº 8 es `mapa-del-portal` y el nº 13 es `matriz-de-confusion` (antes de `medidas-de-centralidad`). En `de-entrada` aparecen `tick-data-y-ohlcv`, `ab-testing`, `coste-y-latencia` y `entrevistas-de-datos` antes de `tipos-y-estructuras-python` y `ficheros-y-encoding`.
   - La ruta **AI Engineer** prometida en `ESPECIFICACION.md` ni siquiera existe en `#/rutas` (solo hay Analista, Científico e Ingeniero).
   - En `#/progreso` ([`08-progreso-1280.png`](capturas/08-progreso-1280.png)), el primer bloque de la pantalla es **«Fecha del examen (opcional)»** —una fuga evidente de la lógica de estudio para oposiciones (OpoFuente)— seguido de un `<input type="date">` sin estilo y jerga críptica (*«cuando respondas con la seguridad encendida»*).
5. **Deuda técnica severa y «cerebro partido» entre 4 repositorios:**
   - `sitio/app.js` mide **885 KB (~11.500 líneas)** en un único fichero; `sitio/estilo.css` mide **179 KB (3.306 líneas)**; el paquete inicial `assets/paquete.js` pesa **1,86 MB sin comprimir (509,6 KB en red)** y tarda **4,38 s** hasta `networkidle` en primera carga; `datos/busqueda.js` pesa **1,99 MB**; `todo.html` pesa **9,87 MB**; y la raíz de `F:\Proyectos\ProyectoServidor\aprender\` acumula **718 scripts temporales `_*.mjs`/`_*.py`**.
   - Cuatro fuentes de verdad desincronizadas: `F:\Proyectos\data-school` (464 conceptos, 14 CSV, paleta azul `#1D4ED8` en `tokens.json`), `F:\Proyectos\ProyectoServidor\aprender` (459 conceptos, 23 datasets, paleta verde `#1f6f54` en `estilo.css`), `ErDeivih/data-school-site` (descripción de GitHub dice *«55 proyectos y 45 paquetes»* aunque sirve 63 ZIPs) y `F:\Proyectos\portfolio` (color `#1d6fa3`, dice *«10 datasets sintéticos»* y *«no los genero yo»* en la misma ficha, y muestra capturas de una versión obsoleta del sitio).

---

## 2. Evaluación crítica por dimensiones

### 2.1 Estructura y navegación
- **Mapa de navegación roto entre escritorio y móvil:** En escritorio la cabecera tiene 5 enlaces (`Temario`, `Proyectos`, `Rutas`, `Mi progreso`, `Glosario`) + `Tu cuaderno`. En móvil ([`01-portada-390.png`](capturas/01-portada-390.png)) la barra fija inferior ofrece `§ Plan · ◈ Repaso · ▤ Progreso · ⌕ Buscar`: ni *Proyectos*, ni *Rutas*, ni *Temario* están ahí, usa el nombre antiguo `Plan` y duplica `Buscar` cuando el buscador ya está fijo en la cabecera superior.
- **Barra lateral esquizofrénica:** En `#/`, `#/temario` y `#/proyectos` no aparece la barra lateral izquierda de 13 fases; sin embargo, al abrir un proyecto (`#/proyectos/P20`), `#/rutas`, `#/empezar`, `#/datasets`, `#/progreso` o `#/glosario` aparece de golpe el árbol completo de 13 fases de conceptos a la izquierda ([`04-proyecto-p20-1280.png`](capturas/04-proyecto-p20-1280.png), [`07-datasets-1280.png`](capturas/07-datasets-1280.png)). Justo donde sí tendría sentido (temario) no está, y donde estorba (ficha de proyecto o progreso) ocupa 330 px.
- **Casos desconectados de la app:** Los 7 archivos de `casos/*.html` son páginas sueltas sin cabecera ni enlace de vuelta a Data School; `#/casos` devuelve **404** (*«Esa dirección no lleva a ninguna parte»*); mientras `#/caso/finanzas` duplica la historia de la luz dentro de la SPA con otro título y otras cifras.
- **Búsqueda fragmentada en 4 interfaces:** Buscador en cabecera (al pulsar `Enter` tras escribir `sql`, salta directamente a `#/c/sql-agregaciones-y-group-by` en lugar de abrir resultados globales), `#/buscar` (que se titula **«Biblioteca»** en vez de «Buscar»), un `<input>` crudo en `#/datasets` y otro filtro en `#/glosario`.

### 2.2 Diseño visual, layouts y cumplimiento de `GUIA-UI.md` / `RECETAS-UI.md`
- **Incumplimientos directos de `GUIA-UI.md`:**
  - *Regla 1 (texto que explica la interfaz + puntos concatenados):* «Tres niveles, del primero al último; el temario completo está en Temario», «El repaso usa tus fallos guardados en este navegador; la prueba corta, las preguntas de cada ficha», «81 temas · Empezar →», «python · pandas · matplotlib», «intermedio · 8 KB», «28 pasos en total · 3 itinerarios · ~239 h si se hicieran todos».
  - *Regla 2 (eyebrows / texto gratuito):* `Itinerarios por rol` encima del H1 en `#/rutas` ([`05-rutas-1280.png`](capturas/05-rutas-1280.png)), `PREGUNTAS EN REPASO` en mayúsculas en `#/progreso`, etiquetas verdes sobre cada tarjeta en `#/proyectos` y `#/empezar`, ornamento `§` en prácticamente todos los `h2`.
  - *Regla 3 (primero el sistema):* Tres sistemas de color incompatibles (`tokens.json` azul `#1D4ED8`, `estilo.css` verde `#1f6f54`, `casos/*.html` `#2e6b4f` + barras azules en `airbnb-madrid.html`, portfolio `#1d6fa3`). Reglas CSS hardcoded que rompen dark mode (`background: #fff`).
  - *Checklist §7:* Inputs sin estilizar en `#/datasets` y `#/progreso`, botones con subrayado de enlace (`Empezar aquí`), falta de estado `:active` consistente y sin verificación visual real en modo oscuro.
- **Incumplimientos de `RECETAS-UI.md`:**
  - *Familia D (Catálogo):* En `#/proyectos`, la frase *«Colecciones seleccionadas; un proyecto puede aparecer en varias.»* va en línea con las píldoras y descuadra las filas; los filtros avanzados quedan escondidos en un `<details>`; y no hay miniaturas visuales del resultado (solo el texto monoespaciado `Resultado: panel`).
  - *Familia F (Documentación):* Falta barra de versión/actualización por ficha, la navegación anterior/siguiente usa un `<h2>` para el título de la siguiente lección (rompe el árbol de encabezados), y en `#/temario` el contrato de `ESPECIFICACION.md` exigía 3 columnas a 1280 px pero se pinta 1 sola columna estrecha centrada con enormes márgenes vacíos ([`02-temario-1280.png`](capturas/02-temario-1280.png)).
  - *Familia I (Informe/Casos):* Los 3 casos principales muestran rejilla de **4 KPIs en 3 columnas (3 arriba + 1 tarjeta huérfana abajo)** ([`10-caso-finanzas-1280.png`](capturas/10-caso-finanzas-1280.png), [`11-caso-f1-1280.png`](capturas/11-caso-f1-1280.png), [`12-caso-airbnb-1280.png`](capturas/12-caso-airbnb-1280.png)), mapas de calor sin leyenda de color (PVPC y Airbnb Madrid) y gráfica de líneas del PVPC sin eje Y.

### 2.3 UI/UX móvil (390×844)
- Aunque no hay desbordamiento horizontal (`overflowX = 0`), la experiencia móvil sufre en densidad y coherencia:
  - La cabecera ocupa **101 px** arriba y la barra inferior otros ~56 px, dejando ~687 px útiles; en `#/proyectos` ([`03-proyectos-390.png`](capturas/03-proyectos-390.png)), las 7 píldoras de colecciones + el desplegable de filtros consumen casi toda la primera pantalla y solo asoma la mitad de la primera tarjeta.
  - Una lección básica (`#/c/como-estudiar`) mide **11.065 px** de alto a 390 px (~13 pantallas completas) sin división en micro-pasos ni colapso progresivo.
  - En `casos/finanzas.html` (líneas 53 y 155), el CSS móvil apila las tablas con `td::before { content: attr(data-label); }`, pero **las celdas `<td>` no tienen atributo `data-label`**, dejando encabezados en blanco en móvil.
  - En `#/proyectos` a 390 px, la auditoría detectó **16 objetivos interactivos <40 px** (10 en navegación/cabecera/pie).

### 2.4 Forma de enseñar, pedagogía de conceptos, proyectos y datasets
- **Orden y prerrequisitos:** `itinerarios.json` tiene secuencias imposibles para un estudiante (ver §1). Además, existen **dos sistemas de rutas inconexos**: `itinerarios.json` (`core`, `de`, `ds`, `quant`, `alg`) frente a los 3 itinerarios de `#/rutas` (Analista, Científico, Ingeniero, 28 pasos, ~239 h) y el `RUTAS-ML-ENGINEER.md` del archivo.
- **Calidad pedagógica de conceptos:** La prosa explicativa y los ejemplos numéricos son muy buenos (claros, sin relleno académico), y los 459 conceptos incluyen sección *«Comprueba que lo sabes»* con preguntas tipo test interactivas. Sin embargo:
  - **Fallo matemático grave detectado en `conceptos/f06/calibracion.md:27`:** escribe `p · 200 > (1 − p) · 2.000, es decir, cuando p < 0,909`. Hay doble error: (a) resolviendo esa desigualdad sale `p > 0,909`, no `<`; (b) el párrafo anterior definió `p` como probabilidad de *impago*, con lo que la desigualdad real es `(1 − p) · 200 > p · 2.000 ⇒ p < 0,091` (9,1 %).
  - **5 conceptos sin código verificable** pese a la afirmación «459 fichas con código ejecutado»: `f00/fuentes-y-canales.md`, `f00/rutas-de-aprendizaje.md`, `f03/terminal-y-shell.md`, `f04/iam-y-permisos-cloud.md`, `f12/certificaciones-de-datos.md`.
  - **Falta práctica activa de escritura de código:** las preguntas son solo de opción múltiple/autoevaluación (`Bien / Regular / Mal`); el alumno lee código ya escrito, pero nunca escribe ni corrige una consulta SQL o transformación pandas en la plataforma.
- **Proyectos guiados y laboratorios:** Los 63 proyectos con rúbrica, entrega de referencia, entrega errónea explicada y ZIP verificable son el mayor activo de Data School. Pero en la UI:
  - P20 **vuelve a duplicar la pregunta** arriba (`La pregunta:` y 60 px debajo `Pregunta de negocio`, [`04-proyecto-p20-1280.png`](capturas/04-proyecto-p20-1280.png)).
  - En `#/proyectos`, la tarjeta dice `Resultado: panel` sin enseñar una miniatura del resultado.
  - En `#/laboratorios`, el laboratorio 1 tiene la falta de ortografía **`L01 · Unidades y ingresos`** (`sitio/laboratorios.js:94`) y expone códigos internos `L01..L08`.
- **Datasets:** El portal sirve **23 conjuntos CC0-1.0**, pero el archivo `F:\Proyectos\data-school\datasets\` mantiene dos manifiestos separados (10 + 4 = 14) y el portfolio aún habla de 10; cada tarjeta muestra **`sintetico`** sin tilde; y no permiten previsualizar las primeras filas ni abrir una consulta SQL inmediata.

### 2.5 Accesibilidad y rendimiento (medidos en producción)
- **Rendimiento (carga inicial fría a 1280 px sobre `https://erdeivih.github.io/data-school-site/`):**
  - Tiempo hasta `networkidle`: **4.377 ms** (4,38 s).
  - Transferencia inicial: **690,6 KB** en 10 peticiones, dominada por `assets/paquete.js` (**509,6 KB en red / 1.855,4 KB sin comprimir**).
  - Carga innecesaria en portada (`#/`): descarga `datos/fase-f00.js` (65,3 KB), `datos/offline.js` (43,0 KB), `datos/datasets.json` (5,2 KB) y `datos/datasets/ventas-mensuales.csv` (1,6 KB) aunque ninguno se renderiza en la portada.
  - Artefacto total `web/`: **50,18 MB** (`todo.html` = 9,87 MB, `datos/busqueda.js` = 1,99 MB, 13 `fase-*.js` entre 644 KB y 1,57 MB).
- **Accesibilidad:**
  - Positivo: `<html lang="es">`, 1 solo `<h1>` por vista, 0 saltos de nivel en portada/proyectos/temario, skip link `.saltar`.
  - Fallos graves: contraste **~1,25:1** en tarjetas de portada y nodos de P20 en modo oscuro; contraste **~2,2:1** en píldora activa de `#/proyectos` en modo oscuro; `<h2>` usado erróneamente para el enlace «siguiente concepto» en lecciones; controles ocultos/anidados en `<details>` reportados con dimensiones anómalas; botón `Empezar aquí` subrayado y falta de foco limpio en navegación (recuadro verde de `<main>`).

### 2.6 Qué haría que un reclutador técnico dijera «esto está a otro nivel»
Un reclutador sénior (Data/ML/Platform Engineering) no evalúa cuántas fichas de texto has escrito: evalúa **si sabes diseñar sistemas de datos reales, interfaces serias y pruebas reproducibles**. Tres saltos convierten Data School en un proyecto bandera a la altura de OpoFuente:
1. **Ejecución real en navegador (cero fricción):** Un *SQL Sandbox* con **DuckDB-WASM** (o `sql.js`) precargado con los 23 datasets CC0 y un *Python Sandbox* diferido con **Pyodide** en lecciones clave y laboratorios, con botón `Ejecutar` + `Comprobar ejercicio` automático (como Kaggle Learn / Mode, pero 100 % estático en GitHub Pages, sin backend).
2. **Casos reales con rigor visual de publicación técnica:** Unificar los 7 casos (`pvpc-luz`, `f1`, `futbol`, `airbnb-madrid`, `taxis-nyc`, `undercuts`, `clasificacion-simulada`) bajo un layout editorial impecable (modo oscuro, leyendas, ejes, cifras 100 % reconciliadas con el portfolio, código desplegable y enlace directo al proyecto/dataset).
3. **Pestaña `evidencia.mdx` en el portfolio al nivel de OpoFuente:** Sustituir las viñetas genéricas actuales por un corte fechado con métricas medidas reales (cobertura verificada de código ejecutado, auditoría de los 63 verificadores ZIP, rendimiento antes/después en KB y ms, accesibilidad claro/oscuro, y límites honestos de los datasets sintéticos frente a reales).

---

## 3. Comparativa con 4 plataformas reales de aprendizaje de datos

| Dimensión | **Kaggle Learn** | **DataCamp** | **Dataquest** | **Mode SQL Tutorial** | **Data School (hoy)** | **Qué adoptar (sin copiar)** |
|---|---|---|---|---|---|---|
| **Modelo de currículo** | Micro-cursos de 3–5 h enfocados en habilidades concretas (Python, Pandas, SQL, ML, GenAI) con orden recomendado lineal. | *Career Tracks* (40–90 h por rol) y *Skill Tracks* con barra de progreso, hitos y *Skill Assessments* de nivel. | *Career Paths* secuenciados sin saltos ni fatiga de decisión; aprendizaje contextual por problema real. | 4 bloques progresivos claros: Basic → Intermediate → Advanced → SQL Analytics Training (casos de negocio). | 13 fases (459 temas) + `itinerarios.json` auto-ordenado (roto) + 3 rutas en `#/rutas` (sin AI Engineer). | **Tronco común + 4 salidas curadas a mano** (Analista, DE, DS, AI Engineer) con micro-módulos de 2–4 h y prerequisitos reales. |
| **Práctica e interactividad** | Cuadernos en la nube (cero instalación) con función `check()` automática y pistas paso a paso. | IDE dividido en navegador (instrucción izq. + código/consola der.) con tests ocultos y feedback inmediato. | 100 % navegador (sin vídeo): 5–10 min de texto + reto de código inmediato sobre CSV/SQL reales. | Editor SQL en navegador en pantalla dividida sobre bases reales (Crunchbase, eventos web). | **Solo lectura + quiz tipo test**; para correr código exige bajar ZIP e instalar Python local. | **SQL Sandbox (DuckDB-WASM) + Python Sandbox (Pyodide diferido)** en navegador con `Comprobar` automático en laboratorios y lecciones clave. |
| **Proyectos y portfolio** | Ejercicios en cuadernos sobre datasets reales y competiciones compartibles. | Proyectos guiados en *DataLab* con datasets sucios reales exportables a portfolio. | *Guided Projects* al final de cada módulo con scaffolding, benchmarks y publicación en GitHub. | Casos analíticos de negocio (churn, retención, embudos) resolviendo preguntas abiertas en SQL. | **Punto fuerte:** 63 proyectos con rúbrica, entrega errónea y ZIP verificable + 7 casos reales, pero mal enlazados y sin miniaturas. | Enseñar **miniatura real del entregable** en cada tarjeta, conectar casos reales ↔ proyectos ↔ datasets y ofrecer «Abrir datos en SQL». |
| **UX y claridad (primeros 5 s)** | Catálogo limpio de cursos con duración, progreso y botón directo al cuaderno. | Diseño «clarity-first»: en 3–5 s sabes qué hacer después; barra de progreso y retomar sesión. | Interfaz enfocada sin ruido: lección actual + consola; sin menús redundantes. | Índice lateral estable + contenido limpio + botón directo para practicar en el editor. | Portada sin código/datos a la vista, 3 bloques de 3 columnas repetidos, monospace en nav, dark mode roto, foco verde en `<main>`. | **Hero con demo visual/código real**, navegación única sans-serif en escritorio y móvil, y botón «Continuar donde lo dejaste». |

**Fuentes web consultadas (2026-12-14):**
- Kaggle Learn: [`kaggle.com/learn`](https://www.kaggle.com/learn) (estructura de micro-cursos de 3–5 h, cuadernos interactivos con `check()` y certificados gratuitos).
- DataCamp: [`datacamp.com`](https://www.datacamp.com/) (Career/Skill Tracks, IDE interactivo en navegador, DataLab Projects, Skill Assessments y principios de baja carga cognitiva).
- Dataquest: [`dataquest.io`](https://www.dataquest.io/) (pedagogía *learn by doing* sin vídeo, entorno Python/SQL en navegador sobre datos reales y *Guided Projects*).
- Mode SQL Tutorial: [`mode.com/sql-tutorial`](https://mode.com/sql-tutorial/) (progresión Basic/Intermediate/Advanced/Analytics Training y editor SQL en pantalla dividida).

---

## 4. Catálogo de fallos concretos detectados (verificados)

| # | Severidad | Dónde (fichero / URL / línea) | Fallo verificado |
|---|---|---|---|
| **B-01** | Crítico | `portfolio/web/src/data/enMarcha.ts:18`, `portfolio/.../datos/data-school-01/index.mdx:17`, `aprender/sitio/casos/finanzas.html`, `aprender/sitio/app.js:3593,10061,11432` | **Hallazgo conocido confirmado y ampliado:** la tarjeta «Datos · finanzas» apunta a un análisis de la luz (PVPC), el fichero se sigue llamando `casos/finanzas.html` y además existe una ruta SPA duplicada `#/caso/finanzas` con migas `Finanzas` y H1 `La factura de la luz`. |
| **B-02** | Crítico | `portfolio/.../datos/data-school-01/index.mdx:8,34-35,53` vs `casos/finanzas.html:92-93,120,123` | **Discrepancia científica de cifras en PVPC:** el portfolio afirma **2.183** horas (descartando la hora del 1 de abril) y media **112,17 €/MWh**; `casos/finanzas.html` incluye esa hora, publica **2.184** horas, media **112,14 €/MWh** y en la tarjeta KPI pone **112,1 €**. |
| **B-03** | Crítico | `portfolio/.../datos/data-school-02/index.mdx:8,29-30` vs `casos/f1.html` ([`11-caso-f1-1280.png`](capturas/11-caso-f1-1280.png)) | **Discrepancia de muestra y análisis en F1:** el portfolio analiza *movimiento de posiciones parrilla→meta (51,2 % abandonos)* sobre **25.958** salidas, pero su `casoUrl` enlaza a `casos/f1.html`, que analiza *probabilidad de podio (log loss 0,2489)* sobre **25.997** filas. Son dos estudios distintos enlazados como si fueran el mismo. |
| **B-04** | Crítico | `data-school-site/` modo oscuro ([`19-portada-oscuro-1280.png`](capturas/19-portada-oscuro-1280.png), `P20`, [`20-proyectos-oscuro-1280.png`](capturas/20-proyectos-oscuro-1280.png)) | **Modo oscuro roto:** las 3 tarjetas `<li>` de *«Cómo funciona»* y los 3 nodos `.bi-nodo` de P20 pintan `rgb(255,255,255)` de fondo con texto `rgb(230,227,221)` (contraste ~1,25:1, ilegible). En `#/proyectos`, la píldora activa `Todos (63)` tiene contraste ~2,2:1 en oscuro. |
| **B-05** | Crítico | `data-school/conceptos/f06/calibracion.md:27` (y espejo en `aprender/contenido/f06/calibracion.md`) | **Error matemático en concepto clave de ML:** escribe `p · 200 > (1 − p) · 2.000, es decir, cuando p < 0,909`. Resolviendo esa expresión resulta `p > 0,909`, y como el párrafo previo define `p` como probabilidad de *impago*, la fórmula correcta es `(1 − p) · 200 > p · 2.000 ⇒ p < 0,091`. |
| **B-06** | Crítico | `aprender/itinerarios.json:10-25,60-75` | **Itinerarios pedagógicamente rotos:** `core-entrada` pone `busqueda-binaria` (#2), `train-val-test` (#4) y `matriz-de-confusion` (#13) antes de `entorno-python` y `medidas-de-centralidad`; `de-entrada` mete `tick-data-y-ohlcv`, `ab-testing` y `entrevistas-de-datos` antes de `tipos-y-estructuras-python`. |
| **B-07** | Alto | Todas las vistas hash ([`02-temario-1280.png`](capturas/02-temario-1280.png), [`03-proyectos-1280.png`](capturas/03-proyectos-1280.png), [`04-proyecto-p20-1280.png`](capturas/04-proyecto-p20-1280.png)) | **Recuadro verde gigante alrededor de `<main>`:** el foco programático al cambiar de ruta activa `:focus-visible` en el contenedor principal y pinta un marco verde alrededor de toda la página. |
| **B-08** | Alto | `portfolio/.../projects/data-school/index.mdx:57,71` y `index.en.mdx:12-13,34-40` ([`15-portfolio-dataschool-1280.png`](capturas/15-portfolio-dataschool-1280.png)) | **Cuatro fallos en la ficha del portfolio:** (1) autocontradicción en 14 líneas (*«no los genero yo»* vs *«10 datasets sintéticos propios»*); (2) captura hero obsoleta de una versión vieja del portal, distinta a las 3 capturas móviles de debajo; (3) `index.en.mdx` tiene `imageAlt` viejo sobre «GDP-per-capita» y `alt` en español; (4) `claveEn` en `data-school-01` usa comas decimales españolas en texto inglés y `data-school-02`/`03` tienen `concepts: []`. |
| **B-09** | Alto | `#/progreso` ([`08-progreso-1280.png`](capturas/08-progreso-1280.png)) | **Fuga de OpoFuente:** la pantalla de progreso abre con *«Fecha del examen (opcional)»* (Data School no tiene examen), un `<input type="date">` sin estilo pegado al texto y la frase críptica *«con la seguridad encendida»*. |
| **B-10** | Alto | `#/datasets` ([`07-datasets-1280.png`](capturas/07-datasets-1280.png)) | **Buscador roto visualmente y errata repetida 23 veces:** `<input>` nativo sin estilo que recorta su propio placeholder (`título, descripción o columi`), y etiqueta `sintetico · CC0-1.0` sin tilde en los 23 conjuntos. |
| **B-11** | Alto | `#/rutas` ([`05-rutas-1280.png`](capturas/05-rutas-1280.png)) | **Tres fallos en Rutas:** (1) metadatos renderizados como lista numerada `1 10 paquetes / 2 69 h estimadas / 3 el orden…`; (2) botón primario filtra meta-lenguaje de portfolio (*«Ruta BI y analítica de negocio · 2 h para un reclutador»*); (3) falta la ruta **AI Engineer** prometida en `ESPECIFICACION.md`. |
| **B-12** | Alto | `#/proyectos/P20` ([`04-proyecto-p20-1280.png`](capturas/04-proyecto-p20-1280.png)) | **Pregunta duplicada al principio de la ficha:** `La pregunta:` y justo debajo `Pregunta de negocio` formulan dos veces el mismo caso; además reaparece el árbol lateral de 13 fases de conceptos en una vista de proyecto. |
| **B-13** | Alto | `aprender/sitio/app.js` (885 KB), `web/assets/paquete.js` (1,86 MB / 509,6 KB wire), `web/datos/busqueda.js` (1,99 MB), `web/todo.html` (9,87 MB) | **Peso excesivo y carga prematura:** 690,6 KB y **4,38 s** en carga inicial de portada descargando `fase-f00.js`, `offline.js` y `ventas-mensuales.csv` sin mostrarlos. |
| **B-14** | Alto | `aprender/sitio/casos/*.html` ([`10-caso-finanzas-1280.png`](capturas/10-caso-finanzas-1280.png), [`11-caso-f1-1280.png`](capturas/11-caso-f1-1280.png), [`12-caso-airbnb-1280.png`](capturas/12-caso-airbnb-1280.png)) | **Casos sin navegación, sin leyenda, sin eje Y y con huérfanos:** 4 KPIs en grid de 3 columnas (1 huérfano), sin enlace de retorno al portal, 2 bloques `<style>` contradictorios en `finanzas.html`, tablas móviles sin `data-label`, mapas de calor sin escala de color, gráfico PVPC sin eje Y, y 2 casos huérfanos sin enlaces (`undercuts.html`, `clasificacion-simulada.html`). |
| **B-15** | Alto | Cabecera 1280 y barra móvil 390 ([`01-portada-1280.png`](capturas/01-portada-1280.png), [`01-portada-390.png`](capturas/01-portada-390.png)) | **Cabecera y navegación móvil desalineadas:** el logo `DS Data School` parte en 2 líneas a 1280 px; la barra inferior móvil (`Plan · Repaso · Progreso · Buscar`) no coincide con el menú de escritorio y duplica el buscador superior. |
| **B-16** | Medio | `#/legal/aviso-legal`, `privacidad`, `cookies`, `terminos` + pie ([`01-portada-1280-full.png`](capturas/01-portada-1280-full.png)) | **4 rutas legales idénticas** (378 caracteres de placeholder «en preparación»), los 9 campos de `titular.json` vacíos estando ya publicado en GitHub Pages, y enlace `Quién está detrás` duplicado en el pie. |
| **B-17** | Medio | `#/laboratorios` (`sitio/laboratorios.js:94`) y `#/sesion` | **Falta de ortografía y slugs crudos en producción:** `L01 · Unidades y ingresos` (debe ser *e ingresos*) y `#/sesion` muestra slugs de fichero (`Práctica como-estudiar`, `Lectura como-leer-un-paper`). |
| **B-18** | Medio | `#/buscar`, cabecera búsqueda ([`18-buscar-sql-1280.png`](capturas/18-buscar-sql-1280.png)) | **UX de búsqueda incoherente:** `Enter` en la cabecera salta al primer concepto en vez de abrir resultados; `#/buscar` se titula «Biblioteca» y muestra el error de concordancia **`Nivel: todas`** (debe ser *todos*). |
| **B-19** | Medio | `#/temario` ([`02-temario-1280.png`](capturas/02-temario-1280.png)), `#/c/como-estudiar` ([`17-leccion-1280.png`](capturas/17-leccion-1280.png)), `#/glosario` ([`09-glosario-1280.png`](capturas/09-glosario-1280.png)) | **Múltiples defectos de pulido:** `#/temario` en 1 columna en lugar de 3 + doble dos puntos (`Antes hace falta: ninguno: se empieza aquí.`); doble triángulo `▶ Detalles ▾` y `<h2>` en enlace «siguiente concepto» en lecciones; 459 etiquetas `Pendiente` en Glosario (parece contenido inacabado) y fases `F3/F8` sin cero inicial. |
| **B-20** | Medio | `aprender/` (raíz) y desincronización entre 4 repos | **718 scripts `_*.mjs`/`_*.py` en la raíz de `aprender/`**; 5 conceptos en `data-school` ausentes en `aprender` (464 vs 459); 5 conceptos en `aprender` sin bloque `verificable`; 4 recuentos distintos de proyectos/datasets entre `README.md`, `data-school-site`, `aprender` y `portfolio`; erratas en `como-funciona-un-llm.md:9` (`demas`, `resumenes`) y `data-school-03/index.mdx:74` (`acote`). |

---

## 5. Tabla de revisión visual y UX (`Before | After | Why`)

Siguiendo el formato obligatorio de `F:\Inforepositorios\indice\GUIA-UI.md` §4:

| Before | After | Why |
|---|---|---|
| Logo `DS Data School` partido en 2 líneas en la cabecera de 1280 px y enlaces de navegación (`Temario`, `Proyectos`, `Rutas`, `Mi progreso`, `Glosario`) + `Tu cuaderno` en fuente monoespaciada. | Logo en una sola línea (`white-space: nowrap`, altura fija 60 px) y toda la navegación y controles de interfaz en la fuente `--sans` con escala de tokens única; `--mono` reservada exclusivamente a código, SQL, comandos y nombres de columna. | La mezcla de serif + sans + monospace en navegación rompe la jerarquía y da aspecto de maqueta inacabada (`GUIA-UI.md` §1.3). |
| Borde verde grueso (3 px) alrededor de todo `<main>` tras cada cambio de ruta hash (`02-temario`, `03-proyectos`, `04-proyecto-p20`). | Quitar el contorno visual de foco en `<main tabindex="-1">` (`main:focus:not(:focus-visible) { outline: none }`) y mover el foco programático al `<h1>` con `outline: none` solo cuando no proviene de teclado, manteniendo el anillo de foco en todos los controles interactivos. | Un marco verde rodeando toda la pantalla parece un bug de CSS en producción y ensucia cada captura. |
| Tarjetas de *«Cómo funciona»* y nodos del diagrama P20 con `background: #fff` hardcoded sobre texto claro en modo oscuro (~1,25:1) y píldora activa `Todos (63)` blanco sobre `#57c39b` (~2,2:1). | Todas las superficies y estados salen de tokens semánticos (`--surface-raised`, `--on-accent` oscuro `#0d1512` sobre menta `#57c39b` ≥ 9:1) y puerta automática de contraste en claro y oscuro. | El modo oscuro actual es literalmente ilegible en la portada y en la ficha estrella P20; suspende WCAG 2.1 AA. |
| Adorno `§` verde delante de cada `h2`, eyebrow `Itinerarios por rol`, texto que explica la interfaz (*«El repaso usa tus fallos…»*) y cadenas con puntos (`intermedio · 8 KB`, `81 temas · Empezar →`). | Eliminar todos los `§` decorativos, eliminar eyebrows y texto de andamio, separar metadatos por tipografía y espaciado en lugar de puntos concatenados, y quitar tamaños en KB de la portada. | Cumple las reglas nº 1 y nº 2 de `GUIA-UI.md` y elimina los rasgos más evidentes de interfaz generada por IA. |
| Portada con hero solo de texto, botón primario `Empezar aquí` subrayado y tres secciones seguidas de 3 columnas (`Por dónde entrar`, `Cómo funciona`, `¿Es para ti?`) que se repiten entre sí. | Hero en dos columnas a 1280 px: propuesta + CTA primario sin subrayado a la izquierda y **vista real ejecutable (mini consulta SQL/Python + salida verificada o gráfico PVPC)** a la derecha; fusionar `Por dónde entrar` y `¿Es para ti?` en una única sección clara de 4 rutas por perfil. | Un reclutador técnico ve en 3 segundos el diferencial real del producto («código a la vista» demostrado, no prometido) y se elimina redundancia vertical. |
| Barra móvil inferior (`§ Plan · ◈ Repaso · ▤ Progreso · ⌕ Buscar`) incompatible con la cabecera de escritorio y duplicando el buscador ya visible arriba. | Barra móvil coherente de 4 destinos principales (`Temario`, `Proyectos`, `Rutas`, `Progreso`) con objetivos ≥44×44 px, iconos SVG limpios (sin `§`) y un único buscador en cabecera. | Coherencia entre dispositivos (`RECETAS-UI.md` §Las diez cosas #7) y acceso directo a Proyectos y Rutas desde móvil. |
| `#/temario` en 1 columna estrecha a 1280 px con `Antes hace falta: ninguno: se empieza aquí.` y una barra gris sin etiqueta; `#/glosario` repitiendo `Pendiente` 459 veces. | `#/temario` en rejilla de 3 columnas reales (Básico / Intermedio / Avanzado) a 1280 px y apilada a 390 px, sin doble dos puntos y con contador `0/81 temas (0 %)`; `#/glosario` muestra insignia solo en temas completados o en curso (sin ruido de «Pendiente» para visitantes nuevos) y fases `F00–F12` uniformes. | Cumple `ESPECIFICACION.md` línea 58, aprovecha el ancho de escritorio y evita que el glosario parezca «contenido pendiente de escribir». |
| `#/proyectos` con nota en línea descuadrando las píldoras, filtros ocultos en `<details>` y tarjetas con `Resultado: panel` en monospace sin imagen. | Barra de filtros visible y ordenada en 2 niveles (colección + nivel/rol con etiquetas activas removibles y botón «Limpiar»), y cada tarjeta incluye una **miniatura visual real** (SVG ligero de gráfico/tabla/esquema) del entregable + pregunta de negocio limpia. | Cumple `RECETAS-UI.md` Familia D y hace que el catálogo de 63 proyectos sea escaneable y creíble para un reclutador. |
| `#/proyectos/P20` duplica `La pregunta:` y `Pregunta de negocio` arriba y abre el árbol lateral de 13 fases de conceptos en una vista de proyecto. | Un único bloque de encargo arriba con pregunta, entregable y descarga directa; el lateral en fichas de proyecto se convierte en **índice de los 8 bloques del proyecto** (o se oculta), nunca en el árbol de 459 conceptos. | Elimina repetición, reduce altura y da navegación contextual relevante. |
| `#/rutas` numera metadatos (`1 10 paquetes / 2 69 h…`), muestra el botón *«2 h para un reclutador»* y omite la ruta AI Engineer. | Metadatos en fila de indicadores limpia (sin `<ol>`), botón orientado al estudiante (*«Recorrido rápido de analítica · 2 h»*) y 4 rutas curadas a mano: Analista, Ingeniero de datos, Científico de datos e **Ingeniero de IA**. | Quita fugas meta-portfolio, arregla un bug evidente de maquetación y alinea el producto con su propia especificación. |
| `#/progreso` abre con *«Fecha del examen (opcional)»* y un `<input type="date">` crudo pegado al texto; `#/datasets` tiene un `<input>` sin estilo que recorta `columi` y dice `sintetico` 23 veces. | `#/progreso` muestra avance visual por ruta, nivel y proyectos completados + botones claros de Exportar/Importar JSON local (sin mención a exámenes); `#/datasets` usa componente de filtro estilizado, corrige `sintético`, muestra vista previa de 5 filas y botón «Explorar en SQL». | Elimina restos de OpoFuente, corrige controles rotos y convierte los datasets en algo usable al instante. |
| `#/c/:id` con doble triángulo `▶ Detalles ▾`, `<h2>` en «siguiente concepto», bloques de código solo copiables y sin ejecución. | Un único indicador de desplegable, bloque de navegación anterior/siguiente semántico (`<nav>` sin `<h2>`), y botón **«Ejecutar y modificar»** en los ejemplos clave mediante SQL/Python Sandbox en navegador. | Corrige accesibilidad/semántica y acerca la experiencia pedagógica al estándar de Kaggle Learn, Dataquest y Mode. |
| `casos/*.html` desconectados (sin volver al portal, sin modo oscuro, 4 KPIs en grid 3+1 huérfano, mapas de calor sin leyenda, PVPC sin eje Y, nombre `finanzas.html` para la luz). | Plantilla editorial unificada con cabecera de retorno a Data School, modo oscuro, rejilla 4 KPIs simétrica (4 cols / 2×2), leyendas y ejes completos en todos los SVG, tablas móviles con `data-label`, índice `#/casos` enlazando los 7 casos y renombre limpio `casos/pvpc-luz.html`. | Los casos reales son la mejor carta de presentación para un reclutador: tienen que parecer informes de nivel profesional, no HTMLs sueltos. |
| Ficha del portfolio `projects/data-school` con captura hero vieja, autocontradicción sobre datasets, alt en español en inglés, sin pestaña `evidencia.mdx` y tarjeta *«Datos · finanzas»* desalineada. | Capturas nuevas coherentes (1280 + 390), texto limpio sin contradicciones, bilingüe revisado, tarjeta *«Datos · energía (PVPC)»* alineada con `casos/pvpc-luz.html`, F1 reconciliado y nueva pestaña **`evidencia.mdx`** con métricas reproducibles al nivel de OpoFuente. | Iguala el listón de calidad y credibilidad de OpoFuente en el portfolio principal de David. |

---

## 6. Plan de rehacer en paquetes de trabajo independientes (22 paquetes)

El plan está diseñado para repartirse en paralelo a decenas de agentes **sin ningún solape de ficheros ni carpetas**. Para lograr paralelismo real sobre un código que hoy es un monolito (`app.js` 885 KB, `estilo.css` 179 KB), **`WP-00` (Fundaciones)** establece el sistema de tokens único y divide el esqueleto en rutas/vistas y hojas CSS independientes. A partir de ahí, las Olas 1, 2 y 3 corren masivamente en paralelo y convergen en **`WP-20` (Integración/QA)** y **`WP-21` (Portfolio y Evidencia)**.

> **Regla de propiedad estricta:** ningún paquete edita ficheros propiedad de otro. Cualquier dato compartido sigue los contratos congelados en `WP-00`.

### Mapa de olas y paralelismo

```mermaid
flowchart TD
    WP00["WP-00 · Fundaciones: tokens, shell y modularización"]
    WP14["WP-14 · Contenido f00-f05"]
    WP15["WP-15 · Contenido f06-f12"]

    subgraph OLA1["Ola 1 · Máximo impacto reclutador (en paralelo)"]
      WP01["WP-01 · Portada con demo viva"]
      WP02["WP-02 · SQL Sandbox WASM"]
      WP03["WP-03 · Python Sandbox Pyodide"]
      WP04["WP-04 · 7 Casos reales + pvpc-luz"]
      WP05["WP-05 · Catálogo proyectos + miniaturas"]
      WP06["WP-06 · Ficha proyecto 8 bloques"]
      WP07["WP-07 · Rutas curadas + AI Engineer"]
    end

    subgraph OLA2["Ola 2 · Estudio, búsqueda, datos y calidad (en paralelo)"]
      WP08["WP-08 · Vista Lección"]
      WP09["WP-09 · Temario 3 cols + Glosario"]
      WP10["WP-10 · Búsqueda unificada ligera"]
      WP11["WP-11 · Progreso, Sesión y Repaso"]
      WP12["WP-12 · Datasets unificados (23)"]
      WP13["WP-13 · Laboratorios interactivos"]
      WP17["WP-17 · Build y presupuesto <220 KB"]
      WP18["WP-18 · Legal real y pie"]
      WP19["WP-19 · Puerta A11y claro/oscuro"]
    end

    WP16["WP-16 · Sincronización repos + limpieza 718 scripts"]
    WP20["WP-20 · Integración final, QA y evidencia medida"]
    WP21["WP-21 · Portfolio + evidencia.mdx (nivel OpoFuente)"]

    WP00 --> OLA1
    WP00 --> OLA2
    WP14 --> WP16
    WP15 --> WP16
    OLA1 --> WP20
    OLA2 --> WP20
    WP16 --> WP20
    WP20 --> WP21
```

---

### Orden de prioridad (por impacto para un reclutador técnico)

> Nota: `WP-00` va primero como requisito habilitante obligatorio; el resto está ordenado de mayor a menor impacto visible para un reclutador técnico, cerrando con `WP-20` (Integración/QA) y `WP-21` (Portfolio).

---

#### `WP-00` — Fundaciones: sistema de diseño único, shell modular y contratos de vistas *(Prerrequisito global)*
- **Impacto reclutador:** Crítico (habilitador) · **Ola:** 0 · **Estimación:** 90 min de agente · **Dependencias:** Ninguna.
- **Ficheros/carpetas que posee:**
  - `F:\Proyectos\ProyectoServidor\aprender\sitio\tokens.css` (nuevo)
  - `F:\Proyectos\ProyectoServidor\aprender\sitio\base.css` (nuevo)
  - `F:\Proyectos\ProyectoServidor\aprender\sitio\shell.js` (nuevo)
  - `F:\Proyectos\ProyectoServidor\aprender\sitio\router.js` (nuevo)
  - `F:\Proyectos\ProyectoServidor\aprender\sitio\estado-local.js` (nuevo)
  - `F:\Proyectos\ProyectoServidor\aprender\sitio\marca.js`
  - `F:\Proyectos\ProyectoServidor\aprender\sitio\app.js` y `sitio\estilo.css` (solo migración a punto de entrada mínimo que delega en `router.js`/`tokens.css` y retira el monolito)
  - `F:\Proyectos\data-school\designs\data-school\project\tokens.json` (sincronizado como fuente única de tokens)
- **Objetivo:** Congelar una única paleta semántica en claro y oscuro (WCAG AA ≥4,5:1 texto, ≥3:1 bordes/UI, incluyendo `--on-accent` oscuro sobre acento claro en dark mode), eliminar monospace de la navegación, fijar cabecera en 1 línea (`DS Data School` sin salto), unificar barra móvil (`Temario · Proyectos · Rutas · Progreso`), eliminar el borde verde de `:focus-visible` sobre `<main>`, quitar el subrayado de botones primarios, retirar el ornamento `§` de la capa base, y definir el contrato de registro de vistas (`sitio/vistas/*.js`), hojas (`sitio/estilos/*.css`) y ganchos de sandbox (`window.DS_SANDBOX`).
- **Criterio de aceptación comprobable:**
  - `tokens.css` y `tokens.json` comparten exactamente los mismos valores hexadecimales para los 14 tokens semánticos en claro y oscuro.
  - A 1280 px el logo ocupa 1 línea (`getClientRects().length === 1`), la cabecera mide ≤64 px y usa `--sans`.
  - Al cambiar de ruta hash, `getComputedStyle(main).outlineStyle === 'none'`.
  - A 390 px la barra inferior muestra 4 destinos con `height >= 44 && width >= 44` y coincide con los destinos de escritorio.
  - El router carga dinámicamente cada módulo de `sitio/vistas/<ruta>.js` y expone estado de carga/error estándar.
- **Cómo verificarlo:** Script Playwright sobre el shell mínimo con vistas stub en 1280×900 y 390×844 en tema claro y oscuro + comparación automática de `tokens.json` vs `tokens.css`.

---

#### `WP-01` — Portada de alto impacto con demostración real del producto
- **Impacto reclutador:** Crítico (#1 visible) · **Ola:** 1 · **Estimación:** 55 min de agente · **Dependencias:** `WP-00`.
- **Ficheros/carpetas que posee:**
  - `F:\Proyectos\ProyectoServidor\aprender\sitio\vistas\portada.js`
  - `F:\Proyectos\ProyectoServidor\aprender\sitio\estilos\portada.css`
- **Objetivo:** Rediseñar `#/` para que en los primeros 5 segundos un reclutador y un alumno entiendan qué hace Data School con evidencia real: hero en 2 columnas (propuesta directa + 1 CTA primario sin subrayado + botón «Continuar» si hay progreso local a la izquierda; **tarjeta interactiva real con pestañas `SQL / Python / Caso PVPC`** mostrando código breve + salida verificada o gráfica SVG real a la derecha), bloque único de 4 rutas por perfil (fusionando los redundantes *Por dónde entrar* y *¿Es para ti?*), tarjetas *Cómo funciona* con tokens dark-safe (corrigiendo B-04), y 3 casos/proyectos destacados con su pregunta y miniatura (sin repetir `Descargar ZIP` + `8 KB`).
- **Criterio de aceptación comprobable:**
  - Sobre el pliegue a 1280×900 es visible el H1, el CTA principal (sin `text-decoration: underline`) y el bloque de demostración con código/gráfico real.
  - 0 `§` decorativos, 0 eyebrows, 0 cadenas concatenadas con 2+ `·`, 0 tamaños en KB.
  - En modo oscuro, contraste ≥4,5:1 en todas las tarjetas (0 cajas `rgb(255,255,255)`).
  - Altura total de portada ≤1.900 px a 1280 px y 0 desbordamiento horizontal a 390 px.
- **Cómo verificarlo:** Playwright a 1280×900 y 390×844 en claro y oscuro verificando métricas geométricas, contraste calculado y ausencia de elementos prohibidos (`GUIA-UI.md`).

---

#### `WP-02` — SQL Sandbox interactivo en navegador (DuckDB-WASM / `sql.js`)
- **Impacto reclutador:** Crítico (#2 diferencial) · **Ola:** 1 · **Estimación:** 90 min de agente · **Dependencias:** `WP-00`.
- **Ficheros/carpetas que posee:**
  - `F:\Proyectos\ProyectoServidor\aprender\sitio\motores\sql-sandbox.js`
  - `F:\Proyectos\ProyectoServidor\aprender\sitio\estilos\sql-sandbox.css`
  - `F:\Proyectos\ProyectoServidor\aprender\recursos\wasm\sql\`
- **Objetivo:** Implementar un motor SQL embebido 100 % cliente (sin backend, compatible con GitHub Pages) usando `sql.js` (SQLite WASM, ~300 KB gzip, carga diferida al pulsar «Ejecutar») o DuckDB-WASM que cargue bajo demanda cualquiera de los 23 CSV del catálogo en tablas SQL reales, ejecute consultas editables del usuario, muestre la tabla resultante (limitada a 200 filas con total real), mida el tiempo en ms y soporte `comprobar(consultaEsperada)` para autocorrección de ejercicios SQL.
- **Criterio de aceptación comprobable:**
  - El bundle WASM **no se descarga** en la carga inicial de portada (0 KB en `#/`).
  - Al ejecutar `SELECT tienda, SUM(ingresos) FROM ventas_mensuales GROUP BY tienda` en navegador headless devuelve filas exactas y tiempo <1.500 ms.
  - Soporta estados explícitos: cargando motor, error de sintaxis SQL con mensaje claro, resultado vacío (0 filas) y «Restablecer consulta».
  - Funciona con teclado (`Ctrl+Enter` ejecuta) y en modo oscuro.
- **Cómo verificarlo:** Prueba E2E en Playwright cargando 3 datasets distintos, ejecutando consulta válida, consulta con error de sintaxis y comprobación de ejercicio automático.

---

#### `WP-03` — Python Sandbox interactivo en navegador (Pyodide diferido)
- **Impacto reclutador:** Crítico (#3 diferencial) · **Ola:** 1 · **Estimación:** 85 min de agente · **Dependencias:** `WP-00`.
- **Ficheros/carpetas que posee:**
  - `F:\Proyectos\ProyectoServidor\aprender\sitio\motores\python-sandbox.js`
  - `F:\Proyectos\ProyectoServidor\aprender\sitio\estilos\python-sandbox.css`
- **Objetivo:** Implementar un componente de ejecución Python en navegador con carga bajo demanda de Pyodide (en Web Worker para no congelar el hilo principal, con timeout de 10 s contra bucles infinitos y fallback limpio si el usuario está sin conexión o sin red). Permite modificar y ejecutar los bloques `python verificable` de las fichas y comparar la salida con la salida real verificada en build.
- **Criterio de aceptación comprobable:**
  - 0 bytes de Pyodide descargados hasta que el usuario pulsa «Ejecutar en navegador».
  - Ejecuta código Python real en Web Worker, captura `stdout`/`stderr`, aborta un `while True: pass` tras timeout configurado y muestra el aviso claro sin bloquear la pestaña.
  - En modo offline sin caché del runtime, muestra estado explicativo con alternativa de copia/descarga (sin romper la página).
- **Cómo verificarlo:** Prueba Playwright con ejecución normal, error de sintaxis, prueba de timeout y prueba con red bloqueada (`page.route` abort).

---

#### `WP-04` — Unificación de los 7 casos de estudio reales + renombre `pvpc-luz.html` + índice `#/casos`
- **Impacto reclutador:** Crítico (#4 prueba de analítica real) · **Ola:** 1 · **Estimación:** 75 min de agente · **Dependencias:** `WP-00`.
- **Ficheros/carpetas que posee:**
  - `F:\Proyectos\ProyectoServidor\aprender\sitio\casos\` (todos los HTML de casos y nueva plantilla compartida `casos-base.css`)
  - `F:\Proyectos\ProyectoServidor\aprender\sitio\vistas\casos.js`
  - `F:\Proyectos\ProyectoServidor\aprender\sitio\estilos\casos.css`
  - `F:\Proyectos\ProyectoServidor\aprender\scripts\exportar-caso-html.mjs`
- **Objetivo:**
  1. Renombrar `casos/finanzas.html` → **`casos/pvpc-luz.html`** y dejar `casos/finanzas.html` como redirección limpia (`meta refresh` + `<link rel="canonical">` + enlace manual) para no romper URLs externas.
  2. Reconciliar cifras con el script fuente: fijar el criterio de corte de trimestre (2.183 horas exactas del T1 2024, media 112,17 €/MWh) y alinear F1 (`casos/f1.html` declarando explícitamente el recorte y enlazando tanto movimiento parrilla→meta como probabilidad de podio, sin contradecir el portfolio).
  3. Crear el índice **`#/casos`** (hoy 404) que enlace los **7 casos reales** (incluyendo los huérfanos `undercuts.html` y `clasificacion-simulada.html`) y redirigir `#/caso/finanzas` → `casos/pvpc-luz.html`.
  4. Corregir diseño de los 7 HTML: barra superior de retorno a Data School + cambio de tema claro/oscuro, eliminar `<style>` duplicado, rejilla de 4 KPIs sin tarjeta huérfana (`repeat(4, 1fr)` en escritorio / `2×2` en móvil), añadir **leyendas de color** a los heatmaps (PVPC y Airbnb Madrid) y **eje Y con valores** al gráfico de líneas del PVPC, paleta de gráficos coherente con `tokens.css` y atributos `data-label` en todas las tablas para móvil.
- **Criterio de aceptación comprobable:**
  - `casos/pvpc-luz.html` responde HTTP 200; `casos/finanzas.html` redirige limpiamente a `pvpc-luz.html`.
  - `#/casos` lista y enlaza los 7 casos con 0 enlaces rotos.
  - En los 7 casos: 0 tarjetas KPI huérfanas a 1280 px, 0 tablas móviles con `data-label` vacío, 100 % de heatmaps con leyenda `<text>` de rango mínimo/máximo, 100 % de gráficas de línea con eje Y etiquetado, y contraste WCAG AA en modo claro y oscuro.
- **Cómo verificarlo:** Script Playwright recorriendo `#/casos` y los 7 `casos/*.html` a 1280 y 390 px en ambos temas.

---

#### `WP-05` — Catálogo de proyectos (`#/proyectos`) con miniaturas reales de resultado y filtros claros
- **Impacto reclutador:** Muy alto · **Ola:** 1 · **Estimación:** 70 min de agente · **Dependencias:** `WP-00`.
- **Ficheros/carpetas que posee:**
  - `F:\Proyectos\ProyectoServidor\aprender\sitio\vistas\proyectos-catalogo.js`
  - `F:\Proyectos\ProyectoServidor\aprender\sitio\estilos\proyectos-catalogo.css`
  - `F:\Proyectos\ProyectoServidor\aprender\recursos\miniaturas-proyectos\` (SVGs ligeros por tipo/proyecto)
- **Objetivo:** Rehacer `#/proyectos` aplicando `RECETAS-UI.md` Familia D: separar la nota explicativa de la fila de píldoras de colección, mostrar filtros de nivel y rol accesibles (sin esconderlos en `<details>`), añadir chips de filtros activos removibles + botón «Limpiar filtros», incluir **miniatura visual real (SVG ligero de tabla/panel/esquema/métrica)** en cada tarjeta en vez de texto `Resultado: panel`, eliminar puntos concatenados (`python · pandas · matplotlib` → etiquetas limpias sin caja excesiva), mantener paginación con estado en URL (para no perder filtros al volver de una ficha) y corregir contraste de píldora activa en dark mode.
- **Criterio de aceptación comprobable:**
  - Al filtrar y entrar a un proyecto y pulsar «Atrás», los filtros y la página actual se conservan exactamente.
  - Cada tarjeta visible muestra miniatura SVG válida (`naturalWidth/bbox > 0`), pregunta de negocio y nivel/horas sin puntos concatenados.
  - Contraste de píldora activa ≥4,5:1 en claro y oscuro; 0 recuentos contradictorios; estado `#proyectos-sin-filtro` con botón «Limpiar filtros» funcional.
- **Cómo verificarlo:** Playwright a 1280 y 390 px probando combinación de filtros, persistencia en historial, vacío con filtros y modo oscuro.

---

#### `WP-06` — Ficha de proyecto (`#/proyectos/:id`): 8 bloques sin duplicación y diagrama dark-safe
- **Impacto reclutador:** Muy alto · **Ola:** 1 · **Estimación:** 60 min de agente · **Dependencias:** `WP-00`.
- **Ficheros/carpetas que posee:**
  - `F:\Proyectos\ProyectoServidor\aprender\sitio\vistas\proyecto-ficha.js`
  - `F:\Proyectos\ProyectoServidor\aprender\sitio\estilos\proyecto-ficha.css`
- **Objetivo:** Corregir los 4 fallos verificados en `#/proyectos/P20` y en el resto de los 63 proyectos: (1) eliminar la duplicación `La pregunta:` / `Pregunta de negocio` (una sola pregunta arriba); (2) retirar el árbol de 13 fases de conceptos del lateral y sustituirlo en escritorio por un **índice contextual de los 8 bloques del proyecto**; (3) arreglar los colores hardcoded de `.bi-nodo` y diagramas en modo oscuro (B-04); (4) ocultar IDs internos (`P20`, `Versión: 1.0.0`) de botones y encabezados, renombrar «Criterio de terminado» → «Cómo saber que está listo», renombrar hitos `H1–H4` → `Paso 1–4`, y añadir botón directo «Abrir dataset en SQL Sandbox» cuando el proyecto tenga CSV local.
- **Criterio de aceptación comprobable:**
  - En P20 (y muestra de 10 proyectos aleatorios): la pregunta aparece exactamente 1 vez, el lateral no contiene las 13 fases, 0 bloques `.bi-nodo` con fondo blanco en dark mode, 0 encabezados con `§`, y estado `#proyecto-no-existe` activo para IDs inválidos.
- **Cómo verificarlo:** Playwright sobre P11, P20, P28, P37, P65 y `P999` a 1280 y 390 px en claro y oscuro.

---

#### `WP-07` — Rutas e Itinerarios pedagógicos curados (tronco común + 4 salidas incl. AI Engineer)
- **Impacto reclutador:** Muy alto · **Ola:** 1 · **Estimación:** 75 min de agente · **Dependencias:** `WP-00`.
- **Ficheros/carpetas que posee:**
  - `F:\Proyectos\ProyectoServidor\aprender\itinerarios.json`
  - `F:\Proyectos\ProyectoServidor\aprender\sitio\vistas\rutas.js`
  - `F:\Proyectos\ProyectoServidor\aprender\sitio\vistas\empezar.js`
  - `F:\Proyectos\ProyectoServidor\aprender\sitio\estilos\rutas.css`
- **Objetivo:** Reescribir `itinerarios.json` con **secuenciación pedagógica curada** (no orden alfabético automático) respetando la decisión de David (D-001/ESPECIFICACION: **tronco común + salidas especializadas**, añadiendo la salida **Ingeniero de IA / LLMs** hoy ausente). Arreglar `#/rutas`: eliminar la lista numerada `1/2/3` en los metadatos de cada ruta, eliminar el texto meta `"2 h para un reclutador"` y el eyebrow `"Itinerarios por rol"`. Arreglar `#/empezar`: rejilla simétrica de 3 columnas a 1280 px (sin tarjeta huérfana) con diagnóstico rápido en 2 preguntas para recomendar ruta.
- **Criterio de aceptación comprobable:**
  - En `itinerarios.json`, cada concepto aparece **después** de todos sus prerequisitos declarados y ningún itinerario `entrada` contiene conceptos de nivel `avanzado`/`experto` ni temas fuera de perfil (p. ej. `tick-data-y-ohlcv` en DE entrada).
  - `#/rutas` muestra el tronco común y las 4 salidas (Analista, Ingeniero de datos, Científico de datos, Ingeniero de IA), 0 listas numeradas para metadatos, 0 menciones a «reclutador» en la UI.
  - `#/empezar` pinta 3 tarjetas en 1 fila a 1280 px (0 tarjetas huérfanas).
- **Cómo verificarlo:** Script Node que valida el DAG y los niveles de `itinerarios.json` + Playwright en `#/rutas` y `#/empezar` a 1280 y 390 px.

---

#### `WP-08` — Vista de Lección (`#/c/:id`): lectura editorial + práctica ejecutable + semántica limpia
- **Impacto reclutador:** Alto · **Ola:** 2 · **Estimación:** 65 min de agente · **Dependencias:** `WP-00` (usa interfaz opcional `window.DS_SANDBOX` de `WP-02`/`WP-03`).
- **Ficheros/carpetas que posee:**
  - `F:\Proyectos\ProyectoServidor\aprender\sitio\vistas\leccion.js`
  - `F:\Proyectos\ProyectoServidor\aprender\sitio\estilos\leccion.css`
- **Objetivo:** Limpiar y elevar las 459–464 páginas de lección: eliminar el doble triángulo `▶ Detalles ▾`, quitar `§` del índice derecho y de todos los `h2`, corregir el `<h2>` indebido en el enlace «siguiente concepto» (pasarlo a `<nav aria-label="Continuar">`), añadir botón **«Ejecutar en navegador»** junto a «Copiar» en los bloques `python verificable` y `sql verificable`, mostrar barra de prerequisitos interactiva (indicando cuáles ya están leídos) y fecha de verificación del código al pie de la ficha.
- **Criterio de aceptación comprobable:**
  - En 5 lecciones representativas (`como-estudiar`, `calidad-de-datos`, `calibracion`, `como-funciona-un-llm`, `sql-agregaciones-y-group-by`): 0 dobles triángulos, 0 `§`, 0 `<h2>` dentro del bloque anterior/siguiente, medida de lectura 65–72 ch a 1280 px, bloques `pre` con `tabindex="0"` y aviso de scroll en móvil, y botón «Ejecutar» operativo cuando existe sandbox.
- **Cómo verificarlo:** Playwright sobre las 5 lecciones a 1280 y 390 px en claro y oscuro + comprobación del árbol de encabezados.

---

#### `WP-09` — Temario por niveles (`#/temario`) en 3 columnas y Glosario (`#/glosario`) limpio
- **Impacto reclutador:** Alto · **Ola:** 2 · **Estimación:** 50 min de agente · **Dependencias:** `WP-00`.
- **Ficheros/carpetas que posee:**
  - `F:\Proyectos\ProyectoServidor\aprender\sitio\vistas\temario.js`
  - `F:\Proyectos\ProyectoServidor\aprender\sitio\vistas\glosario.js`
  - `F:\Proyectos\ProyectoServidor\aprender\sitio\estilos\temario-glosario.css`
- **Objetivo:** Cumplir el contrato de `ESPECIFICACION.md` en `#/temario`: 3 columnas reales (Básico / Intermedio / Avanzado) a 1280 px y apiladas a 390 px, corregir `Antes hace falta: ninguno: se empieza aquí.` → `Sin requisitos previos.`, barra de progreso con porcentaje y conteo legibles, quitar texto que explica botones. En `#/glosario`: quitar la etiqueta `Pendiente` repetida 459 veces (mostrar insignia solo si el usuario ha marcado «En curso» o «Completado»), unificar códigos de fase a 2 dígitos (`F00`..`F12`) y retirar el buscador redundante (o conectarlo limpiamente al filtro alfabético sin duplicar semántica con la cabecera).
- **Criterio de aceptación comprobable:**
  - A 1280 px en `#/temario`, las 3 columnas de nivel comparten coordenada `top` (diferencia ≤4 px).
  - En `#/glosario` con almacenamiento local vacío: 0 apariciones del texto `Pendiente`; todos los prefijos cumplen `/^F\d{2}$/`.
- **Cómo verificarlo:** Playwright a 1280 y 390 px comprobando geometría de columnas y texto renderizado.

---

#### `WP-10` — Búsqueda global unificada (`#/buscar`) e índice ligero (<350 KB)
- **Impacto reclutador:** Alto · **Ola:** 2 · **Estimación:** 65 min de agente · **Dependencias:** `WP-00`.
- **Ficheros/carpetas que posee:**
  - `F:\Proyectos\ProyectoServidor\aprender\sitio\vistas\buscar.js`
  - `F:\Proyectos\ProyectoServidor\aprender\sitio\estilos\buscar.css`
  - `F:\Proyectos\ProyectoServidor\aprender\scripts\generar-indice-busqueda.mjs`
- **Objetivo:** Unificar la experiencia de búsqueda: (1) al escribir en la cabecera y pulsar `Enter`, navegar a `#/buscar?q=<término>` mostrando resultados agrupados (Conceptos, Proyectos, Datasets, Casos, Laboratorios) —solo ir directo a un ítem si el usuario lo selecciona con teclado/clic en el desplegable—; (2) titular `#/buscar` como **«Buscar»** (no «Biblioteca») y corregir **`Nivel: todas`** → **`Nivel: todos`**; (3) compactar el índice de búsqueda eliminando cuerpo HTML redundante y usando tokens normalizados + sinónimos para bajar de **1,99 MB a <350 KB** sin comprimir, cargado de forma diferida al enfocar el buscador.
- **Criterio de aceptación comprobable:**
  - `web/datos/busqueda.json` (o `.js`) pesa `<350 KB` sin comprimir y no se descarga en `#/` antes de enfocar el buscador.
  - Escribir `sql` + `Enter` en la cabecera navega a `#/buscar?q=sql` y devuelve resultados de conceptos, proyectos y casos en <150 ms.
  - Búsqueda tolerante a tildes (`regresion` encuentra `Regresión`), estado «sin resultados con estos filtros» con botón limpiar, 0 errores de concordancia.
- **Cómo verificarlo:** Medición de tamaño de archivo en build + prueba Playwright con 5 consultas (con tilde, sin tilde, errata, sin resultados, navegación por teclado).

---

#### `WP-11` — Panel «Mi progreso» (`#/progreso`), Sesión (`#/sesion`) y Repaso (`#/repaso`) sin restos de OpoFuente
- **Impacto reclutador:** Alto · **Ola:** 2 · **Estimación:** 65 min de agente · **Dependencias:** `WP-00`.
- **Ficheros/carpetas que posee:**
  - `F:\Proyectos\ProyectoServidor\aprender\sitio\vistas\progreso.js`
  - `F:\Proyectos\ProyectoServidor\aprender\sitio\vistas\sesion.js`
  - `F:\Proyectos\ProyectoServidor\aprender\sitio\vistas\repaso.js`
  - `F:\Proyectos\ProyectoServidor\aprender\sitio\estilos\progreso.css`
- **Objetivo:** Retirar por completo **«Fecha del examen (opcional)»** y la jerga opaca *«seguridad encendida»* de `#/progreso`; rediseñar el panel con avance real por **Tronco + 4 Rutas**, **Proyectos completados** y **Conceptos dominados** (con barras accesibles y estado vacío útil que invite a elegir ruta, no un `0 PREGUNTAS EN REPASO` aislado), más tarjeta visible de **Exportar / Importar progreso (JSON)** declarando en 1 línea que se guarda solo en el navegador. En `#/sesion`, resolver todos los IDs a sus títulos humanos (nunca `como-estudiar` ni `como-leer-un-paper`).
- **Criterio de aceptación comprobable:**
  - 0 apariciones de «examen» o «seguridad encendida» en `#/progreso`, `#/sesion` y `#/repaso`.
  - 0 slugs kebab-case (`/^[a-z0-9]+-[a-z0-9-]+$/`) visibles como título en `#/sesion`.
  - Exportar JSON → borrar `localStorage` → importar JSON restaura exactamente el progreso.
- **Cómo verificarlo:** Prueba E2E Playwright del ciclo marcar progreso → exportar → limpiar → importar y comprobación de textos en las 3 rutas.

---

#### `WP-12` — Catálogo de Datasets (`#/datasets`) y unificación de manifiestos (23 conjuntos canónicos)
- **Impacto reclutador:** Alto · **Ola:** 2 · **Estimación:** 60 min de agente · **Dependencias:** `WP-00`.
- **Ficheros/carpetas que posee:**
  - `F:\Proyectos\ProyectoServidor\aprender\sitio\vistas\datasets.js`
  - `F:\Proyectos\ProyectoServidor\aprender\sitio\estilos\datasets.css`
  - `F:\Proyectos\data-school\datasets\` (unificación de `datasets.json` + `datasets-nuevos-2026-11-05.json`, `FICHAS.md`, `VERIFICACION.md`, `_verificar-fichas.ps1` y copia de los CSV faltantes para cuadrar los 23 conjuntos)
- **Objetivo:** Eliminar el divorcio de cifras (10 vs 14 vs 23) unificando el manifiesto canónico con los 23 conjuntos CC0-1.0 y sus checksums SHA-256; corregir `sintetico` → **`sintético`** en todas las tarjetas; reemplazar el `<input>` crudo y truncado (`columi`) por un control de filtro estilizado por dominio/dificultad; y añadir en la ficha de cada dataset **previsualización de las primeras 5 filas**, diccionario de columnas y botón «Consultar en SQL Sandbox».
- **Criterio de aceptación comprobable:**
  - `data-school/datasets/datasets.json` y `aprender/web/datos/datasets.json` declaran los mismos 23 conjuntos con SHA-256 100 % coincidentes.
  - En `#/datasets`: 0 apariciones de `sintetico` sin tilde, 0 inputs con placeholder recortado, y vista de detalle muestra tabla de 5 filas reales.
- **Cómo verificarlo:** Puerta `_verificar-fichas.ps1` generalizada a 23 conjuntos + Playwright en `#/datasets` y `#/datasets/ventas-mensuales` a 1280 y 390 px.

---

#### `WP-13` — Laboratorios interactivos (`#/laboratorios`): corrección, rediseño y puente a sandbox
- **Impacto reclutador:** Alto · **Ola:** 2 · **Estimación:** 55 min de agente · **Dependencias:** `WP-00`.
- **Ficheros/carpetas que posee:**
  - `F:\Proyectos\ProyectoServidor\aprender\sitio\laboratorios.js`
  - `F:\Proyectos\ProyectoServidor\aprender\sitio\vistas\laboratorios.js`
  - `F:\Proyectos\ProyectoServidor\aprender\sitio\estilos\laboratorios.css`
- **Objetivo:** Corregir el fallo gramatical **`Unidades y ingresos` → `Unidades e ingresos`** (`laboratorios.js:94`), quitar códigos internos `L01..L08` de los titulares visibles, estandarizar los controles deslizantes y gráficos SVG con tokens claro/oscuro y añadir en cada laboratorio un enlace «Reproducir en Python/SQL Sandbox» para que el usuario pase del simulador visual al código real.
- **Criterio de aceptación comprobable:**
  - 0 apariciones de `y ingresos` ni `L01 ·` en texto visible.
  - Los 8 laboratorios responden a interacción de usuario, muestran intervalos/denominadores exactos (mismos tests deterministas) y pasan contraste WCAG AA en claro y oscuro.
- **Cómo verificarlo:** Tests unitarios deterministas de `laboratorios.js` + Playwright interactuando con los 8 laboratorios en ambos temas.

---

#### `WP-14` — Auditoría matemática, ortográfica y de ejecutabilidad de conceptos (fases `f00`–`f05`)
- **Impacto reclutador:** Medio-Alto · **Ola:** 3 (paralelo desde el inicio) · **Estimación:** 70 min de agente · **Dependencias:** Ninguna.
- **Ficheros/carpetas que posee:**
  - `F:\Proyectos\ProyectoServidor\aprender\contenido\f00\` a `f05\`
  - `F:\Proyectos\data-school\conceptos\f00\` a `f05\`
- **Objetivo:** Resolver los 4 conceptos sin código verificable en estas fases (`f00/fuentes-y-canales.md`, `f00/rutas-de-aprendizaje.md`, `f03/terminal-y-shell.md`, `f04/iam-y-permisos-cloud.md`) dotándolos de ejemplo verificable real (o campo explícito `tipo: conceptual` si no aplica código para no mentir en las métricas), incorporar `f04/protocolos-iot.md` desde `data-school` a `aprender`, y pasar corrector de tildes/fórmulas en las 213 fichas de `f00–f05`.
- **Criterio de aceptación comprobable:**
  - 100 % de las fichas de `f00–f05` coinciden byte a byte entre `data-school/conceptos/` y `aprender/contenido/`.
  - 0 conceptos marcados como ejecutables sin evidencia verde en `.verificacion/`.
- **Cómo verificarlo:** `tools/verificar-conceptos.ps1` + script diff hash `data-school` vs `aprender` para `f00–f05`.

---

#### `WP-15` — Auditoría matemática, ortográfica y sincronización de conceptos (fases `f06`–`f12`)
- **Impacto reclutador:** Medio-Alto · **Ola:** 3 (paralelo desde el inicio) · **Estimación:** 70 min de agente · **Dependencias:** Ninguna.
- **Ficheros/carpetas que posee:**
  - `F:\Proyectos\ProyectoServidor\aprender\contenido\f06\` a `f12\`
  - `F:\Proyectos\data-school\conceptos\f06\` a `f12\`
- **Objetivo:** Corregir el **error algebraico en `f06/calibracion.md:27`** (`(1 − p) · 200 > p · 2.000 ⇒ p < 0,091` o alinear claramente `p` como probabilidad de pago con `p > 0,909` y el ejemplo de 0,9 vs 0,6), corregir las tildes de `f08/como-funciona-un-llm.md:9` (`demás`, `resúmenes`), sincronizar los 4 conceptos presentes en `data-school` y ausentes en `aprender` (`evaluacion-de-rag`, `benchmark-de-modelos-locales`, `rate-limit-y-cache-de-api`, `deteccion-de-texto-ia`), resolver `f12/certificaciones-de-datos.md` (sin bloque verificable) y auditar fórmulas de `f06–f12`.
- **Criterio de aceptación comprobable:**
  - `calibracion.md` pasa verificación matemática coherente entre definición de `p`, desigualdad y ejemplo numérico.
  - 100 % de paridad byte a byte en `f06–f12` entre `data-school` y `aprender` (elevando el portal de 459 a **464** conceptos verificados).
- **Cómo verificarlo:** `tools/verificar-conceptos.ps1` + script de revisión de frontmatter/tildes y diff hash `f06–f12`.

---

#### `WP-16` — Sincronización canónica de repositorios y saneamiento de los 718 scripts raíz
- **Impacto reclutador:** Medio-Alto (higiene de ingeniería) · **Ola:** 3 · **Estimación:** 50 min de agente · **Dependencias:** `WP-14`, `WP-15`.
- **Ficheros/carpetas que posee:**
  - `F:\Proyectos\ProyectoServidor\aprender\scripts\sincronizar-catalogo.mjs` (nuevo)
  - `F:\Proyectos\ProyectoServidor\aprender\archivo-scripts\` (destino de los 718 scripts `_*.mjs`/`_*.py` retirados de la raíz)
  - `F:\Proyectos\data-school\README.md`, `CONSOLIDACION.md`, `BACKLOG.md`
- **Objetivo:** Acabar con el «cerebro partido»: (1) archivar o retirar de la raíz de `aprender/` los **718 scripts temporales `_*`** y los `.parquet` sueltos (`enero.parquet`, `marzo.parquet`); (2) crear `sincronizar-catalogo.mjs` para comprobar que `data-school` y `aprender` tienen la misma cuenta exacta de conceptos (464), proyectos/paquetes (63), datasets (23) y casos (7); (3) actualizar `README.md`, `CONSOLIDACION.md` y `BACKLOG.md` de `data-school` con las cifras reales unificadas y preparar la descripción actualizada del repo `ErDeivih/data-school-site`.
- **Criterio de aceptación comprobable:**
  - La raíz de `F:\Proyectos\ProyectoServidor\aprender\` contiene **0** ficheros `_*.*` y **0** `.parquet` temporales.
  - `node scripts/sincronizar-catalogo.mjs --check` sale con código 0 y reporta 0 desviaciones entre `data-school` y `aprender`.
- **Cómo verificarlo:** Ejecución directa de `node scripts/sincronizar-catalogo.mjs --check` y conteo de ficheros raíz en PowerShell.

---

#### `WP-17` — Pipeline de compilación y presupuesto de rendimiento (`<220 KB` y `<1,5 s` inicial)
- **Impacto reclutador:** Alto · **Ola:** 2 · **Estimación:** 75 min de agente · **Dependencias:** `WP-00`.
- **Ficheros/carpetas que posee:**
  - `F:\Proyectos\ProyectoServidor\aprender\generar.mjs`
  - `F:\Proyectos\ProyectoServidor\aprender\scripts\preparar-nube.mjs`
  - `F:\Proyectos\ProyectoServidor\aprender\scripts\generar-offline.mjs`
  - `F:\Proyectos\ProyectoServidor\aprender\sitio\worker.js`
- **Objetivo:** Desmantelar el empaquetado monolítico `assets/paquete.js` (1,86 MB / 509,6 KB en red) para servir módulos ligeros por ruta (`shell.js` + `router.js` + vista actual), eliminar los `fetch` prematuros en portada (`fase-f00.js`, `offline.js`, `ventas-mensuales.csv`), evitar incluir `todo.html` (9,87 MB) en el precaché del Service Worker, minificar CSS/JS propios sin añadir frameworks pesados y mantener compatibilidad con despliegue estático en GitHub Pages.
- **Criterio de aceptación comprobable:**
  - Carga inicial fría de `#/` en red real o servidor local con throttling Fast 3G/4G: **≤220 KB transferidos**, **≤1.500 ms** hasta render interactivo, **0** descargas de `fase-*.js`, `busqueda.*` o CSVs antes de navegar a esas vistas.
  - Build determinista: dos ejecuciones seguidas de `npm run build` producen el mismo hash SHA-256 en todos los artefactos.
- **Cómo verificarlo:** Script Playwright midiendo `transferSize`, peticiones iniciales y determinismo de build.

---

#### `WP-18` — Páginas legales diferenciadas, titularidad honesta y pie sin duplicados
- **Impacto reclutador:** Medio · **Ola:** 2 · **Estimación:** 40 min de agente · **Dependencias:** `WP-00`.
- **Ficheros/carpetas que posee:**
  - `F:\Proyectos\ProyectoServidor\aprender\plataforma\legal\`
  - `F:\Proyectos\ProyectoServidor\aprender\legal.mjs`
  - `F:\Proyectos\ProyectoServidor\aprender\sitio\vistas\legal.js`
  - `F:\Proyectos\ProyectoServidor\aprender\sitio\vistas\quien-esta-detras.js`
- **Objetivo:** Sustituir los 4 textos idénticos de 378 caracteres (*«Aviso legal en preparación»*) por 4 páginas específicas y honestas adaptadas al estado real del proyecto (sitio educativo personal sin ánimo de lucro, sin cuentas ni cobros, sin cookies de rastreo, almacenamiento exclusivamente en `localStorage` del navegador, y bloque de datos LSSI leyendo `titular.json` cuando David los rellene sin inventar ninguno); y eliminar el enlace duplicado `Quién está detrás` del pie.
- **Criterio de aceptación comprobable:**
  - Las 4 rutas `#/legal/*` devuelven contenidos distintos, pertinentes y sin placeholders idénticos.
  - En el pie de página, `Quién está detrás` aparece exactamente 1 vez y el pie mantiene 4 columnas con ≤5 enlaces por columna.
- **Cómo verificarlo:** `node plataforma/legal/_comprobar.mjs` + Playwright verificando unicidad de textos y recuento de enlaces del pie.

---

#### `WP-19` — Puerta automatizada de accesibilidad WCAG 2.1 AA (claro + oscuro + teclado)
- **Impacto reclutador:** Alto (evidencia de ingeniería) · **Ola:** 2 · **Estimación:** 55 min de agente · **Dependencias:** `WP-00`.
- **Ficheros/carpetas que posee:**
  - `F:\Proyectos\ProyectoServidor\aprender\scripts\comprobar-accesibilidad.mjs`
  - `F:\Proyectos\ProyectoServidor\aprender\scripts\comprobar-contraste-temas.mjs`
- **Objetivo:** Crear una puerta determinista en Playwright que recorra las 12 vistas principales + los 7 casos HTML a 1280 y 390 px, en **modo claro y modo oscuro**, verificando: contraste calculado ≥4,5:1 en texto y ≥3:1 en controles (detectando regresiones como B-04), 0 objetivos táctiles <44 px en navegación móvil, 0 saltos de encabezados, 0 controles sin nombre accesible, 0 `outline` de foco en `<main>` y navegación completa por `Tab`/`Shift+Tab`/`Escape`/`Enter`.
- **Criterio de aceptación comprobable:**
  - Ejecutable vía `node scripts/comprobar-accesibilidad.mjs` con salida JSON estructurada (`informe-a11y.json`) y código de salida 1 ante cualquier violación.
  - Validada con un test negativo (inyectando una tarjeta blanca en oscuro confirma que el script falla).
- **Cómo verificarlo:** Ejecución positiva sobre el build integrado y prueba negativa controlada.

---

#### `WP-20` — Integración final, QA end-to-end, publicación verificada y dossier de evidencia medida
- **Impacto reclutador:** Crítico (cierre técnico) · **Ola:** 4 · **Estimación:** 75 min de agente · **Dependencias:** `WP-01` a `WP-19`.
- **Ficheros/carpetas que posee:**
  - `F:\Proyectos\ProyectoServidor\aprender\package.json` (alta de scripts unificados de QA)
  - `F:\Proyectos\ProyectoServidor\aprender\scripts\verificar-entrega-final.mjs`
  - `F:\Proyectos\data-school\INFORMES\EVIDENCIA-MEDIDA.md`
- **Objetivo:** Integrar todos los paquetes, ejecutar la batería completa de puertas (`npm run build`, `npm test`, `test:tipografia`, `test:usabilidad`, `test:estados`, `comprobar-accesibilidad`, `verificar-descargas --ejecutar`, `check:links`, presupuesto de rendimiento, sandbox SQL/Python y los 7 casos), generar capturas limpias a 1280×900 y 390×844 en claro y oscuro, y redactar `EVIDENCIA-MEDIDA.md` con tabla comparativa **Antes (2026-12-14) → Después** con cifras reales y reproducibles (pesos en KB, tiempos en ms, contraste mínimo, tests verdes, cobertura de conceptos y ZIPs) y límites honestos.
- **Criterio de aceptación comprobable:**
  - `node scripts/verificar-entrega-final.mjs` termina con código 0 y **0 fallos** en todas las puertas.
  - `EVIDENCIA-MEDIDA.md` cita los comandos literales, fechas y hashes de commit que permiten reproducir cada cifra.
  - Tras publicación (cuando David apruebe push), HTTP 200 en todas las rutas y los 7 casos en `https://erdeivih.github.io/data-school-site/`.
- **Cómo verificarlo:** Salida literal en verde de `verificar-entrega-final.mjs` y comprobación HTTP + Playwright contra la URL desplegada.

---

#### `WP-21` — Actualización del Portfolio (`data-school` + `datos/data-school-01..03`) y pestaña `evidencia.mdx` al nivel de OpoFuente
- **Impacto reclutador:** Crítico (cara visible ante reclutadores) · **Ola:** 4 · **Estimación:** 60 min de agente · **Dependencias:** `WP-20`.
- **Ficheros/carpetas que posee:**
  - `F:\Proyectos\portfolio\web\src\content\projects\data-school\` (`index.mdx`, `index.en.mdx`, nuevos `evidencia.mdx` y `evidencia.en.mdx`)
  - `F:\Proyectos\portfolio\web\src\content\datos\data-school-01\`, `data-school-02\`, `data-school-03\`
  - `F:\Proyectos\portfolio\web\src\data\enMarcha.ts`
  - `F:\Proyectos\portfolio\web\public\projects\data-school\` (nuevas capturas 1280/390 y `thumb.png`)
- **Objetivo:** Elevar la presencia de Data School en `erdeivih.github.io` exactamente al listón de OpoFuente:
  1. Corregir `enMarcha.ts:18` de `Datos · finanzas` / `Data · finance` → **`Datos · energía (PVPC)` / `Data · electricity (PVPC)`** y actualizar `casoUrl` de `data-school-01` a `casos/pvpc-luz.html`.
  2. Reconciliar `data-school-02` (F1) con `casos/f1.html`, completar `concepts` en `data-school-02` y `03`, corregir `acoté` (`data-school-03:74`) y los decimales ingleses en `claveEn` (`82.22`, `2,183` en lugar de `82,22`, `2.183`).
  3. Reescribir `projects/data-school/index.mdx` e `index.en.mdx`: eliminar la autocontradicción sobre datasets (*«no los genero yo»* vs *«10 datasets propios»*), actualizar cifras canónicas (464 fichas, 63 proyectos con verificador, 23 datasets CC0, 7 casos reales, SQL/Python en navegador), alinear `color` con la paleta definitiva, corregir `imageAlt` y `alt` en español dentro de `index.en.mdx`, y sustituir todas las capturas obsoletas por capturas nuevas a 1280 y 390 px (mostrando portada con sandbox, catálogo con miniaturas y caso PVPC).
  4. Crear **`evidencia.mdx` + `evidencia.en.mdx`** siguiendo la estructura de `opofuente/evidencia.mdx`: el problema, qué hace, cómo se mide (cifras de `EVIDENCIA-MEDIDA.md`: ejecución de código, verificación de ZIPs, rendimiento, accesibilidad, errores cazados y corregidos) y **resultado y límite honesto** (por qué los datasets sintéticos sirven para método y no para inferencia real, límites de Pyodide offline, falta de telemetría de uso).
- **Criterio de aceptación comprobable:**
  - `npm run build` de `F:\Proyectos\portfolio\web\` termina con código 0 y 0 avisos de esquema Astro/MDX.
  - 0 referencias a `Datos · finanzas` ni `casos/finanzas.html` en `portfolio/web/src/`.
  - 0 texto en español dentro de `index.en.mdx` ni `evidencia.en.mdx`.
  - La pestaña «Evidencia verificable» se renderiza en `/proyectos/data-school/` y `/en/projects/data-school/` con todas las capturas nuevas cargando a 200.
- **Cómo verificarlo:** Build local de Astro + Playwright verificando `/`, `/proyectos/data-school/`, `/en/projects/data-school/` y `/datos/data-school-01..03/` a 1280 y 390 px.

---

### Resumen ejecutivo de esfuerzo y paralelismo

| Ola | Paquetes | Agentes en paralelo | Tiempo crítico de la ola | Suma total de minutos de agente |
|---|---|---:|---:|---:|
| **Ola 0 (Fundaciones)** | `WP-00` | 1 | ~90 min | 90 min |
| **Ola 1 (Impacto reclutador)** | `WP-01`..`WP-07` | 7 | ~90 min | 515 min |
| **Ola 2 (Estudio, búsqueda, datos, perf, legal, a11y)** | `WP-08`..`WP-13`, `WP-17`, `WP-18`, `WP-19` | 9 | ~75 min | 525 min |
| **Ola 3 (Contenido y limpieza repos)** | `WP-14`, `WP-15` → `WP-16` | 2 → 1 | ~120 min *(en paralelo con Olas 0–2)* | 190 min |
| **Ola 4 (Integración QA y Portfolio)** | `WP-20` → `WP-21` | 1 → 1 | ~135 min | 135 min |
| **Total** | **22 paquetes independientes (0 solapes)** | Hasta **18 en paralelo** | **~5,5 h de reloj** | **1.455 min (~24,2 h-agente)** |

---

## 7. Índice de capturas de evidencia (`capturas/`)

Todas tomadas el 2026-12-14 en Edge/Chromium headless sobre las URLs reales publicadas:

- **Data School publicado (`https://erdeivih.github.io/data-school-site/`):**
  - Portada: [`01-portada-1280.png`](capturas/01-portada-1280.png), [`01-portada-1280-full.png`](capturas/01-portada-1280-full.png), [`01-portada-390.png`](capturas/01-portada-390.png), [`19-portada-oscuro-1280.png`](capturas/19-portada-oscuro-1280.png)
  - Temario: [`02-temario-1280.png`](capturas/02-temario-1280.png), [`02-temario-390.png`](capturas/02-temario-390.png)
  - Proyectos y P20: [`03-proyectos-1280.png`](capturas/03-proyectos-1280.png), [`03-proyectos-390.png`](capturas/03-proyectos-390.png), [`20-proyectos-oscuro-1280.png`](capturas/20-proyectos-oscuro-1280.png), [`04-proyecto-p20-1280.png`](capturas/04-proyecto-p20-1280.png), [`04-proyecto-p20-390.png`](capturas/04-proyecto-p20-390.png)
  - Rutas y Empezar: [`05-rutas-1280.png`](capturas/05-rutas-1280.png), [`05-rutas-390.png`](capturas/05-rutas-390.png), [`06-empezar-1280.png`](capturas/06-empezar-1280.png), [`06-empezar-390.png`](capturas/06-empezar-390.png)
  - Datasets, Progreso, Glosario, Lección y Búsqueda: [`07-datasets-1280.png`](capturas/07-datasets-1280.png), [`07-datasets-390.png`](capturas/07-datasets-390.png), [`08-progreso-1280.png`](capturas/08-progreso-1280.png), [`08-progreso-390.png`](capturas/08-progreso-390.png), [`09-glosario-1280.png`](capturas/09-glosario-1280.png), [`09-glosario-390.png`](capturas/09-glosario-390.png), [`17-leccion-1280.png`](capturas/17-leccion-1280.png), [`17-leccion-390.png`](capturas/17-leccion-390.png), [`18-buscar-sql-1280.png`](capturas/18-buscar-sql-1280.png), [`18-buscar-sql-390.png`](capturas/18-buscar-sql-390.png)
  - Casos HTML: [`10-caso-finanzas-1280.png`](capturas/10-caso-finanzas-1280.png), [`10-caso-finanzas-1280-full.png`](capturas/10-caso-finanzas-1280-full.png), [`10-caso-finanzas-390.png`](capturas/10-caso-finanzas-390.png), [`11-caso-f1-1280.png`](capturas/11-caso-f1-1280.png), [`12-caso-airbnb-1280.png`](capturas/12-caso-airbnb-1280.png), [`13-caso-taxis-1280.png`](capturas/13-caso-taxis-1280.png)
- **Portfolio (`https://erdeivih.github.io/`):**
  - Referencia OpoFuente: [`14-portfolio-opofuente-1280.png`](capturas/14-portfolio-opofuente-1280.png), [`14-portfolio-opofuente-1280-full.png`](capturas/14-portfolio-opofuente-1280-full.png), [`14-portfolio-opofuente-390.png`](capturas/14-portfolio-opofuente-390.png)
  - Ficha actual Data School y portada portfolio: [`15-portfolio-dataschool-1280.png`](capturas/15-portfolio-dataschool-1280.png), [`15-portfolio-dataschool-1280-full.png`](capturas/15-portfolio-dataschool-1280-full.png), [`15-portfolio-dataschool-390.png`](capturas/15-portfolio-dataschool-390.png), [`16-portfolio-home-1280.png`](capturas/16-portfolio-home-1280.png)
