# P57 · Opciones: Black-Scholes y un millón de caminos

| Campo | Valor |
| --- | --- |
| ID | P57 |
| Ruta | quant |
| Nivel | avanzado |
| Roles | científico de datos |
| Tiempo | 12 h |
| Dataset local | `precios-accion` (250 filas × 6 columnas, CC0-1.0) |
| API real | Ninguna: solo el CSV local |
| Entregable | notebook con Black-Scholes, Monte Carlo y la comparación de precios |

## Qué demuestra

Que sabes valorar una opción por dos vías independientes y comprobar que coinciden dentro de su error, en
vez de elegir la cifra que suena mejor. Que la volatilidad sale del CSV con una convención declarada, no
de un número elegido a gusto. Y que distingues el precio que da un modelo de lo que el mercado cotiza y
de lo que una prima promete.

## Enunciado

Con la serie diaria del CSV, estima la volatilidad, fija las entradas de un Black-Scholes europeo (precio
del subyacente, strike, plazo, tasa libre de riesgo y volatilidad), calcula el precio analítico y
compáralo con un millón de caminos Monte Carlo de movimiento browniano geométrico, con semilla fija y su
error estándar. La comparación se publica como una tabla: precio analítico, precio Monte Carlo, error
estándar y diferencia entre ambos.

El detalle que decide la dificultad está en tres piezas. Primera, la **volatilidad**: se estima de los
retornos del CSV, se dice si es diaria o anualizada y con qué factor (la serie tiene calendario natural,
así que la convención de la casa es √365; mezclar √252 y √365 invalida la comparación). Segunda, el
**error estándar de Monte Carlo**: no es la desviación de los caminos, es la desviación de los pagos
descontados dividida por √n; con un millón de caminos, duplicar el número solo reduce el error por ≈ √2,
y la convergencia se demuestra duplicando n y viendo caer el error. Tercera, la **honestidad de las
entradas**: la tasa libre de riesgo no está en el CSV y se declara como supuesto; el strike y el plazo se
fijan antes de mirar el precio; y el modelo asume volatilidad constante, log-normalidad, sin dividendos,
sin saltos y sin costes.

El criterio del catálogo exige que la diferencia entre los dos precios quede **por debajo del error
estándar** de la simulación, no «más o menos cerca». Si no cabe, lo más probable es que haya un error de
unidades, un descuento olvidado o dos volatilidades distintas.

El CSV es local, sintético y determinista, CC0-1.0: un activo anónimo en euros y 250 días de calendario
natural (sábados y domingos incluidos). No hay API en este proyecto: el precio de la opción no se
descarga, se calcula. El contraste con un mercado real queda fuera y se declara.

## Datos y preparación

- **Fichero:** [`precios-accion.csv`](../../datasets/csv/precios-accion.csv) — **250 filas** y
  **6 columnas**; sintético, semilla 20261003 y CC0-1.0. Checksum y columnas en
  [`datasets.json`](../../datasets/datasets.json).
- **Estructura:** 250 días consecutivos, del 2026-01-01 al 2026-09-07, sin nulos. La clave natural es
  `fecha`; una fila por día. No es un calendario de bolsa: están sábados y domingos.
- **Coherencia:** `apertura` coincide con el cierre del día anterior en las 249 comparaciones posibles;
  `maximo` es mayor o igual que apertura y cierre en 250/250 y `minimo` menor o igual en 250/250.
- **Rangos medidos:** cierre entre 85,66 y 102,89 €; volumen entre 502 797 y 1 492 124 acciones; primer
  cierre 101,34 € y último 93,81 €. Retorno total −7,4 %.
- **Volatilidad:** diaria 1,16 % de los retornos; anualizada con √365, 22,2 %. Es la entrada σ del
  modelo y se declara con su convención; no se recalcula con otra ventana para que el precio cuadre.
- **Entradas del modelo:** precio inicial S declarado (por ejemplo el último cierre, 93,81 €), strike K
  fijado antes (por ejemplo 95 €), plazo T en años (por ejemplo 90/365) y tasa r declarada como supuesto
  (por ejemplo 2 % anual). Las cuatro van escritas en el notebook.
- **Lo que no hay:** dividendos, tipos de interés, precios de opciones, volatilidad implícita, otro
  activo, intradía ni comisiones. No se puede calibrar contra el mercado: el modelo no se valida con el
  CSV, solo se comprueba contra la propia simulación.
- **Monte Carlo:** un millón de caminos, semilla fija declarada y guardada; el pago final se descuenta a
  r. El error estándar se calcula sobre los pagos descontados y el error se compara en euros.
- **Convergencia:** tabla con n = 10³, 10⁴, 10⁵ y 10⁶ caminos, su error estándar y la diferencia frente a
  Black-Scholes; el error baja como 1/√n y la tabla lo tiene que enseñar.
- **Convención de la casa:** las fechas son naturales, no bursátiles; anualizar con √252 y luego usar T
  en días de calendario mezcla dos calendarios. Se declara uno y se usa en todo el notebook.

## Código y lecciones por paso

El proyecto completo está en
[`p57-opciones-black-scholes-y-monte-carlo/codigo/`](../p57-opciones-black-scholes-y-monte-carlo/codigo/README.md)
y se descarga entero en
[`p57-opciones-black-scholes-y-monte-carlo-codigo.zip`](../p57-opciones-black-scholes-y-monte-carlo/p57-opciones-black-scholes-y-monte-carlo-codigo.zip).
`python verificar.py` deja **19 comprobaciones** en verde (solo stdout, sin red): el CSV de 250 × 6 es
copia literal del catálogo (sha256 comprobado), la volatilidad del CSV es 1,16 % diaria y 22,24 % anual
con √365, Black-Scholes da 3,796263 €, el millón de caminos con semilla 20261112 da 3,792085 € con error
estándar 0,006206 €, la diferencia es 0,67 errores estándar y el error cae por 32,37 al pasar de 1.000 a
1.000.000 de caminos (teórico 31,6). La salida real está en `resultados/ejemplo-salida.txt`.

| Paso del código | Qué hace | Lección del temario |
| --- | --- | --- |
| 1 · CSV y procedencia | Valida columnas, series y checksum del catálogo | [Contratos de datos](../../conceptos/f04/contratos-de-datos.md) |
| 2 · Volatilidad con convención | Retornos logarítmicos y anualización con √365 | [Varianza y desviación típica](../../conceptos/f01/varianza-y-desviacion.md) |
| 3 · Black-Scholes y paridad | Precio analítico y su comprobación put-call | [Valoración de opciones](../../conceptos/f09/valoracion-de-opciones.md) |
| 4 · Caminos con semilla | Movimiento browniano geométrico bajo r | [Movimiento browniano](../../conceptos/f09/movimiento-browniano.md) |
| 5 · Error estándar | s/√n sobre los pagos descontados | [Simulación de Monte Carlo](../../conceptos/f09/simulacion-de-monte-carlo.md) |
| 6 · Diferencia y convergencia | Comparar contra el error, no contra la intuición | [Ley de los grandes números](../../conceptos/f01/ley-de-los-grandes-numeros.md) |
| 7 · Puerta offline | Paridad, monotonía y tolerancias como contrato | [Precisión y error numérico](../../conceptos/f01/precision-y-error-numerico.md) |

## Roadmap de 3 fases

| Fase | Objetivo | Entregable |
| --- | --- | --- |
| 1 · Modelo | implementar Black-Scholes y sus entradas | precio analítico con su fórmula |
| 2 · Caminos | simular un millón de caminos | precio Monte Carlo con su error |
| 3 · Comparar | contrastar los dos precios y los supuestos | cuadro de comparación y límite |

## Hitos

| Hito | Título | Criterio de cierre |
| --- | --- | --- |
| H1 | Implementar Black-Scholes | el precio sale de la fórmula con sus entradas declaradas |
| H2 | Simular los caminos | un millón de caminos con semilla fija y su error estándar |
| H3 | Comparar los precios | la diferencia cae dentro del error estándar |
| H4 | Declarar los supuestos | dice qué asume el modelo y cuándo falla |

## Criterios de terminado

> **Criterio del catálogo:** «El notebook compara Black-Scholes con un millón de caminos y la diferencia
> entre ambos precios queda por debajo del error estándar, con la volatilidad estimada del CSV local.»

- [ ] La volatilidad sale de los retornos del CSV, con la convención de anualización escrita (√365) y su
      valor (1,16 % diaria, 22,2 % anual); no se cambia para que el precio cuadre.
- [ ] Black-Scholes implementa la fórmula con S, K, T, r y σ declarados antes del resultado, y repite la
      comprobación de paridad put-call o de monotonías (el precio baja al subir K).
- [ ] La simulación usa un millón de caminos con semilla fija declarada; dos ejecuciones dan el mismo
      precio Monte Carlo.
- [ ] El error estándar se calcula como s/√n sobre los pagos descontados y la diferencia |analítico −
      Monte Carlo| queda por debajo de ese error (cifra en euros).
- [ ] La tabla de convergencia con n = 10³ a 10⁶ muestra el error cayendo como 1/√n (al duplicar n, el
      error baja ≈ √2).
- [ ] Un apartado de supuestos enumera volatilidad constante, log-normalidad, sin saltos, sin dividendos
      y sin costes, y dice cuándo falla cada uno.
- [ ] El notebook separa «precio del modelo» de «prima cotizada» y no presenta el resultado como una
      previsión de retorno.
- [ ] `README.md` reproduce el notebook con un comando y reejecutar da el mismo precio y el mismo error.

## Entregables

- Notebook `opciones.ipynb` (o `black_scholes.py` + `monte_carlo.py`) con el modelo, los caminos y la
  comparación.
- `data/precios-limpio.csv` con la serie validada y los retornos logarítmicos.
- `resultados/volatilidad.csv` con la volatilidad diaria, la anualizada y la convención usada.
- `resultados/monte-carlo.csv` con el precio, el error estándar y la diferencia para cada n de caminos.
- `resultados/caminos-muestra.csv` con una muestra de caminos para inspección (no los un millón).
- Figuras: distribución del pago final y curva de convergencia del error.
- `README.md` con entradas del modelo, semilla, supuestos, convención de anualización y límites.

## Rúbrica

| ID | Criterio | Peso | % | Cómo se comprueba |
| --- | --- | --- | --- | --- |
| R1 | aplica Black-Scholes con volatilidad | 3 | 28 % | automático: el precio analítico sale de la fórmula con la σ estimada del CSV y sus entradas escritas |
| R2 | simula caminos con Monte Carlo | 3 | 27 % | autoevaluado: un millón de caminos con semilla fija y pago descontado, reproducible |
| R3 | compara con el error estándar | 3 | 27 % | autoevaluado: la tabla enfrenta los dos precios y la diferencia queda por debajo del error estándar |
| R4 | presenta el precio y sus supuestos | 2 | 18 % | autoevaluado: el notebook declara las entradas, los supuestos y el límite del modelo |

## Riesgos típicos

- **Dos volatilidades:** estimar σ con √252 y pasar T en días de calendario; el precio se desvía y la
  diferencia ya no cabe en el error estándar. Se elige una convención y se usa en todo.
- **Error estándar mal calculado:** usar la desviación de los precios finales en vez de la de los pagos
  descontados, o dividir por n en vez de por √n.
- **Olvidar el descuento:** comparar el pago esperado sin descontar con el precio analítico; la diferencia
  sale del orden de r·T, no del error de la simulación.
- **Semilla no declarada:** un millón de caminos sin semilla no se puede repetir y el precio cambia en
  cada ejecución.
- **Elegir el strike después:** probar strikes hasta que la diferencia quede pequeña; el strike se fija
  antes y el resultado se publica tal cual.
- **Presentar la prima como retorno:** una prima más alta no es más rentabilidad; el precio del modelo no
  es una promesa.
- **Supuestos olvidados:** Black-Scholes asume volatilidad constante y log-normalidad; el CSV tiene
  saltos y la serie real no es log-normal. El notebook lo dice.
- **Serie corta:** 250 días de un activo anónimo dan una σ con error; la incertidumbre de σ no se propaga
  al precio y conviene decirlo.

## Repositorios que te sirven para esto

Consulta documentada (RAG local de Inforepositorios, 2026-11-06):
`python F:\Inforepositorios\consultar.py "valoración de opciones con Black-Scholes y Monte Carlo" -n 5 --json` · o `node tools/sugerir-repos.mjs P57`.

La consulta no devolvió repositorios que sirvan para este proyecto (2026-11-06). El catálogo de Inforepositorios
pesa hoy hacia herramientas de agentes e IA local, y aquí hace falta valoración de opciones. Se deja la consulta para
repetirla cuando el catálogo crezca; no se rellena con ruido. El contrato del hueco está en
[`RAG-REPOSITORIOS.md`](../RAG-REPOSITORIOS.md).
## Enlaces

- [CSV `precios-accion`](../../datasets/csv/precios-accion.csv)
- [Ficha de los 10 datasets](../../datasets/FICHAS.md)
- [Manifiesto del dataset](../../datasets/datasets.json)
- [P49 · Análisis de una empresa y su sector, con ratios](p49-empresa-y-sector-con-ratios.md) — la misma
  ruta quant y la misma exigencia de declarar fuente y límite.
- [P54 · Simulador de dados: 100.000 tiradas contra el valor esperado](p54-simulador-de-dados.md) — la
  base de simulación con semilla fija, antes de Monte Carlo.
- [Código ejecutable](../p57-opciones-black-scholes-y-monte-carlo/codigo/README.md) — instalación,
  ejecución y `verificar.py` offline con 19 comprobaciones.
- [ZIP del código](../p57-opciones-black-scholes-y-monte-carlo/p57-opciones-black-scholes-y-monte-carlo-codigo.zip)
  — la carpeta entera, lista para descargar y ejecutar.
- [Índice de las fichas del lote](README.md)
