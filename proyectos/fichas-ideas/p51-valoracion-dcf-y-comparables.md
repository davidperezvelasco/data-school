# P51 · Valoración: DCF, comparables y rango objetivo

| Campo | Valor |
| --- | --- |
| ID | P51 |
| Ruta | quant |
| Nivel | avanzado |
| Roles | científico de datos |
| Tiempo | 14 h |
| Dataset local | `fundamentales-empresa` (50 filas × 16 columnas, CC0-1.0) |
| API real | `sec-edgar` (sin clave; datos públicos de EE. UU. reutilizables citando a la SEC), `fred` (clave gratuita; cada serie mantiene sus condiciones de uso) |
| Entregable | informe de valoración con DCF, comparables y rango objetivo |

## Qué demuestra

Que valoras una empresa con flujos descontados, no con una corazonada: el valor por acción sale de un
FCF proyectado y de un WACC escrito, con el peso del valor terminal a la vista. Que contrastas ese
número con múltiplos de empresas del mismo sector, sabiendo que solo hay dos por sector. Y que entregas
una horquilla con sensibilidad en lugar de un precio único disfrazado de certeza.

## Enunciado

El CSV trae 50 filas: diez empresas ficticias (`EMP-A`…`EMP-J`), dos por sector, con cinco ejercicios
(2021–2025) de cuenta de resultados, deuda, patrimonio y precio. Elige una empresa, proyecta su flujo de
caja libre y descuéntalo con un WACC declarado para obtener un valor por acción. Después aplícale
múltiplos de las empresas del mismo sector, compara el valor implícito con el del DCF y termina con un
rango objetivo y su sensibilidad al coste de capital.

La dificultad no está en la fórmula del descuento: está en que el CSV **no trae inversión (capex), ni
variación de capital circulante, ni caja, ni dividendos, ni deuda neta, ni beta, ni prima de riesgo, ni
tipos de interés**. El FCF exige capex y capital circulante como supuestos declarados; el WACC combina
el tipo de FRED con una prima y una beta que también son supuestos escritos; y como no hay columna de
caja, el valor del patrimonio se obtiene restando la deuda total al valor de la empresa, con caja = 0
declarado como supuesto. Los comparables son solo dos empresas por sector: no hay muestra para un
múltiplo de sector estable, y se dice.

Lo local es de práctica: el CSV es sintético, con semilla fija y CC0-1.0. El dato real se busca con
`sec-edgar` para los estados de empresas de EE. UU. —no hay API gratuita verificable de cuentas
españolas— y con `fred` para la tasa libre de riesgo, respetando las condiciones de cada serie. El portal
no se conecta a ninguna API en ejecución.

## Datos y preparación

- **Fichero:** [`fundamentales-empresa.csv`](../../datasets/csv/fundamentales-empresa.csv) — **50
  filas** y **16 columnas**; sintético, determinista, semilla 20261115 y CC0-1.0. Tamaño y checksum en
  [`datasets-nuevos-2026-11-05.json`](../../datasets/datasets-nuevos-2026-11-05.json).
- **Estructura:** 10 empresas × 5 ejercicios, clave natural `(empresa, ejercicio)`, única. Diez
  empresas `EMP-A`…`EMP-J`, dos por sector (energía, tecnología, salud, consumo e industria).
- **Unidades:** importes en **millones de euros**; `acciones` en millones; `precio_accion` en euros por
  acción. El valor por acción del DCF se calcula en euros y se compara con `precio_accion` en la misma
  unidad; cualquier mezcla se declara.
- **Identidades que se comprueban antes de valorar:** `beneficio_neto = ebitda − depreciacion −
  intereses − impuestos`; `impuestos = 25 %` del resultado antes de impuestos cuando es positivo;
  `patrimonio_neto` acumula el beneficio de cada ejercicio.
- **Rangos:** ingresos 639,2–2910,8 M€; beneficio 88,9–294,1 M€; precio por acción 4,52–32,55 €.
- **Lo que no hay:** capex, variación de capital circulante, flujo de caja, caja, dividendos, deuda
  neta, beta, prima de riesgo, inflación ni tipos de interés. Tampoco múltiplos de mercado.
- **Para el DCF:** el FCF se construye como beneficio operativo después de impuestos menos capex menos
  variación de capital circulante, con capex y capital circulante declarados como supuestos. El valor
  terminal se calcula con un crecimiento perpetuo declarado y se informa qué porcentaje del valor total
  aporta. Sin caja en el CSV, el valor del patrimonio es valor de empresa menos `deuda_total`.
- **Para el WACC:** la tasa libre de riesgo sale de `fred`; la prima de mercado, la beta y el coste de
  la deuda son supuestos declarados. El WACC se escribe con su fórmula y sus componentes, no como un
  número elegido.
- **Para los comparables:** se usan las dos empresas del mismo sector que hay en el CSV; el múltiplo se
  calcula con unidades homogéneas y se advierte de que dos casos no forman una mediana de sector.
- **API real — `sec-edgar` (SEC EDGAR (XBRL)):** <https://data.sec.gov/api/xbrl/>. Sin clave. Contenido
  del Gobierno de EE. UU. y presentaciones públicas: la SEC declara que son «free to access and reuse»;
  se cita a la SEC como fuente.
- **API real — `fred` (FRED):** <https://api.stlouisfed.org/fred/>. Clave gratuita. Los términos de uso
  no alteran los derechos de las series, que pueden ser de terceros y estar sujetas a copyright: hay que
  respetar las restricciones de cada serie y citar la fuente.
- **Límite declarado:** la SEC publica empresas de EE. UU.; no hay API gratuita verificable de estados
  financieros de empresas españolas, así que el contraste real se hace con empresas de EE. UU. y se dice.

## Código y lecciones por paso

Código ejecutable: [`codigo/README.md`](../p51-valoracion-dcf-y-comparables/codigo/README.md) y
[`p51-valoracion-dcf-y-comparables-codigo.zip`](../p51-valoracion-dcf-y-comparables/p51-valoracion-dcf-y-comparables-codigo.zip).
`python codigo/verificar.py` termina en `RESULTADO: VERDE` con 29 comprobaciones, sin red.

| Paso del código | Qué se aprende | Lección del temario |
| --- | --- | --- |
| 1 · Cargar y validar | Series completas y unidades homogéneas | [`Calidad de datos`](../../conceptos/f03/calidad-de-datos.md) |
| 2 · WACC | Beta, prima y coste de capital con sus piezas | [`Alpha y beta`](../../conceptos/f09/alpha-y-beta.md) |
| 3 · Flujo de caja libre | De EBITDA a FCF con capex y capital circulante | [`Datos de mercado y acciones corporativas`](../../conceptos/f04/datos-de-mercado-y-acciones-corporativas.md) |
| 4 · Descuento y terminal | Valor actual y peso del valor terminal | [`Curva de tipos y descuento`](../../conceptos/f09/curva-de-tipos-y-descuento.md) |
| 5 · Sensibilidad | Mover una variable cada vez y dar un rango | [`Predicción con incertidumbre`](../../conceptos/f05/prediccion-con-incertidumbre.md) |

## Roadmap de 3 fases

| Fase | Objetivo | Entregable |
| --- | --- | --- |
| 1 · DCF | descontar los flujos con un WACC declarado | valor por acción del DCF |
| 2 · Comparables | aplicar múltiplos del sector | tabla de múltiplos y valor implícito |
| 3 · Rango | sensibilizar el WACC y dar el rango | rango objetivo con su límite |

## Hitos

| Hito | Título | Criterio de cierre |
| --- | --- | --- |
| H1 | Construir el DCF | descuenta flujos y da valor por acción |
| H2 | Justificar el WACC | usa el tipo de FRED y declara la prima de riesgo |
| H3 | Aplicar comparables | usa múltiplos de empresas del mismo sector |
| H4 | Dar un rango | sensibiliza el WACC y no presenta un número único |

## Criterios de terminado

> **Criterio del catálogo:** «El DCF da un valor por acción con su rango y la sensibilidad al WACC está
> calculada; los datos usados son el CSV local y los tipos de FRED.»

- [ ] `verificar.py` comprueba 50 filas, 10 empresas, 5 ejercicios, la clave única y las identidades de
      beneficio, impuestos y patrimonio; devuelve 0 solo si todo cuadra.
- [ ] El FCF está construido con capex y variación de capital circulante declarados como supuestos, y
      el README los marca como tales.
- [ ] El WACC se presenta con su fórmula y sus componentes: tasa de FRED, prima declarada, beta
      declarada y coste de la deuda; ningún componente aparece sin fuente o sin la etiqueta de supuesto.
- [ ] El DCF da un valor por acción y dice qué porcentaje del valor total viene del valor terminal.
- [ ] Los comparables usan las dos empresas del mismo sector del CSV, con el múltiplo en unidades
      homogéneas, y declaran que dos casos no son una mediana de sector.
- [ ] El rango objetivo sale de mover el WACC (y el crecimiento terminal) una variable cada vez, y se
      presenta como horquilla, no como precio.
- [ ] El contraste con la SEC está documentado como trabajo real aparte, con empresas de EE. UU., sin
      mezclar sus cifras con el CSV sintético.
- [ ] `README.md` reproduce todas las tablas con comandos y reejecutar da los mismos números.

## Entregables

- Código: `cargar.py`, `valoracion.py` (DCF, WACC y valor terminal), `comparables.py` (múltiplos y valor
  implícito), `sensibilidad.py` (barrido del WACC y del crecimiento) y `verificar.py`.
- `data/fundamentales-limpio.csv` con las identidades comprobadas y el activo no corriente derivado.
- `resultados/dcf.csv` (flujos, descuento y valor por acción), `resultados/comparables.csv` (múltiplos y
  valor implícito) y `resultados/sensibilidad.csv` (valor por acción para cada WACC y crecimiento).
- `valoracion.xlsx` con las hojas de supuestos, DCF, WACC, comparables y rango, y el notebook que lo
  reproduce.
- `informe.pdf` o `informe.md` con el valor, el rango, el peso del terminal y los límites.
- `README.md` con comandos, supuestos, fuentes de FRED y de la SEC, unidades y límites.

## Rúbrica

| ID | Criterio | Peso | % | Cómo se comprueba |
| --- | --- | --- | --- | --- |
| R1 | hace el descuento de flujos | 3 | 28 % | automático: el valor por acción sale de descontar los flujos y el valor terminal con el WACC escrito, y el validador lo recalcula |
| R2 | declara el WACC y su tasa | 3 | 27 % | autoevaluado: el WACC trae fórmula, tasa de FRED, prima y beta, cada pieza con fuente o etiqueta de supuesto |
| R3 | presenta un rango objetivo | 3 | 27 % | autoevaluado: el informe da una horquilla con el WACC sensibilizado y no un único precio |
| R4 | hace sensibilidad a un supuesto | 2 | 18 % | autoevaluado: la tabla de sensibilidad mueve una sola variable cada vez y muestra el efecto en el valor por acción |

## Riesgos típicos

- **WACC a ojo:** elegir un 8 % «porque suena bien» sin tasa de FRED ni prima declarada convierte todo
  el DCF en un número inventado con formato de modelo.
- **Beta de la nada:** el CSV no trae beta; si se usa, se declara y se justifica, y no se presenta como
  dato observado.
- **Valor terminal dominante:** si la mayor parte del valor está en el terminal, el DCF es una apuesta a
  un supuesto; se mide el peso, se dice y se sensibiliza el crecimiento perpetuo.
- **Mezclar valor de empresa y valor del patrimonio:** descontar flujos y comparar el resultado con el
  precio de la acción sin restar la deuda es un error de una línea que cambia la conclusión.
- **Caja supuesta sin declarar:** el CSV no trae caja; el valor del patrimonio se obtiene con caja = 0 y
  eso se escribe, no se esconde.
- **Comparables de otro sector:** solo hay dos empresas por sector; usar una de fuera invalida el
  múltiplo, y dos casos no sostienen una mediana.
- **Sensibilidad con dos variables a la vez:** mover WACC y crecimiento juntos impide saber qué mueve el
  valor; cada fila mueve una sola variable.
- **Presentar el rango como precio:** un rango con el 90 % del peso en el terminal no es una certeza; el
  informe lo dice y no promete rentabilidad.

## Repositorios que te sirven para esto

Consulta documentada (RAG local de Inforepositorios, 2026-11-06):
`python F:\Inforepositorios\consultar.py "valoración por flujos descontados y comparables" -n 5 --json` · o `node tools/sugerir-repos.mjs P51`.

La consulta no devolvió repositorios que sirvan para este proyecto (2026-11-06). El catálogo de Inforepositorios
pesa hoy hacia herramientas de agentes e IA local, y aquí hace falta valoración por descuento de flujos. Se deja la consulta para
repetirla cuando el catálogo crezca; no se rellena con ruido. El contrato del hueco está en
[`RAG-REPOSITORIOS.md`](../RAG-REPOSITORIOS.md).
## Enlaces

- [CSV `fundamentales-empresa`](../../datasets/csv/fundamentales-empresa.csv)
- [Ficha del dataset](../../datasets/FICHAS-NUEVOS-2026-11-05.md)
- [Manifiesto del dataset](../../datasets/datasets-nuevos-2026-11-05.json)
- [P50 · Modelo financiero de 3 estados con escenarios](p50-modelo-financiero-tres-estados.md) — los
  estados de los que salen los flujos que aquí se descuentan.
- [P49 · Análisis de una empresa y su sector, con ratios](p49-empresa-y-sector-con-ratios.md) — el
  análisis sectorial previo.
- [Código ejecutable de P51](../p51-valoracion-dcf-y-comparables/codigo/README.md) y
  [ZIP descargable](../p51-valoracion-dcf-y-comparables/p51-valoracion-dcf-y-comparables-codigo.zip) —
  los siete pasos comentados y la puerta del proyecto.
