# Especificación — Data School

Estado: **borrador para revisar**. Proyecto nuevo, sin material previo en el disco: se construye desde cero.

---

# Vuelta de academia (2026-11-14) — mapa nuevo

**Por qué.** La revisión de David y las dos revisiones por CLI (`INFORMES/REVISION-CLI-2026-11-14.md`)
coinciden: el sitio funciona como **índice de ficheros**, no como **academia**. El contenido está;
lo que falta es la entrada, la relación entre las piezas y el lenguaje. Esta sección **sustituye el
mapa de pantallas de la tanda anterior**; el modelo de datos (rutas, recursos, proyectos, datasets,
progreso) sigue vigente.

## Decisión de producto

1. **La portada orienta, no lista.** Tres niveles —**Básico, Intermedio, Avanzado**— cada uno con
   qué se aprende y cuántos temas tiene, más «cómo funciona esto» en tres pasos:
   *aprender → practicar → demostrar*.
2. **El temario se entra por nivel**, no por un árbol de 13 fases a la izquierda. El árbol completo
   queda como «ver todo el temario» dentro de `#/temario`.
3. **Buscador en la cabecera**, en todas las pantallas. A 390 px, segunda fila de la cabecera; a
   1280 px, en la misma fila que la navegación. Se retira el buscador del lateral.
4. **Menú superior a cinco entradas**: Temario · Proyectos · Rutas · Mi progreso · Glosario.
   «Pendientes», «Método» y «Aprender» se alcanzan desde Temario y desde el pie.
5. **«Entrada con usuario» = perfil local**, sin contraseña: el sitio no tiene backend
   (`config.js`, `api: ""`) y no se va a fingir una cuenta. El perfil guarda avances en este
   navegador, se puede exportar e importar, y la interfaz lo dice con todas las letras. Una cuenta
   real con recuperación y sincronización exige un servicio externo: **fuera de alcance**.
6. **El aviso de conexión sale del cuerpo de lectura**: pasa al pie de la lección y al área de
   estado, nunca entre el titular y el primer párrafo.
7. **Anglicismos**: en la interfaz se escribe en español y el término inglés, cuando ayuda, va entre
   paréntesis la primera vez (*conjunto de datos (dataset)*, *prueba corta (quiz)*). Los
   identificadores de código y los nombres de herramienta no se traducen.
8. **Pie en cuatro grupos**: Academia · Tu progreso · Ayuda · Legal y privacidad, con cinco enlaces
   como máximo por grupo. Las páginas internas de muestra salen del pie.

## Mapa de pantallas

| # | Pantalla | Ruta | Qué tiene que lograr |
|---|---|---|---|
| 1 | Inicio de academia | `#/` | Que en una pantalla se entienda qué es, por dónde empezar y cuánto hay |
| 2 | Temario por niveles | `#/temario` | Tres niveles con sus fases y temas; el árbol completo, accesible pero no impuesto |
| 3 | Proyectos | `#/proyectos` | Qué se construye, con qué nivel y con qué temas se relaciona |
| 4 | Lección | `#/aprender/…` | Leer sin interrupciones; sin aviso de conexión entre titular y primer párrafo |
| 5 | Buscar | `#/buscar` | Buscar desde cualquier pantalla, desde la cabecera |
| 6 | Mi progreso | `#/progreso` | Qué llevas hecho, en este navegador, con copia exportable |
| 7 | Pie | — | Cierre de academia: identidad, grupos, legal |

## Criterios de aceptación (medibles)

| Criterio | 390×844 | 1280×900 |
|---|---|---|
| Buscador en la cabecera | visible sin abrir nada | en la fila de navegación, ≥240 px |
| Buscador duplicado | 0 campos de búsqueda en el lateral | 0 |
| Menú superior | 5 entradas | 5 entradas |
| Portada con tres niveles | los tres, apilados, primero cabe en pantalla | los tres en una fila |
| Temario por niveles | tres bloques apilados, 0 desbordamiento horizontal | tres columnas |
| Cada tema aparece en un nivel | 0 lecciones huérfanas | 0 |
| Aviso de conexión en el cuerpo | 0 entre `h1` y primer párrafo | 0 |
| Pie | 4 grupos, ≤5 enlaces cada uno | 4 columnas |
| Anglicismos en la navegación | 0 sin traducir | 0 |
| Enlaces anteriores | siguen funcionando | siguen funcionando |

## Alcance de esta vuelta y lo que queda

**Entra ahora:** buscador en cabecera y fuera del lateral (1), menú a cinco entradas (4), portada de
academia con tres niveles y «cómo funciona» (1), `#/temario` por niveles (2), aviso de conexión
fuera del cuerpo (6), pie en cuatro grupos (8), etiquetas de navegación en español (7).

**Queda para la siguiente, con motivo:** relación completa tema ↔ proyecto en los 63 proyectos
(exige trabajo editorial, no se puede inferir sin inventar), traducción de los títulos de contenido
(351 lecciones; se hace por lotes con revisión), y cuentas reales (necesitan backend).


## Objetivo

Una **academia de datos**: el sitio donde David aprende a ser *data engineer*, *data scientist* y *AI engineer*, con las tres rutas en una sola casa y los mejores recursos que existen en internet, ordenados y verificados.

No es un curso. Es **el índice maestro**: qué aprender, en qué orden, con qué recurso, con qué dataset y con qué proyecto para demostrarlo.

## Qué significa «todo en uno»

El producto tiene cinco piezas, y todas cuelgan del mismo modelo de datos:

1. **Rutas** — itinerarios por perfil: data engineer, data scientist, AI engineer. Y los puntos donde se cruzan.
2. **Recursos** — cursos, documentación, vídeos, libros, artículos, repositorios. **Enlazados, no copiados** (ver riesgos).
3. **Proyectos** — qué construir para demostrar cada tramo, con su enunciado, sus criterios de terminado y su nivel.
4. **Datasets** — conjuntos de datos reales, con su licencia, su tamaño y para qué sirven.
5. **Progreso y apuntes** — qué está estudiado, qué está practicado, qué está demostrado con un proyecto.

**La regla de oro**: un recurso sin licencia clara no entra; un temario ajeno no se copia, se enlaza y se resume con criterio propio.

## Familia y recetas

Familias **F (documentación)** para el catálogo, **A (panel)** para el progreso y **B (SaaS)** para rutas e itinerarios. Ver `F:\Inforepositorios\indice\RECETAS-UI.md`.

Para el diseño visual: existen ya las skills `claude-design`, `claude-design-system` y `claude-dashboard` instaladas en DSH. **Hay que crear el sistema de diseño antes de la primera pantalla**, no después.

## Pantallas de esta tanda

### 1. Portada
- [ ] Las tres rutas presentadas en una línea cada una
- [ ] Qué toca hoy: el siguiente paso pendiente
- [ ] Estado vacío: «todavía no has elegido ruta»

### 2. Lista de rutas
- [ ] Las tres rutas con su duración estimada y su nivel de entrada
- [ ] Qué comparten y en qué se separan

### 3. Ficha de ruta (itinerario)
- [ ] Tramos ordenados, con sus recursos y sus proyectos
- [ ] Marca de lo completado
- [ ] Qué requisito tiene cada tramo

### 4. Ficha de recurso
- [ ] Tipo, idioma, duración, coste, licencia
- [ ] A qué tramo sirve
- [ ] **Enlace original** y fecha en que se comprobó que sigue vivo
- [ ] Estado vacío para recurso caído: marcar, no ocultar

### 5. Catálogo de proyectos
- [ ] Enunciado, nivel y criterios de terminado
- [ ] Qué demuestra y a qué tramo pertenece

### 6. Catálogo de datasets
- [ ] Licencia, tamaño, dominio y dificultad
- [ ] Para qué proyecto sirve

### 7. Mi progreso
- [ ] Por ruta, por tramo y total
- [ ] Qué está pendiente y qué está demostrado

## Estados obligatorios

- [ ] Vacío · [ ] Cargando · [ ] Error · [ ] Sin permiso · [ ] **Enlace caído** (propio de este producto)

## Decisiones que hay que tomar antes de construir

| Decisión | Por qué manda | Estado |
|---|---|---|
| ¿Tres rutas separadas o una sola con tres salidas? | decide el modelo entero | **pendiente** |
| ¿El progreso es por recurso, por tramo o por proyecto? | decide la pantalla de progreso | **pendiente** |
| ¿Los apuntes son texto propio dentro de la plataforma, o enlaces a un cuaderno externo? | decide si hay editor | **pendiente** |
| ¿Los datasets se enlazan o se descargan a un almacén local? | decide coste de disco y de mantenimiento | **pendiente** |
| ¿El catálogo es privado o público? | decide si hay cuentas | **pendiente** |

## Fuentes candidatas — **el agente debe verificarlas una a una antes de darlas por buenas**

Ninguna de estas está comprobada todavía. Todas entran como **candidatas**, y cada una necesita: licencia, si el contenido es gratis o de pago, idioma, y si sigue viva.

- **Itinerarios**: roadmap.sh, DataTalksClub (DE Zoomcamp), MIT OCW, freeCodeCamp, Kaggle Learn, dbt Learn, Google Cloud Skills Boost.
- **Cursos y vídeos**: Coursera, edX, DeepLearning.AI, fast.ai, YouTube (canales técnicos).
- **Libros y documentación**: documentación oficial de las herramientas (Python, SQL, dbt, Spark, Airflow, DuckDB) y libros abiertos.
- **Datasets**: Kaggle, Hugging Face Datasets, data.gov, datos.gob.es, UCI ML Repository, IMDb/otros dominios de práctica.
- **Papers**: arXiv, Papers with Code.

El agente **no puede copiar el temario de un curso**: enlaza, resume con sus palabras y acredita la fuente.

## Riesgos

- **Derechos de autor.** Enlazar y resumir está bien; copiar temarios, vídeos o PDFs ajenos, no. Un recurso de pago solo se enlaza.
- **Enlaces que mueren.** Hace falta un comprobador de enlaces y una fecha de última comprobación por recurso. Sin eso, el catálogo se pudre en meses.
- **Anuncios de «aprende IA en 3 meses».** El criterio de calidad no son las vistas: es si el recurso enseña y si se puede verificar.
- **Sobreabundancia.** Cien recursos por tramo paralizan. La regla: **un principal y dos alternativas por tramo**, no veinte.

## Puertas antes de dar una pantalla por buena

1. Pruebas en verde.
2. Comprobador de enlaces ejecutado: 0 enlaces caídos sin marcar.
3. `ai-design-check` o la lista de diez de las recetas.
4. Ojos frescos con este fichero y una captura.

## Primera tarea

**Investigar y verificar fuentes.** Antes de escribir una sola pantalla: comprobar las candidatas de arriba, descartar las muertas o de pago sin avisar, y escribir `FUENTES.md` con licencia, idioma, coste y estado de cada una. Solo después se decide el modelo de datos.

## Decisión de David (2026-11-04): una ruta, tres salidas

La pregunta era «¿tres rutas separadas o una sola con tres salidas?». **Resuelto: un tronco común y tres salidas.**

### Qué significa, en claro

No son tres itinerarios independientes. Es **un camino común** (la base que comparten los tres perfiles: Python, SQL, estadística, git, tratamiento de datos) y, al terminarlo, **tres puertas**: data engineer, data scientist y AI engineer.

### Por qué

Data engineer, data scientist y AI comparten la mayor parte de la base. Tres rutas separadas **duplicarían esa base tres veces** y obligarían a mantener tres catálogos de recursos que se solapan. Un tronco con tres salidas enseña lo común una vez y no obliga a elegir perfil antes de saber si te gusta.

### Consecuencias en el modelo y en la interfaz

- Un **tronco** con sus hitos, requisito para abrir las salidas.
- **Tres salidas** especializadas, cada una con sus recursos y proyectos.
- Un recurso o un proyecto puede servir al tronco **y** a una o varias salidas: misma tabla, relaciones.
- La portada enseña el tronco y las tres salidas; el progreso se mide **en el tronco y en la salida elegida**.
- El semáforo de estados del sistema de diseño (`verified` / `pending` / `broken`) se mantiene.

Con esto, la decisión 1 queda cerrada y se desbloquea el modelo de datos. Las otras cuatro decisiones (progreso por recurso/tramo/proyecto, apuntes dentro o fuera, datasets enlazados o locales, catálogo público o privado) se resuelven en la siguiente sesión **con criterio del agente**: recomienda y sigue.


## Interfaz — tanda de tipografía y tres pantallas (2026-11-13)

El contrato de interfaz de esta tanda vive en el repositorio de la aplicación:
`F:\Proyectos\ProyectoServidor\aprender\ESPECIFICACION.md`. Allí están las pantallas, la
composición de cada una, los estados, los tokens tipográficos y las medidas antes/después. Lo que
sigue es el resumen que se entrega aquí, junto con `UI-REPORT.md`, `medicion.json` y `capturas/`.

**Las tres pantallas de esta tanda** (no se rediseñan las demás; heredan el sistema):

| Pantalla | Ruta | Estados cubiertos |
|---|---|---|
| Portada | `#/` | carga, error de catálogo |
| Índice de paquetes (63 proyectos) | `#/proyectos` | carga, vacío sin datos, vacío con filtros, error |
| Ficha P20 | `#/proyectos/P20` | carga, dato ausente (no se inventa), **proyecto inexistente** (nuevo) |

**Sistema tipográfico (medible, no estético):** una escala de cuatro pasos con H1 34 px a 390 y
43,5 px a 1280; lectura a 66–72 caracteres por línea a 1280; ninguna tabla obliga a desplazarse a
390 px (las anchas se apilan con el rótulo de su columna); los bloques de código que desbordan
llevan aviso «desliza →» y se recorren con teclado; todo encabezado tiene ancla estable derivada de
su texto.

**Fuera de alcance:** el contenido de los paquetes (`proyectos/`, `contenido/`, `datos/`, ZIP de
`recursos/`), los verificadores, la lógica de progreso/entrega y el cobro. No se añaden
dependencias.
