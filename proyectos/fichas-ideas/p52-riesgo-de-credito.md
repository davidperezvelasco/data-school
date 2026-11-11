# P52 · Riesgo de crédito: ratios, scoring y probabilidad de impago

| Campo | Valor |
| --- | --- |
| ID | P52 |
| Ruta | quant |
| Nivel | avanzado |
| Roles | científico de datos, ingeniero de datos |
| Tiempo | 12 h |
| Dataset local | `credito-empresas` (300 filas × 8 columnas, CC0-1.0) |
| API real | `sec-edgar` (sin clave; datos públicos de EE. UU. reutilizables citando a la SEC) |
| Entregable | scoring con ratios, PD calibrada, umbral por coste e informe |

## Qué demuestra

Que conviertes ratios contables en una probabilidad de impago calibrada, no en una etiqueta. Que eliges
el punto de corte por el coste de cada error y no por la costumbre del 0,5. Y que reconoces los límites
de la muestra —27 impagos, un `anyo` que no es una serie— antes de prometer un sistema de crédito.

## Enunciado

El CSV trae 300 empresas con deuda/equity, cobertura de intereses, liquidez, margen y tamaño; 27 de
ellas (el 9,0 %) impagan. Calcula los ratios, entrena un scoring de impago, conviértelo en una
probabilidad calibrada y elige un umbral por coste con una lectura de negocio. Contrasta después el
resultado con las cuentas reales de la SEC y declara que la muestra es de práctica.

La dificultad no está en ajustar una regresión logística: está en que **solo hay 27 positivos**. Cualquier
métrica lleva un intervalo ancho y una tabla de calibración con diez tramos no se puede llenar con 27
casos. Además, `anyo` está asignado en ciclo (2021–2025) y no forma una serie por empresa: no hay panel
temporal, así que la validación es aleatoria y se declara. Y el coste de un falso negativo y de un falso
positivo no está en el CSV: es un supuesto de negocio que se escribe.

Lo local es de práctica: el CSV es sintético, con semilla fija y CC0-1.0, y las empresas no existen. El
contraste real de estados financieros se hace con `sec-edgar`, que publica empresas de EE. UU. y no pide
clave. No hay API gratuita verificable de impagos españoles y no se finge una.

## Datos y preparación

- **Fichero:** [`credito-empresas.csv`](../../datasets/csv/credito-empresas.csv) — **300 filas** y **8
  columnas**; sintético, determinista, semilla 20261116 y CC0-1.0. Tamaño y checksum en
  [`datasets-nuevos-2026-11-05.json`](../../datasets/datasets-nuevos-2026-11-05.json).
- **Estructura:** 300 filas, `empresa` única (`C001`–`C300`). Cada empresa aparece **una vez**, con un
  `anyo` asignado en ciclo 2021–2025: no es un panel y no hay dos ejercicios de la misma empresa.
- **Prevalencia:** 27 impagos de 300 (**9,0 %**). Una línea base que diga «nunca impaga» acierta el 91 %
  y no detecta a nadie.
- **Rangos:** `deuda_equity` 0,15–3,73; `cobertura_intereses` 0,8–11,78; `liquidez` 0,5–2,5; `margen`
  2,2–27,9 %; `tamano` 20,5–2891,8 M€ de ingresos. Sin nulos en la compilación actual.
- **Señal observada:** con la muestra ordenada por deuda/equity, el cuartil de más deuda impaga 17 de 75
  (22,7 %) y el de menos, 2 de 75 (2,7 %). La dirección es la del generador: deuda alta asusta;
  cobertura, liquidez, margen y tamaño protegen.
- **`anyo` no es tiempo:** el año no ordena una historia de cada empresa; sirve como categoría, no como
  corte temporal. Cualquier validación es aleatoria o agrupada, y se declara.
- **Lo que no hay:** sector, país, rating, colateral, historial de impagos, importe de la deuda ni
  fechas. No se puede comparar por industria ni construir una PD de cartera real.
- **Para el scoring:** 27 positivos limitan la complejidad; un modelo con muchas variables sobreajusta.
  La calibración se presenta con pocos tramos y con el n de cada uno. Los ratios se calculan desde las
  columnas, con su unidad explicada, y `impago` no entra nunca como variable de entrada.
- **Para el umbral:** el coste de un falso negativo (crédito impagado) y de un falso positivo (operación
  perdida) no está en el CSV; se declara como supuesto y se barre el umbral con ese coste.
- **API real — `sec-edgar` (SEC EDGAR (XBRL)):** <https://data.sec.gov/api/xbrl/>. Sin clave. Contenido
  del Gobierno de EE. UU. y presentaciones públicas: la SEC declara que son «free to access and reuse»;
  se cita a la SEC como fuente.
- **Límite declarado:** la SEC publica empresas de EE. UU.; no hay API gratuita verificable de impagos
  ni de estados financieros de empresas españolas, así que el contraste real se hace con empresas de
  EE. UU. y se dice.

## Código y lecciones por paso

Código ejecutable: [`codigo/README.md`](../p52-riesgo-de-credito/codigo/README.md) y
[`p52-riesgo-de-credito-codigo.zip`](../p52-riesgo-de-credito/p52-riesgo-de-credito-codigo.zip).
`python codigo/verificar.py` termina en `RESULTADO: VERDE` con 26 comprobaciones, sin red.

| Paso del código | Qué se aprende | Lección del temario |
| --- | --- | --- |
| 1 · Cargar y prevalencia | Clase minoritaria y línea base honesta | [`Desbalanceo de clases`](../../conceptos/f05/desbalanceo-de-clases.md) |
| 2 · Ratios y cuartiles | Unidades y señal univariante con n | [`Datos de mercado y acciones corporativas`](../../conceptos/f04/datos-de-mercado-y-acciones-corporativas.md) |
| 3 · Partición fuera de muestra | Train/test reproducible y sin fuga del objetivo | [`Train, validación y test`](../../conceptos/f06/train-val-test.md) |
| 4 · Scoring logístico | Sigmoide, pérdida y regularización | [`GLM y regresión logística`](../../conceptos/f06/glm-y-logistica.md) |
| 5 · Calibración y umbral | Probabilidad frente a frecuencia y corte por coste | [`Calibración`](../../conceptos/f06/calibracion.md) |

## Roadmap de 3 fases

| Fase | Objetivo | Entregable |
| --- | --- | --- |
| 1 · Ratios | calcular deuda/equity, cobertura y liquidez | tabla de ratios por empresa |
| 2 · Scoring | entrenar y validar la probabilidad de impago | modelo con su curva de calibración |
| 3 · Decisión | elegir el umbral por coste | umbral y su coste con límite |

## Hitos

| Hito | Título | Criterio de cierre |
| --- | --- | --- |
| H1 | Calcular los ratios | cada ratio sale de las columnas y su unidad se explica |
| H2 | Entrenar el scoring | valida fuera de muestra y muestra la curva de calibración |
| H3 | Elegir el umbral | asigna un coste a cada error y elige el corte |
| H4 | Declarar el límite | dice que la muestra es de práctica y qué falta |

## Criterios de terminado

> **Criterio del catálogo:** «El scoring da una probabilidad de impago calibrada y el umbral se elige
> por coste sobre el CSV local; el contraste real queda para los estados de la SEC.»

- [ ] `verificar.py` comprueba 300 filas, 8 columnas, `empresa` única, los rangos y la prevalencia
      (27/300); devuelve 0 solo si todo cuadra.
- [ ] Los ratios están calculados desde las columnas con su unidad explicada y ninguno se inventa.
- [ ] El análisis por tramos trae n por celda y muestra la dirección de la deuda y de la cobertura.
- [ ] El scoring se valida fuera de muestra con una partición declarada y no usa `impago` como entrada.
- [ ] La calibración se presenta por tramos con n y Brier, y el informe dice que 27 positivos limitan su
      resolución.
- [ ] El umbral se elige con una tabla de costes explícita y un barrido reproducible; el coste es un
      supuesto escrito.
- [ ] El contraste con la SEC está documentado como trabajo real aparte (empresas de EE. UU.), sin
      mezclar sus cifras con el CSV sintético.
- [ ] `README.md` reproduce todas las tablas con comandos y reejecutar da los mismos números.

## Entregables

- Código: `cargar.py`, `ratios.py`, `scoring.py` (entrenamiento y validación), `umbral.py` (barrido de
  costes) y `verificar.py`.
- `data/credito-limpio.csv` con los ratios calculados y su unidad.
- `resultados/prevalencia.csv`, `resultados/tramos.csv`, `resultados/calibracion.csv` (probabilidad
  declarada frente a frecuencia observada, con n) y `resultados/umbrales.csv` (coste por corte).
- `resultados/metricas.json` con las métricas y sus intervalos.
- `informe.pdf` o `informe.md` con el umbral elegido, su coste y los límites.
- `README.md` con comandos, supuestos de coste, calibración, contraste SEC y límites.

## Rúbrica

| ID | Criterio | Peso | % | Cómo se comprueba |
| --- | --- | --- | --- | --- |
| R1 | calcula ratios de liquidez y cobertura | 3 | 28 % | autoevaluado: la tabla de ratios trae liquidez y cobertura por empresa, con su unidad, calculadas desde las columnas |
| R2 | estima la probabilidad de impago | 3 | 27 % | automático: el scoring da una probabilidad por empresa, validada fuera de muestra, y el validador la recalcula desde el modelo |
| R3 | elige el umbral por coste | 3 | 27 % | autoevaluado: hay tabla de costes por corte y el umbral elegido es el de menor coste esperado con ese supuesto |
| R4 | comprueba la calibración | 2 | 18 % | autoevaluado: la curva de calibración compara probabilidad y frecuencia por tramo, con n y Brier |

## Riesgos típicos

- **Exactitud con 9 % de impago:** acertar el 91 % es no detectar a nadie; la exactitud sola no evalúa
  un scoring. Se miran precisión, recall y la curva de calibración.
- **Umbral fijo:** sin costes declarados, el 0,5 no significa nada; el corte se elige por coste esperado.
- **Calibración con diez tramos:** 27 positivos no llenan diez bins; la tabla se hace con pocos tramos y
  con n a la vista.
- **`anyo` como serie temporal:** no hay panel por empresa; una validación por años sería inventada.
- **Fuga del objetivo:** usar `impago` como variable de entrada o derivar un ratio de él hace que el
  modelo parezca perfecto y no sirva para nada.
- **28 variables para 27 positivos:** sobreajuste garantizado; menos variables y validación honesta.
- **Coste del falso negativo inventado:** se declara como supuesto de negocio, no como dato; cambiarlo
  cambia el umbral y el informe lo muestra.
- **Presentar la SEC como dato español:** son empresas de EE. UU.; no hay API gratuita de impagos
  españoles en el catálogo.

## Repositorios que te sirven para esto

Consulta documentada (RAG local de Inforepositorios, 2026-11-06):
`python F:\Inforepositorios\consultar.py "riesgo de crédito: ratios y probabilidad de impago" -n 5 --json` · o `node tools/sugerir-repos.mjs P52`.

La consulta no devolvió repositorios que sirvan para este proyecto (2026-11-06). El catálogo de Inforepositorios
pesa hoy hacia herramientas de agentes e IA local, y aquí hace falta scoring de crédito y calibración. Se deja la consulta para
repetirla cuando el catálogo crezca; no se rellena con ruido. El contrato del hueco está en
[`RAG-REPOSITORIOS.md`](../RAG-REPOSITORIOS.md).
## Enlaces

- [CSV `credito-empresas`](../../datasets/csv/credito-empresas.csv)
- [Ficha del dataset](../../datasets/FICHAS-NUEVOS-2026-11-05.md)
- [Manifiesto del dataset](../../datasets/datasets-nuevos-2026-11-05.json)
- [P49 · Análisis de una empresa y su sector, con ratios](p49-empresa-y-sector-con-ratios.md) — los
  ratios como herramienta de análisis, antes de convertirlos en probabilidad.
- [P53 · Dashboard de cartera: asignación, riesgo y benchmark](p53-dashboard-de-cartera.md) — la otra
  lectura de riesgo del lote, sobre retornos.
- [Código ejecutable de P52](../p52-riesgo-de-credito/codigo/README.md) y
  [ZIP descargable](../p52-riesgo-de-credito/p52-riesgo-de-credito-codigo.zip) — los siete pasos
  comentados y la puerta del proyecto.
