# P44 · LLM por dentro: tokenizador BPE, atención y generación

| Campo | Valor |
| --- | --- |
| ID | P44 |
| Ruta | ciencia |
| Nivel | avanzado |
| Roles | ingeniero de IA |
| Tiempo | 14 h |
| Dataset local | `resenas-texto` (600 filas × 5 columnas, CC0-1.0; la copia local no está en `datasets/csv/`) |
| API real | `arxiv` (sin clave; metadatos CC0 1.0), `semantic-scholar` (clave gratuita personal; datos CC BY-NC u ODC-BY con atribución) |
| Entregable | repo con el tokenizador, la atención implementada y un cuaderno de generación |

## Qué demuestra

Que un LLM se entiende construyendo sus tres piezas: el tokenizador que convierte texto en ids, la
atención que mezcla posiciones y la generación que predice el siguiente token. Que compruebas lo que
implementas con números —el tokenizador reconstruye, los pesos de atención suman uno, la perplejidad se
mide sobre texto no visto— y que citas los papers con su licencia en vez de decir «lo he leído». Es la
ficha que separa a quien usa una API de quien sabe qué hay dentro.

## Enunciado

Con las 600 reseñas sintéticas del CSV, entrena un **tokenizador BPE pequeño** con la parte de
entrenamiento, comprueba que reconstruye el texto y reporta el vocabulario y los tokens por palabra.
Después implementa la **atención escalada** a mano —consulta, clave y valor— y verifica que cada fila de
pesos suma uno. Por último, entrena o carga un modelo diminuto, **genera texto** y mide la
**perplejidad** sobre la parte no vista con dos tamaños de contexto.

La dificultad está en no hacer trampa en cada paso. El tokenizador se entrena **solo con el train**;
entrenarlo con todo el corpus y medir perplejidad en el resto es fuga. La atención se implementa, no se
importa: si los pesos no suman uno, el softmax está mal y la comprobación lo caza. Y la perplejidad de
un modelo diminuto sobre un corpus de 110 palabras distintas es alta y no se compara con la de un LLM
real: es una medida interna del experimento, y se escribe así.

Lo local es de práctica: el CSV es sintético, con semilla fija y CC0-1.0. El dato real son los papers:
`arxiv` da metadatos sin clave para citar las fuentes de BPE, atención y perplejidad, y
`semantic-scholar` permite contrastar las citas con su clave gratuita. Ningún modelo grande se ejecuta
aquí: el alcance es un cuaderno de construcción.

## Datos y preparación

- **Dataset:** `resenas-texto` — **600 filas** y **5 columnas** (`id`, `texto`, `etiqueta`,
  `longitud_palabras`, `canal`); sintético, semilla 20261109 y CC0-1.0. La copia local no está en
  `datasets/csv/`: las cifras vienen de la ficha del dataset del portal
  (`docs/fichas-proyecto/resenas-texto.md`, solo lectura) y no se enlaza un CSV que no existe.
- **Estructura:** `id` único (`R0001`–`R0600`), sin nulos. Textos de 8–14 palabras y **110 palabras
  distintas** en todo el corpus: un vocabulario minúsculo para entrenar BPE, y eso se declara.
- **Repeticiones:** 367 textos únicos de 600 (38,8 %) y 177 primeras frases únicas. La partición para
  train y evaluación se fija antes de entrenar el tokenizador y se agrupa por texto para no repetir
  plantillas en los dos lados.
- **Etiquetas:** positiva 241, negativa 188 y neutra 171. La etiqueta no se usa para el modelo de
  lenguaje: el texto se trata como texto; se conserva por trazabilidad.
- **Orden del corpus:** el tokenizador aprende de las secuencias de entrenamiento; el orden de las filas
  no es una variable y se baraja con semilla declarada.
- **API real — `arxiv` (arXiv):** <https://export.arxiv.org/api/>. Sin clave. Los metadatos descriptivos
  de arXiv se pueden usar, almacenar, transformar y compartir bajo CC0 1.0; el contenido de los
  e-prints se usa para uso personal o investigación citando la fuente. Se citan y se enlazan, no se
  copian los PDF al repositorio.
- **API real — `semantic-scholar` (Semantic Scholar):** <https://api.semanticscholar.org/graph/v1/>.
  Clave gratuita por registro. Los datos se rigen por la licencia que acompaña a cada registro
  (CC BY-NC u ODC-BY) y se atribuyen; la clave es personal y no se comparte. Sirve para contrastar las
  citas de los tres papers que fundamentan el cuaderno.
- **Lo que no hay:** reseñas largas, vocabulario amplio ni corpus externo. Tampoco hay modelos
  preentrenados incluidos: el modelo es diminuto y se entrena o se carga con licencia declarada.
- **Límite de la medición:** la perplejidad de este modelo no es comparable con la de un LLM real. Es
  una medida interna para comparar dos tamaños de contexto sobre el mismo corpus.

## Código y lecciones por paso

El proyecto completo está en
[`p44-llm-por-dentro/codigo/`](../p44-llm-por-dentro/codigo/README.md) y se descarga entero en
[`p44-llm-por-dentro-codigo.zip`](../p44-llm-por-dentro/p44-llm-por-dentro-codigo.zip).
`python verificar.py` deja **22 comprobaciones** en verde (solo stdout, sin red): el BPE se entrena solo
con el train y da **300 símbolos / 265 fusiones** idénticas al reentrenar, reconstruye **182/182** textos
de test, la atención de 8 × 8 tiene todas las filas sumando 1 con tolerancia 1e-12, y la perplejidad
sobre el test baja de **124,184** (contexto 1) a **5,915** (contexto 2). La salida real está en
`resultados/ejemplo-salida.txt`.

| Paso del código | Qué hace | Lección del temario |
| --- | --- | --- |
| 1 · CSV y partición | Partir agrupando por texto, sin fuga de plantillas | [Fuga de datos](../../conceptos/f05/fuga-de-datos.md) |
| 2 · Entrenar el BPE | Fusiones, vocabulario y tokens por palabra | [Tokenización](../../conceptos/f07/tokenizacion.md) |
| 3 · Reconstruir el texto | Un vocabulario mal cerrado pierde caracteres | [Tokenización](../../conceptos/f07/tokenizacion.md) |
| 4 · Atención escalada | Consulta, clave, valor y softmax a mano | [Atención](../../conceptos/f07/atencion.md) |
| 5 · Comprobar las sumas | Si los pesos no suman uno, el softmax está mal | [Transformers](../../conceptos/f07/transformers.md) |
| 6 · Perplejidad con contexto | Entropía y log-verosimilitud sobre texto no visto | [Entropía e información](../../conceptos/f01/entropia-e-informacion.md) |
| 7 · Generar texto | Un modelo diminuto repite y deforma; se declara | [Transformers](../../conceptos/f07/transformers.md) |
| 8 · Fixtures de las APIs | Metadatos con licencia, sin claves ni red | [APIs y peticiones HTTP](../../conceptos/f03/apis-y-peticiones-http.md) |

## Roadmap de 3 fases

| Fase | Objetivo | Entregable |
| --- | --- | --- |
| 1 · Tokenizar | entrenar un BPE pequeño y comprobar que reconstruye | tokenizador con su vocabulario |
| 2 · Atender | implementar la atención y verificar que suma uno | atención con sus pesos comprobados |
| 3 · Generar | generar texto y medir perplejidad con el contexto | cuaderno de generación y perplejidad |

## Hitos

| Hito | Título | Criterio de cierre |
| --- | --- | --- |
| H1 | Entrenar el tokenizador | el BPE se entrena con el corpus y reconstruye el texto |
| H2 | Implementar la atención | los pesos de cada consulta suman uno |
| H3 | Generar y medir perplejidad | genera texto y la perplejidad se mide sobre una parte no vista |
| H4 | Medir el contexto | compara la perplejidad con dos tamaños de contexto |

## Criterios de terminado

> **Criterio del catálogo:** «El repo entrena el tokenizador con el corpus local, la atención devuelve
> pesos que suman uno y la perplejidad se mide sobre el CSV local; arXiv da los papers sin clave y con
> la clave gratuita de Semantic Scholar se contrastan además las citas.»

- [ ] El tokenizador BPE se entrena **solo con la parte de entrenamiento**, su vocabulario está fijado y
      reconstruye el texto de prueba sin perder caracteres.
- [ ] El tokenizador reporta tokens por palabra y se ha medido con el corpus; no se afirma un número que
      no salga del código.
- [ ] La atención está implementada a mano y cada fila de pesos suma 1, con la tolerancia declarada; la
      comprobación está en `verificar.py`.
- [ ] La perplejidad se mide sobre la parte no vista, con la misma partición que el tokenizador, y se
      compara entre dos tamaños de contexto.
- [ ] El cuaderno genera texto y lo lee con criterio: enseña ejemplos y dice qué se puede y qué no se
      puede concluir de un modelo diminuto.
- [ ] Los tres papers están citados con su enlace y su licencia; las citas contrastadas con
      `semantic-scholar` se distinguen de las que solo tienen metadatos de `arxiv`.
- [ ] `README.md` reproduce el entrenamiento y la medición con comandos; ninguna clave real aparece en el
      repositorio.

## Entregables

- Código: `bpe.py` (entrenamiento y codificación), `atencion.py` (atención escalada y comprobación de
  sumas), `modelo.py` (modelo diminuto), `generar.py` y `verificar.py`.
- `resultados/tokenizador.json` (vocabulario, tokens por palabra y texto reconstruido) y
  `data/corpus-particion.csv` con la partición fijada.
- `resultados/atencion.csv` con los pesos de una consulta de ejemplo y su suma.
- `resultados/perplejidad.csv` con los dos tamaños de contexto y `cuaderno-generacion.md` con ejemplos.
- `README.md` con comandos, partición, licencias de los papers y límites.

## Rúbrica

| ID | Criterio | Peso | % | Cómo se comprueba |
| --- | --- | --- | --- | --- |
| R1 | construye un tokenizador BPE | 3 | 28 % | autoevaluado: el BPE se entrena con el train, se guarda su vocabulario y reconstruye el texto |
| R2 | implementa la atención | 3 | 27 % | automático: `verificar.py` recorre las consultas y comprueba que cada fila de pesos suma 1 |
| R3 | mide la perplejidad de la generación | 3 | 27 % | autoevaluado: la perplejidad se calcula sobre la parte no vista, no sobre el train |
| R4 | declara el límite de contexto | 2 | 18 % | autoevaluado: hay dos tamaños de contexto y el README dice qué limita la ventana |

## Riesgos típicos

- **Tokenizador entrenado con todo:** entrenar BPE con la parte de evaluación y medir perplejidad allí es
  la fuga típica de esta ficha.
- **Atención importada:** usar una capa de una librería y llamarla «implementada» no demuestra nada; el
  softmax y las sumas se comprueban a mano.
- **Perplejidad comparada con un LLM:** la del modelo diminuto no es comparable; se declara como medida
  interna.
- **Vocabulario que no reconstruye:** un BPE con vocabulario mal cerrado pierde caracteres; el texto de
  prueba tiene que volver idéntico.
- **Contexto sin justificar:** dos tamaños de contexto sin decir cuál es el máximo y por qué no se sube
  más es un número suelto.
- **Papers sin licencia:** los metadatos de arXiv son CC0, pero el PDF no se redistribuye; la clave de
  Semantic Scholar es personal y va en variable de entorno.
- **Leer la generación como si fuera un LLM:** un modelo diminuto sobre 110 palabras produce texto
  repetitivo; el cuaderno lo dice en vez de maquillarlo.
- **Confundir corpus con temario:** las reseñas son de práctica; no son el temario del portal ni
  documentación real.

## Repositorios que te sirven para esto

Consulta documentada (RAG local de Inforepositorios, 2026-11-06):
`python F:\Inforepositorios\consultar.py "tokenizador BPE y atención de un transformer" -n 5 --json` · o `node tools/sugerir-repos.mjs P44`.

La consulta no devolvió repositorios que sirvan para este proyecto (2026-11-06). El catálogo de Inforepositorios
pesa hoy hacia herramientas de agentes e IA local, y aquí hace falta un tokenizador y atención desde cero. Se deja la consulta para
repetirla cuando el catálogo crezca; no se rellena con ruido. El contrato del hueco está en
[`RAG-REPOSITORIOS.md`](../RAG-REPOSITORIOS.md).
## Enlaces

- Ficha del dataset en el portal: `docs/fichas-proyecto/resenas-texto.md` (solo lectura; no viaja al
  repositorio).
- [P43 · NLP clásico](p43-nlp-clasico-a-embeddings.md) — el mismo corpus, la comparación en vez de la
  construcción.
- [Plantilla de las fichas](../fichas-ideas/PLANTILLA.md)
- [Código ejecutable](../p44-llm-por-dentro/codigo/README.md) — instalación, ejecución y `verificar.py`
  offline con 22 comprobaciones.
- [ZIP del código](../p44-llm-por-dentro/p44-llm-por-dentro-codigo.zip) — la carpeta entera, lista para
  descargar y ejecutar.
- [Índice de la tanda de portfolio](README.md)
