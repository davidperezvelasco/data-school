# P37 · scikit-learn: un pipeline que no se autoengaña

| Campo | Valor |
| --- | --- |
| ID | P37 |
| Ruta | ciencia |
| Nivel | intermedio |
| Roles | científico de datos, ingeniero de IA |
| Tiempo | 10 h |
| Dataset local | `clientes-churn` (200 filas × 5 columnas, CC0-1.0) |
| API real | Ninguna: solo el CSV local |
| Entregable | repo con el pipeline, el informe de métricas fuera de muestra y la semilla fija |

## Qué demuestra

Que montas un pipeline completo —imputación, escalado y modelo— y que la validación cruzada mide lo que
dices que mide. Que no hay fuga: ningún paso se ajusta con el pliegue de prueba ni la etiqueta entra en
una transformación. Que eliges la métrica antes de ver el resultado y que presentas la incertidumbre de
200 filas, en vez de la mejor cifra de un pliegue.

## Enunciado

El CSV tiene **200 clientes** con antigüedad, uso mensual y reclamaciones, y una etiqueta `baja`. Monta
un pipeline con imputación, escalado y clasificador, evalúalo con validación cruzada estratificada y
presenta las métricas fuera de muestra por pliegue, con su media y su dispersión. El ajuste final se
repite con la misma semilla y da la misma tabla.

El detalle que decide la dificultad es que el dataset es pequeño y tiene **tres predictores**. Con 200
filas y 94 bajas, un pliegue de prueba tiene unos 40 clientes: la diferencia entre dos configuraciones
cabe dentro del ruido, así que la comparación honesta se hace con la media y la desviación entre
pliegues, no con el mejor pliegue. Y la etiqueta está bastante repartida (47 % de bajas): la exactitud
de la clase mayoritaria es 53 %, que no es un resultado, es la línea base.

La fuga es el otro enemigo. Escalar o imputar con todo el dataset antes de partir filtra información de
prueba; usar `id_cliente` como predictor memoriza el orden del fichero; elegir el umbral o la métrica
después de mirar el test convierte la medición en una profecía. Todo eso se declara y se demuestra con
el código.

El dato es local, sintético y CC0-1.0: las relaciones entre reclamaciones, uso y baja las impone el
generador. No hay API: el trabajo se hace **solo con el CSV local**.

## Datos y preparación

- **Fichero:** [`clientes-churn.csv`](../../datasets/csv/clientes-churn.csv) — **200 filas** y
  **5 columnas**; sintético, determinista y CC0-1.0. Checksum y definición en
  [`datasets.json`](../../datasets/datasets.json).
- **Columnas:** `id_cliente` (texto `C0001`–`C0200`), `antiguedad_meses` (entero, 1–48),
  `uso_mensual` (entero, 4–42), `reclamaciones` (entero, 0–3) y `baja` (booleano 0/1).
- **Grano:** una fila es un cliente; `id_cliente` es única y no se repite. 0 nulos en las cinco
  columnas, así que la imputación del pipeline no cambia ningún valor: se declara igualmente porque el
  contrato del pipeline tiene que ser el mismo con datos futuros.
- **Etiqueta:** 94 bajas de 200 (47 %). La clase mayoritaria acierta el 53 %; esa es la línea base que
  hay que batir y la que hay que enseñar al lado del modelo.
- **Relaciones medidas:** con `reclamaciones` ≥ 2 hay 60 bajas de 93 clientes (64,5 %); con menos de 2,
  34 de 107 (31,8 %). `uso_mensual` medio 22,71 sesiones y `antiguedad_meses` media 25,29 meses.
- **Predictores:** solo tres columnas numéricas. `id_cliente` es un identificador secuencial, no una
  variable: entra en la tabla, no en el modelo.
- **Lo que no hay:** fecha de alta o de baja, importe, plan, canal, uso por sesión ni motivo de la
  reclamación. No se puede hacer validación temporal ni análisis de supervivencia con estas columnas.
- **Límite del tamaño:** 200 filas dan para practicar el método, no para un modelo con garantías. Con
  tres predictores, el techo de acierto es bajo y se declara.
- **Sin API:** el catálogo declara `api: []`; el entrenamiento y la evaluación usan **solo el CSV
  local**.

## Código y lecciones por paso

El proyecto completo está en
[`proyectos/p37-scikit-learn-sin-autoengano/codigo/`](../p37-scikit-learn-sin-autoengano/codigo/README.md):
`pipeline.py` con el objeto único, `verificar.py` offline y la salida real de la verificación en
`resultados/ejemplo-salida.txt`. Descarga directa:
[`p37-scikit-learn-sin-autoengano-codigo.zip`](../p37-scikit-learn-sin-autoengano/p37-scikit-learn-sin-autoengano-codigo.zip).
Se comprueba con `python codigo/verificar.py` (termina en `RESULTADO: VERDE`) o con
`node tools/verificar-codigo-proyectos.mjs --ejecutar`.

El código entrena sobre las 200 filas y 3 predictores del CSV: 5 pliegues estratificados con
semilla **20261002**, holdout 140/60 y un `holdout.json` con la prueba de que el escalador se
ajustó solo con el entrenamiento (su media coincide con la del train y no con la del dataset
completo). Reejecutar deja los mismos ficheros byte a byte.

| Paso del código | Qué hace | Lección del temario |
| --- | --- | --- |
| 1 · Cargar | lee el CSV y deja fuera el id y la etiqueta | [Pandas: fundamentos](../../conceptos/f03/pandas-fundamentos.md) |
| 2 · Pipeline | imputación, escalado y modelo en un objeto | [Pipelines de machine learning](../../conceptos/f06/pipelines-de-ml.md) |
| 3 · Validar | 5 pliegues estratificados con semilla fija | [Validación cruzada](../../conceptos/f06/validacion-cruzada.md) |
| 4 · Medir | holdout, matriz de confusión y línea base del 53 % | [Métricas de clasificación](../../conceptos/f06/metricas-de-clasificacion.md) |
| 5 · Sin fuga | prueba de que el escalador no vio el test | [Fuga de datos](../../conceptos/f05/fuga-de-datos.md) |
| 6 · Escalar | escalado dentro del pipeline, no antes del split | [Escalado y transformación](../../conceptos/f05/escalado-y-transformacion.md) |
| 7 · Umbral | barrido de cortes y reproducibilidad | [Selección de hiperparámetros](../../conceptos/f06/seleccion-de-hiperparametros.md) |

El README declara el límite: 200 filas y tres predictores dan para aprender el método, no para
prometer un modelo; las relaciones las impone el generador del dataset.

## Roadmap de 3 fases

| Fase | Objetivo | Entregable |
| --- | --- | --- |
| 1 · Pipeline | montar imputación, escalado y modelo en un solo objeto | pipeline que se ajusta con una llamada |
| 2 · Validar | medir con validación cruzada sin fuga | tabla de métricas por pliegue |
| 3 · Cerrar | declarar el límite y la métrica elegida | informe corto con la decisión |

## Hitos

| Hito | Título | Criterio de cierre |
| --- | --- | --- |
| H1 | Montar el pipeline | imputación, escalado y modelo van dentro del mismo objeto |
| H2 | Validar sin fuga | ningún paso se ajusta con el pliegue de prueba |
| H3 | Medir fuera de muestra | presenta métricas de los pliegues, no del entrenamiento |
| H4 | Reproducir el resultado | la misma semilla da la misma tabla de métricas |

## Criterios de terminado

> **Criterio del catálogo:** «El repo entrena el pipeline sin fuga, mide las métricas fuera de muestra y
> el ajuste se repite con el CSV local y la misma semilla.»

- [ ] El pipeline es un objeto único con imputación, escalado y modelo; se ajusta con una sola llamada
      sobre el entrenamiento de cada pliegue.
- [ ] La validación es cruzada y estratificada, con 5 pliegues y semilla declarada; cada fila se predice
      una vez fuera de su pliegue de entrenamiento.
- [ ] Ninguna transformación se ajusta con datos de prueba: se demuestra que el escalador y el imputador
      van dentro del pipeline, no antes del `split`.
- [ ] `id_cliente` no entra como predictor y la etiqueta no se usa en ninguna transformación.
- [ ] La métrica se elige antes de mirar el test y se justifica; se presenta al lado de la línea base de
      clase mayoritaria (53 % de exactitud).
- [ ] La tabla de resultados trae los 5 pliegues con media y desviación, no solo el mejor.
- [ ] Dos ejecuciones con la misma semilla producen exactamente la misma tabla.
- [ ] `README.md` reproduce el ajuste con comandos, fija versiones y declara el límite de 200 filas.

## Entregables

- `pipeline.py` con `construir_pipeline()`, `evaluar_cv()` y `entrenar_final()`.
- `notebook.ipynb` con la exploración, la tabla por pliegue y la lectura de la incertidumbre.
- `resultados/metricas-por-pliegue.csv` con exactitud, precisión, recall y ROC-AUC de cada pliegue.
- `resultados/umbral.csv` con la matriz de confusión y las métricas para al menos tres umbrales.
- `README.md` con la semilla, las versiones de scikit-learn y pandas, y la decisión de métrica.

## Rúbrica

| ID | Criterio | Peso | % | Cómo se comprueba |
| --- | --- | --- | --- | --- |
| R1 | usa un pipeline completo | 3 | 27 % | autoevaluado: imputación, escalado y modelo están dentro del mismo objeto y se ajustan juntos |
| R2 | valida con validación cruzada | 3 | 27 % | autoevaluado: hay 5 pliegues estratificados con semilla y una tabla de métricas por pliegue |
| R3 | mide fuera de muestra | 3 | 28 % | automático: las métricas salen de predicciones de pliegues no vistos y el validador las recalcula |
| R4 | fija la semilla y reproduce | 2 | 18 % | autoevaluado: dos ejecuciones dejan la misma tabla con la misma semilla |

## Riesgos típicos

- **Fuga por escalado:** ajustar el escalador o el imputador con todo el dataset antes de partir; el
  test se cuela en la media y las métricas salen optimistas.
- **`id_cliente` como predictor:** es una secuencia; el modelo puede aprender el orden de las filas y
  parecer que acierta.
- **Exactitud sin línea base:** con 47 % de bajas, un 60 % de exactitud puede ser peor que la clase
  mayoritaria en recall; siempre se compara.
- **Elegir la métrica después:** mirar el test, cambiar recall por exactitud y quedarse con la mejor es
  el autoengaño que el título del proyecto señala.
- **Mejor pliegue como resultado:** presentar el máximo de cinco pliegues sin la media ni la dispersión
  convierte el ruido en hallazgo.
- **Ajustar hiperparámetros con el test:** un `GridSearchCV` sobre los mismos pliegues que luego se
  reportan mide la mejor de muchas tiradas, no el rendimiento.
- **Umbral 0,5 sin decirlo:** la decisión de baja tiene costes distintos a cada lado; el umbral se elige
  y se justifica.
- **Reproducibilidad a medias:** fijar `random_state` pero no el orden de las columnas o la versión de
  la librería; la tabla cambia y nadie sabe por qué.

## Repositorios que te sirven para esto

Consulta documentada (RAG local de Inforepositorios, 2026-11-06):
`python F:\Inforepositorios\consultar.py "pipeline de scikit-learn con validación cruzada y sin fuga de datos" -n 5 --json` · o `node tools/sugerir-repos.mjs P37`.

La consulta no devolvió repositorios que sirvan para este proyecto (2026-11-06). El catálogo de Inforepositorios
pesa hoy hacia herramientas de agentes e IA local, y aquí hace falta un pipeline de scikit-learn con validación. Se deja la consulta para
repetirla cuando el catálogo crezca; no se rellena con ruido. El contrato del hueco está en
[`RAG-REPOSITORIOS.md`](../RAG-REPOSITORIOS.md).
## Enlaces

- [CSV `clientes-churn`](../../datasets/csv/clientes-churn.csv)
- [Ficha del dataset](../../datasets/FICHAS.md)
- [Manifiesto del dataset](../../datasets/datasets.json)
- [P38 · XGBoost con clases desequilibradas](p38-xgboost-desequilibrado.md) — el otro modelo, con el
  desbalanceo como problema central.
- [Código del proyecto](../p37-scikit-learn-sin-autoengano/codigo/README.md) ·
  [ZIP de descarga](../p37-scikit-learn-sin-autoengano/p37-scikit-learn-sin-autoengano-codigo.zip)
