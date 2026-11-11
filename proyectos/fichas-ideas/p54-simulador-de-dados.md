# P54 · Simulador de dados: 100.000 tiradas contra el valor esperado

| Campo | Valor |
| --- | --- |
| ID | P54 |
| Ruta | ciencia |
| Nivel | básico |
| Roles | científico de datos |
| Tiempo | 5 h |
| Dataset local | Datos propios: 100.000 tiradas de un dado de seis caras generadas por el propio proyecto con semilla fija 20261109; no hace falta CSV. No hay CSV que cargar. |
| API real | Ninguna: los datos los genera el propio proyecto; no hay CSV ni API. |
| Entregable | notebook con la simulación, el histograma y la convergencia a 3,5 |

## Qué demuestra

Que una simulación se juzga por su reproducibilidad y por su error, no por el número final que sale en
pantalla. Que separas el valor esperado teórico (3,5) de la media observada y sabes explicar por qué la
diferencia baja al crecer el número de tiradas. Y que no confundes simular un modelo con probabilidades
conocidas con medir un dado físico.

## Enunciado

Genera 100.000 tiradas de un dado de seis caras con semilla fija 20261109 y compáralas con el modelo:
media, histograma de caras, media acumulada frente a 3,5 y una curva de convergencia que muestre cómo la
desviación de la media baja al crecer n. Todo se ejecuta en un notebook; no hay fichero de entrada ni
servicio que consultar.

El detalle que decide la dificultad está en cuatro decisiones que se declaran y se comprueban. Primera,
la semilla: el mismo valor reproduce exactamente las mismas tiradas y la misma media; si se cambia, se
dice el nuevo valor y por qué. Segunda, el tamaño: no es «muchas tiradas», son 100.000, y cada gráfico
dice con cuántas está hecho. Tercera, el error: la convergencia se mide contra el error estándar teórico
de la media, √(35/12)/√n, que con 100.000 tiradas vale ≈ 0,0054; sin esa referencia, una línea que se
mueve no demuestra nada. Cuarta, la lectura: 100.000 tiradas de un modelo no dicen nada sobre ningún dado
real.

Todo es local y sintético. El dado es un modelo uniforme en {1, …, 6} con probabilidades conocidas; el
proyecto no estima la probabilidad de un dado de verdad ni afirma que el dado exista. No hay API: el
enunciado no pide ninguna y los datos se generan en el propio proyecto.

## Datos y preparación

- **Sin fichero:** no hay CSV. Los datos son 100.000 tiradas generadas por el notebook, con semilla fija
  20261109; el resultado se guarda en `data/tiradas.csv` para poder reejecutar la comprobación.
- **Modelo declarado:** dado de seis caras, uniforme, tiradas independientes. Valor esperado 3,5,
  varianza teórica 35/12 ≈ 2,9167 y desviación típica ≈ 1,7078. Son cuentas del modelo, no medidas.
- **Error estándar de la media:** σ/√n. Con n = 100.000 vale ≈ 0,0054; con n = 1.000, ≈ 0,054. La tabla
  de medias por n tiene que enseñar los dos y decir qué n usa cada fila.
- **Tamaños de la tabla:** al menos 10, 100, 1.000, 10.000 y 100.000 tiradas, con la media y la
  diferencia frente a 3,5 en cada fila. El gráfico de convergencia usa la serie acumulada completa.
- **Reproducibilidad:** se declara el generador (por ejemplo `numpy.random.default_rng(20261109)`) y la
  versión de la librería; una semilla sin el generador declarado no es reproducible entre versiones.
- **Lo que no hay:** ni CSV, ni API, ni dependencia entre tiradas, ni dado sesgado que estimar, ni
  intervalo de confianza sobre un dado real. El límite se escribe: la ley de los grandes números vale
  para el modelo, no demuestra que ningún dado físico sea justo.
- **Lo que se mide:** la desviación de la media acumulada frente a 3,5, el histograma por cara y el
  recuento de cada valor; nada de esto se copia de fuera, se calcula.

## Código y lecciones por paso

El proyecto completo está en
[`p54-simulador-de-dados/codigo/`](../p54-simulador-de-dados/codigo/README.md) y se descarga entero en
[`p54-simulador-de-dados-codigo.zip`](../p54-simulador-de-dados/p54-simulador-de-dados-codigo.zip).
`python verificar.py` deja **13 comprobaciones** en verde (solo stdout, sin red): la media de 100.000
tiradas es 3,49621 frente a 3,5 (0,70 errores estándar), el histograma suma las 100.000 tiradas, la tabla
por n baja en error estándar y la desviación de la media cae como 1/√n (cociente 9,05 con réplicas,
teórico 10). La salida real está en `resultados/ejemplo-salida.txt`.

| Paso del código | Qué hace | Lección del temario |
| --- | --- | --- |
| 1 · Parámetros del dado | Declara el modelo, la semilla y los tamaños antes de simular | [Axiomas de probabilidad](../../conceptos/f01/probabilidad-axiomas.md) |
| 2 · Tiradas con semilla | `default_rng(semilla)` repite las mismas tiradas | [Aleatoriedad y muestreo](../../conceptos/f10/aleatoriedad-y-muestreo.md) |
| 3 · Media frente a 3,5 | Compara la media observada con el valor esperado | [Ley de los grandes números](../../conceptos/f01/ley-de-los-grandes-numeros.md) |
| 4 · Error estándar | σ/√n como vara de la diferencia | [Varianza y desviación típica](../../conceptos/f01/varianza-y-desviacion.md) |
| 5 · Convergencia | La desviación de la media baja como 1/√n | [Simulación de Monte Carlo](../../conceptos/f09/simulacion-de-monte-carlo.md) |
| 6 · Histograma y puerta | Recuentos y tolerancias que no se pueden fingir | [Precisión y error numérico](../../conceptos/f01/precision-y-error-numerico.md) |

## Roadmap de 3 fases

| Fase | Objetivo | Entregable |
| --- | --- | --- |
| 1 · Simular | generar tiradas con semilla fija | array de tiradas reproducible |
| 2 · Comparar | medir la media y el valor esperado | tabla de medias por n |
| 3 · Converger | mostrar cómo baja la desviación | gráfico de convergencia con su lectura |

## Hitos

| Hito | Título | Criterio de cierre |
| --- | --- | --- |
| H1 | Simular con semilla fija | dice la semilla y obtiene el mismo resultado al repetir |
| H2 | Comparar con el valor esperado | la media se acerca a 3,5 al crecer n |
| H3 | Medir la convergencia | muestra cómo baja la desviación con n |
| H4 | Explicar el límite | dice que simular no es medir el mundo real |

## Criterios de terminado

> **Criterio del catálogo:** «El notebook simula 100.000 tiradas con semilla fija, muestra la media
> frente al valor esperado 3,5 y comprueba que la desviación baja al crecer n con datos propios.»

- [ ] El notebook declara la semilla 20261109 y el generador; dos ejecuciones seguidas dan la misma
      media y el mismo `data/tiradas.csv` (recuento: 100.000 filas).
- [ ] La tabla de medias por n trae al menos cinco tamaños, con la media, la diferencia frente a 3,5 y
      el error estándar teórico de cada fila.
- [ ] El histograma cubre las seis caras y sus recuentos suman 100.000; no hay caras vacías.
- [ ] La curva de convergencia enseña la media acumulada y la banda de ±2 errores estándar; la lectura
      dice que la banda se estrecha como 1/√n, no que la media «tiende a 3,5» sin más.
- [ ] El notebook comprueba que la desviación de la media a n = 100.000 es menor que a n = 1.000 y
      cuantifica cuánto (≈ √100 veces menor).
- [ ] Una sección de límites dice que el dado es un modelo, que la simulación no mide ningún dado real
      y que 100.000 tiradas no estiman la probabilidad de un dado físico.
- [ ] `README.md` reproduce el notebook con un comando y reejecutar da los mismos números.

## Entregables

- Notebook `dados.ipynb` (o `simulacion.py` con salida equivalente) con la simulación, la tabla por n y
  los dos gráficos.
- `data/tiradas.csv` con 100.000 filas (índice y cara) generado por el código.
- `resultados/medias-por-n.csv` con n, media, diferencia frente a 3,5 y error estándar teórico.
- `resultados/convergencia.csv` con la media acumulada y la banda de confianza por paso.
- Las figuras del histograma y de la convergencia, exportadas como PNG estático.
- `README.md` con el comando, la semilla, el generador y la versión de las librerías.

## Rúbrica

| ID | Criterio | Peso | % | Cómo se comprueba |
| --- | --- | --- | --- | --- |
| R1 | usa una semilla fija y tiradas | 3 | 28 % | automático: el README y el código declaran la semilla 20261109 y dos ejecuciones dan la misma media |
| R2 | compara media con el valor esperado | 3 | 27 % | autoevaluado: la tabla por n enfrenta la media observada con 3,5 en cada tamaño |
| R3 | muestra la convergencia de la desviación | 3 | 27 % | autoevaluado: el gráfico dibuja la media acumulada y la banda de error estándar, con su lectura |
| R4 | declara el límite de la simulación | 2 | 18 % | autoevaluado: la sección de límites separa el modelo del dado real y no promete nada |

## Riesgos típicos

- **Semilla sin declarar o cambiada a conveniencia:** sin semilla el resultado no se reproduce, y si se
  elige la semilla después de ver la media se está haciendo trampa.
- **Llamar «muchas» a mil tiradas:** con n = 1.000 el error estándar de la media es ≈ 0,054; la curva se
  ve movida y no demuestra la convergencia que pide el proyecto.
- **Medir la desviación equivocada:** enseñar la desviación típica de las tiradas (≈ 1,7078) y llamarla
  convergencia; lo que baja con n es la desviación de la **media**, no la de una tirada.
- **Gráfico sin n:** una curva de convergencia sin decir con cuántas tiradas está hecha cada punto no se
  puede leer ni repetir.
- **Media como prueba del dado:** presentar 3,498 como demostración de que un dado real es justo; el
  modelo lo impone y el dado físico no se ha tocado.
- **Reproducibilidad aparente:** guardar la media y no las tiradas; si no se guarda la serie, el
  resultado no se puede auditar.
- **Convención de redondeo:** comparar la media con 3,5 sin decir cuántos decimales se usan y declarar
  «no converge» por una diferencia de redondeo.

## Repositorios que te sirven para esto

Consulta documentada (RAG local de Inforepositorios, 2026-11-06):
`python F:\Inforepositorios\consultar.py "simulación de Monte Carlo con NumPy" -n 5 --json` · o `node tools/sugerir-repos.mjs P54`.

La consulta no devolvió repositorios que sirvan para este proyecto (2026-11-06). El catálogo de Inforepositorios
pesa hoy hacia herramientas de agentes e IA local, y aquí hace falta simulación de Monte Carlo con NumPy. Se deja la consulta para
repetirla cuando el catálogo crezca; no se rellena con ruido. El contrato del hueco está en
[`RAG-REPOSITORIOS.md`](../RAG-REPOSITORIOS.md).
## Enlaces

- [Fichas de los 10 datasets](../../datasets/FICHAS.md) — ninguno hace falta aquí: el dato es propio y
  se genera con semilla.
- [P55 · Kelly: qué pasa apostando 5 %, 20 % y 60 % de la banca](p55-simulador-de-kelly.md) — la misma
  disciplina de semilla y trayectorias, con ruina de por medio.
- [P57 · Opciones: Black-Scholes y un millón de caminos](p57-opciones-black-scholes-y-monte-carlo.md) —
  Monte Carlo con comparación contra un valor de referencia.
- [Código ejecutable](../p54-simulador-de-dados/codigo/README.md) — instalación, ejecución y
  `verificar.py` offline con 13 comprobaciones.
- [ZIP del código](../p54-simulador-de-dados/p54-simulador-de-dados-codigo.zip) — la carpeta entera,
  lista para descargar y ejecutar.
- [Índice de las fichas del lote](README.md)
