# P38 · XGBoost con clases desequilibradas

| Campo | Valor |
| --- | --- |
| ID | P38 |
| Ruta | ciencia |
| Nivel | intermedio |
| Roles | científico de datos, ingeniero de IA |
| Tiempo | 12 h |
| Dataset local | `transacciones-fraude` (3000 filas × 9 columnas, CC0-1.0; la copia local no está en `datasets/csv/`) |
| API real | Ninguna: solo el CSV local |
| Entregable | repo con el modelo, la matriz de confusión y el umbral por coste |

## Qué demuestra

Que mides el desbalanceo antes de modelar y que no confundes exactitud con detección. Que presentas la
matriz de confusión fuera de muestra junto a una línea base honesta. Que el umbral es una decisión de
coste declarada, no un 0,5 heredado. Y que distingues la señal que puso el generador del ruido que
también puso.

## Enunciado

El CSV contiene **3000 pagos** con importe, hora, canal, país, dispositivo, intentos en 24 h y
antigüedad de la cuenta; 69 son fraude (**2,3 %**). Entrena un boosting de árboles, presenta la matriz
de confusión fuera de muestra, barre umbrales con una tabla de costes explícita y compara todo con una
línea base ingenua.

El detalle que decide el trabajo: con 2,3 % de positivos, un modelo que diga «nunca fraude» acierta el
97,7 % y no detecta nada. La exactitud sobra; la conversación es de precisión, recall y coste. Y los
costes no están en el CSV: el coste de un falso positivo y el de un falso negativo son un supuesto que
se escribe, se justifica y se usa igual en el barrido.

Hay una segunda trampa. El generador construyó el fraude con una fórmula logística —importe alto,
muchos intentos, móvil, canal app y país MA suben la probabilidad; la antigüedad la baja—, pero `hora`
se generó **fuera** de esa fórmula. Un modelo que la ponga arriba está explotando casualidad de la
muestra. El informe tiene que distinguir señal del generador de ruido, y no llamar causal a una
importancia.

El dato es local, sintético y CC0-1.0; no hay transacciones reales ni clientes detrás. No hay API: el
trabajo se hace **solo con el CSV local**.

## Datos y preparación

- **Fichero:** `transacciones-fraude` — **3000 filas** y **9 columnas**; sintético, semilla fija y
  CC0-1.0. **La copia local no está en `datasets/csv/`**: no aparece en los manifiestos del workspace y
  por eso esta ficha no enlaza el CSV. La referencia es la ficha del portal
  (`aprender/docs/fichas-proyecto/transacciones-fraude.md`, solo lectura) y el generador del portal
  (`datos/generar-datasets.mjs`). Checksum declarado:
  `sha256:830cd8b8e2abf8479702530665490dbe2821dc674403471c3b35c25ee838b2a7`.
- **Columnas:** `id` (texto `T00001`–`T03000`), `importe_eur` (decimal, EUR), `hora` (entero, 0–23),
  `canal` (texto), `pais` (texto), `dispositivo` (texto), `intentos_24h` (entero, 1–8),
  `antiguedad_dias` (entero, 1–1180) y `fraude` (booleano 0/1).
- **Clases:** 69 fraudes de 3000 (**2,3 %**). La línea base «nunca fraude» acierta el 97,7 % de las
  filas y detecta 0 de 69: sirve como suelo, no como resultado.
- **Calidad del crudo:** clave `id` única, sin nulos. No hay fecha ni marca temporal: solo `hora` del
  día, así que una validación temporal sería inventada y la partición es aleatoria y se declara.
- **Rangos:** importe 5–899,95 € (muy sesgado a la izquierda), `hora` 0–23, `intentos_24h` 1–8,
  `antiguedad_dias` 1–1180. Categorías: canal `web` 1027, `app` 1010, `tienda` 963; país `ES` 756, `FR`
  807, `PT` 722, `MA` 715; dispositivo `movil` 1682 y `escritorio` 1318.
- **Señal observada:** tasa de fraude por dispositivo (móvil 3,1 %, escritorio 1,3 %), por país (MA
  4,1 %, FR 2,0 %, PT 1,9 %, ES 1,3 %) y por canal (web 2,9 %, app 2,6 %, tienda 1,3 %). Los fraudes
  tienen importe medio ≈637 € frente a ≈299 €, intentos 5,1 frente a 2,6 y antigüedad 271 frente a 453
  días.
- **`hora` no es señal:** no entra en la fórmula del fraude. Los 69 casos aparecen en 22 horas distintas
  y como mucho 7 en la misma hora; usarla como predictor es buscar ruido.
- **Pocos positivos:** 69 casos. Cualquier recall lleva intervalo o advertencia; un 80 % con 69 casos
  tiene un margen ancho y no se presenta como cifra exacta.
- **Lo que no hay:** fecha, cliente, comercio, IP, importe acumulado, coste real de un falso positivo ni
  de un falso negativo. Los costes del umbral son un supuesto declarado.
- **Sin API:** el catálogo declara `api: []`; el modelo y la evaluación usan **solo el CSV local**.

## Código y lecciones por paso

El proyecto completo está en
[`p38-xgboost-desequilibrado/codigo/`](../p38-xgboost-desequilibrado/codigo/README.md) y se descarga
entero en
[`p38-xgboost-desequilibrado-codigo.zip`](../p38-xgboost-desequilibrado/p38-xgboost-desequilibrado-codigo.zip).
El README trae instalación, ejecución, verificación y los fallos típicos; `python verificar.py` deja el
proyecto en verde con **26 comprobaciones** y la salida real está en `resultados/ejemplo-salida.txt`.
El código no descarga nada: el CSV de 3000 filas viaja en `datos-ejemplo/` con su sha256.

| Paso del código | Qué hace | Lección del temario |
| --- | --- | --- |
| 1 · Cargar y medir el desbalanceo | Prevalencia de 69/3000 antes de modelar | [Desbalanceo de clases](../../conceptos/f05/desbalanceo-de-clases.md) |
| 2 · Partir estratificado | Train y test con 48 y 21 positivos | [Train, validación y test](../../conceptos/f06/train-val-test.md) |
| 3 · Línea base | El suelo honesto: 97,7 % y cero detecciones | [Métricas de clasificación](../../conceptos/f06/metricas-de-clasificacion.md) |
| 4 · Modelo simple | Regresión logística como contraste | [Regresión lineal](../../conceptos/f06/regresion-lineal.md) |
| 5 · Entrenar XGBoost | 80 árboles, profundidad 3 y semilla fija | [XGBoost, LightGBM y CatBoost](../../conceptos/f06/xgboost-lightgbm-catboost.md) |
| 6 · Matriz de confusión | TP, FP, FN y TN fuera de muestra | [Matriz de confusión](../../conceptos/f06/matriz-de-confusion.md) |
| 7 · Umbral por coste | Barrido con `FN·200 € + FP·5 €` | [Umbrales y coste](../../conceptos/f06/umbrales-y-coste.md) |
| 8 · Importancias y `hora` | Importancia no es causalidad | [Causalidad y correlación](../../conceptos/f02/causalidad-vs-correlacion.md) |
| 9 · Verificador offline | Comprobar sin red y sin escribir | [Testing con pytest](../../conceptos/f03/testing-con-pytest.md) |

## Roadmap de 3 fases

| Fase | Objetivo | Entregable |
| --- | --- | --- |
| 1 · Datos | medir el desbalanceo y partir sin fuga | tabla de clases y partición declarada |
| 2 · Modelo | entrenar el boosting y mirar la matriz de confusión | modelo con matriz de confusión |
| 3 · Decidir | barrer umbrales por coste y comparar con la línea base | umbral elegido con su coste |

## Hitos

| Hito | Título | Criterio de cierre |
| --- | --- | --- |
| H1 | Medir el desbalanceo | da la proporción de fraude y por qué importa |
| H2 | Entrenar el boosting | presenta la matriz de confusión fuera de muestra |
| H3 | Elegir el umbral por coste | barre umbrales y elige el de menor coste |
| H4 | Comparar con la línea base | compara con un modelo ingenuo o la clase mayoritaria |
| H5 | Declarar el límite | dice qué no se puede concluir con estas transacciones |

## Criterios de terminado

> **Criterio del catálogo:** «El repo muestra la matriz de confusión, el umbral elegido por coste y la
> comparación con la línea base sobre el CSV local.»

- [ ] `verificar.py` comprueba 3000 filas, 9 columnas, `id` única, rangos, categorías y 69 fraudes;
      devuelve 0 solo si todo cuadra.
- [ ] La partición es estratificada, con semilla fija y declarada como aleatoria; la etiqueta no entra
      en ninguna transformación ni en la selección de variables.
- [ ] La tabla de resultados incluye la línea base «nunca fraude» y un modelo simple, con las mismas
      métricas que el boosting.
- [ ] La matriz de confusión es fuera de muestra y va con precisión, recall y PR-AUC; no con exactitud
      sola.
- [ ] El barrido de umbrales es reproducible, la tabla de costes está escrita y el umbral elegido se
      justifica con el coste esperado, no con el 0,5 por defecto.
- [ ] El informe comprueba si `hora` sale como variable importante y explica por qué no es señal del
      generador; no la presenta como causal.
- [ ] Las métricas de recall llevan intervalo o advertencia por los 69 positivos.
- [ ] `README.md` reproduce todo con comandos y declara los costes supuestos y los límites.

## Entregables

- `modelo.py` con `cargar()`, `partir()`, `entrenar()`, `barrer_umbrales()` y `elegir_por_coste()`.
- `verificar.py` con los recuentos, rangos y categorías del crudo.
- `resultados/clases.csv` con la prevalencia y la tabla de clases por partición.
- `resultados/matriz.csv` con la matriz de confusión fuera de muestra y las métricas derivadas.
- `resultados/umbrales.csv` con el coste esperado de cada umbral y el elegido.
- `README.md` con comandos, costes supuestos, métricas con intervalo y límites.

## Rúbrica

| ID | Criterio | Peso | % | Cómo se comprueba |
| --- | --- | --- | --- | --- |
| R1 | mide el desbalanceo de clases | 3 | 20 % | autoevaluado: la prevalencia 69/3000 aparece antes de modelar y se explica su efecto |
| R2 | entrena un boosting de árboles | 3 | 20 % | autoevaluado: hay un modelo XGBoost o equivalente con su configuración declarada |
| R3 | presenta la matriz de confusión | 3 | 20 % | automático: la matriz es fuera de muestra y el validador recalcula sus celdas |
| R4 | justifica precisión y recall | 3 | 20 % | autoevaluado: las dos métricas aparecen y se explica el coste de cada error |
| R5 | elige el umbral por coste | 3 | 20 % | autoevaluado: hay barrido de umbrales y una tabla de costes que justifica el elegido |

## Riesgos típicos

- **Exactitud como métrica:** con 2,3 % de fraude, acertar el 97,7 % es no detectar a nadie; el número
  suena bien y no dice nada.
- **Umbral fijo en 0,5:** sin costes declarados no hay justificación; y los costes son un supuesto, no
  un dato del CSV.
- **Fuga por la etiqueta:** usar `fraude` en una imputación o en una variable derivada antes de partir
  mete el test en el entrenamiento.
- **Partición temporal inventada:** no hay fechas; partir «por tiempo» sería una ficción. Se declara la
  partición aleatoria y su límite.
- **Cazar el ruido:** `hora` no entra en el generador del fraude; un modelo que la destaque está
  explotando casualidad de la muestra.
- **Pocos positivos:** 69 casos; sin intervalo, el recall es una cifra frágil que cambia con una fila.
- **Costes inventados sin declarar:** el coste de un falso negativo no está en el CSV; va escrito y se
  usa igual en todo el barrido.
- **Doble corrección del desbalanceo:** ponderar clases y además mover el umbral sin decir cuánto aporta
  cada cosa deja un resultado que no se puede explicar.

## Repositorios que te sirven para esto

Consulta documentada (RAG local de Inforepositorios, 2026-11-06):
`python F:\Inforepositorios\consultar.py "XGBoost con clases desequilibradas y umbral por coste" -n 5 --json` · o `node tools/sugerir-repos.mjs P38`.

La consulta no devolvió repositorios que sirvan para este proyecto (2026-11-06). El catálogo de Inforepositorios
pesa hoy hacia herramientas de agentes e IA local, y aquí hace falta boosting con clases desequilibradas. Se deja la consulta para
repetirla cuando el catálogo crezca; no se rellena con ruido. El contrato del hueco está en
[`RAG-REPOSITORIOS.md`](../RAG-REPOSITORIOS.md).
## Enlaces

- Ficha del dataset en el portal (solo lectura): `aprender/docs/fichas-proyecto/transacciones-fraude.md`.
- [Manifiesto de los 10 datasets](../../datasets/datasets.json) y
  [manifiesto del lote nuevo](../../datasets/datasets-nuevos-2026-11-05.json) — comprobados: ninguno
  incluye `transacciones-fraude`, por eso el CSV no está en `datasets/csv/`.
- [P41 · Limpieza a escala con contrato de calidad](p41-limpieza-con-contrato.md) — el mismo CSV, la
  mitad de ingeniería.
