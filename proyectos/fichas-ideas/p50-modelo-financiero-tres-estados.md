# P50 · Modelo financiero de 3 estados con escenarios

| Campo | Valor |
| --- | --- |
| ID | P50 |
| Ruta | quant |
| Nivel | avanzado |
| Roles | científico de datos, ingeniero de datos |
| Tiempo | 14 h |
| Dataset local | `fundamentales-empresa` (50 filas × 16 columnas, CC0-1.0) |
| API real | `sec-edgar` (sin clave; datos públicos de EE. UU. reutilizables citando a la SEC) |
| Entregable | modelo de 3 estados en hoja de cálculo y notebook, con dos escenarios |

## Qué demuestra

Que construyes cuenta de resultados, balance y estado de caja desde los mismos supuestos, y que los
tres se sostienen entre sí en cada ejercicio. Que distingues un dato observado de una identidad
derivada: el CSV no trae activo total, así que el balance se cierra con una fórmula declarada y no con
una columna disfrazada. Y que un escenario adverso es una tabla de cifras con su diferencia, no una
frase de portada.

## Enunciado

El CSV trae 50 filas: diez empresas ficticias (`EMP-A`…`EMP-J`), dos por sector, con cinco ejercicios
(2021–2025) de cuenta de resultados, deuda, patrimonio y precio de la acción. Elige una empresa,
proyecta sus ejercicios con supuestos explícitos y construye los tres estados —resultados, balance y
caja— de forma que cada uno se pueda auditar contra el anterior. Cierra con un escenario base y otro
adverso, con sus cifras y con la diferencia entre ambos.

La dificultad no está en proyectar ventas: está en que el CSV **no trae activo total, ni activo no
corriente, ni inversión, ni variación de capital circulante, ni flujo de caja**. El balance se comprueba
con la identidad derivada `activo no corriente = (pasivo corriente + deuda total + patrimonio neto) −
activo corriente`, y el estado de caja obliga a declarar una inversión que el fichero no da. Además,
todos los importes están en millones de euros salvo `precio_accion`, que va en euros por acción: mezclar
esas unidades al calcular un múltiplo produce cifras absurdas.

Lo local es de práctica: el CSV es sintético, con semilla fija y licencia CC0-1.0, y las empresas no
existen. El contraste real se hace con `sec-edgar`, que publica estados de empresas de EE. UU. y no pide
clave; no hay API gratuita verificable de cuentas de empresas españolas, y el informe lo dice.

## Datos y preparación

- **Fichero:** [`fundamentales-empresa.csv`](../../datasets/csv/fundamentales-empresa.csv) — **50
  filas** y **16 columnas**; sintético, determinista, semilla 20261115 y CC0-1.0. Tamaño y checksum en
  [`datasets-nuevos-2026-11-05.json`](../../datasets/datasets-nuevos-2026-11-05.json).
- **Estructura:** 50 filas = 10 empresas × 5 ejercicios. Clave natural `(empresa, ejercicio)`, única.
  Las empresas son `EMP-A`…`EMP-J`, dos por sector: energía, tecnología, salud, consumo e industria.
- **Unidades:** `ingresos`, `coste_ventas`, `ebitda`, `depreciacion`, `intereses`, `impuestos`,
  `beneficio_neto`, `activo_corriente`, `pasivo_corriente`, `deuda_total` y `patrimonio_neto` en
  **millones de euros**; `acciones` en millones; `precio_accion` en euros por acción.
- **Identidades internas:** `beneficio_neto = ebitda − depreciacion − intereses − impuestos`;
  `impuestos = 25 %` del resultado antes de impuestos cuando es positivo (nunca negativo);
  `patrimonio_neto` acumula el beneficio de cada ejercicio. Comprobarlas es el primer control.
- **Balance:** no hay columna de activo total ni de activo no corriente. Con lo que hay, el activo no
  corriente derivado es `(pasivo_corriente + deuda_total + patrimonio_neto) − activo_corriente`; en el
  fichero sale positivo (mínimo ≈529 M€), pero es una identidad derivada, no un dato observado.
- **Rangos:** ingresos 639,2–2910,8 M€; beneficio 88,9–294,1 M€; precio por acción 4,52–32,55 €.
- **Lo que no hay:** activo no corriente, inversión (capex), variación de capital circulante, flujo de
  caja, dividendos, deuda neta, tipos de interés ni múltiplos de mercado.
- **Para el modelo:** el estado de caja necesita una inversión que no está; se escribe el supuesto (por
  ejemplo, inversión = depreciación en estado estacionario, o un porcentaje de ingresos) y se marca
  como supuesto. Los escenarios se aplican sobre crecimiento, margen y coste de la deuda.
- **API real — `sec-edgar` (SEC EDGAR (XBRL)):** <https://data.sec.gov/api/xbrl/>. Sin clave.
  Contenido del Gobierno de EE. UU. y presentaciones públicas: la SEC declara que son «free to access
  and reuse»; se cita a la SEC como fuente.
- **Límite declarado:** el dato abierto y gratuito de estados financieros es el de la SEC (empresas de
  EE. UU.); para empresas españolas no hay API gratuita verificable, así que el contraste real se hace
  con empresas de EE. UU. y se dice.

## Código y lecciones por paso

Código ejecutable: [`codigo/README.md`](../p50-modelo-financiero-tres-estados/codigo/README.md) y
[`p50-modelo-financiero-tres-estados-codigo.zip`](../p50-modelo-financiero-tres-estados/p50-modelo-financiero-tres-estados-codigo.zip).
`python codigo/verificar.py` termina en `RESULTADO: VERDE` con 26 comprobaciones, sin red.

| Paso del código | Qué se aprende | Lección del temario |
| --- | --- | --- |
| 1 · Validar el panel | Clave natural y ejercicio completo | [`Calidad de datos`](../../conceptos/f03/calidad-de-datos.md) |
| 2 · Identidades contables | Beneficio, impuestos y patrimonio encadenados | [`Datos de mercado y acciones corporativas`](../../conceptos/f04/datos-de-mercado-y-acciones-corporativas.md) |
| 3 · Balance derivado | Derivar el activo no corriente y comprobar el cuadre | [`Reconciliación y pruebas`](../../conceptos/f04/reconciliacion-y-pruebas.md) |
| 4 · Supuestos | Separar dato de supuesto por escrito | [`Escribir un informe`](../../conceptos/f12/escribir-un-informe.md) |
| 5 · Escenarios | Dar cifras al escenario adverso | [`Predicción con incertidumbre`](../../conceptos/f05/prediccion-con-incertidumbre.md) |

## Roadmap de 3 fases

| Fase | Objetivo | Entregable |
| --- | --- | --- |
| 1 · Supuestos | fijar crecimiento, margen y tipos | lista de supuestos con su fuente |
| 2 · Estados | construir los tres estados y cuadrarlos | modelo con balance que cuadra |
| 3 · Escenarios | comparar base y adverso | tabla de escenarios con su impacto |

## Hitos

| Hito | Título | Criterio de cierre |
| --- | --- | --- |
| H1 | Escribir los supuestos | nombra crecimiento, margen y coste de la deuda |
| H2 | Construir los tres estados | resultados, balance y caja salen de los mismos supuestos |
| H3 | Cuadrar el balance | activo igual a pasivo más patrimonio en cada ejercicio |
| H4 | Comparar escenarios | base y adverso con sus cifras y su diferencia |

## Criterios de terminado

> **Criterio del catálogo:** «El modelo de 3 estados cuadra (activo = pasivo + patrimonio) y los
> escenarios base y adverso salen del CSV local; los estados reales se contrastan con la SEC.»

- [ ] `verificar.py` comprueba 50 filas, 10 empresas, 5 ejercicios, la clave `(empresa, ejercicio)`
      única y las identidades de beneficio, impuestos y patrimonio; devuelve 0 solo si todo cuadra.
- [ ] El balance cuadra en los cinco ejercicios con la identidad derivada, y el README dice que el CSV
      no trae activo total ni activo no corriente.
- [ ] Los supuestos —crecimiento, margen, depreciación, coste de la deuda e inversión— están escritos y
      cada uno marcado como dato del CSV o como supuesto; la inversión de la caja es un supuesto.
- [ ] El escenario base y el adverso traen cifras y diferencia, no solo una frase; se ve qué variable
      cambia en cada uno.
- [ ] El flujo de caja sale del beneficio y la depreciación, resta la inversión y cuadra con la
      variación de caja del balance.
- [ ] Todas las tablas declaran unidades (millones de euros, millones de acciones, euros por acción) y
      ningún múltiplo mezcla dos de ellas.
- [ ] `README.md` reproduce todas las tablas con comandos y reejecutar da los mismos números.

## Entregables

- Código: `cargar.py` (lectura y validación), `modelo.py` (supuestos y tres estados), `escenarios.py`
  (base y adverso) y `verificar.py`.
- `data/fundamentales-limpio.csv` con las identidades comprobadas y el activo no corriente derivado.
- `resultados/estados.csv` (tres estados por ejercicio), `resultados/escenarios.csv` (cifras y
  diferencia) y `resultados/supuestos.csv` (supuesto, valor, fuente o carácter de supuesto).
- `modelo.xlsx` con las hojas de supuestos, resultados, balance y caja, y el notebook que lo reproduce.
- `README.md` con comandos, unidades, supuestos, fuente del contraste y límites.
- Registro de comprobaciones de `verificar.py`.

## Rúbrica

| ID | Criterio | Peso | % | Cómo se comprueba |
| --- | --- | --- | --- | --- |
| R1 | construye los estados y los cuadra | 3 | 28 % | automático: el balance da activo = pasivo + patrimonio en los cinco ejercicios y el validador lo recalcula |
| R2 | define escenario base y adverso | 3 | 27 % | autoevaluado: la tabla de escenarios trae las cifras de los dos casos y su diferencia |
| R3 | calcula el flujo de caja | 3 | 27 % | autoevaluado: la caja sale del beneficio y la depreciación y cuadra con la variación del balance |
| R4 | declara supuestos y sensibilidad | 2 | 18 % | autoevaluado: cada supuesto lleva su valor y su fuente, y hay una sensibilidad sobre el que más mueve el resultado |

## Riesgos típicos

- **Cuadrar con un ajuste oculto:** forzar una partida de cierre para que el balance cuadre siempre
  hace que el cuadre no demuestre nada; si hay ajuste, se declara y se explica.
- **Inventar la inversión:** el capex no está en el CSV; usarlo sin declararlo convierte el estado de
  caja en una ficción con apariencia de modelo.
- **Mezclar unidades:** millones de euros, millones de acciones y euros por acción en la misma tabla sin
  declararlo producen múltiplos y valores por acción absurdos.
- **Impuestos mal aplicados:** olvidar el 25 % o permitir impuestos negativos rompe la identidad del
  beneficio y, con ella, el cuadre del patrimonio.
- **Patrimonio que no acumula:** el `patrimonio_neto` suma el beneficio de cada ejercicio; fijarlo o
  recalcularlo sin esa acumulación deja el balance roto en el segundo ejercicio.
- **Escenario adverso decorativo:** bajar una variable un 1 % no es un escenario; el adverso cambia
  crecimiento, margen o coste de la deuda de forma visible y se compara en cifras.
- **Proyectar sin supuestos:** cinco ejercicios con un crecimiento «razonable» sin fuente ni
  sensibilidad no son un modelo, son una extrapolación.
- **Dato real presentado como local:** la SEC publica empresas de EE. UU.; mezclar sus cifras con el
  CSV sintético sin decirlo invalida la comparación.

## Repositorios que te sirven para esto

Consulta documentada (RAG local de Inforepositorios, 2026-11-06):
`python F:\Inforepositorios\consultar.py "modelo financiero de estados contables" -n 5 --json` · o `node tools/sugerir-repos.mjs P50`.

La consulta no devolvió repositorios que sirvan para este proyecto (2026-11-06). El catálogo de Inforepositorios
pesa hoy hacia herramientas de agentes e IA local, y aquí hace falta modelado financiero de estados contables. Se deja la consulta para
repetirla cuando el catálogo crezca; no se rellena con ruido. El contrato del hueco está en
[`RAG-REPOSITORIOS.md`](../RAG-REPOSITORIOS.md).
## Enlaces

- [CSV `fundamentales-empresa`](../../datasets/csv/fundamentales-empresa.csv)
- [Ficha del dataset](../../datasets/FICHAS-NUEVOS-2026-11-05.md)
- [Manifiesto del dataset](../../datasets/datasets-nuevos-2026-11-05.json)
- [P51 · Valoración: DCF, comparables y rango objetivo](p51-valoracion-dcf-y-comparables.md) — el mismo
  CSV, la valoración que sale de estos estados.
- [P49 · Análisis de una empresa y su sector, con ratios](p49-empresa-y-sector-con-ratios.md) — el
  análisis sectorial previo.
- [Código ejecutable de P50](../p50-modelo-financiero-tres-estados/codigo/README.md) y
  [ZIP descargable](../p50-modelo-financiero-tres-estados/p50-modelo-financiero-tres-estados-codigo.zip)
  — los siete pasos comentados y la puerta del proyecto.
