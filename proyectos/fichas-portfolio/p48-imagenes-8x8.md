# P48 · Análisis de imágenes: dígitos 8×8 con scikit-learn

| Campo | Valor |
| --- | --- |
| ID | P48 |
| Ruta | ciencia |
| Nivel | avanzado |
| Roles | científico de datos, ingeniero de IA |
| Tiempo | 10 h |
| Dataset local | `pixeles-digitos` (1200 filas × 66 columnas, CC0-1.0; la copia local no está en `datasets/csv/`) |
| API real | Ninguna: solo el CSV local |
| Entregable | notebook con la matriz de confusión, el acierto y el límite del modelo |

## Qué demuestra

Que conviertes una imagen en un vector, reduces dimensión con PCA midiendo la varianza explicada y
clasificas sin autoengañarte. Que lees una matriz de confusión de 10×10 en vez de mirar solo el acierto
global, y que reconoces un juguete: el acierto alto viene de plantillas casi duplicadas, no de haber
aprendido a leer dígitos escritos a mano.

## Enunciado

El CSV trae 1200 imágenes de dígitos 0–9 en una rejilla de 8×8: cada fila tiene un `id`, sus 64 píxeles
(0–255) y la etiqueta. Construye la matriz de 64 columnas por imagen, aplica **PCA** midiendo la varianza
explicada y eligiendo el número de componentes, entrena un clasificador con scikit-learn y presenta la
**matriz de confusión** completa frente al **azar del 10 %** y a una línea base trivial. Repite con una
partición más exigente y escribe qué baja y por qué.

La dificultad está en la partición y en la lectura, no en el modelo. Las imágenes se generaron desde
diez plantillas con desplazamientos de −2 a +2 píxeles y ruido: muchas parejas son casi idénticas, y un
split aleatorio reparte variantes de la misma plantilla entre train y test, así que el acierto sale
optimista. Además las filas van **ciclando la etiqueta** (la 1 es un 0, la 2 un 1…): el índice del
fichero es una variable que delata la clase y nunca debe entrar. El PCA se ajusta solo con train; si se
ajusta con train y test, la reducción ya ha visto el test.

Lo local es de práctica: el CSV es sintético, con semilla fija y CC0-1.0, y no son dígitos escritos por
personas reales. Este proyecto no tiene API: **solo el CSV local**, y así se declara. Un problema real de
imágenes pediría más resolución, más ejemplos y separar por escritor; aquí se aprende el flujo y se
declara el límite.

## Datos y preparación

- **Dataset:** `pixeles-digitos` — **1200 filas** y **66 columnas** (`id`, `p00`…`p63`, `etiqueta`);
  sintético, semilla 20261112 y CC0-1.0. La copia local no está en `datasets/csv/`: las cifras vienen de
  la ficha del dataset del portal (`docs/fichas-proyecto/pixeles-digitos.md`, solo lectura) y no se
  enlaza un CSV que no existe.
- **Estructura:** 1200 filas = 120 imágenes por dígito, clases balanceadas, `id` único (`D0001`–`D1200`).
  Las filas van ciclando la etiqueta: la fila 1 es un 0, la 2 un 1, …, la 10 un 9, la 11 un 0. El orden
  no es aleatorio y no se usa como variable.
- **Píxeles:** 64 columnas `p00`–`p63`, valores 0–255, media global 74,3. Cada imagen tiene entre 4 y 23
  píxeles encendidos (por encima de 128) y una media de 14; no hay imágenes vacías.
- **Plantillas:** diez dibujos de 8×8; cada fila aplica un desplazamiento de −2 a +2 píxeles en cada eje
  y un ruido de tres uniformes sumados (aprox. ±135) recortado a 0–255. El dígito 1 es el más estrecho y
  el 8 el que más píxeles enciende.
- **Clases:** 120 por dígito; el azar acierta el **10 %**. La línea base trivial (predecir siempre el
  mismo dígito) también acierta el 10 % con clases balanceadas; la comparación útil es contra el azar.
- **Casi duplicados:** cada plantilla genera 120 variantes con desplazamientos pequeños. Un split
  aleatorio reparte variantes de la misma plantilla entre train y test y el acierto sale optimista; se
  declara y se usa partición estratificada; si se puede, se agrupa por vecindad antes de partir.
- **Escala:** los valores son 0–255, no 0–16 como en el dataset de dígitos de scikit-learn. Si el modelo
  es sensible a escala, se escala dentro del pipeline, ajustado solo con train.
- **Lo que no hay:** escritores identificados, imágenes de más resolución, más de diez clases, rotaciones
  grandes ni ejemplos fuera de las plantillas. No hay forma de evaluar generalización real.
- **Sin API:** el proyecto declara que no hay fuente externa asignada. **Solo el CSV local**; los
  resultados no se comparan con cifras de un tutorial.

## Código y lecciones por paso

El proyecto completo está en
[`p48-imagenes-8x8/codigo/`](../p48-imagenes-8x8/codigo/README.md) y se descarga entero en
[`p48-imagenes-8x8-codigo.zip`](../p48-imagenes-8x8/p48-imagenes-8x8-codigo.zip). El README trae
instalación, ejecución, verificación y los fallos típicos; `python verificar.py` deja el proyecto en
verde con **26 comprobaciones** y la salida real está en `resultados/ejemplo-salida.txt`. El código no
descarga nada: el CSV de 1200 imágenes viaja en `datos-ejemplo/` con su sha256.

| Paso del código | Qué hace | Lección del temario |
| --- | --- | --- |
| 1 · Cargar y validar | 10 clases × 120 imágenes y rango 0–255 | [NumPy: fundamentos](../../conceptos/f03/numpy-fundamentos.md) |
| 2 · Convertir en matriz | Una imagen es un vector de 64 números | [Escalares, vectores y matrices](../../conceptos/f01/escalares-vectores-matrices.md) |
| 3 · Partir estratificado | 840 train / 360 test con diez clases | [Train, validación y test](../../conceptos/f06/train-val-test.md) |
| 4 · Reducir con PCA | 45 componentes para el 90 % de varianza | [PCA](../../conceptos/f06/pca.md) |
| 5 · Clasificar con SVM | Núcleo RBF con semilla fija | [SVM](../../conceptos/f06/svm.md) |
| 6 · Leer la confusión | Matriz 10×10, precisión y recall por clase | [Matriz de confusión](../../conceptos/f06/matriz-de-confusion.md) |
| 7 · Partición por vecindad | Casi duplicados y estimación honesta | [La maldición de la dimensionalidad](../../conceptos/f06/maldicion-de-la-dimensionalidad.md) |
| 8 · Verificador offline | Comprobar sin red y sin escribir | [Testing con pytest](../../conceptos/f03/testing-con-pytest.md) |

## Roadmap de 3 fases

| Fase | Objetivo | Entregable |
| --- | --- | --- |
| 1 · Píxeles | leer la rejilla y convertirla en vector | matriz de 64 columnas y su etiqueta |
| 2 · Reducir | aplicar PCA y elegir componentes | varianza explicada y decisión de componentes |
| 3 · Clasificar | entrenar, medir y leer la matriz de confusión | matriz de confusión e informe del límite |

## Hitos

| Hito | Título | Criterio de cierre |
| --- | --- | --- |
| H1 | Convertir la imagen en vector | una fila es una imagen y las 64 columnas son sus píxeles |
| H2 | Reducir con PCA | da la varianza explicada y elige el número de componentes |
| H3 | Clasificar y medir | da el acierto fuera de muestra frente al azar |
| H4 | Leer la matriz de confusión | dice qué clases se confunden y por qué |

## Criterios de terminado

> **Criterio del catálogo:** «La matriz de confusión cubre las diez clases, el acierto supera claramente
> el azar y el recuento de imágenes cuadra con el CSV local.»

- [ ] El validador comprueba 1200 filas, 66 columnas, 120 imágenes por dígito, rangos 0–255 e `id` única;
      devuelve 0 solo si todo cuadra.
- [ ] La matriz de imagen tiene 64 columnas más etiqueta, y el README dice que las filas van ciclando la
      etiqueta y por qué el orden no se usa como variable.
- [ ] La partición es estratificada y el informe declara los casi duplicados por plantilla y el sesgo
      optimista del acierto.
- [ ] El PCA se ajusta **solo con train** y se reporta la varianza explicada acumulada; la decisión de
      componentes está justificada.
- [ ] El acierto fuera de muestra se compara con el 10 % del azar y con la línea base trivial, en la
      misma tabla.
- [ ] La matriz de confusión es 10×10, con precisión y recall por clase, y el informe interpreta qué
      dígitos se confunden y por qué.
- [ ] La prueba con una partición más exigente está hecha y la conclusión no vende una generalización que
      el juguete no tiene.
- [ ] `README.md` reproduce el flujo con comandos; reejecutar da las mismas métricas.

## Entregables

- Código: `cargar.py`, `pca.py`, `clasificar.py`, `verificar.py`.
- `data/pixeles.csv` con la matriz de 64 columnas, la etiqueta y la partición marcada.
- `resultados/varianza.csv` (componentes y varianza explicada), `resultados/matriz.csv` y
  `resultados/metricas.json` con acierto, precisión y recall por clase.
- Gráfico de la matriz de confusión y una muestra de imágenes por dígito (estático, sin servidor).
- `README.md` con comandos, partición, varianza explicada, métricas y límites.

## Rúbrica

| ID | Criterio | Peso | % | Cómo se comprueba |
| --- | --- | --- | --- | --- |
| R1 | trata los píxeles como matriz | 3 | 25 % | autoevaluado: la matriz es de 64 columnas más etiqueta y el orden de las filas no entra como variable |
| R2 | reduce con PCA y componentes | 3 | 25 % | autoevaluado: PCA ajustado solo con train, varianza explicada y número de componentes justificado |
| R3 | lee la matriz de confusión por clase | 3 | 25 % | automático: `verificar.py` reconstruye la matriz 10×10 desde las predicciones y comprueba las diez clases |
| R4 | mide la generalización frente al azar | 3 | 25 % | autoevaluado: el acierto fuera de muestra aparece junto al 10 % del azar y a la línea base trivial |

## Riesgos típicos

- **Split aleatorio con casi duplicados:** variantes de la misma plantilla caen en train y test; el
  acierto se infla y no se nota.
- **Usar el orden de las filas:** la etiqueta cicla cada 10 filas; el índice es una variable que delata
  la clase y nunca debe entrar.
- **Escala olvidada:** píxeles 0–255 con modelos sensibles a escala; escalar con todo el dataset es fuga,
  se ajusta dentro del pipeline.
- **PCA con test:** ajustar PCA con train y test y reportar el acierto como si no se hubiera visto el
  test.
- **Solo acierto global:** con diez clases balanceadas, el 10 % es el azar; un 90 % puede esconder dos
  clases confundidas.
- **Confundir con el dataset de scikit-learn:** los valores y las plantillas son otros; no se comparan
  cifras de un tutorial.
- **Prometer visión:** 8×8 sintético no es reconocimiento de escritura a mano; el límite se escribe.
- **Inventar una API:** el proyecto declara que no hay fuente externa; solo el CSV local.

## Repositorios que te sirven para esto

Consulta documentada (RAG local de Inforepositorios, 2026-11-06):
`python F:\Inforepositorios\consultar.py "clasificación de imágenes con PCA y scikit-learn" -n 5 --json` · o `node tools/sugerir-repos.mjs P48`.

La consulta no devolvió repositorios que sirvan para este proyecto (2026-11-06). El catálogo de Inforepositorios
pesa hoy hacia herramientas de agentes e IA local, y aquí hace falta clasificación de imágenes con PCA. Se deja la consulta para
repetirla cuando el catálogo crezca; no se rellena con ruido. El contrato del hueco está en
[`RAG-REPOSITORIOS.md`](../RAG-REPOSITORIOS.md).
## Enlaces

- Ficha del dataset en el portal: `docs/fichas-proyecto/pixeles-digitos.md` (solo lectura; no viaja al
  repositorio).
- [P44 · LLM por dentro](p44-llm-por-dentro.md) — otro cuaderno de construcción con comprobaciones
  numéricas y límite declarado.
- [Plantilla de las fichas](../fichas-ideas/PLANTILLA.md)
- [Índice de la tanda de portfolio](README.md)
