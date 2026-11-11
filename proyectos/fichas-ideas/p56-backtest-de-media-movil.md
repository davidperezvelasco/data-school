# P56 · Backtest de media móvil con costes, Sharpe y lookahead

| Campo | Valor |
| --- | --- |
| ID | P56 |
| Ruta | quant |
| Nivel | intermedio |
| Roles | científico de datos, ingeniero de datos |
| Tiempo | 12 h |
| Dataset local | `precios-empresa` (4000 filas × 8 columnas, CC0-1.0) |
| API real | `alpha-vantage` (Alpha Vantage; clave gratuita y EULA de uso personal y no comercial) |
| Entregable | repo con el backtest, los costes, el Sharpe y la prueba de lookahead |

## Qué demuestra

Que un backtest se juzga por sus costes, su Sharpe y su prueba de lookahead, no por el retorno que sale
en la última línea. Que sabes separar la señal que solo mira al pasado de la que se cuela el futuro. Y
que distingues lo que aporta la estrategia de lo que aporta el mercado común.

## Enunciado

Construye un repo con un backtest de cruce de medias móviles sobre el CSV de ocho empresas: señal cuando
la media corta cruza la larga, comisión y slippage descontados en cada operación, Sharpe del retorno neto
y una prueba automática de que cada señal usa solo sesiones anteriores. El CSV tiene 4000 filas, ocho
empresas y 500 sesiones por empresa; el backtest se puede hacer por empresa y comparar, pero cada cifra
declara sobre qué empresa y qué ventana está calculada.

El detalle que decide la dificultad son los tres supuestos que el CSV no trae y que hay que escribir:
**costes** (comisión por operación y slippage en el precio de ejecución, con su valor declarado, no
cero), **tasa libre de riesgo** para el Sharpe (no está en el fichero; se declara, y se dice con qué
convención se anualiza: √252 sobre retornos diarios) y **momento de ejecución** (la señal del cierre t se
ejecuta con datos hasta t, no con el cierre de t como si se conociera antes). Sin los tres, el resultado
no es defendible aunque el código corra.

La prueba de lookahead es obligatoria y automática: se recalcula la señal en cada sesión usando solo los
precios hasta esa sesión y se comprueba que la señal publicada no cambia; el criterio del catálogo exige
que el recuento de señales con datos futuros salga **0**. Además, el CSV tiene tres episodios comunes de
mercado (una caída larga en las sesiones 180–199, otra corta en 300–307 y un rebote en 380–394), así que
el informe lee el backtest dentro y fuera de esos tramos: parte del retorno es del mercado, no de la
señal.

Lo local es de práctica: los precios son sintéticos, con semilla fija, licencia CC0-1.0 y empresas que no
existen. El dato real de precios se documenta con `alpha-vantage` (clave gratuita; uso personal y no
comercial) y no se mezcla con el CSV sin decirlo.

## Datos y preparación

- **Fichero:** [`precios-empresa.csv`](../../datasets/csv/precios-empresa.csv) — **4000 filas** y
  **8 columnas**; sintético, semilla 20261114 y CC0-1.0. Checksum y columnas en
  [`datasets-nuevos-2026-11-05.json`](../../datasets/datasets-nuevos-2026-11-05.json).
- **Estructura:** 8 empresas × 500 sesiones. Clave natural `(fecha, empresa)`, única. Fechas laborables
  del 2025-01-02 al 2026-12-02, sin sábados ni domingos y sin festivos: no es un calendario de bolsa real.
- **Perfiles:** cada empresa tiene su deriva (0,01 %–0,09 % diaria) y su volatilidad (1,0 %–2,4 %
  diaria); el cierre va de 13,95 a 251,56 € y el volumen de 548 593 a 12 153 050 acciones.
- **Coherencia de precios:** `apertura` es el cierre anterior con ±0,2 %, y `maximo`/`minimo` acotan
  apertura y cierre con ±1,2 %. El validador comprueba las tres relaciones y cuenta las violaciones.
- **Episodios comunes:** −1 %/día en las sesiones 180–199, −0,4 % en 300–307 y +0,8 % en 380–394, en las
  ocho empresas. Un backtest que no los separa confunde mercado con estrategia.
- **Costes:** comisión y slippage **no están en el CSV**; se declaran como supuesto (por ejemplo, 0,10 %
  por operación y 0,05 % de slippage) y se aplican a cada entrada y a cada salida, no una vez al final.
- **Tasa libre de riesgo:** **no está en el CSV**. Se declara como supuesto (por ejemplo, 0 % o 2 %
  anual), se escribe en el README y se usa en la misma unidad que el retorno del backtest.
- **Lo que no hay:** ratios, dividendos, splits, índice de mercado, intradía, comisiones ni tipos. Una
  fila es una sesión; la apertura y el cierre no son dos precios independientes.
- **API real — `alpha-vantage` (Alpha Vantage):** <https://www.alphavantage.co/query>. Clave gratuita por
  registro; EULA de uso personal y no comercial y, según su FAQ, peticiones ilimitadas para proyectos
  educativos u open source verificados. Es el caso real de precios diarios; el portal no descarga nada en
  ejecución.
- **Límite de la muestra:** 500 sesiones son unos dos años; un Sharpe calculado sobre dos años no
  distingue una estrategia buena de una con suerte, y el informe lo dice.

## Código y lecciones por paso

Código ejecutable: [`codigo/README.md`](../p56-backtest-de-media-movil/codigo/README.md) y
[`p56-backtest-de-media-movil-codigo.zip`](../p56-backtest-de-media-movil/p56-backtest-de-media-movil-codigo.zip).
`python codigo/verificar.py` termina en `RESULTADO: VERDE` con 19 comprobaciones, sin red.

| Paso del código | Qué se aprende | Lección del temario |
| --- | --- | --- |
| 1 · Validar precios | Clave única y coherencia de precios | [`Calidad de datos`](../../conceptos/f03/calidad-de-datos.md) |
| 2 · Señal de cruce | Indicadores con ventanas y sin futuro | [`Indicadores técnicos`](../../conceptos/f09/indicadores-tecnicos.md) |
| 3 · Costes por operación | Comisión y slippage en cada entrada | [`Slippage y comisiones`](../../conceptos/f09/slippage-y-comisiones.md) |
| 4 · Sharpe neto | Exceso por unidad de riesgo con tasa | [`Ratio de Sharpe`](../../conceptos/f09/ratio-de-sharpe.md) |
| 5 · Prueba de lookahead | Demostrar que la señal no ve el futuro | [`Sesgo de mirar al futuro`](../../conceptos/f09/sesgo-de-mirar-al-futuro.md) |
| 6 · Episodios comunes | Mercado y estrategia, separados | [`Regímenes de mercado`](../../conceptos/f09/regimenes-de-mercado.md) |

## Roadmap de 3 fases

| Fase | Objetivo | Entregable |
| --- | --- | --- |
| 1 · Señal | definir el cruce de medias con datos del pasado | serie de señales sin futuro |
| 2 · Costes | aplicar comisión y slippage a cada operación | backtest con costes |
| 3 · Medir | calcular Sharpe y probar el lookahead | informe con métricas y prueba |

## Hitos

| Hito | Título | Criterio de cierre |
| --- | --- | --- |
| H1 | Definir la señal | el cruce usa medias calculadas solo con datos anteriores |
| H2 | Aplicar los costes | cada operación descuenta comisión y slippage |
| H3 | Calcular el Sharpe | da el Sharpe del backtest con su unidad |
| H4 | Probar el lookahead | una prueba demuestra que la señal no ve el futuro |

## Criterios de terminado

> **Criterio del catálogo:** «El backtest de media móvil incluye costes, da el Sharpe y la comprobación
> de que no hay lookahead (0 señales con datos futuros) sale 0 sobre el CSV local.»

- [ ] El validador comprueba 4000 filas, 8 empresas, 500 sesiones por empresa y la clave `(fecha,
      empresa)` única; devuelve 0 solo si todo cuadra.
- [ ] La señal se calcula con medias que solo usan sesiones anteriores y la prueba de lookahead devuelve
      **0 señales con datos futuros** (recuento impreso en `resultados/lookahead.txt`).
- [ ] Cada operación descuenta comisión y slippage declarados; el informe enseña retorno bruto y neto y
      cuánto se lleva el coste en puntos porcentuales.
- [ ] El Sharpe se calcula con el retorno neto, la tasa libre de riesgo escrita y la convención de
      anualización declarada; la cifra va con su n de sesiones.
- [ ] El backtest se lee también dentro y fuera de los tres episodios comunes, y el informe separa
      resultado de mercado y resultado de estrategia.
- [ ] La comparación entre empresas usa la misma ventana de sesiones y las mismas ventanas de medias; no
      se elige la empresa después de ver cuál gana.
- [ ] `README.md` reproduce el backtest con comandos, declara costes, tasa y calendario, y reejecutar da
      los mismos números.

## Entregables

- Código: `cargar.py` (lectura y validación), `backtest.py` (señal, costes, Sharpe), `lookahead.py`
  (prueba automática), `verificar.py`.
- `data/precios-limpio.csv` con retornos y medias calculadas por empresa.
- `resultados/backtest.csv` con operaciones, retorno bruto y neto, coste acumulado y Sharpe por empresa.
- `resultados/lookahead.txt` con el recuento de señales con datos futuros (0) y el detalle de la prueba.
- `resultados/episodios.csv` con el resultado dentro y fuera de los tres tramos comunes.
- `README.md` con comandos, costes supuestos, tasa libre de riesgo, calendario y límites.

## Rúbrica

| ID | Criterio | Peso | % | Cómo se comprueba |
| --- | --- | --- | --- | --- |
| R1 | define el cruce de medias móviles | 3 | 25 % | autoevaluado: la señal sale de dos ventanas declaradas y solo con sesiones anteriores |
| R2 | aplica comisiones y slippage | 3 | 25 % | autoevaluado: cada operación descuenta los dos costes y el informe muestra bruto y neto |
| R3 | calcula el Sharpe del backtest | 3 | 25 % | automático: la tabla de salida trae el Sharpe con la tasa declarada y la anualización escrita |
| R4 | prueba que no hay lookahead | 3 | 25 % | autoevaluado: hay una prueba ejecutable y su recuento de señales con datos futuros es 0 |

## Riesgos típicos

- **Costes a cero:** un backtest sin comisión ni slippage sobre 500 sesiones da resultados que no
  existen; el coste se declara y se aplica a cada operación.
- **Lookahead por el cierre del día:** usar el cierre de la sesión t para decidir y ejecutar en la misma
  sesión t; la señal se calcula con datos hasta t y se ejecuta después.
- **Media con el dato que se predice:** incluir la sesión t en la media que genera la señal de t es el
  error clásico; la prueba automática existe para detectarlo.
- **Sharpe sin tasa o con otra unidad:** restar una tasa anual a un retorno diario, o anualizar sin
  declarar √252, cambia el número y lo hace incomparable.
- **Elegir la empresa o la ventana después:** probar veinte combinaciones y publicar la mejor es
  sobreajuste; la ventana y la empresa se fijan antes.
- **Ignorar los episodios comunes:** los tres tramos mueven a las ocho empresas; el retorno del backtest
  en esos tramos es mercado, no señal.
- **Dos años como prueba:** 500 sesiones dan un Sharpe con mucho ruido; el informe no lo presenta como
  garantía.
- **Mezclar lo local y lo real:** enseñar precios de `alpha-vantage` junto a los sintéticos sin decir cuál
  es cada cosa.

## Repositorios que te sirven para esto

Consulta documentada (RAG local de Inforepositorios, 2026-11-06):
`python F:\Inforepositorios\consultar.py "backtesting con costes y sesgo de lookahead" -n 5 --json` · o `node tools/sugerir-repos.mjs P56`.

- **day-trader-skill** (<https://github.com/Jakeschincariol/day-trader-skill>) — replay de cada resultado antes de arriesgar: referencia de cómo se plantea un backtest honesto antes de operar. Licencia MIT; límite: no es una librería de backtesting y su ficha es automática (sin instalación ni pruebas).

Solo se pega lo que sirve; el resto de resultados de la consulta se descartó. El contrato del hueco y cómo se rellena están en
[`RAG-REPOSITORIOS.md`](../RAG-REPOSITORIOS.md).
## Enlaces

- [CSV `precios-empresa`](../../datasets/csv/precios-empresa.csv)
- [Ficha del dataset](../../datasets/FICHAS-NUEVOS-2026-11-05.md)
- [Manifiesto del dataset](../../datasets/datasets-nuevos-2026-11-05.json)
- [P49 · Análisis de una empresa y su sector, con ratios](p49-empresa-y-sector-con-ratios.md) — el mismo
  CSV, la otra mitad del trabajo: retornos, volatilidad y comparación sectorial.
- [Código ejecutable de P56](../p56-backtest-de-media-movil/codigo/README.md) y
  [ZIP descargable](../p56-backtest-de-media-movil/p56-backtest-de-media-movil-codigo.zip) — el backtest
  con costes, Sharpe y la prueba de lookahead.
- [Índice de las fichas del lote](README.md)
