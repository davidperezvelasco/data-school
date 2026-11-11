# P61 · Datos desbalanceados: el umbral es una decisión de negocio

| Campo | Valor |
| --- | --- |
| ID | P61 |
| Ruta | ciencia |
| Nivel | intermedio |
| Roles | científico de datos, ingeniero de IA |
| Tiempo | 10 h |
| Dataset local | `transacciones-fraude` (3000 filas × 9 columnas, CC0-1.0) |
| API real | Ninguna: solo el CSV local (la pasada real de UCI es una descarga, no una API) |
| Entregable | informe con métricas desbalanceadas, umbral por coste y la pasada sobre el CSV real |

## Qué demuestra

Que mides el desbalanceo antes de modelar y sabes por qué la exactitud engaña cuando el 2,3 % de las
filas es la clase que importa. Que comparas precisión, recall y PR-AUC en vez de un solo número. Y que
el umbral de decisión es una elección con costes declarados: barres, calculas coste esperado y
justificas el corte, en lugar de dejar 0,5 porque es el defecto.

## Enunciado

El CSV trae 3000 pagos sintéticos con importe, hora, canal, país, dispositivo, intentos en 24 h y
antigüedad de la cuenta. **69 son fraude**: el 2,3 %. La línea base que dice siempre «no fraude»
acierta el 97,7 % y no detecta ninguno. Mide el desbalanceo, entrena un clasificador con partición
estratificada y presenta la matriz de confusión fuera de muestra junto a la línea base.

El segundo paso son las métricas. Compara exactitud, precisión, recall y F1; calcula la curva
precisión–recall y su área (PR-AUC), y mira el ROC-AUC solo como contraste, no como métrica principal.
Con 69 positivos, cualquier recall lleva intervalo: un 80 % sobre 69 casos es una cifra frágil y se
escribe como tal. El informe explica con la matriz por qué un modelo con exactitud alta puede no
detectar casi nada.

El detalle que decide la dificultad es el umbral. Declara el coste de un falso negativo (fraude no
detectado) y el de un falso positivo (revisión manual); por ejemplo 200 € y 5 €. Barre umbrales de
0,05 a 0,95, calcula el coste esperado `FN·c_FN + FP·c_FP` en cada corte y elige el mínimo. Presenta
también cuánto cuesta el corte de 0,5 frente al elegido y cómo cambia la decisión si el coste relativo
se multiplica por dos.

Cierra con la pasada real. El catálogo la llama «el conjunto real de UCI»: UCI publica con CC BY 4.0
*Default of Credit Card Clients* (30 000 filas × 23 columnas, morosidad de tarjeta, no fraude), y el
conjunto de fraude de tarjetas de referencia es el de Kaggle del grupo de ULB (unos 144 MB según el
catálogo del portal), con la licencia que declara Kaggle. Elige uno, escribe el guion de la pasada
(misma limpieza, mismo modelo, umbral recalculado) y di que ninguno de los dos entra al repositorio.

## Datos y preparación

- **Fichero:** `transacciones-fraude.csv`, **3000 filas** y **9 columnas**: `id` (texto, `T00001`–
  `T03000`), `importe_eur`, `hora`, `canal`, `pais`, `dispositivo`, `intentos_24h`, `antiguedad_dias`
  y `fraude` (0/1). La copia local no está en `datasets/csv/`.
- **Clases:** **69 fraudes de 3000 (2,3 %)**. La línea base «nunca fraude» acierta el 97,7 %; el
  azar sobre la clase positiva es el 2,3 %. Todo lo que se publique va contra esas dos referencias.
- **Rangos:** importe 5–899,95 € (sesgado a la izquierda); `hora` 0–23; `intentos_24h` 1–8;
  `antiguedad_dias` 1–1180. Canales: `web` 1027, `app` 1010, `tienda` 963. Países: `ES` 756, `FR` 807,
  `PT` 722, `MA` 715. Dispositivo: `movil` 1682, `escritorio` 1318. Sin nulos por construcción.
- **Señal:** tasa de fraude por dispositivo (móvil 3,1 %, escritorio 1,3 %), por país (MA 4,1 %, FR
  2,0 %, PT 1,9 %, ES 1,3 %) y por canal (web 2,9 %, app 2,6 %, tienda 1,3 %). Los fraudes tienen
  importe medio ≈637 € frente a ≈299 €, intentos 5,1 frente a 2,6 y antigüedad 271 frente a 453 días.
- **`hora` no es señal:** no entra en la fórmula que generó el fraude. Los 69 casos caen en 22 horas
  distintas y como mucho 7 en una misma hora; usarla como predictor es buscar ruido.
- **Lo que no trae:** fecha, cliente, comercio, IP, importe acumulado, coste real de un falso positivo
  o de un falso negativo. Sin fecha no hay validación temporal: la partición es aleatoria y se declara.
- **Costes del umbral:** son un supuesto escrito, no un dato del CSV. Se declaran los dos y se hace
  análisis de sensibilidad.
- **Pasada real:** UCI *Default of Credit Card Clients* (<https://archive.ics.uci.edu/dataset/350/default+of+credit+card+clients>,
  CC BY 4.0, 30 000 × 23, fichero de 5,3 MB). La prevalencia no es la del CSV local, así que el umbral
  se recalcula. El conjunto de fraude de tarjetas (~144 MB) está en Kaggle y no entra al repositorio.

## Código y lecciones por paso

El proyecto completo está en
[`p61-metricas-en-datos-desbalanceados/codigo/`](../p61-metricas-en-datos-desbalanceados/codigo/README.md)
y se descarga entero en
[`p61-metricas-en-datos-desbalanceados-codigo.zip`](../p61-metricas-en-datos-desbalanceados/p61-metricas-en-datos-desbalanceados-codigo.zip).
El README trae instalación, ejecución, verificación y el fallo típico de cada paso; `python verificar.py`
deja el proyecto en verde con **21 comprobaciones** y la salida real está en
`resultados/ejemplo-salida.txt`. El código no descarga nada: el CSV de 3000 filas viaja en
`datos-ejemplo/` con su sha256 y la pasada sobre el conjunto real de UCI queda como guion.

| Paso del código | Qué hace | Lección del temario |
| --- | --- | --- |
| 1 · Cargar y validar | Contrato de columnas y de `id` antes de modelar | [Pandas: fundamentos](../../conceptos/f03/pandas-fundamentos.md) |
| 2 · Medir el desbalanceo | Línea base y por qué la exactitud engaña | [Desbalanceo de clases](../../conceptos/f05/desbalanceo-de-clases.md) |
| 3 · Partición estratificada | Repartir sin romper la proporción de la clase rara | [Validación cruzada](../../conceptos/f06/validacion-cruzada.md) |
| 4 · Entrenar el modelo | Regresión logística determinista con semilla | [Métricas de clasificación](../../conceptos/f06/metricas-de-clasificacion.md) |
| 5 · Matriz y métricas | Precisión, recall y matriz que cuadran | [Matriz de confusión](../../conceptos/f06/matriz-de-confusion.md) |
| 6 · PR-AUC frente a ROC | Qué curva ordena mejor con clases desbalanceadas | [Precisión, recall y PR](../../conceptos/f06/precision-recall-y-pr.md) |
| 7 · Umbral por coste | Convertir dos costes supuestos en un corte decidido | [Umbrales y coste](../../conceptos/f06/umbrales-y-coste.md) |
| 8 · Verificador offline | Comprobar con tolerancia y reproducir sin red | [Precisión y error numérico](../../conceptos/f01/precision-y-error-numerico.md) |

## Roadmap de 3 fases

| Fase | Objetivo | Entregable |
| --- | --- | --- |
| 1 · Clases | medir el desbalanceo y la línea base | proporción de fraude y baseline |
| 2 · Métricas | comparar exactitud con precisión, recall y PR-AUC | tabla de métricas por modelo |
| 3 · Decisión | elegir el umbral por coste y preparar UCI | umbral y guion de la pasada real |

## Hitos

| Hito | Título | Criterio de cierre |
| --- | --- | --- |
| H1 | Medir el desbalanceo | da la proporción de fraude y la línea base |
| H2 | Comparar métricas | muestra por qué la exactitud engaña con precisión y recall |
| H3 | Calcular PR-AUC | presenta la curva y su área |
| H4 | Elegir el umbral por coste | barre umbrales y elige el de menor coste |
| H5 | Preparar la pasada real | documenta cómo aplicar el mismo proceso al CSV real de UCI |

## Criterios de terminado

> **Criterio del catálogo:** «El informe muestra precisión, recall y PR-AUC con el CSV local, elige el
> umbral por coste y deja preparada la pasada final sobre el conjunto real de UCI.»

- [ ] `verificar.py` comprueba 3000 filas, 9 columnas, `id` única, rangos, categorías y prevalencia
      (69/3000); devuelve 0 solo si todo cuadra.
- [ ] La línea base de clase mayoritaria está en la misma tabla que el modelo, con exactitud,
      precisión, recall y PR-AUC, y el informe explica por qué la exactitud sola no sirve.
- [ ] La partición es estratificada y declarada; el número de positivos por lado está escrito.
- [ ] La curva precisión–recall y su área están, con el punto de operación marcado en el umbral
      elegido.
- [ ] El barrido de umbrales cubre de 0,05 a 0,95 y la tabla trae por corte TP, FP, FN, precisión,
      recall y coste esperado; el umbral elegido es el mínimo de esa tabla.
- [ ] Los dos costes son supuestos declarados y hay una fila de sensibilidad con el coste relativo
      duplicado.
- [ ] El guion de la pasada real dice de dónde se descarga (UCI o Kaggle), con qué licencia, qué
      columnas hacen de etiqueta y por qué el umbral se recalcula.
- [ ] `README.md` reproduce todo con comandos; reejecutar da las mismas métricas y el mismo umbral.

## Entregables

- Código: `cargar.py`, `baseline.py`, `modelo.py`, `umbral.py`, `pasada-real.py` y `verificar.py`.
- `data/transacciones-limpias.csv` con la partición marcada.
- `resultados/clases.csv` (prevalencia y línea base), `resultados/metricas.csv` (por modelo),
  `resultados/pr.csv` (curva) y `resultados/umbrales.csv` (coste por corte).
- Figura estática de la curva precisión–recall con el umbral elegido.
- `informe.md` o `informe.pdf` con la matriz, el umbral, los costes y el guion de la pasada real.
- `README.md` con comandos, supuestos de coste, intervalos y límites.

## Rúbrica

| ID | Criterio | Peso | % | Cómo se comprueba |
| --- | --- | --- | --- | --- |
| R1 | mide el desbalanceo de clases | 3 | 28 % | autoevaluado: la prevalencia 69/3000 está escrita y la línea base aparece con sus métricas |
| R2 | usa precisión y recall | 3 | 27 % | autoevaluado: la tabla trae precisión, recall, F1 y matriz de confusión fuera de muestra |
| R3 | elige el umbral por coste | 3 | 27 % | automático: el script barre umbrales, calcula coste esperado y selecciona el mínimo |
| R4 | documenta la pasada sobre el CSV real de UCI | 2 | 18 % | autoevaluado: el informe cita la fuente, la licencia, la columna etiqueta y el recálculo del umbral |

## Riesgos típicos

- **Exactitud como métrica:** con 2,3 % de fraude, acertar el 97,7 % es no detectar a nadie; si el
  informe solo enseña exactitud, el proyecto falla aunque el modelo sea bueno.
- **Umbral fijo en 0,5:** sin costes declarados no hay justificación; y los costes son un supuesto, no
  un dato.
- **Fuga por la etiqueta:** usar `fraude` en una imputación, una transformación o un escalado antes de
  partir; el acierto se dispara y no vale nada.
- **Barrido con fuga de test:** elegir el umbral mirando la misma partición con la que se publica la
  métrica; hay que fijarlo con validación y solo después medir en test.
- **Cazar el ruido:** `hora` no entra en el generador del fraude; un modelo que la destaque explota
  casualidad de la muestra y el informe debe decirlo.
- **Pocos positivos:** 69 casos; un recall sin intervalo o sin advertencia se lee como una cifra
  exacta que no es.
- **ROC-AUC como métrica reina:** con 2,3 % de positivos infla la sensación de calidad; la PR-AUC y la
  precisión son las que hablan del problema real.
- **Confundir morosidad con fraude:** el conjunto de UCI es de impago de tarjeta, no de fraude; si se
  usa, se dice, y no se presentan los números como si fueran fraude.

## Repositorios que te sirven para esto

Consulta documentada (RAG local de Inforepositorios, 2026-11-06):
`python F:\Inforepositorios\consultar.py "métricas con datos desbalanceados: precisión, recall y PR-AUC" -n 5 --json` · o `node tools/sugerir-repos.mjs P61`.

La consulta no devolvió repositorios que sirvan para este proyecto (2026-11-06). El catálogo de Inforepositorios
pesa hoy hacia herramientas de agentes e IA local, y aquí hace falta métricas de clasificación desbalanceada. Se deja la consulta para
repetirla cuando el catálogo crezca; no se rellena con ruido. El contrato del hueco está en
[`RAG-REPOSITORIOS.md`](../RAG-REPOSITORIOS.md).
## Enlaces

- Ficha del dataset en el portal (solo lectura, no viaja al repositorio):
  `aprender/docs/fichas-proyecto/transacciones-fraude.md` — de ahí salen filas × columnas, rangos y
  señal observada.
- El CSV no está en este repositorio: `datasets/csv/transacciones-fraude.csv` todavía no existe, así
  que no se enlaza.
- [README de los datasets](../../datasets/README.md) — cómo se regeneran y qué se copia.
- [Conjunto de UCI, Default of Credit Card Clients (CC BY 4.0)](https://archive.ics.uci.edu/dataset/350/default+of+credit+card+clients)
  — el dato real de la pasada final, fuera del repositorio.
- [Conjunto de fraude de tarjetas de Kaggle, del grupo de ULB](https://www.kaggle.com/datasets/mlg-ulb/creditcardfraud)
  — la descarga pesada (~144 MB según el catálogo del portal); no entra al repositorio y su licencia
  es la que declare su página.
- [P59 · Red neuronal desde cero en NumPy, y su paisaje de pérdida](p59-red-neuronal-desde-cero.md)
  — otra ficha del lote: medir antes de modelar.
