# Rutas ML Engineer en 4 mundos · cuatro rutas de aprendizaje, no un proyecto

**Qué es.** El «Roadmap ML Engineer en 4 mundos» del lote de ideas de Instagram **no se convirtió en
proyecto: se convirtió en cuatro rutas de aprendizaje**. Este documento las deja por escrito con los
conceptos de esta carpeta enlazados uno a uno y con los proyectos del catálogo vivo que las
demuestran. Escrito el **2026-11-05**.

**Por qué no es un proyecto.** Un proyecto del catálogo tiene una entrega, unos hitos y un criterio
de terminado **observable**; un temario no tiene nada de eso. Convertirlo en proyecto habría sido
fingir que una lista de conceptos es un entregable: es la decisión **D-027** del registro
([`../DECISIONES.md`](../DECISIONES.md)). Lo que sí se puede hacer con un temario es esto: decir qué
conceptos, en qué orden y con qué prerrequisitos, y a qué proyecto real manda cada tramo.

**Fuente de verdad.** `F:\Proyectos\ProyectoServidor\aprender\itinerarios.json` (portal vivo, leído
en **solo lectura** el 2026-11-05; versión 1). El portal publica 14 itinerarios; los 4 de esta
familia son los `ml-ingeniero-*`. De ahí salen el título, la descripción, el nivel, el resultado y la
secuencia de conceptos de cada ruta, **sin inventar ni reordenar nada**. Los títulos de los proyectos
citados salen de `sitio/proyectos.js` del mismo portal (catálogo de 54 proyectos).
La documentación viva de cada concepto está en el portal (`aprender/docs/` y sus fichas): se cita
como **texto**, no como enlace, porque este repositorio no la copia.

---

## 1. Qué es una ruta y por qué el tronco es común

### Una ruta es una secuencia de conceptos con prerrequisitos, no un curso

Una ruta **no es un curso**: no tiene lecciones, ni vídeos, ni un temario que se recorre por orden de
página. Es una **secuencia de conceptos de esta carpeta** —cada uno con su ficha, sus prerrequisitos
y sus fuentes— ordenada para que cada paso se apoye en el anterior. El propio itinerario del portal
lo dice con precisión: los conceptos se derivan de «la secuencia ordenada por prerrequisitos de los
datos publicados»; el resultado y el proyecto son de autoría.

Por eso una ruta **se lee de arriba abajo y se comprueba**: el orden importa tanto como la lista. Y
por eso este documento lleva una puerta automática (`tools/verificar-rutas-ml.mjs`) que comprueba
que el orden sigue siendo el de la fuente y que cada enlace apunta a un fichero de concepto real.

### El tronco: la ruta 1, y el tenedor después de la 2

El tronco es común porque **las cuatro rutas arrancan de la misma base y no la repiten**. Las fichas
de los conceptos declaran sus prerrequisitos, y esos prerrequisitos dibujan la cadena:

- **La ruta 2 se apoya en la 1:** `regresion-lineal` pide `notacion-matematica` y
  `medidas-de-centralidad`; `metricas-de-regresion` pide `medidas-de-centralidad`.
- **La ruta 3 se apoya en la 2 y, por transitividad, en la 1:** `perceptron-y-mlp` pide
  `regresion-lineal`; `sobreajuste-en-redes` pide `sesgo-varianza` y `train-val-test`;
  `dropout-y-regularizacion` pide `regularizacion-l1-l2`.
- **La ruta 4 se apoya en la 1:** `apis-y-peticiones-http` pide `tipos-y-estructuras-python`;
  `git-para-datos` pide `entorno-python`, y `contenedores` pide `entorno-python` y
  `docker-para-datos`.

Ahí está el tenedor: **1 → 2 → 3** por el lado del modelo y **1 → 4** por el lado de la producción.
MLOps no necesita pasar por el ML clásico para existir como ruta; *deep learning* sí necesita el
clásico. La ruta 1 es el tronco literal de las otras tres; la 2 es el segundo tramo común solo para
quien va hacia el 3.

### Lo que comparten no es solo el arranque

**Ningún concepto de las cuatro rutas se repite**: 48 enlaces y 48 ids distintos. Cada ruta avanza,
no recicla. Y lo que queda fuera de las cuatro también está fuera del tronco: cada ruta declara
además prerrequisitos que viven en el resto del temario (`covarianza-y-correlacion`, `derivadas-y-reglas`,
`pytorch-fundamentos`, `calidad-de-datos`…); esas piezas **no se absorben aquí**, se estudian en su
concepto cuando la ruta las necesita.

---

## 2. Las cuatro rutas

En el orden en que las publica el portal. Cada una lleva su itinerario, su nivel, para quién es, la
secuencia de conceptos enlazada y **2–4 proyectos del catálogo P35–P64** que la demuestran, con su
título literal. Las fichas de los proyectos P49–P64 están en [`fichas-ideas/`](fichas-ideas/README.md)
y las de los proyectos P11–P22 en [`fichas/`](fichas/README.md).

## Ruta 1 · ML Engineer · 1 Fundamentos

**Nivel:** básico · **Itinerario del portal:** `ml-ingeniero-1-fundamentos` · **Ruta de estudio del portal:** `ds`

**Para quién es.** Para quien ya ha escrito algún script o ha hecho un par de cuadernos en Python y
quiere la base completa **antes de entrenar nada**: datos, probabilidad y SQL con las cuentas claras.

**Qué declara el itinerario.** «Python, NumPy, Pandas, probabilidad y SQL: lo que hay que manejar
antes de entrenar nada.» Su resultado, en sus palabras: «Escribir un cuaderno que carga datos, los
resume y los consulta con SQL, explicando qué significa cada cifra.»

### Conceptos, en orden de prerrequisitos

1. [entorno-python](../conceptos/f03/entorno-python.md) — aislar el intérprete y fijar las versiones de las librerías.
2. [tipos-y-estructuras-python](../conceptos/f03/tipos-y-estructuras-python.md) — listas, tuplas, diccionarios y conjuntos: cuál toca y por qué.
3. [notacion-matematica](../conceptos/f00/notacion-matematica.md) — leer Σ, Π, ∂, ∇ y E[…] como abreviaturas, no como un muro.
4. [escalares-vectores-matrices](../conceptos/f01/escalares-vectores-matrices.md) — qué eje es qué en una tabla antes de operar con ella.
5. [numpy-fundamentos](../conceptos/f03/numpy-fundamentos.md) — el ndarray: memoria contigua y un tipo para toda la columna.
6. [numpy-broadcasting](../conceptos/f03/numpy-broadcasting.md) — estirar formas compatibles sin copiar, y el error que no avisa.
7. [pandas-fundamentos](../conceptos/f03/pandas-fundamentos.md) — DataFrame e índice: qué devuelve cada corchete.
8. [probabilidad-axiomas](../conceptos/f01/probabilidad-axiomas.md) — espacio muestral, sucesos y las reglas de la suma.
9. [variable-aleatoria](../conceptos/f01/variable-aleatoria.md) — la función que da un número a cada resultado y su distribución.
10. [medidas-de-centralidad](../conceptos/f01/medidas-de-centralidad.md) — media, mediana y moda: cada una miente de una forma distinta.
11. [sql-select-y-filtros](../conceptos/f03/sql-select-y-filtros.md) — SELECT y WHERE con su orden real de evaluación y la lógica de los NULL.
12. [sql-agregaciones-y-group-by](../conceptos/f03/sql-agregaciones-y-group-by.md) — partir la tabla por una clave y resumir cada montón en una fila.

### Proyectos del catálogo que la demuestran

| Proyecto | Título del catálogo | Ruta · nivel | Qué tramo demuestra |
| --- | --- | --- | --- |
| `P35` | NumPy de verdad: vectorizar un análisis | datos · básico | `numpy-fundamentos` y `numpy-broadcasting` sobre un análisis de ventas real. |
| `P36` | Pandas: limpiar y agregar sin perder filas | datos · básico | `pandas-fundamentos` con el recuento de filas como criterio de que no se perdió nada. |
| `P54` | Simulador de dados: 100.000 tiradas contra el valor esperado | ciencia · básico | `probabilidad-axiomas`, `variable-aleatoria` y `medidas-de-centralidad` frente a una simulación. |

**Entregable que declara el itinerario.** «Un cuaderno con un script de Python que carga un CSV, lo
resume con estadística y responde tres preguntas con SQL» (proyecto «Primer análisis reproducible»).

## Ruta 2 · ML Engineer · 2 ML clásico

**Nivel:** intermedio · **Itinerario del portal:** `ml-ingeniero-2-ml-clasico` · **Ruta de estudio del portal:** `ds`

**Para quién es.** Para quien ya lee un CSV y hace un gráfico, y ahora necesita un modelo **que se
pueda defender**: validación honesta, métricas elegidas por el coste del error y boosting con criterio.

**Qué declara el itinerario.** «Regresión, clasificación, árboles y boosting, con validación honesta
y métricas elegidas por su coste.» Su resultado, en sus palabras: «Elegir y validar un modelo clásico
con métricas justificadas y compararlo con una línea base.»

### Conceptos, en orden de prerrequisitos

1. [paradigmas-de-aprendizaje](../conceptos/f06/paradigmas-de-aprendizaje.md) — de dónde sale la señal con la que aprende cada enfoque.
2. [train-val-test](../conceptos/f06/train-val-test.md) — entrenar, decidir y medir una sola vez: tres papeles distintos.
3. [matriz-de-confusion](../conceptos/f06/matriz-de-confusion.md) — la tabla de cuatro casillas de aciertos y errores.
4. [metricas-de-clasificacion](../conceptos/f06/metricas-de-clasificacion.md) — exactitud, precisión, exhaustividad y F1 según lo que cueste cada error.
5. [regresion-lineal](../conceptos/f06/regresion-lineal.md) — la recta que minimiza la suma de errores al cuadrado y sus coeficientes.
6. [metricas-de-regresion](../conceptos/f06/metricas-de-regresion.md) — MAE, MSE, RMSE, MAPE y R cuadrado: unidades y engaños.
7. [sesgo-varianza](../conceptos/f06/sesgo-varianza.md) — el error al predecir datos nuevos se reparte entre ruido, sesgo y varianza.
8. [regularizacion-l1-l2](../conceptos/f06/regularizacion-l1-l2.md) — Ridge encoge los coeficientes y Lasso lleva algunos a cero.
9. [arboles-de-decision](../conceptos/f06/arboles-de-decision.md) — preguntas binarias que reducen impureza: potentes y sobreajustables.
10. [gradient-boosting](../conceptos/f06/gradient-boosting.md) — árboles pequeños que corrigen el error del anterior.
11. [validacion-cruzada](../conceptos/f06/validacion-cruzada.md) — k pliegues para estimar y elegir sin gastar el conjunto de prueba.
12. [xgboost-lightgbm-catboost](../conceptos/f06/xgboost-lightgbm-catboost.md) — los tres motores de boosting que dominan los datos tabulares.

### Proyectos del catálogo que la demuestran

| Proyecto | Título del catálogo | Ruta · nivel | Qué tramo demuestra |
| --- | --- | --- | --- |
| `P37` | scikit-learn: un pipeline que no se autoengaña | ciencia · intermedio | `train-val-test` y `validacion-cruzada` dentro de un pipeline que no filtra el test. |
| `P38` | XGBoost con clases desequilibradas | ciencia · intermedio | `gradient-boosting` y `xgboost-lightgbm-catboost` cuando el error de una clase cuesta más. |
| `P60` | Regresión por kernel: ancho de banda y compromiso sesgo-varianza | ciencia · intermedio | `sesgo-varianza` con un hiperparámetro que se mueve de punta a punta. |
| `P61` | Datos desbalanceados: el umbral es una decisión de negocio | ciencia · intermedio | `matriz-de-confusion` y `metricas-de-clasificacion` con el umbral como decisión. |

**Entregable que declara el itinerario.** «Un modelo entrenado, validado sin fuga, comparado con una
línea base y con la métrica elegida por el coste del error» (proyecto «Modelo clásico defendido»).

## Ruta 3 · ML Engineer · 3 Deep learning

**Nivel:** avanzado · **Itinerario del portal:** `ml-ingeniero-3-deep-learning` · **Ruta de estudio del portal:** `ds`

**Para quién es.** Para quien ya ha entrenado y validado modelos clásicos y quiere entender **qué
hace una red por dentro**, de la neurona al transformer, sin cajas negras.

**Qué declara el itinerario.** «Redes, entrenamiento, convolucionales, atención y transformers: cómo
aprende un modelo profundo.» Su resultado, en sus palabras: «Explicar cómo se entrena una red
profunda y qué hace cada pieza, de la convolución al transformer.»

### Conceptos, en orden de prerrequisitos

1. [perceptron-y-mlp](../conceptos/f07/perceptron-y-mlp.md) — neurona, sesgo y capas: por qué una capa oculta ya no es una recta.
2. [funciones-de-activacion](../conceptos/f07/funciones-de-activacion.md) — sigmoide, tanh, ReLU y GELU: sin ellas, veinte capas son una regresión.
3. [funciones-de-perdida](../conceptos/f07/funciones-de-perdida.md) — elegir la pérdida es decidir qué error te importa y cuál puedes ignorar.
4. [retropropagacion](../conceptos/f07/retropropagacion.md) — la regla de la cadena capa a capa, con comprobación numérica del gradiente.
5. [optimizadores](../conceptos/f07/optimizadores.md) — SGD, momento, RMSprop y Adam hacen cosas distintas con la misma información.
6. [tasas-de-aprendizaje-y-schedulers](../conceptos/f07/tasas-de-aprendizaje-y-schedulers.md) — el hiperparámetro que más cambia el resultado y cómo moverlo.
7. [sobreajuste-en-redes](../conceptos/f07/sobreajuste-en-redes.md) — leer las dos curvas y decidir qué tocar y en qué orden.
8. [dropout-y-regularizacion](../conceptos/f07/dropout-y-regularizacion.md) — apagar neuronas al azar, encoger pesos y parar a tiempo.
9. [cnn](../conceptos/f07/cnn.md) — el mismo filtro diminuto deslizado por la imagen, con los pesos compartidos.
10. [embeddings](../conceptos/f07/embeddings.md) — palabras y categorías como vectores donde la distancia significa parecido.
11. [atencion](../conceptos/f07/atencion.md) — cada posición consulta a todas las demás y se queda con lo relevante.
12. [transformers](../conceptos/f07/transformers.md) — autoatención multi-cabeza sin recurrencia: el bloque de casi todo modelo de lenguaje.

### Proyectos del catálogo que la demuestran

| Proyecto | Título del catálogo | Ruta · nivel | Qué tramo demuestra |
| --- | --- | --- | --- |
| `P59` | Red neuronal desde cero en NumPy, y su paisaje de pérdida | ciencia · avanzado | `perceptron-y-mlp`, `retropropagacion` y `optimizadores` escritos a mano, sin framework. |
| `P43` | NLP clásico: de bolsa de palabras a embeddings | ciencia · avanzado | `embeddings` como representación densa que sustituye a la bolsa de palabras. |
| `P44` | LLM por dentro: tokenizador BPE, atención y generación | ciencia · avanzado | `atencion` y `transformers` abiertos pieza a pieza, incluida la generación. |

**Ficha ya escrita del P59:** [`fichas-ideas/p59-red-neuronal-desde-cero.md`](fichas-ideas/p59-red-neuronal-desde-cero.md),
con su nivel, su tiempo, su dataset y su rúbrica.

**Entregable que declara el itinerario.** «Una red entrenada de principio a fin con su curva de
pérdida, el efecto de la atención y una frase que explique qué aprende» (proyecto «Red profunda y su
lectura»).

## Ruta 4 · ML Engineer · 4 MLOps

**Nivel:** avanzado · **Itinerario del portal:** `ml-ingeniero-4-mlops` · **Ruta de estudio del portal:** `de`

**Para quién es.** Para quien tiene un modelo que funciona en su máquina y ahora quiere **servirlo,
probarlo y vigilarlo** sin que se caiga, sin que mienta y sin que nadie sepa por qué cambió.

**Qué declara el itinerario.** «FastAPI, Docker, CI/CD, monitorización, drift y reproducibilidad:
llevar un modelo a producción y mantenerlo.» Su resultado, en sus palabras: «Desplegar y monitorizar
un modelo con un servicio, un contenedor, una prueba automática y un aviso de deriva.»

### Conceptos, en orden de prerrequisitos

1. [apis-y-peticiones-http](../conceptos/f03/apis-y-peticiones-http.md) — método, ruta, código y formato: leer una API sin abusar del servidor.
2. [apis-rest](../conceptos/f11/apis-rest.md) — recursos, verbos y códigos de estado bien elegidos.
3. [fastapi](../conceptos/f11/fastapi.md) — rutas, validación con Pydantic y documentación automática para servir un modelo.
4. [git-para-datos](../conceptos/f03/git-para-datos.md) — ramas y commits en un proyecto de datos; el crudo no se versiona en git.
5. [testing-piramide](../conceptos/f11/testing-piramide.md) — muchas unitarias, algunas de integración y muy pocas de extremo a extremo.
6. [ci-cd](../conceptos/f11/ci-cd.md) — automatizar pruebas, construcción y publicación; qué corre en cada fase.
7. [docker-para-datos](../conceptos/f04/docker-para-datos.md) — la imagen empaqueta código, librerías y versiones exactas.
8. [contenedores](../conceptos/f11/contenedores.md) — procesos con namespaces y capas, no máquinas virtuales pequeñas.
9. [reproducibilidad-del-entrenamiento](../conceptos/f07/reproducibilidad-del-entrenamiento.md) — qué fuentes de azar fijar y qué determinismo no se recupera.
10. [seguimiento-de-experimentos](../conceptos/f07/seguimiento-de-experimentos.md) — qué guardar de cada ejecución para comparar de verdad, no de memoria.
11. [exportar-y-servir-modelos](../conceptos/f07/exportar-y-servir-modelos.md) — ONNX, TorchScript: fuera del portátil, parecido pero no idéntico.
12. [monitorizacion-de-drift](../conceptos/f04/monitorizacion-de-drift.md) — la distribución cambió: el aviso antes de que lo cuente la métrica de negocio.

### Proyectos del catálogo que la demuestran

| Proyecto | Título del catálogo | Ruta · nivel | Qué tramo demuestra |
| --- | --- | --- | --- |
| `P42` | Ingesta incremental idempotente | datos · avanzado | `git-para-datos` y `reproducibilidad-del-entrenamiento` aplicados a una ingesta que se repite sin duplicar. |
| `P47` | Orquestación de flujos: un DAG con reintentos y auditoría | datos · avanzado | `testing-piramide` y `ci-cd` llevados a un flujo con reintentos y registro. |
| `P41` | Limpieza a escala con contrato de calidad | datos · intermedio | `reproducibilidad-del-entrenamiento` y el contrato de calidad: una limpieza a escala que falla cuando debe y se repite igual. |

**Entregable que declara el itinerario.** «Un servicio con FastAPI en un contenedor, una prueba de CI
y un panel de métricas que detecte deriva con datos nuevos» (proyecto «Modelo en producción»).

---

## 3. Qué comparten y qué las separa

### Comparten

- **El tronco.** La ruta 1 es prerrequisito declarado de las otras tres; la 2 lo es del tramo de
  *deep learning*; y **ningún concepto se repite entre las cuatro** (48 enlaces, 48 ids distintos).
- **La unidad de trabajo.** Las cuatro son listas de conceptos de esta carpeta con su ficha, su orden
  y sus prerrequisitos: la ruta no sustituye a la ficha, la ordena.
- **La doctrina de calidad.** La ruta 2 elige métricas por el coste del error, la 3 exige entender
  cada pieza antes de usarla y la 4 exige pruebas y reproducibilidad. La misma regla en los cuatro
  mundos: nada se da por bueno porque funcione una vez.
- **El cierre práctico.** Todas terminan en proyectos del catálogo con criterio de terminado
  observable, no en un certificado ni en una lista de vídeos.

### Las separa

- **El nivel y el techo.** Una es básica, una intermedia y dos avanzadas. La 1 se puede empezar sin
  saber entrenar; la 3 y la 4 asumen que ya hay un modelo detrás.
- **La entrega que pide el itinerario.** Cuaderno reproducible (1), modelo validado (2), red entrenada
  y explicada (3), servicio desplegado y vigilado (4). Esa frase es la que las distingue de verdad.
- **El bloque de conceptos.** La 1 vive en f00/f01/f03 (matemáticas, probabilidad, Python y SQL); la
  2 en f06 (estadística de modelos); la 3 en f07 (redes); la 4 en f03/f11/f04/f07 (HTTP, servicios,
  contenedores y deriva).
- **La ruta de estudio del portal.** Las rutas 1, 2 y 3 se publican en la ruta `ds` (data science);
  la 4 se publica en `de` (data engineering). Mismo catálogo, otra puerta de entrada.
- **El punto del tenedor.** La 3 necesita el ML clásico de la 2; la 4 no. Quien va a producción puede
  entrar después de los fundamentos.

---

## 4. Tabla de comprobación

Recuento hecho sobre este mismo documento por `tools/verificar-rutas-ml.mjs`: conceptos enlazados,
cuántos son distintos y proyectos del catálogo citados por ruta.

| Ruta | Itinerario del portal | Nivel | Conceptos enlazados | Únicos | Proyectos citados | Estado |
| --- | --- | --- | ---: | ---: | ---: | --- |
| 1 | `ml-ingeniero-1-fundamentos` | básico | 12 | 12 | 3 | OK |
| 2 | `ml-ingeniero-2-ml-clasico` | intermedio | 12 | 12 | 4 | OK |
| 3 | `ml-ingeniero-3-deep-learning` | avanzado | 12 | 12 | 3 | OK |
| 4 | `ml-ingeniero-4-mlops` | avanzado | 12 | 12 | 3 | OK |
| **Total** | 4 rutas | básico–avanzado | 48 | 48 | 13 | OK |

**Sustituciones: ninguna.** Los 48 conceptos de los cuatro itinerarios existen en esta carpeta como
`conceptos/fXX/<id>.md`, con el frontmatter `id:` igual al nombre del fichero. No hubo que sustituir
ningún concepto por otro «más cercano»: el itinerario y el repositorio coinciden uno a uno.

---

## 5. Cómo se comprueba este documento

La puerta es `tools/verificar-rutas-ml.mjs` (Node, sin dependencias). Comprueba:

- que están las cuatro rutas, numeradas 1–4, con el id de su itinerario, su título y su nivel;
- que cada enlace `../conceptos/fXX/<id>.md` resuelve a un fichero real cuyo frontmatter `id:`
  coincide con el nombre del fichero, y que el texto del enlace es ese mismo id;
- que cada ruta enlaza **8–12 conceptos**, sin repetir dentro de la ruta ni entre rutas, y que la
  secuencia es **exactamente** la del itinerario del portal (ni inventada, ni reordenada, ni recortada);
- que cada ruta cita **2–4 proyectos** del catálogo, con el título literal de `sitio/proyectos.js`
  (si el portal no está montado, avisa y salta esa comprobación);
- que la tabla de comprobación cuadra con lo contado y que no hay enlaces relativos rotos ni
  marcadores pendientes.

Se ejecuta desde la raíz del proyecto y sale en verde solo si todo pasa:

```
node tools/verificar-rutas-ml.mjs
```

### Material ya escrito en la carpeta que ayuda a seguir las rutas

- [`fichas/telemetria-f1.md`](fichas/telemetria-f1.md): ficha de los proyectos P11–P13 sobre
  telemetría de F1. Es el ejemplo más cercano del formato con el que se trabaja una ruta: datos
  asignados, nivel y rutas, entregables y criterio de terminado.
- [`fichas-ideas/README.md`](fichas-ideas/README.md): índice de las 16 fichas de proyecto del lote
  P49–P64. Cuatro de los proyectos citados aquí (P54, P59, P60 y P61) caen en ese lote; el resto son
  del catálogo vivo, anteriores al lote.
- [`fichas-ideas/p59-red-neuronal-desde-cero.md`](fichas-ideas/p59-red-neuronal-desde-cero.md): la
  ficha del proyecto que demuestra la ruta 3 con una red escrita a mano en NumPy.
- [`../DECISIONES.md`](../DECISIONES.md): la decisión D-027, que explica por qué este «roadmap» es un
  documento de rutas y no un proyecto con entrega.
