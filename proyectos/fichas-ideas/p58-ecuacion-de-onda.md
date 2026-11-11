# P58 · Ecuación de onda: la membrana de un tambor

| Campo | Valor |
| --- | --- |
| ID | P58 |
| Ruta | ciencia |
| Nivel | avanzado |
| Roles | científico de datos, ingeniero de IA |
| Tiempo | 10 h |
| Dataset local | Datos propios: Rejilla de membrana generada por el propio proyecto con condiciones iniciales fijas y semilla 20261111; no hace falta CSV. No hay CSV que cargar. |
| API real | Ninguna: los datos los genera el propio proyecto; no hay CSV ni API. |
| Entregable | notebook con la animación de la membrana y el error frente a la solución |

## Qué demuestra

Que sabes discretizar una ecuación en derivadas parciales y justificar por qué el esquema no explota, en
vez de ajustar el paso hasta que la animación se vea bien. Que distingues estabilidad de precisión: CFL
garantiza que no explota, no que el resultado sea exacto. Y que mides el error contra una solución
analítica al refinar la rejilla, con una tabla de convergencia y no con una impresión.

## Enunciado

Resuelve la ecuación de onda de una membrana cuadrada, ∂²u/∂t² = c²·(∂²u/∂x² + ∂²u/∂y²), con
diferencias finitas centradas en una rejilla de 64 × 64, bordes fijos y una condición inicial generada
por el propio proyecto con semilla 20261111. Anima la vibración y mide el error frente a la solución
analítica de un modo propio, afinando la rejilla.

El detalle que decide la dificultad está en el paso temporal. El esquema explícito de cinco puntos es
estable solo si se cumple la condición CFL en 2D, c·dt/dx ≤ 1/√2 ≈ 0,7071; si se elige dt «pequeño» por
intuición o se refina dx sin tocar dt, el esquema puede explotar en pocos pasos y la animación se ve
igual de bonita hasta que los valores son enormes. La ficha exige declarar c, dx, dt y el margen sobre
CFL (por ejemplo, 0,9 del límite) y comprobar que se cumple en cada rejilla. Además, estabilidad no es
precisión: en el límite de CFL el esquema es estable y dispersivo; por eso el margen y la tabla de error
se declaran por separado.

La segunda pieza es el error. Para un modo propio de la membrana cuadrada con bordes fijos, la solución
analítica es u(x,y,t) = sen(mπx/L)·sen(nπy/L)·cos(ωt), con ω = cπ·√(m²+n²)/L; con m = n = 1 el modo
fundamental marca la escala. El proyecto mide el error máximo en un tiempo fijo t contra esa solución,
refina la rejilla a 16, 32, 64 y 128 nodos por lado reduciendo dx y dt en la misma proporción, y publica
la tabla: al afinar, el error baja como dx² (≈ ÷4 al dividir dx entre 2), que es el orden del esquema.

Todo es local y sintético: no hay CSV ni API. La membrana es un modelo, no una membrana física medida; la
semilla fija la condición inicial para que dos ejecuciones den el mismo resultado y el error sea
comparable. Los datos no vienen de ningún sensor.

## Datos y preparación

- **Sin fichero:** no hay CSV ni API. La rejilla y la condición inicial las genera el notebook con semilla
  fija 20261111; la condición inicial se guarda para que la comparación no dependa de volver a generarla.
- **Rejilla:** membrana cuadrada de lado L declarado; 64 × 64 nodos en la simulación principal (4096
  nodos), con dx = L/(N−1). El proyecto también corre 16, 32 y 128 nodos por lado para la tabla de error.
- **Parámetros declarados:** velocidad de propagación c (por ejemplo 1 m/s), L (por ejemplo 1 m) y
  condición de borde fija en los cuatro lados. Sin c y sin L no hay unidades y el error no se puede
  interpretar.
- **Condición CFL (2D):** c·dt/dx ≤ 1/√2 ≈ 0,7071 para el esquema explícito de cinco puntos. Se declara
  el margen usado (por ejemplo dt = 0,9 · dx/(c·√2)) y se comprueba con números, no de palabra. En cada
  rejilla de la tabla se recalcula el paso temporal.
- **Condición inicial:** superficie con la forma del modo fundamental (o suma declarada de dos modos) y
  velocidad inicial nula. Cualquier componente aleatoria de la superficie (ruido para probar estabilidad)
  usa la semilla 20261111 y se dice cuánta amplitud tiene.
- **Solución analítica:** modo (m, n) con u = sen(mπx/L)·sen(nπy/L)·cos(ωt) y ω = cπ·√(m²+n²)/L. El error
  se mide en un t fijo, con la misma condición de borde, y se dice qué norma se usa (máximo o L²).
- **Tabla de error:** N = 16, 32, 64, 128 con dx, dt, CFL cumplida y error máximo; la columna de orden
  estimado (log₂ del cociente de errores) tiene que rondar 2 si el esquema es de segundo orden.
- **Lo que no hay:** ni CSV, ni API, ni solución analítica para una forma arbitraria de la membrana: el
  error solo se puede medir contra un modo propio. Para una membrana con golpe irregular no hay solución
  de referencia y se dice.
- **Lo que se mide:** estabilidad (los valores no crecen sin límite), error máximo frente a la analítica
  en cada rejilla y tiempo de simulación; nada se copia de fuera.

## Código y lecciones por paso

El proyecto completo está en
[`p58-ecuacion-de-onda/codigo/`](../p58-ecuacion-de-onda/codigo/README.md) y se descarga entero en
[`p58-ecuacion-de-onda-codigo.zip`](../p58-ecuacion-de-onda/p58-ecuacion-de-onda-codigo.zip).
`python verificar.py` deja **14 comprobaciones** en verde (solo stdout, sin red): la rejilla de 64 × 64
con c·dt/dx = 0,6364 respeta el límite 2D de 0,7071, la serie max|u| se queda en 1,010860, el caso
inestable con c·dt/dx = 0,9130 llega a 1,00e+27, y el error frente a la analítica baja de 1,699e−03 a
2,113e−05 con orden 2,00–2,22 al pasar de 16 a 128 nodos. La salida real está en
`resultados/ejemplo-salida.txt`.

| Paso del código | Qué hace | Lección del temario |
| --- | --- | --- |
| 1 · Rejilla y paso espacial | Discretiza el dominio con dx = L/(N−1) | [Derivadas parciales y gradiente](../../conceptos/f01/derivadas-parciales-y-gradiente.md) |
| 2 · Condición inicial con semilla | Reproduce la superficie de partida | [Aleatoriedad y muestreo](../../conceptos/f10/aleatoriedad-y-muestreo.md) |
| 3 · Esquema y CFL | Estabilidad del esquema explícito en 2D | [Ecuaciones diferenciales estocásticas](../../conceptos/f09/ecuaciones-diferenciales-estocasticas.md) |
| 4 · Arranque de segundo orden | El primer paso decide el orden del error | [Precisión y error numérico](../../conceptos/f01/precision-y-error-numerico.md) |
| 5 · Error y convergencia | Compara con la analítica y estima el orden | [Precisión y error numérico](../../conceptos/f01/precision-y-error-numerico.md) |
| 6 · Animación y figuras | La vibración se enseña, no sustituye a la prueba | [Visualización con Matplotlib](../../conceptos/f03/visualizacion-matplotlib.md) |

## Roadmap de 3 fases

| Fase | Objetivo | Entregable |
| --- | --- | --- |
| 1 · Rejilla | montar la rejilla y las condiciones iniciales | membrana definida con su paso |
| 2 · Esquema | aplicar diferencias finitas y comprobar estabilidad | simulación estable con su condición |
| 3 · Medir | animar y medir el error al refinar | animación y tabla de error |

## Hitos

| Hito | Título | Criterio de cierre |
| --- | --- | --- |
| H1 | Montar la rejilla | declara el paso espacial y la condición inicial |
| H2 | Aplicar el esquema | justifica la condición de estabilidad (CFL) |
| H3 | Animar la membrana | la animación muestra la vibración sin explotar |
| H4 | Medir el error | el error frente a la solución analítica baja al afinar |

## Criterios de terminado

> **Criterio del catálogo:** «La simulación de la membrana con datos propios y semilla fija es estable, se
> anima y el error frente a la solución analítica baja al afinar la rejilla.»

- [ ] La rejilla y la condición inicial se generan con semilla 20261111 y se guardan; dos ejecuciones dan
      la misma membrana inicial y el mismo error.
- [ ] Se declaran c, L, dx, dt y los bordes; la condición CFL en 2D (c·dt/dx ≤ 1/√2) se comprueba con el
      número de cada rejilla y el margen usado.
- [ ] La simulación de 64 × 64 se mantiene acotada: el máximo de |u| no crece con el tiempo y la
      animación no explota en ningún fotograma.
- [ ] El error máximo frente a la solución analítica del modo propio se mide en un t fijo y la tabla
      trae N = 16, 32, 64 y 128 con dx, dt y error.
- [ ] El orden estimado del error ronda 2 (al dividir dx entre 2, el error baja ≈ ÷4); si no, se explica
      por qué con el esquema elegido.
- [ ] La animación se exporta como fichero reproducible (por ejemplo GIF o MP4) y cada fotograma declara
      el tiempo simulado.
- [ ] Una sección de límites dice que estabilidad no es precisión, que la solución analítica solo existe
      para modos propios y que la membrana no es un objeto físico medido.
- [ ] `README.md` reproduce la simulación y la tabla con comandos; reejecutar da los mismos números.

## Entregables

- Notebook `onda.ipynb` (o `onda.py` + `animar.py`) con la rejilla, el esquema, la animación y la tabla de
  error.
- `data/membrana-inicial.csv` con la superficie inicial (64 × 64) generada con la semilla declarada.
- `resultados/convergencia.csv` con N, dx, dt, CFL, error máximo y orden estimado.
- `resultados/serie-temporal.csv` con el máximo de la superficie por paso de tiempo (control de
  estabilidad).
- Animación `resultados/membrana.gif` y figura estática de un fotograma con la solución analítica al lado.
- `README.md` con parámetros, semilla, condición CFL, norma del error y límites.

## Rúbrica

| ID | Criterio | Peso | % | Cómo se comprueba |
| --- | --- | --- | --- | --- |
| R1 | discretiza la rejilla con su paso | 3 | 28 % | autoevaluado: declara N, dx, dt y la condición inicial generada con semilla |
| R2 | justifica la estabilidad (CFL) | 3 | 27 % | automático: la simulación no explota y la comprobación de CFL se ejecuta con el número de cada rejilla |
| R3 | mide el error frente a la analítica | 3 | 27 % | autoevaluado: tabla de error con N = 16 a 128 y orden estimado calculado |
| R4 | presenta la animación de la membrana | 2 | 18 % | autoevaluado: hay animación reproducible y cada fotograma declara su tiempo |

## Riesgos típicos

- **Violar CFL:** elegir dt por intuición; el esquema explota en pocos pasos y los valores crecen sin
  límite aunque la animación parezca correcta al principio.
- **Refinar dx sin tocar dt:** al afinar la rejilla se incumple CFL; hay que recalcular dt con el mismo
  margen en cada N.
- **Confundir estabilidad con precisión:** cumplir CFL y llamar exacto al resultado; en el límite el
  esquema es dispersivo y el error de fase se ve.
- **Comparar en tiempos distintos:** medir el error numérico a un t y la analítica a otro; el t se fija y
  se escribe.
- **Medir el error donde la solución es cero:** elegir un t o un punto donde u ≈ 0 hace que el error
  salga pequeño sin que la simulación sea buena; se declara el t y se usa el máximo en toda la rejilla.
- **Bordes mal puestos:** bordes fijos en una simulación preparada para bordes libres; la solución
  analítica de referencia deja de valer.
- **Semilla ausente:** condición inicial aleatoria sin semilla; dos ejecuciones dan errores distintos y la
  tabla de convergencia no se puede comparar.
- **Aliasing de la condición inicial:** una superficie con detalle más fino que dx no se representa; se
  dice y se suaviza o se refina.

## Repositorios que te sirven para esto

Consulta documentada (RAG local de Inforepositorios, 2026-11-06):
`python F:\Inforepositorios\consultar.py "ecuación de onda con diferencias finitas" -n 5 --json` · o `node tools/sugerir-repos.mjs P58`.

La consulta no devolvió repositorios que sirvan para este proyecto (2026-11-06). El catálogo de Inforepositorios
pesa hoy hacia herramientas de agentes e IA local, y aquí hace falta diferencias finitas para una EDP. Se deja la consulta para
repetirla cuando el catálogo crezca; no se rellena con ruido. El contrato del hueco está en
[`RAG-REPOSITORIOS.md`](../RAG-REPOSITORIOS.md).
## Enlaces

- [Fichas de los 10 datasets](../../datasets/FICHAS.md) — ninguno hace falta aquí: el dato es propio y se
  genera con semilla.
- [P57 · Opciones: Black-Scholes y un millón de caminos](p57-opciones-black-scholes-y-monte-carlo.md) —
  otro modelo matemático comprobado contra una referencia, con su error.
- [P54 · Simulador de dados: 100.000 tiradas contra el valor esperado](p54-simulador-de-dados.md) — la
  semilla fija y la reproducibilidad, sin ecuación diferencial.
- [Código ejecutable](../p58-ecuacion-de-onda/codigo/README.md) — instalación, ejecución y
  `verificar.py` offline con 14 comprobaciones.
- [ZIP del código](../p58-ecuacion-de-onda/p58-ecuacion-de-onda-codigo.zip) — la carpeta entera, lista
  para descargar y ejecutar.
- [Índice de las fichas del lote](README.md)
