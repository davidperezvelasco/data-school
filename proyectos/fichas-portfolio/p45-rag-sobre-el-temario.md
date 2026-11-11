# P45 · RAG sobre el propio temario

| Campo | Valor |
| --- | --- |
| ID | P45 |
| Ruta | ciencia |
| Nivel | avanzado |
| Roles | ingeniero de IA |
| Tiempo | 14 h |
| Dataset local | `documentos-corpus` (120 filas × 5 columnas, CC0-1.0; la copia local no está en `datasets/csv/`) |
| API real | `huggingface-hub` (sin clave; licencia por ítem, el modelo de embeddings declara apache-2.0) |
| Entregable | demo que responde preguntas con el contexto recuperado y su evaluación |

## Qué demuestra

Que un RAG se juzga por su recuperación y su evaluación, no por una respuesta que suena bien. Que
declaras el troceado, guardas el origen de cada fragmento, citas el fragmento que sostiene la respuesta
y distingues «no está en el corpus» de inventar. Y que reconoces el tamaño del juguete: 120 documentos
sintéticos no son el temario real del curso, y cualquier conclusión sobre «el sistema funciona» tiene ese
tamaño detrás.

## Enunciado

El CSV trae 120 documentos breves sobre seis temas, con título, texto de 2 a 4 frases, tema y nivel.
Construye un RAG completo: **trocear** el corpus con un criterio declarado, **indexar** los fragmentos
con su documento de origen y su tema, **recuperar** los más cercanos a una pregunta y **responder**
citando el fragmento. Cierra con una batería de preguntas que mida aciertos, citas correctas y falsos «no
sé».

La dificultad está en la evaluación y en el troceado, no en la demo. Los documentos son cortos (23–74
palabras): un chunk por documento puede ser correcto, pero si se parte por frases hay que declarar el
tamaño y el solapamiento sin cortar frases a la mitad. La batería se escribe **antes** de mirar los
resultados, incluye preguntas sin respuesta en el corpus y no cuenta como acierto una respuesta sin cita.
El corpus tiene frases de repertorio compartidas entre documentos: el mismo fragmento puede recuperarse
desde varios, y eso hay que saberlo al interpretar la cita.

Lo local es de práctica: el CSV es sintético, con semilla fija y CC0-1.0, y **no es el temario del
portal** (el temario real son 459 fichas de `contenido/`). El dato real que se usa es el modelo de
embeddings de `huggingface-hub`, sin clave, `all-MiniLM-L6-v2`, apache-2.0; sin red se entrega con
embeddings calculados en local y se declara el modo. Ningún LLM grande se ejecuta aquí: la respuesta se
compone con el contexto recuperado.

## Datos y preparación

- **Dataset:** `documentos-corpus` — **120 filas** y **5 columnas** (`id`, `titulo`, `texto`, `tema`,
  `nivel`); sintético, semilla 20261113 y CC0-1.0. La copia local no está en `datasets/csv/`: las cifras
  vienen de la ficha del dataset del portal (`docs/fichas-proyecto/documentos-corpus.md`, solo lectura) y
  no se enlaza un CSV que no existe.
- **Estructura:** `id` único (`DOC001`–`DOC120`), sin nulos. No hay fecha, autor, URL de origen ni
  idioma declarado; el texto está en castellano.
- **Temas:** 20 documentos por tema — `datos`, `f1`, `futbol`, `finanzas`, `energia` y `salud`. El
  vocabulario de cada tema es propio, así que el tema se deduce del texto; sirve para clasificación y
  para recuperación.
- **Niveles:** básico 42, intermedio 42 y avanzado 36; dentro de cada tema, 7 básicos, 7 intermedios y 6
  avanzados.
- **Tamaño:** textos de 23 a 74 palabras (2 a 4 frases). **115 textos únicos** y **30 títulos únicos**
  para 120 documentos (5 por tema): el título no identifica el documento.
- **Frases de repertorio:** cada tema tiene 8 frases y 5 títulos. Los documentos mezclan 2–4 frases sin
  repetirlas dentro del mismo documento, pero las frases se repiten entre documentos: un fragmento
  recuperado puede aparecer en varios.
- **Índice:** guarda fragmento, `id` del documento de origen y tema. Sin esas tres cosas no se puede
  citar ni auditar la recuperación.
- **API real — `huggingface-hub` (Hugging Face Hub):** <https://huggingface.co/api/>. Sin clave. Los
  términos del Hub rigen el servicio y la licencia de cada ítem se declara en su ficha; se usa solo lo
  que permita uso educativo no comercial con atribución. `all-MiniLM-L6-v2` declara **apache-2.0** y se
  cita con su licencia.
- **Lo que no hay:** documentos largos, metadatos de fuente, enlaces, fechas, autores, permisos ni
  relación con las fichas reales del portal. No hay grafo de conocimiento ni citas.
- **Declaración obligatoria:** el corpus es sintético y **no es el temario real** del portal; sirve para
  aprender el flujo, no para responder sobre el contenido del curso.

## Código y lecciones por paso

El proyecto completo está en
[`p45-rag-sobre-el-temario/codigo/`](../p45-rag-sobre-el-temario/codigo/README.md) y se descarga entero en
[`p45-rag-sobre-el-temario-codigo.zip`](../p45-rag-sobre-el-temario/p45-rag-sobre-el-temario-codigo.zip).
`python verificar.py` deja **22 comprobaciones** en verde (solo stdout, sin red): 120 documentos con 6
temas × 20, 30 títulos únicos y 115 textos únicos; el troceado es **1 fragmento por documento** (máximo
80 palabras, solapamiento 0) y el índice guarda documento, tema y vector tf-idf (897 términos). La batería
de 12 preguntas —**9 contestables y 3 sin respuesta**— acierta **9/9 y 3/3** con 9 citas correctas y 0
falsos «no sé». La salida real está en `resultados/ejemplo-salida.txt`.

| Paso del código | Qué hace | Lección del temario |
| --- | --- | --- |
| 1 · Corpus y recuentos | Validar el corpus antes de indexar | [Chunking y embeddings](../../conceptos/f08/chunking-y-embeddings.md) |
| 2 · Troceado declarado | Unidad, máximo y solapamiento escritos | [Chunking y embeddings](../../conceptos/f08/chunking-y-embeddings.md) |
| 3 · Índice con origen | Fragmento, documento y tema inseparables | [Arquitectura de un RAG](../../conceptos/f08/rag-arquitectura.md) |
| 4 · Recuperación vectorial | Cos mínimo y top-k con el id | [Índices y búsqueda en texto](../../conceptos/f10/indices-y-busqueda-en-texto.md) |
| 5 · Responder citando | La cita es la prueba de la respuesta | [Evaluación de RAG](../../conceptos/f08/evaluacion-de-rag.md) |
| 6 · «No está en el corpus» | Umbral y preguntas sin respuesta | [Evaluación de RAG](../../conceptos/f08/evaluacion-de-rag.md) |
| 7 · Batería completa | Aciertos, citas y falsos «no sé» | [Métricas de ranking](../../conceptos/f06/metricas-de-ranking.md) |

## Roadmap de 3 fases

| Fase | Objetivo | Entregable |
| --- | --- | --- |
| 1 · Trocear | dividir el corpus y elegir el tamaño de fragmento | corpus troceado con su criterio |
| 2 · Recuperar | indexar y recuperar los fragmentos relevantes | índice y búsqueda funcionando |
| 3 · Evaluar | responder con contexto y medir aciertos | demo con su batería de preguntas |

## Hitos

| Hito | Título | Criterio de cierre |
| --- | --- | --- |
| H1 | Trocear el corpus | declara el tamaño de fragmento y no parte frases a la mitad |
| H2 | Construir el índice | indexa los fragmentos y guarda su origen |
| H3 | Responder con contexto | cada respuesta cita el fragmento recuperado |
| H4 | Evaluar el RAG | mide aciertos y declara las preguntas sin respuesta |

## Criterios de terminado

> **Criterio del catálogo:** «La demo cita el fragmento recuperado y la evaluación mide aciertos; sin
> clave se entrega con embeddings locales y con Hugging Face se demuestra el mismo índice con un modelo
> descargado, declarando las preguntas sin respuesta sobre el CSV local.»

- [ ] El validador comprueba 120 filas, 5 columnas, `id` única, 20 documentos por tema, niveles y 115
      textos únicos; devuelve 0 solo si todo cuadra.
- [ ] El criterio de troceado está escrito (tamaño, solapamiento y por qué) y no corta frases a la mitad.
- [ ] El índice guarda el documento de origen y el tema de cada fragmento, y la búsqueda devuelve el `id`
      además del texto.
- [ ] Cada respuesta cita el fragmento recuperado; las preguntas sin respuesta en el corpus se responden
      «no está» y se cuentan aparte.
- [ ] La batería de evaluación está completa (aciertos, fallos y no contestables) y se puede reejecutar;
      no se eligen solo las preguntas que salen bien.
- [ ] El README dice que el corpus es sintético y no es el temario real, y cita el modelo y su licencia
      (apache-2.0) sin ninguna clave real.
- [ ] La demo funciona en los dos modos declarados: embeddings locales y modelo descargado del Hub.

## Entregables

- Código: `cargar.py`, `trocear.py`, `indice.py` (construcción y búsqueda), `responder.py`,
  `evaluar.py` y `verificar.py`.
- `data/fragmentos.csv` (fragmento, documento, tema) y `data/indice/` con el índice serializado.
- `resultados/preguntas.csv` (pregunta, respuesta, fragmento citado, acierto) y
  `resultados/evaluacion.json` con aciertos, citas correctas y no contestables.
- `demo.md` o cuaderno con tres preguntas de ejemplo y su traza de recuperación.
- `README.md` con comandos, criterio de troceado, evaluación, licencia y límites.

## Rúbrica

| ID | Criterio | Peso | % | Cómo se comprueba |
| --- | --- | --- | --- | --- |
| R1 | trocea en fragmentos con criterio | 3 | 25 % | autoevaluado: tamaño y solapamiento escritos, y la comprobación de que no se cortan frases |
| R2 | usa embeddings y búsqueda vectorial | 3 | 25 % | autoevaluado: cada fragmento tiene vector y la búsqueda devuelve los más cercanos con su `id` |
| R3 | responde con el contexto recuperado | 3 | 25 % | automático: `verificar.py` comprueba que toda respuesta cita un fragmento que está en el índice |
| R4 | evalúa con preguntas | 3 | 25 % | autoevaluado: la batería completa está en el repo, con aciertos, fallos y no contestables |

## Riesgos típicos

- **Creer que el corpus es el temario:** es un sustituto sintético; las respuestas no valen sobre las
  fichas reales de `contenido/`.
- **Documentos diminutos:** 23–74 palabras; trocear por frases sin criterio deja fragmentos sin contexto
  suficiente.
- **Título como clave:** solo hay 30 títulos para 120 documentos; usarlo como identificador mezcla
  documentos.
- **Frases repetidas:** 5 textos duplicados y frases compartidas entre documentos; el mismo fragmento
  puede recuperarse desde varios y la cita hay que leerla con eso en cuenta.
- **Evaluación a la carta:** elegir preguntas fáciles o contar como acierto una respuesta sin cita. La
  batería se escribe antes.
- **«No sé» que no existe:** si todas las preguntas tienen respuesta en el corpus, no se prueba el caso
  importante.
- **Índice sin origen:** guardar solo el texto del fragmento impide citar y auditar; el `id` y el tema
  van con cada fragmento.
- **Licencia y claves:** el modelo se usa con su licencia y su cita; ninguna clave real entra en el
  repositorio.

## Repositorios que te sirven para esto

Consulta documentada (RAG local de Inforepositorios, 2026-11-06):
`python F:\Inforepositorios\consultar.py "RAG con embeddings y base de datos vectorial" -n 5 --json` · o `node tools/sugerir-repos.mjs P45`.

- **RAGFlow** (<https://github.com/infiniflow/ragflow>) — motor RAG completo con fragmentación por plantillas y citas trazables: sirve de referencia de arquitectura y para contrastar tu implementación mínima. Licencia Apache-2.0; límite: es una plataforma grande; para un corpus de 120 documentos es sobredimensionada.
- **KiviDB** (<https://github.com/kividbio/kividb>) — base de datos compatible con Redis con búsqueda vectorial HNSW integrada: alternativa local para el índice vectorial del proyecto (no la devuelve esta consulta; está en la categoría datos-y-bases-de-datos). Licencia AGPL-3.0; límite: es una base de datos completa, no una librería de embeddings; AGPL-3.0 condiciona el despliegue.

Solo se pega lo que sirve; el resto de resultados de la consulta se descartó. El contrato del hueco y cómo se rellena están en
[`RAG-REPOSITORIOS.md`](../RAG-REPOSITORIOS.md).
## Enlaces

- Ficha del dataset en el portal: `docs/fichas-proyecto/documentos-corpus.md` (solo lectura; no viaja al
  repositorio).
- [P46 · Agentes con herramientas](p46-agentes-con-herramientas.md) — el mismo corpus, con agente encima
  del índice.
- [Plantilla de las fichas](../fichas-ideas/PLANTILLA.md)
- [Código ejecutable](../p45-rag-sobre-el-temario/codigo/README.md) — instalación, ejecución y
  `verificar.py` offline con 22 comprobaciones.
- [ZIP del código](../p45-rag-sobre-el-temario/p45-rag-sobre-el-temario-codigo.zip) — la carpeta entera,
  lista para descargar y ejecutar.
- [Índice de la tanda de portfolio](README.md)
