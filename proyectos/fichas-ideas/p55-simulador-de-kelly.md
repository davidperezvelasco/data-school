# P55 · Kelly: qué pasa apostando 5 %, 20 % y 60 % de la banca

| Campo | Valor |
| --- | --- |
| ID | P55 |
| Ruta | ciencia |
| Nivel | básico |
| Roles | científico de datos |
| Tiempo | 6 h |
| Dataset local | Datos propios: Simulación de 10.000 apuestas de una moneda con ventaja conocida y banca inicial fija, con semilla 20261110; no hace falta CSV. No hay CSV que cargar. |
| API real | Ninguna: los datos los genera el propio proyecto; no hay CSV ni API. |
| Entregable | notebook con las tres fracciones de banca, la ruina y el crecimiento |

## Qué demuestra

Que sabes montar una simulación comparable: misma moneda, misma semilla y misma banca inicial para las
tres fracciones, de modo que la única diferencia sea la fracción apostada. Que distingues crecimiento de
suerte y que la fracción grande no crece más, sino que arruina antes. Y que una simulación cerrada no
promete ninguna ganancia en el mundo real.

## Enunciado

Simula 10.000 apuestas de una moneda con ventaja conocida (55 % de caras y pago 1 a 1, declarados antes
de mirar el resultado), partiendo de una banca inicial fija y apostando cada vez el 5 %, el 20 % y el
60 % de la banca **actual**. Las tres trayectorias usan la misma secuencia de caras y cruces: si cada
fracción ve una moneda distinta, la comparación no mide la fracción, mide la suerte de cada semilla.

El detalle que decide la dificultad son las definiciones, no el gráfico. La fracción del 60 % no llega a
cero de forma exacta — apostar una fracción nunca multiplica la banca por cero —, así que la **ruina se
define con un umbral declarado** (por ejemplo, banca por debajo del 1 % de la inicial) y se cuenta
cuántas trayectorias lo cruzan. El crecimiento se mide con el logaritmo de la banca (media geométrica),
no con la media aritmética de la banca final, que una trayectoria afortunada puede inflar. Y antes de
simular se calcula el crecimiento esperado por apuesta, g(f) = p·ln(1+f) + q·ln(1−f), que con esta
moneda vale +0,00375 con 5 %, ≈ −0,00014 con 20 % y ≈ −0,1538 con 60 %: la simulación tiene que parecerse
a esa cuenta, no a una intuición.

Todo es local y sintético: no hay CSV ni API. La moneda es un modelo con ventaja declarada; no es una
apuesta real, no hay límite de mesa, ni pagos distintos de 1 a 1, ni la posibilidad de parar. El proyecto
no predice ninguna apuesta de verdad.

## Datos y preparación

- **Sin fichero:** no hay CSV ni API; el notebook genera 3 × 10.000 = 30.000 apuestas con semilla fija
  20261110 y guarda las tres trayectorias para poder repetir la comprobación.
- **Ventaja declarada:** moneda con p = 0,55 de ganar y pago 1 a 1. Con esas entradas el criterio de
  Kelly da una fracción óptima f\* = 2p − 1 = 10 % de la banca; el 5 % es media Kelly, el 20 % es el doble
  y el 60 % es seis veces la fracción óptima. Son cuentas del modelo, no medidas.
- **Crecimiento esperado por apuesta:** g(f) = p·ln(1+f) + q·ln(1−f), con q = 0,45. Vale +0,00375 (5 %),
  ≈ −0,00014 (20 %) y ≈ −0,1538 (60 %). Sirve de referencia para comprobar la simulación: una trayectoria
  puede acabar arriba y aun así tener crecimiento esperado negativo.
- **Banca inicial:** una cifra declarada (por ejemplo 1.000 unidades) e idéntica en las tres fracciones;
  se apuesta la fracción de la banca del momento, no de la inicial.
- **Ruina:** se declara el umbral antes de simular (banca < 1 % de la inicial, o «no llega a la apuesta
  mínima»). El recuento por fracción es una de las salidas; sin umbral declarado el recuento es 0 en las
  tres y no dice nada.
- **Crecimiento medido:** banca final, banca mediana, media del logaritmo de la banca y máximo de caída
  desde el máximo previo; las cuatro por fracción, en la misma tabla.
- **Lo que no hay:** ni CSV, ni API, ni secuencia de resultados real, ni series de precios, ni costes,
  ni límites de mesa, ni pagos distintos de 1 a 1. La moneda no está sesgada hacia nada que el proyecto
  pueda descubrir: la ventaja viene impuesta.
- **Reproducibilidad:** se declara el generador y la semilla; las tres trayectorias se guardan en CSV para
  que la comprobación no dependa de volver a simular.

## Código y lecciones por paso

El proyecto completo está en
[`p55-simulador-de-kelly/codigo/`](../p55-simulador-de-kelly/codigo/README.md) y se descarga entero en
[`p55-simulador-de-kelly-codigo.zip`](../p55-simulador-de-kelly/p55-simulador-de-kelly-codigo.zip).
`python verificar.py` deja **17 comprobaciones** en verde (solo stdout, sin red): la fracción de Kelly
sale el 10 % de la banca, el 5 % crece +0,003788 por apuesta con ruina 0 %, el 20 % arruina al 85 % de las
réplicas y el 60 % arruina al 100 % y pierde −0,153338 por apuesta; lo medido coincide con el g(f)
calculado antes de simular y las tres fracciones comparten la misma secuencia de caras. La salida real
está en `resultados/ejemplo-salida.txt`.

| Paso del código | Qué hace | Lección del temario |
| --- | --- | --- |
| 1 · Ventaja declarada | Probabilidad y pago fijados antes de ver el resultado | [Axiomas de probabilidad](../../conceptos/f01/probabilidad-axiomas.md) |
| 2 · Fracción de Kelly | `f* = (p·(b+1) − 1)/b`: el óptimo sale del modelo | [Criterio de Kelly](../../conceptos/f09/criterio-de-kelly.md) |
| 3 · Crecimiento en logaritmo | Media geométrica: más apuesta no es más crecimiento | [Volatility drag](../../conceptos/f09/volatility-drag.md) |
| 4 · Secuencia compartida | Comparar fracciones exige la misma moneda y la misma semilla | [Simulación de Monte Carlo](../../conceptos/f09/simulacion-de-monte-carlo.md) |
| 5 · Ruina con umbral | La ruina se define antes; apostar una fracción no llega a cero | [Riesgo de ruina](../../conceptos/f09/riesgo-de-ruina.md) |
| 6 · Semilla y muestra | Reproducibilidad de la trayectoria y del dato de ejemplo | [Aleatoriedad y muestreo](../../conceptos/f10/aleatoriedad-y-muestreo.md) |

## Roadmap de 3 fases

| Fase | Objetivo | Entregable |
| --- | --- | --- |
| 1 · Regla | definir la ventaja y la regla de apuesta | probabilidad y pago declarados |
| 2 · Simular | apostar 5, 20 y 60 % con semilla fija | tres trayectorias comparables |
| 3 · Leer | comparar ruina y crecimiento | conclusión sin promesas |

## Hitos

| Hito | Título | Criterio de cierre |
| --- | --- | --- |
| H1 | Definir la ventaja | declara probabilidad de ganar y pago |
| H2 | Simular las fracciones | las tres parten de la misma banca y usan la misma semilla |
| H3 | Medir la ruina | cuenta cuántas trayectorias llegan a cero por fracción |
| H4 | Comparar el crecimiento | muestra que la fracción mayor no da más crecimiento |

## Criterios de terminado

> **Criterio del catálogo:** «El notebook simula las fracciones del 5, 20 y 60 % con semilla fija y
> muestra que la de 60 % arruina más y crece menos con datos propios.»

- [ ] El notebook declara p = 0,55, pago 1 a 1, banca inicial y semilla 20261110 antes de cualquier
      resultado, y dos ejecuciones seguidas dan las mismas tres bancas finales.
- [ ] Las tres trayectorias parten de la misma banca y comparten la secuencia de caras y cruces; la
      comprobación lo demuestra (mismo recuento de caras en las tres).
- [ ] La ruina se mide con un umbral escrito antes de simular y la tabla da el recuento de trayectorias
      arruinadas por fracción.
- [ ] La tabla de crecimiento trae banca final, banca mediana y media del logaritmo por fracción; la
      lectura usa el logaritmo, no la media aritmética de la banca.
- [ ] La conclusión dice que el 60 % arruina más y crece menos, y la contrasta con el g(f) calculado
      antes de simular (el orden de magnitud coincide).
- [ ] Un apartado de límites dice que la moneda es un modelo, que 10.000 apuestas no predicen ninguna
      apuesta real y que ninguna fracción garantiza ganar.
- [ ] `README.md` reproduce el notebook con un comando y reejecutar da los mismos resultados.

## Entregables

- Notebook `kelly.ipynb` (o `simulacion.py` con salida equivalente) con la regla, las tres trayectorias y
  las tablas de ruina y crecimiento.
- `data/trayectorias.csv` con las tres series de banca (10.000 filas × 3 fracciones).
- `resultados/resumen.csv` con fracción, banca final, banca mediana, media del logaritmo, máximo drawdown
  y recuento de ruina.
- `resultados/crecimiento-teorico.csv` con el g(f) calculado antes de simular para las tres fracciones.
- Figuras de las tres trayectorias en escala logarítmica y de la distribución de bancas finales.
- `README.md` con el comando, la semilla, las definiciones de ruina y crecimiento y los límites.

## Rúbrica

| ID | Criterio | Peso | % | Cómo se comprueba |
| --- | --- | --- | --- | --- |
| R1 | declara la fracción de banca | 3 | 28 % | automático: el código apuesta 0,05, 0,20 y 0,60 de la banca del momento y lo declara |
| R2 | mide la ruina | 3 | 27 % | autoevaluado: hay umbral declarado antes y recuento de trayectorias arruinadas por fracción |
| R3 | compara el crecimiento medio | 3 | 27 % | autoevaluado: la tabla enfrenta las tres fracciones con la media del logaritmo y el g(f) teórico |
| R4 | concluye sin prometer ganancias | 2 | 18 % | autoevaluado: la conclusión separa modelo y realidad y no anuncia rentabilidad |

## Riesgos típicos

- **Semillas distintas por fracción:** cada fracción con su propia moneda no compara fracciones; la
  comparación válida exige la misma secuencia de resultados.
- **Media aritmética de la banca:** promediar bancas finales premia trayectorias rarísimas; con apuestas
  multiplicativas el criterio correcto es la media del logaritmo (o la mediana).
- **Ruina igual a cero:** apostar una fracción nunca deja la banca exactamente a cero; sin umbral
  declarado, el recuento de ruina sale 0 en las tres y el hito no se demuestra.
- **Fracción de la banca inicial:** apostar siempre el 5 % de la banca de partida no es Kelly y cambia la
  trayectoria; hay que apostar la fracción de la banca actual y decirlo.
- **Ventaja puesta a posteriori:** elegir p después de ver qué fracción gana; la ventaja y el pago se
  declaran antes de simular.
- **Prometer ganancias:** leer «el 60 % arruina» como «el 20 % es seguro»; con 10.000 apuestas hay
  trayectorias afortunadas y ninguna fracción garantiza nada.
- **Confundir ruina con suspensión:** la simulación no tiene límite de mesa ni capital mínimo; si se
  añade la regla, se documenta y se reejecuta.
- **Cambiar la fracción a mitad:** si se prueba una regla mixta, se declara; mezclar reglas en la misma
  trayectoria sin decirlo invalida la comparación.

## Repositorios que te sirven para esto

Consulta documentada (RAG local de Inforepositorios, 2026-11-06):
`python F:\Inforepositorios\consultar.py "criterio de Kelly y riesgo de ruina" -n 5 --json` · o `node tools/sugerir-repos.mjs P55`.

- **The Trader skill** (<https://github.com/Jakeschincariol/trader-skill>) — dimensiona posiciones con presupuesto, colchón de caja y tope por valor: contraste práctico con el criterio de Kelly que vas a simular. Licencia MIT; límite: no calcula Kelly ni riesgo de ruina; aplica reglas de tamaño, no una fracción óptima.

Solo se pega lo que sirve; el resto de resultados de la consulta se descartó. El contrato del hueco y cómo se rellena están en
[`RAG-REPOSITORIOS.md`](../RAG-REPOSITORIOS.md).
## Enlaces

- [Fichas de los 10 datasets](../../datasets/FICHAS.md) — ninguno hace falta aquí: el dato es propio y se
  genera con semilla.
- [P54 · Simulador de dados: 100.000 tiradas contra el valor esperado](p54-simulador-de-dados.md) — la
  misma semilla fija y la misma exigencia de reproducibilidad, sin ruina.
- [P57 · Opciones: Black-Scholes y un millón de caminos](p57-opciones-black-scholes-y-monte-carlo.md) —
  simulación con Monte Carlo y error estándar, en vez de trayectorias de banca.
- [Código ejecutable](../p55-simulador-de-kelly/codigo/README.md) — instalación, ejecución y
  `verificar.py` offline con 17 comprobaciones.
- [ZIP del código](../p55-simulador-de-kelly/p55-simulador-de-kelly-codigo.zip) — la carpeta entera,
  lista para descargar y ejecutar.
- [Índice de las fichas del lote](README.md)
