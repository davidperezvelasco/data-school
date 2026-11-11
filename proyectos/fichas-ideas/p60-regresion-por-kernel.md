# P60 · Regresión por kernel: ancho de banda y compromiso sesgo-varianza

| Campo | Valor |
| --- | --- |
| ID | P60 |
| Ruta | ciencia |
| Nivel | intermedio |
| Roles | científico de datos |
| Tiempo | 8 h |
| Dataset local | `ventas-mensuales` (180 filas × 4 columnas, CC0-1.0) |
| API real | Ninguna: solo el CSV local |
| Entregable | notebook con Nadaraya-Watson, el ancho de banda y la curva sesgo-varianza |

## Qué demuestra

Que implementas un método no paramétrico a mano y entiendes qué hace el ancho de banda, en vez de llamar
a una función y aceptar el valor por defecto. Que eliges el hiperparámetro por error de validación, no por
lo bonita que queda la curva. Y que explicas el compromiso sesgo-varianza con la serie delante, no como
una frase de manual.

## Enunciado

Implementa Nadaraya-Watson sobre la serie de ventas diarias del CSV: cada predicción es una media
ponderada de las observaciones, con pesos de kernel gaussiano que dependen de la distancia en días y del
ancho de banda h. Prueba al menos tres anchos de banda, mide el error en entrenamiento y en validación,
elige uno por validación y presenta la curva del compromiso sesgo-varianza.

El detalle que decide la dificultad está en la escala temporal y en cómo se parte la serie. La serie es
**diaria**, no mensual, y tiene ciclo semanal: sábado, domingo y viernes venden más que el martes. Eso fija
la escala del ancho de banda: con h muy pequeño (menos de un día) cada punto se predice con su vecino y el
ajuste copia el ruido; con h grande (más de una semana) el suavizado aplana el ciclo semanal y el error de
validación sube por sesgo. El barrido tiene que cubrir los dos lados, con valores a ambos lados de 7 días.

La segunda decisión es la partición: la serie está ordenada en el tiempo, así que la validación es
temporal —se entrena con los primeros días y se mide con los últimos— y no aleatoria, que filtraría el
futuro al entrenamiento. Con 180 días, un corte de 30 días deja unos cuatro ciclos semanales en
validación: suficiente para comparar anchos, poco para hablar de meses. Se declara qué días entran en cada
parte y cuántas observaciones quedan.

La tercera pieza es la curva sesgo-varianza. El notebook no solo pinta el error: estima el sesgo y la
varianza del estimador por separado (por ejemplo, con réplicas sobre submuestras o descomponiendo el error
de validación) y los presenta frente a h, con la lectura de qué crece y qué baja. La varianza baja al
crecer h (más puntos pesan en cada predicción) y el sesgo sube (la media ponderada se aleja de la curva
real). El ancho elegido es el que minimiza el error de validación, y se dice con qué criterio.

El CSV es local, sintético y determinista, CC0-1.0. No hay API: el proyecto solo usa el fichero. `ingresos`
es una columna derivada (`unidades × precio`, con un precio que no está en el CSV), así que modelarla
contra `unidades` es casi una tautología; el proyecto elige una variable objetivo y lo dice.

## Datos y preparación

- **Fichero:** [`ventas-mensuales.csv`](../../datasets/csv/ventas-mensuales.csv) — **180 filas** y
  **4 columnas**; sintético, semilla 20261001 y CC0-1.0. Checksum y columnas en
  [`datasets.json`](../../datasets/datasets.json).
- **Estructura:** 180 días consecutivos, del 2026-01-01 al 2026-06-29, con una fila por fecha; la clave
  natural es `fecha` y no hay nulos. **No es un panel:** la tienda rota (`tienda = día % 3`), así que cada
  tienda aparece 60 veces, una cada tres días, y dos tiendas no comparten ninguna fecha.
- **El nombre engaña:** se llama «ventas mensuales» y la frecuencia es diaria. Para hablar de meses hay
  que agregar, y **junio está incompleto** (29 días): su total no se compara con meses cerrados.
- **Rangos medidos:** `unidades` de 49 a 121; `ingresos` de 603,31 a 1738,51 €; totales del fichero
  14 295 unidades y 192 292,08 €.
- **`ingresos` es derivada:** `ingresos = unidades × precio`, con un precio no observado entre 12,03 y
  14,98 €. Predecir `ingresos` con `unidades` da una R² alta por construcción; si se usa, se declara.
- **Estacionalidad:** ciclo semanal (media de unidades: sábado 99, domingo 89, viernes 92, martes 60) y
  tendencia suave (enero 2329 unidades, mayo 2651). El ciclo está atado al índice `k % 7` del generador,
  no a la semana ISO: se usa por día de la semana, no por número de semana.
- **Lo que no hay:** precio, coste, margen, producto, devoluciones, stock ni calendario laboral. No se
  puede comparar tiendas el mismo día ni calcular beneficio.
- **Para el kernel:** la variable de entrada es el índice de día (o la fecha convertida a días) y la
  objetivo una de las numéricas, declarada. Con 180 puntos y ciclo de 7 días, el barrido de h tiene que
  incluir valores por debajo y por encima de 7.
- **Partición:** entrenamiento con los primeros 150 días y validación con los últimos 30 (o el corte que
  se declare), sin barajar; se escribe cuántas filas caen en cada parte y qué días cubre la validación.
- **Error de referencia:** media y desviación de la objetivo en entrenamiento, para comparar el RMSE del
  kernel con un modelo trivial; un RMSE sin referencia no dice si el ajuste sirve.

## Código y lecciones por paso

Código ejecutable: [`codigo/README.md`](../p60-regresion-por-kernel/codigo/README.md) y
[`p60-regresion-por-kernel-codigo.zip`](../p60-regresion-por-kernel/p60-regresion-por-kernel-codigo.zip).
`python codigo/verificar.py` termina en `RESULTADO: VERDE` con 25 comprobaciones, sin red.

| Paso del código | Qué se aprende | Lección del temario |
| --- | --- | --- |
| 1 · Serie y frecuencia | Una serie diaria con nombre engañoso | [`Series temporales en pandas`](../../conceptos/f03/series-temporales-en-pandas.md) |
| 2 · Partición temporal | Validar sin ver el futuro | [`Validación temporal`](../../conceptos/f05/validacion-temporal.md) |
| 3 · Nadaraya-Watson | Media ponderada por kernel | [`KNN y métodos locales`](../../conceptos/f06/knn.md) |
| 4 · Barrido de h | Elegir hiperparámetro por validación | [`Selección de hiperparámetros`](../../conceptos/f06/seleccion-de-hiperparametros.md) |
| 5 · Sesgo-varianza | Las dos componentes del error | [`Sesgo, varianza y MSE`](../../conceptos/f02/sesgo-varianza-mse.md) |
| 6 · Lectura y límite | Leer una curva sin prometer de más | [`Visualización honesta`](../../conceptos/f12/visualizacion-honesta.md) |

## Roadmap de 3 fases

| Fase | Objetivo | Entregable |
| --- | --- | --- |
| 1 · Implementar | escribir Nadaraya-Watson a mano | regresión que predice con kernel |
| 2 · Barrer | probar tres anchos de banda | tabla de error por ancho |
| 3 · Leer | elegir por validación y explicar el compromiso | curva sesgo-varianza con su lectura |

## Hitos

| Hito | Título | Criterio de cierre |
| --- | --- | --- |
| H1 | Implementar el kernel | la predicción es una media ponderada por kernel |
| H2 | Barrer el ancho de banda | prueba al menos tres valores y mide su error |
| H3 | Elegir por validación | el ancho elegido sale del error de validación |
| H4 | Explicar sesgo-varianza | relaciona el ancho con suavidad y varianza |

## Criterios de terminado

> **Criterio del catálogo:** «El notebook compara tres anchos de banda por validación y muestra el
> compromiso sesgo-varianza con el CSV local.»

- [ ] Nadaraya-Watson está implementado a mano (pesos de kernel normalizados por la suma) y la predicción
      en un punto es una media ponderada de las observaciones de entrenamiento; no se usa una función de
      librería que oculte el cálculo.
- [ ] El barrido trae al menos tres anchos de banda, con valores por debajo y por encima de 7 días, y la
      tabla da RMSE de entrenamiento y de validación, junto con el de referencia trivial.
- [ ] La partición es temporal y está declarada: entrenamiento con los primeros días, validación con los
      últimos 30, sin barajar; se dice cuántas filas y qué fechas cubre cada parte.
- [ ] El ancho elegido es el de menor error de validación y el notebook explica por qué los extremos
      fallan: h muy pequeño copia el ruido, h grande aplana el ciclo semanal.
- [ ] La curva sesgo-varianza presenta las dos componentes frente a h y la lectura relaciona h con
      suavidad y varianza; no es solo un gráfico del error total.
- [ ] El README explica que la serie es diaria aunque el fichero se llame «mensual», que junio está
      incompleto y que `ingresos` es una columna derivada.
- [ ] Un apartado de límites dice que 180 puntos son pocos, que la serie es sintética y que el ancho
      elegido no se extrapola fuera del periodo.
- [ ] `README.md` reproduce el barrido con comandos; reejecutar da los mismos errores y el mismo ancho.

## Entregables

- Notebook `kernel.ipynb` (o `nadaraya_watson.py` + `barrido.py`) con la implementación, el barrido y la
  curva sesgo-varianza.
- `data/ventas-limpio.csv` con la serie validada y la columna de día de la semana.
- `resultados/barrido-anchos.csv` con h, RMSE de entrenamiento, RMSE de validación y número de puntos que
  pesan de media.
- `resultados/sesgo-varianza.csv` con las componentes estimadas por h y el método usado para estimarlas.
- Figuras: ajuste con h pequeño, h elegido y h grande sobre la serie; curva sesgo-varianza.
- `README.md` con comandos, partición, variable objetivo, semilla del generador y límites.

## Rúbrica

| ID | Criterio | Peso | % | Cómo se comprueba |
| --- | --- | --- | --- | --- |
| R1 | usa un kernel con ancho de banda | 3 | 28 % | autoevaluado: la predicción es una media ponderada con kernel gaussiano y h explícito |
| R2 | explica sesgo y varianza | 3 | 27 % | autoevaluado: la curva separa las dos componentes y la lectura relaciona h con cada una |
| R3 | elige por validación | 3 | 27 % | automático: el ancho publicado es el de menor error de validación de la tabla |
| R4 | declara el límite del método | 2 | 18 % | autoevaluado: hay un apartado de límites sobre muestra corta, serie sintética y extrapolación |

## Riesgos típicos

- **Elegir el ancho mirando la curva:** escoger h porque el ajuste «queda bonito» no es validación; el
  ancho sale del error de validación y se escribe el criterio.
- **Validación aleatoria:** barajar una serie temporal filtra el futuro al entrenamiento; la partición es
  por fechas y el corte se declara.
- **Error de entrenamiento como prueba:** con h muy pequeño el RMSE de entrenamiento baja y el de
  validación sube; publicar solo el primero es sobreajuste disfrazado.
- **Ignorar la escala semanal:** h mayor que 7 días aplana el ciclo; el barrido tiene que cruzar ese
  valor para que el compromiso se vea.
- **Usar `ingresos` contra `unidades`:** es una relación construida (`unidades × precio`), no un hallazgo;
  si se modela, se dice y no se presenta como predicción útil.
- **Tratar la serie como panel:** las tres tiendas no comparten fechas; comparar tiendas «el mismo día» no
  es posible con este fichero.
- **Llamarla mensual:** agregar sin declarar el periodo ni la incompletez de junio produce cifras que no
  se comparan.
- **Extrapolar:** el kernel no predice fuera del rango observado; el notebook no lo usa para pronosticar
  meses futuros sin decirlo.

## Repositorios que te sirven para esto

Consulta documentada (RAG local de Inforepositorios, 2026-11-06):
`python F:\Inforepositorios\consultar.py "regresión por kernel y ancho de banda" -n 5 --json` · o `node tools/sugerir-repos.mjs P60`.

La consulta no devolvió repositorios que sirvan para este proyecto (2026-11-06). El catálogo de Inforepositorios
pesa hoy hacia herramientas de agentes e IA local, y aquí hace falta regresión no paramétrica por kernel. Se deja la consulta para
repetirla cuando el catálogo crezca; no se rellena con ruido. El contrato del hueco está en
[`RAG-REPOSITORIOS.md`](../RAG-REPOSITORIOS.md).
## Enlaces

- [CSV `ventas-mensuales`](../../datasets/csv/ventas-mensuales.csv)
- [Ficha de los 10 datasets](../../datasets/FICHAS.md)
- [Manifiesto del dataset](../../datasets/datasets.json)
- [P56 · Backtest de media móvil con costes, Sharpe y lookahead](p56-backtest-de-media-movil.md) — el mismo
  cuidado con el orden temporal: la validación no puede ver el futuro.
- [Código ejecutable de P60](../p60-regresion-por-kernel/codigo/README.md) y
  [ZIP descargable](../p60-regresion-por-kernel/p60-regresion-por-kernel-codigo.zip) — Nadaraya-Watson,
  el barrido de anchos y la descomposición sesgo-varianza.
- [Índice de las fichas del lote](README.md)
