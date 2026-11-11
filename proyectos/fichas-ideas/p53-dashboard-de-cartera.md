# P53 · Dashboard de cartera: asignación, riesgo y benchmark

| Campo | Valor |
| --- | --- |
| ID | P53 |
| Ruta | quant |
| Nivel | intermedio |
| Roles | ingeniero de datos, científico de datos |
| Tiempo | 10 h |
| Dataset local | `cartera-acciones` (360 filas × 3 columnas, CC0-1.0) |
| API real | `alpha-vantage` (clave gratuita; uso personal y no comercial), `fred` (clave gratuita; cada serie mantiene sus condiciones de uso) |
| Entregable | panel con asignación, riesgo, benchmark y su lectura |

## Qué demuestra

Que montas el panel de una cartera con pesos que suman 1 y con métricas de riesgo calculadas sobre la
serie de riqueza, no sobre los retornos sueltos. Que anualizas con una convención escrita y que el
Sharpe lleva su tasa libre de riesgo declarada. Y que comparas la cartera con el índice con la misma
convención, para que la comparación signifique algo.

## Enunciado

El CSV es un panel mensual: 60 meses de retornos de cinco acciones y un índice. Construye la serie de
riqueza de cada activo, define una cartera con pesos que sumen 1 y justifica la asignación. Mide la
volatilidad, el drawdown y el Sharpe de la cartera, ponla al lado del índice y monta un panel donde se
lea qué activo aporta y qué no. Cierra con una lectura y con el límite del histórico.

La dificultad no está en multiplicar retornos: está en que el CSV **no trae precios ni pesos**, solo
retornos en tanto por uno. La riqueza se construye como producto acumulado de `(1 + retorno)`; la caída
máxima se mide sobre esa riqueza y con datos mensuales es una cota, no el máximo verdadero. Anualizar
exige componer y no multiplicar por 12, y el Sharpe necesita una tasa libre de riesgo que tampoco está:
se declara como supuesto. El índice es el benchmark, pero el CSV no trae capital inicial ni comisiones, y
el panel lo dice.

Lo local es de práctica: el CSV es sintético, con semilla fija y CC0-1.0, y los retornos salen de un
factor de mercado común más ruido propio. Para el contraste real, `alpha-vantage` da precios con una
clave gratuita sujeta a su EULA de uso personal y no comercial, y `fred` da la tasa libre de riesgo con
clave gratuita y condiciones por serie. El dato real no se mezcla con el CSV sin decirlo.

## Datos y preparación

- **Fichero:** [`cartera-acciones.csv`](../../datasets/csv/cartera-acciones.csv) — **360 filas** y **3
  columnas**; sintético, semilla fija y CC0-1.0. Tamaño y checksum en
  [`datasets.json`](../../datasets/datasets.json).
- **Estructura:** 360 filas = 60 meses × 6 activos (`indice`, `accion-a` … `accion-e`). Clave natural
  `(mes, activo)`; no hay nulos ni claves repetidas en la compilación actual, pero se comprueba en el
  pipeline. Para operar hay que **pivotar** a una matriz 60 × 6 y verificar que no quedan huecos.
- **`retorno` está en tanto por uno**, no en porcentaje ni en euros. Un `-0.03` es −3 %. No hay columna
  de precios: la serie de riqueza se construye como producto acumulado de `(1 + retorno)`.
- **Frecuencia mensual:** anualizar un retorno medio mensual no es multiplicar por 12; la forma correcta
  es componer, `(1 + r)^12 − 1`, y la volatilidad anual se obtiene multiplicando la mensual por `√12`.
  Hay que declarar qué convención se usa en cada tabla.
- **Caída máxima (drawdown):** se calcula sobre la riqueza acumulada, no sobre la serie de retornos. Con
  datos mensuales, la caída dentro del mes no se ve: es una cota, no el máximo verdadero.
- **Sharpe:** necesita una tasa libre de riesgo que **no está en el CSV**. Se usa una tasa declarada (por
  ejemplo, 0) y se justifica; sin esa declaración el Sharpe no es una cifra defendible.
- **Pesos:** no están en el CSV. La cartera se define con pesos explícitos por activo, que suman 1, y la
  elección se justifica; una cartera equiponderada no es «el mercado».
- **Lo que no hay:** precios, inflación, tipos, dividendos, comisiones, pesos de cartera ni capital
  inicial. Tampoco hay datos intradía: un mes es una fila por activo.
- **Señal esperada:** los retornos salen de un factor de mercado común más ruido propio, así que el
  índice explica parte de cada acción y las correlaciones no son cero; con 60 observaciones, beta y alfa
  salen ruidosos por diseño.
- **API real — `alpha-vantage` (Alpha Vantage):** <https://www.alphavantage.co/query>. Clave gratuita.
  EULA de uso personal y no comercial; la FAQ añade peticiones ilimitadas para proyectos open source o
  educativos verificados. Serie de precios para repetir el panel con activos reales.
- **API real — `fred` (FRED):** <https://api.stlouisfed.org/fred/>. Clave gratuita. Los términos de uso
  no alteran los derechos de las series, que pueden ser de terceros y estar sujetas a copyright: hay que
  respetar las restricciones de cada serie y citar la fuente. Es la fuente de la tasa libre de riesgo.
- **Límite declarado:** el panel es sintético y de 60 meses; sirve para practicar las métricas y la
  comparación, no para conclusiones de inversión. El contraste real se hace fuera del CSV y se dice.

## Código y lecciones por paso

Código ejecutable: [`codigo/README.md`](../p53-dashboard-de-cartera/codigo/README.md) y
[`p53-dashboard-de-cartera-codigo.zip`](../p53-dashboard-de-cartera/p53-dashboard-de-cartera-codigo.zip).
Genera `resultados/panel.html` y `python codigo/verificar.py` termina en `RESULTADO: VERDE` con 27
comprobaciones, sin red.

| Paso del código | Qué se aprende | Lección del temario |
| --- | --- | --- |
| 1 · Pivotar el panel | Pasar de tabla larga a matriz sin huecos | [`Reformar tablas: ancho y largo`](../../conceptos/f03/reformar-tablas-ancho-y-largo.md) |
| 2 · Riqueza acumulada | Componer retornos en vez de sumarlos | [`Retornos logarítmicos`](../../conceptos/f09/retornos-logaritmicos.md) |
| 3 · Pesos de la cartera | Asignación que suma 1 | [`Construcción de carteras`](../../conceptos/f09/construccion-de-carteras.md) |
| 4 · Drawdown y Sharpe | Caída sobre la riqueza y tasa declarada | [`Máximo drawdown`](../../conceptos/f09/maximo-drawdown.md) |
| 5 · Benchmark | Beta, alfa y comparación con el índice | [`Alpha y beta`](../../conceptos/f09/alpha-y-beta.md) |

## Roadmap de 3 fases

| Fase | Objetivo | Entregable |
| --- | --- | --- |
| 1 · Pesos | definir la asignación y comprobar que suma 1 | tabla de pesos por activo |
| 2 · Riesgo | medir volatilidad, drawdown y Sharpe | ficha de riesgo de la cartera |
| 3 · Benchmark | comparar con el índice y leer | panel con la comparación y el límite |

## Hitos

| Hito | Título | Criterio de cierre |
| --- | --- | --- |
| H1 | Definir los pesos | la asignación por activo suma 1 y se explica |
| H2 | Medir el riesgo | da volatilidad, drawdown y Sharpe de la cartera |
| H3 | Comparar con el índice | pone la cartera al lado del benchmark |
| H4 | Leer el panel | dice qué activo aporta y qué no, con su límite |

## Criterios de terminado

> **Criterio del catálogo:** «El panel muestra la asignación, la volatilidad, el drawdown y el
> benchmark, y la suma de pesos sale 1 con el CSV local.»

- [ ] El pipeline valida 360 filas, 60 meses, 6 activos y la clave `(mes, activo)`, y el pivote produce
      una matriz 60 × 6 sin huecos.
- [ ] La riqueza acumulada es reproducible desde `retorno`; el README muestra que el retorno total es
      `prod(1 + r) − 1` y no la suma de los retornos mensuales.
- [ ] Los pesos por activo suman exactamente 1 y cada uno tiene su motivo escrito.
- [ ] La volatilidad anual y el Sharpe llevan la convención de anualización escrita y una tasa libre de
      riesgo declarada; ninguna tabla publica un Sharpe sin esas dos piezas.
- [ ] El drawdown se calcula sobre la riqueza de la cartera y se declara que, con frecuencia mensual, es
      una cota inferior de la caída real.
- [ ] La cartera se compara con el índice en retorno y en riesgo con la misma convención y la misma
      ventana de meses.
- [ ] El panel muestra la asignación, el riesgo, el benchmark y una lectura de qué activo aporta; el
      límite del histórico está en el propio panel.
- [ ] `README.md` reproduce todas las tablas con comandos y reejecutar da los mismos números.

## Entregables

- Código: `cargar.py` (panel y validación), `cartera.py` (pesos y riqueza), `riesgo.py` (volatilidad,
  drawdown y Sharpe), `benchmark.py` (comparación con el índice) y `verificar.py`.
- `data/retornos-limpio.csv` (panel validado) y `data/riqueza.csv` (serie acumulada por activo y por
  cartera).
- `resultados/pesos.csv`, `resultados/riesgo.csv` y `resultados/benchmark.csv`.
- `panel.py` de Streamlit con la asignación, la serie de riqueza, el drawdown, la tabla de riesgo y la
  comparación con el índice.
- `README.md` con comandos, convenciones de anualización, tasa libre de riesgo declarada, pesos y límites.
- Registro de comprobaciones de `verificar.py`.

## Rúbrica

| ID | Criterio | Peso | % | Cómo se comprueba |
| --- | --- | --- | --- | --- |
| R1 | define la asignación y los pesos | 3 | 28 % | automático: la tabla de pesos por activo está y el validador comprueba que suma 1 |
| R2 | mide volatilidad y drawdown | 3 | 27 % | autoevaluado: la ficha de riesgo trae volatilidad y drawdown de la cartera, calculados sobre la riqueza |
| R3 | compara con el benchmark | 3 | 27 % | autoevaluado: la cartera y el índice aparecen en la misma tabla y en el mismo gráfico, con la misma convención |
| R4 | cuadra la suma de pesos | 2 | 18 % | autoevaluado: el total de la tabla de pesos es 1 y no queda capital sin asignar ni de más |

## Riesgos típicos

- **Pesos que no suman 1:** dejar un 5 % sin asignar o pasarse sin decirlo invalida la volatilidad y el
  Sharpe de la cartera; la comprobación es exacta y va en el validador.
- **Anualizar mal:** multiplicar el retorno medio mensual por 12 y presentarlo como retorno anual, o
  sumar retornos mensuales como si fueran aditivos.
- **Drawdown sobre retornos:** calcular la caída máxima sobre la media o sobre el retorno mensual en vez
  de sobre la riqueza acumulada da una cifra que no es una caída.
- **Sharpe sin tasa:** publicar un Sharpe sin declarar la tasa libre de riesgo; el CSV no la trae y el
  número no es defendible sin ese supuesto.
- **Ignorar el factor común:** los retornos comparten mercado; presentar la cartera como diversificada
  sin mirar las correlaciones exagera el efecto de los pesos.
- **Comparar con otra convención:** poner la cartera anualizada frente a un índice mensual, o con
  ventanas distintas, hace que la comparación no diga nada.
- **Sobreajustar los pesos a la muestra:** elegir pesos mirando el resultado de los 60 meses y
  presentarlo como una cartera recomendable es ajustar al pasado.
- **Presentarlo como consejo:** el panel es de práctica, con datos sintéticos; no es una recomendación
  de inversión y el límite va visible.

## Repositorios que te sirven para esto

Consulta documentada (RAG local de Inforepositorios, 2026-11-06):
`python F:\Inforepositorios\consultar.py "dashboard de cartera: asignación, riesgo y benchmark" -n 5 --json` · o `node tools/sugerir-repos.mjs P53`.

- **The Trader skill** (<https://github.com/Jakeschincariol/trader-skill>) — reconstruye una cartera desde su 13F y calcula pesos normalizados y comprobaciones de riesgo: referencia directa de qué enseña un panel de cartera. Licencia MIT; límite: no calcula beta, Sharpe ni benchmark; son habilidades de agente, no una app.
- **Aurelio** (<https://github.com/LosaLosSantos/aurelio-finance>) — panel local de patrimonio con posiciones, coste, ganancia y dividendos: enseña qué datos necesita un dashboard de cartera antes de calcular nada. Licencia MIT; límite: es de finanzas personales y no hace analítica de riesgo ni comparación con índice.
- **OpenChart** (<https://github.com/longsurf-ai/openchart>) — análisis de mercado con gráficos e indicadores: referencia de la parte de benchmark y de indicadores del panel. Licencia Apache-2.0 modificada; límite: no gestiona carteras ni pesos; licencia modificada con condiciones comerciales.

Solo se pega lo que sirve; el resto de resultados de la consulta se descartó. El contrato del hueco y cómo se rellena están en
[`RAG-REPOSITORIOS.md`](../RAG-REPOSITORIOS.md).
## Enlaces

- [CSV `cartera-acciones`](../../datasets/csv/cartera-acciones.csv)
- [Ficha del dataset](../../datasets/FICHAS.md) — procedencia, checksum y preguntas que permite responder.
- [Manifiesto del dataset](../../datasets/datasets.json)
- [Ficha del proyecto P14/P15/P16/P22 sobre el mismo CSV](../fichas/cartera-acciones.md) — el análisis de
  riesgo y alpha del que este panel es la versión de comunicación.
- [P52 · Riesgo de crédito: ratios, scoring y probabilidad de impago](p52-riesgo-de-credito.md) — la otra
  lectura de riesgo del lote, sobre balances.
- [Código ejecutable de P53](../p53-dashboard-de-cartera/codigo/README.md) y
  [ZIP descargable](../p53-dashboard-de-cartera/p53-dashboard-de-cartera-codigo.zip) — los siete pasos
  comentados y la puerta del proyecto.
