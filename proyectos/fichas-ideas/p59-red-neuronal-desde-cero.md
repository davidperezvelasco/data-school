# P59 · Red neuronal desde cero en NumPy, y su paisaje de pérdida

| Campo | Valor |
| --- | --- |
| ID | P59 |
| Ruta | ciencia |
| Nivel | avanzado |
| Roles | ingeniero de IA, científico de datos |
| Tiempo | 14 h |
| Dataset local | `pixeles-digitos` (1200 filas × 66 columnas, CC0-1.0) |
| API real | Ninguna: solo el CSV local |
| Entregable | repo con la red en NumPy, el entrenamiento y el paisaje de pérdida |

## Qué demuestra

Que una red no es una caja: escribes el forward con matrices, derivas la retropropagación a mano y
demuestras el gradiente contra diferencias finitas. Que entrenas con descenso de gradiente y lees la
curva de pérdida junto al hueco entre entrenamiento y validación. Y que dibujas el paisaje de pérdida
moviendo dos pesos, que es la prueba de que entiendes la pérdida como función del parámetro.

## Enunciado

El CSV trae 1200 imágenes de 8×8 píxeles: 64 columnas de píxeles, una etiqueta de 0 a 9 y un `id`.
Construye con NumPy puro una red de una capa oculta: `Z1 = X·W1 + b1`, activación, `Z2 = A1·W2 + b2`,
softmax y entropía cruzada. Nada de frameworks: ni autograd, ni Keras, ni PyTorch. El forward y la
forma de cada matriz van escritos y comprobados.

Lo que decide la dificultad es el gradiente. Deriva a mano `∂L/∂W2`, `∂L/∂b2`, `∂L/∂W1` y `∂L/∂b1`;
después comprueba cada uno con diferencias centrales sobre una muestra de parámetros,
`(L(θ+ε) − L(θ−ε)) / 2ε`, y publica el error relativo máximo con su tolerancia declarada. Si el
gradiente analítico está mal, el entrenamiento puede bajar la pérdida por casualidad y la comprobación
numérica lo delata.

El tercer paso es el paisaje: fija todos los pesos menos dos y dibuja la pérdida en una rejilla,
marcando el punto entrenado. Un paisaje se lee, no se decora: ¿hay un valle, una meseta, un mínimo
local cerca? Se cierra con la curva de pérdida de entrenamiento y validación y con la precisión por
clase, que es donde se ve si el juguete se aprende de verdad o solo se memoriza.

Los datos son locales, sintéticos, con semilla fija y licencia CC0-1.0: no son dígitos escritos por
personas y no hay escritores identificados. El catálogo no asigna API: el trabajo se hace solo con el
CSV. El CSV no está copiado en `datasets/csv/` de este repositorio; las cifras de esta ficha salen de
la ficha del portal.

## Datos y preparación

- **Fichero:** `pixeles-digitos.csv`, **1200 filas** y **66 columnas**: `id` (texto, `D0001`–`D1200`),
  `p00`…`p63` (enteros 0–255) y `etiqueta` (dígito 0–9). La copia local no está en `datasets/csv/`.
- **Clases:** **120 imágenes por dígito**, diez clases balanceadas. El azar acierta el 10 %; una línea
  base que prediga siempre el mismo dígito también.
- **Píxeles:** media global 74,3 sobre 0–255; cada imagen enciende entre 4 y 23 píxeles por encima de
  128, con una media de 14. No hay imágenes vacías. Se normaliza a [0, 1] con la escala calculada solo
  con el conjunto de entrenamiento.
- **Orden de las filas:** la etiqueta cicla (fila 1 = 0, fila 2 = 1, …, fila 11 = 0). El índice del
  fichero delata la clase: no es una variable y no entra en el modelo.
- **Casi duplicados:** las imágenes salen de diez plantillas con desplazamiento de −2 a +2 píxeles y
  ruido, así que muchas parejas son casi la misma imagen. Una partición aleatoria reparte variantes de
  la plantilla entre train y test e infla el acierto; se usa partición estratificada y se declara.
- **Lo que no trae:** escritores, resolución mayor, rotaciones grandes, clases extra ni ejemplos fuera
  de las plantillas. No se puede medir generalización real.
- **Tamaño del modelo:** con una capa oculta de 16 neuronas son 64·16 + 16 + 16·10 + 10 = **1210
  parámetros** para 1200 imágenes; el sobreajuste está a la vuelta de la esquina y hay que mirarlo.
- **API:** ninguna (`api: []`). No se inventa una fuente externa para este proyecto.

## Código y lecciones por paso

Código ejecutable: [`codigo/README.md`](../p59-red-neuronal-desde-cero/codigo/README.md) y
[`p59-red-neuronal-desde-cero-codigo.zip`](../p59-red-neuronal-desde-cero/p59-red-neuronal-desde-cero-codigo.zip).
`python codigo/verificar.py` termina en `RESULTADO: VERDE` con 29 comprobaciones, sin red.

| Paso del código | Qué se aprende | Lección del temario |
| --- | --- | --- |
| 1 · Datos y clases | Clases balanceadas y normalización | [`Perceptrón y MLP`](../../conceptos/f07/perceptron-y-mlp.md) |
| 2 · Forward | Capas, activación y softmax estable | [`Perceptrón y MLP`](../../conceptos/f07/perceptron-y-mlp.md) |
| 3 · Backward a mano | Regla de la cadena sobre matrices | [`Retropropagación`](../../conceptos/f07/retropropagacion.md) |
| 4 · Gradiente numérico | Diferencias centrales y tolerancia | [`Derivadas parciales y gradiente`](../../conceptos/f01/derivadas-parciales-y-gradiente.md) |
| 5 · Entrenamiento y evaluación | Descenso, matriz de confusión y sobreajuste | [`Matriz de confusión`](../../conceptos/f06/matriz-de-confusion.md) |

## Roadmap de 3 fases

| Fase | Objetivo | Entregable |
| --- | --- | --- |
| 1 · Capas | implementar forward con NumPy puro | red que calcula logits |
| 2 · Gradiente | derivar y comprobar el gradiente | gradiente analítico validado |
| 3 · Entrenar | entrenar y dibujar el paisaje de pérdida | modelo con su curva y su límite |

## Hitos

| Hito | Título | Criterio de cierre |
| --- | --- | --- |
| H1 | Implementar la capa oculta | forward usa pesos y activación y da logits |
| H2 | Calcular el gradiente a mano | el gradiente analítico coincide con el numérico |
| H3 | Entrenar con descenso | la pérdida baja y la precisión sube en el CSV |
| H4 | Dibujar el paisaje | muestra la pérdida respecto a dos parámetros |

## Criterios de terminado

> **Criterio del catálogo:** «La red en NumPy aprende los dígitos del CSV local, la pérdida baja y el
> gradiente numérico coincide con el analítico.»

- [ ] `verificar.py` comprueba 1200 filas, 66 columnas, 120 imágenes por dígito, `id` única y rango
      0–255; devuelve 0 solo si todo cuadra.
- [ ] El forward es NumPy puro: no hay ninguna llamada a un framework de autograd ni a Keras, y el
      README lista las matrices con sus formas.
- [ ] El gradiente se comprueba con diferencias centrales sobre una muestra de parámetros, con ε
      declarado, y el error relativo máximo es menor que la tolerancia escrita.
- [ ] La pérdida de entrenamiento baja entre la primera y la última época y se publica junto a la de
      validación, no sola.
- [ ] La matriz de confusión es 10×10 y hay precisión por clase; el informe dice qué dígitos se
      confunden.
- [ ] El paisaje de pérdida mueve exactamente dos parámetros con el resto fijos y marca el punto
      entrenado; las etiquetas de los ejes dicen qué pesos son.
- [ ] El informe declara los casi duplicados, la partición y que el acierto del juguete no es
      reconocimiento de escritura.
- [ ] `README.md` reproduce todo con comandos y una segunda ejecución da los mismos números.

## Entregables

- Código: `red.py` (forward y backward), `gradiente.py` (comprobación numérica), `entrenar.py`,
  `paisaje.py` y `verificar.py`.
- `data/pixeles.csv` con la matriz de 64 columnas, la etiqueta y la marca de partición.
- `resultados/gradiente.csv` (parámetro, analítico, numérico, error), `resultados/perdida.csv` por
  época, `resultados/precision-clase.csv` y `resultados/paisaje.csv` con la rejilla.
- Figuras estáticas: curva de pérdida, matriz de confusión y paisaje con el punto entrenado.
- `README.md` con arquitectura, formas, tolerancia del gradiente, partición y límites.

## Rúbrica

| ID | Criterio | Peso | % | Cómo se comprueba |
| --- | --- | --- | --- | --- |
| R1 | usa capas con pesos y activación | 3 | 28 % | autoevaluado: el forward encadena `X·W1+b1`, la activación y `A1·W2+b2`, y devuelve diez logits |
| R2 | valida el gradiente numérico | 3 | 27 % | automático: el script compara analítico y numérico y falla si el error relativo supera la tolerancia |
| R3 | muestra que la pérdida baja | 3 | 27 % | autoevaluado: la curva de entrenamiento y la de validación bajan entre la primera y la última época |
| R4 | mide la precisión por clase | 2 | 18 % | autoevaluado: la matriz 10×10 y la tabla de precisión por dígito están y el recuento cuadra |

## Riesgos típicos

- **Framework escondido:** usar autograd, Keras o PyTorch y llamarlo «NumPy puro»; sin capas propias,
  el proyecto no demuestra lo que dice.
- **Gradiente comprobado a la ligera:** un ε demasiado grande trunca el error y uno demasiado pequeño
  lo amplifica; sin ε ni tolerancia escritos, la comprobación no vale.
- **Comprobar una pérdida y entrenar otra:** se valida el gradiente con entropía cruzada y luego se
  entrena con otra función, o con una regularización añadida a medias, y la coincidencia ya no
  significa nada.
- **Softmax inestable:** `exp` sin restar el máximo desborda y devuelve `NaN`; el síntoma se confunde
  con un gradiente mal derivado.
- **Casi duplicados:** partición aleatoria con variantes de la misma plantilla en train y test; el
  acierto sube y no es generalización.
- **Usar el orden de las filas:** la etiqueta cicla cada diez filas; si el índice entra como variable,
  el modelo aprende el fichero.
- **Paisaje decorativo:** mover más de dos parámetros a la vez, o dibujar la curva de pérdida y
  llamarla paisaje; la rejilla de dos ejes es lo que se pide.
- **Sobreajuste no leído:** 1210 parámetros para 1200 imágenes; entrenar sin validación da una curva
  preciosa que no dice si el modelo generaliza.

## Repositorios que te sirven para esto

Consulta documentada (RAG local de Inforepositorios, 2026-11-06):
`python F:\Inforepositorios\consultar.py "red neuronal desde cero con NumPy" -n 5 --json` · o `node tools/sugerir-repos.mjs P59`.

- **Handwired** (<https://github.com/chenglou/handwired>) — traduce código JavaScript a una red diferenciable: lectura de contraste sobre qué significa derivar a mano y comprobar el gradiente. Licencia MIT; límite: no es Python ni NumPy; sirve para entender la idea, no como implementación del proyecto.

Solo se pega lo que sirve; el resto de resultados de la consulta se descartó. El contrato del hueco y cómo se rellena están en
[`RAG-REPOSITORIOS.md`](../RAG-REPOSITORIOS.md).
## Enlaces

- Ficha del dataset en el portal (solo lectura, no viaja al repositorio):
  `aprender/docs/fichas-proyecto/pixeles-digitos.md` — de ahí salen filas × columnas y límites.
- El CSV no está en este repositorio: `datasets/csv/pixeles-digitos.csv` todavía no existe, así que no
  se enlaza.
- [README de los datasets](../../datasets/README.md) — cómo se regeneran y qué se copia.
- [P61 · Datos desbalanceados: el umbral es una decisión de negocio](p61-metricas-en-datos-desbalanceados.md)
  — otra ficha del lote: elegir la métrica antes de modelar.
- [Código ejecutable de P59](../p59-red-neuronal-desde-cero/codigo/README.md) y
  [ZIP descargable](../p59-red-neuronal-desde-cero/p59-red-neuronal-desde-cero-codigo.zip) — la red en
  NumPy, el gradiente comprobado y el paisaje de pérdida.
