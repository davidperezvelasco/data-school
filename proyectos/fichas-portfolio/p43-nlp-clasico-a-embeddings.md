# P43 · NLP clásico: de bolsa de palabras a embeddings

| Campo | Valor |
| --- | --- |
| ID | P43 |
| Ruta | ciencia |
| Nivel | avanzado |
| Roles | ingeniero de IA, científico de datos |
| Tiempo | 12 h |
| Dataset local | `resenas-texto` (600 filas × 5 columnas, CC0-1.0; la copia local no está en `datasets/csv/`) |
| API real | `huggingface-hub` (sin clave; licencia por ítem, el modelo de embeddings declara apache-2.0) |
| Entregable | repo con los dos clasificadores, la comparación y el informe de métricas |

## Qué demuestra

Que comparas dos representaciones del texto —bolsa de palabras y embeddings densos— con la misma
partición, la misma línea base y métricas fuera de muestra, en vez de enseñar el acierto de un solo
modelo. Y que detectas la fuga que hace que un problema sintético parezca resuelto: las plantillas del
generador y los textos repetidos. Es la ficha de NLP que se puede defender en una entrevista porque
enseña la comparación, no el resultado.

## Enunciado

El CSV trae 600 reseñas sintéticas en castellano con su etiqueta (`positiva`, `negativa` o `neutra`), la
longitud en palabras y el canal. Construye dos clasificadores comparables: uno con **TF-IDF y un modelo
lineal**, otro con **embeddings densos** que produzcan un vector por reseña. Evalúa los dos fuera de
muestra contra la **línea base de clase mayoritaria** y explica la diferencia con la matriz de
confusión, precisión y recall por clase.

La dificultad no es entrenar: es que el dataset está construido para que casi todo acierte. Cada
etiqueta tiene su propio repertorio de frases y cierres, así que las palabras separan las clases casi
solas; y 233 de los 600 textos están repetidos (38,8 %). Un split aleatorio por fila mete copias del
mismo texto en train y test e infla la métrica. La entrega honesta deduplica o agrupa por texto antes de
partir, declara cuántos textos únicos quedan y dice que el acierto alto viene de las plantillas, no de
una comprensión del lenguaje.

Lo local es de práctica: el CSV es sintético, con semilla fija y CC0-1.0, y no son opiniones de personas
reales. El dato real de la API es el modelo de embeddings: `huggingface-hub` se consulta sin clave para
demostrar la misma comparación con un modelo descargado (`all-MiniLM-L6-v2`, apache-2.0); sin red, la
entrega se cierra con embeddings calculados en local y se dice cuál es cada modo.

## Datos y preparación

- **Dataset:** `resenas-texto` — **600 filas** y **5 columnas** (`id`, `texto`, `etiqueta`,
  `longitud_palabras`, `canal`); sintético, semilla 20261109 y CC0-1.0. La copia local no está en
  `datasets/csv/`: las cifras vienen de la ficha del dataset del portal
  (`docs/fichas-proyecto/resenas-texto.md`, solo lectura) y no se enlaza un CSV que no existe.
- **Estructura:** `id` único (`R0001`–`R0600`), sin nulos. Sin fecha ni autor: la reseña es una foto,
  no una serie temporal.
- **Etiquetas:** positiva 241 (40,2 %), negativa 188 (31,3 %) y neutra 171 (28,5 %). La línea base de
  clase mayoritaria acierta el **40,2 %**; sin esa cifra, un 95 % no se sabe si es bueno.
- **Canales:** `web` 206, `tienda` 199 y `app` 195; el canal es independiente de la etiqueta en el
  generador.
- **Longitud:** 8–14 palabras, media 11,6. `longitud_palabras` se calcula del propio texto: **no es una
  variable independiente** y usarla como feature junto al texto es redundante.
- **Vocabulario diminuto:** 110 palabras distintas en todo el corpus, 367 textos únicos de 600 (38,8 %
  de repeticiones) y 177 primeras frases únicas. Las plantillas se repiten con el mismo producto y otro
  cierre.
- **Cómo se generó:** producto (8 opciones) + frase del repertorio de la etiqueta (8 elogios, 8 quejas o
  7 neutros) + cierre del repertorio de la etiqueta (3 por etiqueta). La etiqueta determina el
  repertorio: la separación es casi perfecta y artificial.
- **Fuga de plantilla:** los mismos textos aparecen varias veces; un split por fila mete copias del
  mismo texto en train y test. Hay que agrupar por texto o deduplicar antes de partir, y reportar cuántos
  textos quedan.
- **API real — `huggingface-hub` (Hugging Face Hub):** <https://huggingface.co/api/>. Sin clave. Los
  términos del Hub rigen el servicio y la licencia de cada modelo o dataset se declara en su ficha
  (`cardData.license` o etiqueta `license:`); solo se usa un ítem cuya licencia permita uso educativo no
  comercial con atribución. El embeddings citado declara **apache-2.0**; cualquier otro ítem se lee
  antes de usarlo.
- **Lo que no hay:** reseñas largas, estrellas, fechas, producto identificado, idioma distinto del
  castellano ni respuestas. No hay corpus externo ni pesos preentrenados incluidos en el repositorio.

## Código y lecciones por paso

El proyecto completo está en
[`p43-nlp-clasico-a-embeddings/codigo/`](../p43-nlp-clasico-a-embeddings/codigo/README.md) y se descarga
entero en
[`p43-nlp-clasico-a-embeddings-codigo.zip`](../p43-nlp-clasico-a-embeddings/p43-nlp-clasico-a-embeddings-codigo.zip).
`python verificar.py` deja **19 comprobaciones** en verde (solo stdout, sin red): 600 filas × 5 columnas
con 367 textos únicos y 233 duplicados auditados, la partición agrupada por texto deja **train 418 / test
182 con 0 textos compartidos**, TF-IDF acierta **1,000** y los embeddings locales de 64 dimensiones
**0,951**, frente a la línea base **0,451** del test (40,2 % de clase mayoritaria en el corpus). La salida
real está en `resultados/ejemplo-salida.txt`.

| Paso del código | Qué hace | Lección del temario |
| --- | --- | --- |
| 1 · CSV y validación | Contrato de columnas y recuentos antes de modelar | [Contratos de datos](../../conceptos/f04/contratos-de-datos.md) |
| 2 · Auditoría de duplicados | 367 textos únicos y 233 repetidos: la fuga de plantilla | [Fuga de datos](../../conceptos/f05/fuga-de-datos.md) |
| 3 · Partición agrupada | Partir por texto, no por fila, para no filtrar el test | [Fuga de datos](../../conceptos/f05/fuga-de-datos.md) |
| 4 · TF-IDF | Vocabulario e idf calculados solo con el train | [Índices y búsqueda en texto](../../conceptos/f10/indices-y-busqueda-en-texto.md) |
| 5 · Embeddings por hashing | Vector denso local, reproducible y declarado | [Embeddings](../../conceptos/f07/embeddings.md) |
| 6 · Centroides y coseno | Clasificar por similitud | [Producto punto y similitud](../../conceptos/f01/producto-punto-y-similitud.md) |
| 7 · Evaluación y matriz | Acierto, macro F1 y matriz de confusión por clase | [Métricas de clasificación](../../conceptos/f06/metricas-de-clasificacion.md) |

## Roadmap de 3 fases

| Fase | Objetivo | Entregable |
| --- | --- | --- |
| 1 · Texto | limpiar el texto y declarar la partición | corpus limpio y partición fija |
| 2 · Modelos | entrenar bolsa de palabras y embeddings | dos clasificadores comparables |
| 3 · Comparar | medir fuera de muestra y leer la mejora | informe con métricas y límite |

## Hitos

| Hito | Título | Criterio de cierre |
| --- | --- | --- |
| H1 | Limpiar y partir el texto | declara la limpieza y usa la misma partición en todo |
| H2 | Clasificar con bolsa de palabras | vectoriza con TF-IDF y entrena el modelo |
| H3 | Clasificar con embeddings | usa vectores densos y explica de dónde salen |
| H4 | Comparar fuera de muestra | compara con la línea base y con la matriz de confusión |

## Criterios de terminado

> **Criterio del catálogo:** «El informe compara bolsa de palabras y embeddings con métricas fuera de
> muestra; sin clave se entrega con embeddings calculados en local y con la API de Hugging Face se
> demuestra la misma comparación con un modelo descargado, y la línea base por clase mayoritaria queda
> sobre el CSV local.»

- [ ] El validador comprueba 600 filas, 5 columnas, `id` única, etiquetas, canales y la política de
      duplicados aplicada; devuelve 0 solo si todo cuadra.
- [ ] El informe declara 367 textos únicos, que la partición agrupa o deduplica, y que ninguna reseña
      completa está a la vez en train y test.
- [ ] La línea base de clase mayoritaria (40,2 %) aparece en la misma tabla que los dos modelos.
- [ ] TF-IDF y embeddings usan la misma partición y se comparan con matriz de confusión, precisión y
      recall por clase, no solo con el acierto global.
- [ ] El informe explica que el acierto casi perfecto sale de las plantillas del generador y no de una
      comprensión del lenguaje.
- [ ] El origen de los vectores está declarado: entrenados en el corpus, de un modelo local o
      descargados del Hub, con su licencia y su límite.
- [ ] `README.md` reproduce las métricas con comandos y no contiene ninguna clave real.

## Entregables

- Código: `cargar.py` (validación y recuentos), `partir.py` (política de duplicados y partición),
  `bolsa.py` (TF-IDF y modelo lineal), `embeddings.py` (vectores densos), `verificar.py`.
- `data/resenas-limpio.csv` con la política de duplicados aplicada y la columna de partición.
- `resultados/comparacion.csv` (TF-IDF, embeddings y línea base), `resultados/matriz.csv` y
  `resultados/metricas.json` con precisión y recall por clase.
- `informe.md` de dos páginas con la tabla, la matriz de confusión, la fuga de plantilla y el límite.
- `README.md` con comandos, política de partición, licencia del modelo y modo sin red.

## Rúbrica

| ID | Criterio | Peso | % | Cómo se comprueba |
| --- | --- | --- | --- | --- |
| R1 | usa bolsa de palabras | 3 | 25 % | autoevaluado: hay vectorización TF-IDF con limpieza declarada y un modelo entrenado |
| R2 | usa embeddings densos | 3 | 25 % | autoevaluado: hay un vector por reseña y se explica de dónde sale |
| R3 | mide con métricas de clasificación | 3 | 25 % | automático: la matriz de confusión y las métricas se recalculan desde las predicciones guardadas |
| R4 | compara con una línea base F1 | 3 | 25 % | autoevaluado: la línea base y su F1 aparecen en la misma tabla que los dos modelos |

## Riesgos típicos

- **Fuga por duplicados:** 233 textos repetidos de 600; un split por fila reparte el mismo texto entre
  train y test e infla el acierto.
- **Creerse el casi 100 %:** es una propiedad de las plantillas del generador, no una señal de
  comprensión; decirlo forma parte de la entrega.
- **`longitud_palabras` como feature:** es una función del texto; usarla junto al texto es redundante y
  puede colar la etiqueta si se calcula mal.
- **Partición distinta por modelo:** comparar dos modelos con splits distintos no es comparar nada.
- **Línea base ausente:** sin la clase mayoritaria, un 95 % no se sabe si es bueno.
- **Embeddings sin declarar el origen:** «uso embeddings» sin decir si son entrenados en el corpus, de un
  modelo local o descargados; cada uno tiene un límite distinto.
- **Neutra ambigua:** la clase neutra comparte frases con el resto; se mira la matriz por clase, no solo
  el acierto global.
- **Clave o licencia mal tratadas:** la clave del Hub no se guarda; la licencia la declara cada ítem y
  no se redistribuye lo que no lo permita.

## Repositorios que te sirven para esto

Consulta documentada (RAG local de Inforepositorios, 2026-11-06):
`python F:\Inforepositorios\consultar.py "clasificación de texto clásica y embeddings" -n 5 --json` · o `node tools/sugerir-repos.mjs P43`.

La consulta no devolvió repositorios que sirvan para este proyecto (2026-11-06). El catálogo de Inforepositorios
pesa hoy hacia herramientas de agentes e IA local, y aquí hace falta clasificación de texto y embeddings. Se deja la consulta para
repetirla cuando el catálogo crezca; no se rellena con ruido. El contrato del hueco está en
[`RAG-REPOSITORIOS.md`](../RAG-REPOSITORIOS.md).
## Enlaces

- Ficha del dataset en el portal: `docs/fichas-proyecto/resenas-texto.md` (solo lectura; no viaja al
  repositorio).
- [P44 · LLM por dentro](p44-llm-por-dentro.md) — el mismo corpus, la construcción en vez de la
  comparación.
- [Plantilla de las fichas](../fichas-ideas/PLANTILLA.md)
- [Código ejecutable](../p43-nlp-clasico-a-embeddings/codigo/README.md) — instalación, ejecución y
  `verificar.py` offline con 19 comprobaciones.
- [ZIP del código](../p43-nlp-clasico-a-embeddings/p43-nlp-clasico-a-embeddings-codigo.zip) — la carpeta
  entera, lista para descargar y ejecutar.
- [Índice de la tanda de portfolio](README.md)
