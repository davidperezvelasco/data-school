# P49 · Análisis de una empresa y su sector, con ratios

| Campo | Valor |
| --- | --- |
| ID | P49 |
| Ruta | quant |
| Nivel | intermedio |
| Roles | científico de datos, ingeniero de datos |
| Tiempo | 10 h |
| Dataset local | `precios-empresa` (4000 filas × 8 columnas, CC0-1.0) |
| API real | `alpha-vantage` (clave gratuita; uso personal y no comercial), `sec-edgar` (sin clave; datos públicos de EE. UU.) |
| Entregable | informe con la comparación de la empresa y su sector, ratios y gráficos |

## Qué demuestra

Que sabes leer una serie de precios donde parte del movimiento es común a todo el mercado y separar
lo que es empresa de lo que es mercado. Que comparas de verdad —dos empresas del mismo sector, mismas
sesiones, misma unidad— en vez de poner una subida al lado de otra. Y que un ratio se trae de una
fuente con licencia y fecha, no se estima a ojo desde el precio.

## Enunciado

El CSV trae 4000 filas: ocho empresas ficticias (`EMP-A`…`EMP-H`) repartidas en cinco sectores, 500
sesiones cada una, con apertura, cierre, máximo, mínimo y volumen. Elige una empresa, encuentra las dos
del mismo sector que existen en el fichero y construye una comparación con retornos, volatilidad,
medias móviles y ratios. Cierra con un informe de dos páginas que diga qué se puede concluir y qué no.

La dificultad no está en calcular un retorno: está en que **las ocho empresas comparten dos episodios
de mercado** (una caída larga en las sesiones 180–199 y un rebote en las 380–394), así que una
comparación de retornos brutos atribuye a la empresa lo que hizo el mercado. Además, el CSV **no trae
ratios**: si el informe enseña un PER o un deuda/equity, o sale de `fundamentales-empresa` o se
contrasta con la SEC, y se dice cuál de las dos cosas es.

Lo local es de práctica: los precios son sintéticos, con semilla fija y licencia CC0-1.0, y las
empresas no existen. El dato real se busca con `alpha-vantage` para precios y `sec-edgar` para los
estados financieros, y no se mezcla con el CSV sin decirlo.

## Datos y preparación

- **Fichero:** [`precios-empresa.csv`](../../datasets/csv/precios-empresa.csv) — **4000 filas** y
  **8 columnas**; sintético, determinista y CC0-1.0. Checksum y definición de columnas en
  [`datasets-nuevos-2026-11-05.json`](../../datasets/datasets-nuevos-2026-11-05.json).
- **Estructura:** 8 empresas × 500 sesiones. Clave natural `(fecha, empresa)`, única. Las fechas son
  **días laborables** del 2025-01-02 al 2026-12-02 — sin sábados ni domingos y sin festivos: no es un
  calendario de bolsa real.
- **Sectores:** energía (`EMP-A`, `EMP-G`), tecnología (`EMP-B`, `EMP-F`), salud (`EMP-C`, `EMP-H`),
  consumo (`EMP-D`) e industria (`EMP-E`). «Dos del sector» solo es posible en los tres primeros:
  donde hay una sola empresa se declara y no se compara.
- **Coherencia de precios:** `apertura` es el cierre anterior con ±0,2 %, y `maximo`/`minimo` acotan
  apertura y cierre con ±1,2 %. Son tres relaciones que el validador tiene que comprobar.
- **Episodios comunes:** caída de −1 %/día en las sesiones 180–199, caída de −0,4 % en 300–307 y rebote
  de +0,8 % en 380–394. Son de las ocho empresas: sirven para separar mercado de empresa, y también
  para comprobar que el análisis no los confunde con habilidad.
- **Lo que no hay:** ratios, dividendos, splits, capitalización, beneficios, tipos de interés ni índice
  de mercado. Una fila es una sesión, no hay intradía.
- **API real — `alpha-vantage` (Alpha Vantage):** <https://www.alphavantage.co/query>. EULA de uso
  personal y no comercial; clave gratuita y 25 peticiones/día en el plan gratuito. Serie diaria de
  precios.
- **API real — `sec-edgar` (SEC EDGAR (XBRL)):** <https://data.sec.gov/api/xbrl/>. Sin clave.
  Contenido del Gobierno de EE. UU. y presentaciones públicas: la SEC declara que son «free to access
  and reuse»; se cita a la SEC como fuente. Es la fuente real de los ratios, no los precios.
- **Límite declarado:** el dato abierto y gratuito de estados financieros es el de la SEC (empresas de
  EE. UU.); para empresas españolas no hay API gratuita verificable, así que el contraste real se hace
  con empresas de EE. UU. y se dice.

## Código y lecciones por paso

Código ejecutable y descargable: [`codigo/README.md`](../p49-empresa-y-sector-con-ratios/codigo/README.md)
y [`p49-empresa-y-sector-con-ratios-codigo.zip`](../p49-empresa-y-sector-con-ratios/p49-empresa-y-sector-con-ratios-codigo.zip).
Recorre los siete pasos con los dos CSV de ejemplo (CC0-1.0, copia literal) y `python codigo/verificar.py`
termina en `RESULTADO: VERDE` con 27 comprobaciones, sin red y sin escribir ficheros.

| Paso del código | Qué se aprende | Lección del temario |
| --- | --- | --- |
| 1 · Validar los precios | Clave natural y bandas de coherencia | [`Calidad de datos`](../../conceptos/f03/calidad-de-datos.md) |
| 2 · Retornos y volatilidad | Logaritmos, anualización y desviación | [`Retornos logarítmicos`](../../conceptos/f09/retornos-logaritmicos.md) |
| 3 · Medias móviles | Por qué dos ventanas no son una tendencia | [`Series temporales en pandas`](../../conceptos/f03/series-temporales-en-pandas.md) |
| 4 · Episodios comunes | Qué parte del movimiento es mercado | [`Alpha y beta`](../../conceptos/f09/alpha-y-beta.md) |
| 5 · Comparación sectorial | Misma ventana y mismo sector | [`Agrupaciones y joins`](../../conceptos/f03/pandas-agrupaciones-y-joins.md) |
| 6 · Ratios con fuente | Un ratio no se estima desde el precio | [`Datos de mercado y acciones corporativas`](../../conceptos/f04/datos-de-mercado-y-acciones-corporativas.md) |
| 7 · Informe y límite | Qué se puede y qué no se puede concluir | [`Escribir un informe`](../../conceptos/f12/escribir-un-informe.md) |

## Roadmap de 3 fases

| Fase | Objetivo | Entregable |
| --- | --- | --- |
| 1 · Precios | cargar la serie y calcular retornos y medias | tabla de retornos por empresa |
| 2 · Ratios | calcular ratios y compararlos con el sector | tabla comparativa con ratios |
| 3 · Informe | escribir la comparación con fuente y límite | informe de dos páginas |

## Hitos

| Hito | Título | Criterio de cierre |
| --- | --- | --- |
| H1 | Calcular retornos y volatilidad | da retorno medio y volatilidad por empresa |
| H2 | Trazar medias móviles | usa al menos dos ventanas y distingue tendencia de ruido |
| H3 | Comparar ratios con el sector | contrasta la empresa con dos del mismo sector |
| H4 | Cerrar con fuente y límite | declara de dónde salen los datos y qué no permite concluir |

## Criterios de terminado

> **Criterio del catálogo:** «El informe compara la empresa con dos del sector con retornos, volatilidad
> y ratios, y la comprobación de sesiones cuadra con el CSV local; los fundamentales reales se
> contrastan con la SEC.»

- [ ] El validador comprueba 4000 filas, 8 empresas, 500 sesiones por empresa y la clave `(fecha,
      empresa)` única; devuelve 0 solo si todo cuadra.
- [ ] Comprueba las tres relaciones de precio (apertura contra el cierre anterior, máximo y mínimo
      contra apertura y cierre) y cuenta las violaciones: el recuento es 0.
- [ ] El informe identifica los episodios comunes y compara retornos relativos al sector o al mercado,
      no retornos brutos, para no atribuir a la empresa lo que es movimiento común.
- [ ] La comparación usa dos empresas del mismo sector solo donde existen dos; los sectores con una
      sola empresa se declaran y no se rellenan con otra de fuera.
- [ ] Las medias móviles usan al menos dos ventanas, con la tendencia y el ruido separados, y el informe
      no llama tendencia a un tramo de veinte sesiones.
- [ ] Cada ratio enseña su fuente (SEC o `fundamentales-empresa`) y su fecha; ninguno se deduce de los
      precios del CSV.
- [ ] `README.md` reproduce todas las tablas con comandos y reejecutar da los mismos números.

## Entregables

- Código: `cargar.py` (lectura y validación), `analisis.py` (retornos, volatilidad, medias, episodios),
  `ratios.py` (comparación con el sector y fuente de cada ratio), `verificar.py`.
- `data/precios-limpio.csv` con retornos y medias calculadas, y `data/sectores.csv` con el mapa
  empresa–sector.
- `resultados/comparacion.csv` (retorno, volatilidad, medias y ratios por empresa) y
  `resultados/episodios.csv` con el efecto de los tres episodios comunes.
- `informe.pdf` o `informe.md` de dos páginas con la comparación, la fuente y el límite.
- `README.md` con comandos, calendario supuesto, fuentes de los ratios y límites.

## Rúbrica

| ID | Criterio | Peso | % | Cómo se comprueba |
| --- | --- | --- | --- | --- |
| R1 | calcula retorno y volatilidad | 3 | 28 % | automático: la tabla de salida trae retorno medio y volatilidad por empresa y el validador los recalcula |
| R2 | compara con el sector | 3 | 27 % | autoevaluado: hay dos empresas del sector de la elegida, con la misma ventana de sesiones |
| R3 | cuadra las sesiones con el origen | 2 | 18 % | autoevaluado: el recuento por empresa y la clave `(fecha, empresa)` salen 0 de diferencia |
| R4 | cita la fuente real (SEC) | 3 | 27 % | autoevaluado: el informe nombra la fuente de cada ratio y su fecha; la SEC aparece como fuente real |

## Riesgos típicos

- **Ignorar el mercado común:** los episodios mueven a las ocho empresas; comparar retornos brutos
  confunde empresa con mercado y hace parecer buena una empresa que solo cayó con todas.
- **Sectores con una sola empresa:** consumo e industria no permiten «dos del sector»; rellenar la
  comparación con una empresa de otro sector invalida la conclusión.
- **Ratios inventados:** estimar un PER o un deuda/equity desde los precios es inventar; los ratios van
  de una fuente con licencia y fecha.
- **Anualizar mal:** multiplicar el retorno medio diario por 252 sin componer, o sumar retornos diarios
  como si fueran aditivos.
- **Calendario ficticio:** son días laborables sintéticos, sin festivos ni subastas; comparar con un
  calendario real de bolsa no se sostiene.
- **Tendencia de veinte sesiones:** llamar tendencia a cualquier tramo, sin ventana declarada ni
  contraste contra el ruido.
- **Mezclar lo local y lo real:** enseñar un ratio de la SEC junto a precios sintéticos sin decir cuál
  es cada cosa.

## Repositorios que te sirven para esto

Consulta documentada (RAG local de Inforepositorios, 2026-11-06):
`python F:\Inforepositorios\consultar.py "análisis de acciones: retornos, volatilidad y ratios" -n 5 --json` · o `node tools/sugerir-repos.mjs P49`.

- **OpenChart** (<https://github.com/longsurf-ai/openchart>) — espacio de trabajo de análisis de mercados con indicadores y alertas: referencia de cálculo e interfaz para retornos y medias móviles. Licencia Apache-2.0 modificada (condiciones comerciales por umbral); límite: no calcula ratios contables; la licencia es Apache-2.0 modificada con condiciones comerciales a partir de un umbral.
- **The Trader skill** (<https://github.com/Jakeschincariol/trader-skill>) — habilidades que reconstruyen carteras desde el 13F de la SEC y dimensionan posiciones: referencia para la parte de cartera y para acotar el riesgo medido. Licencia MIT; límite: son habilidades para un agente, no una librería de análisis; no hace la comparación sectorial que pide el proyecto.

Solo se pega lo que sirve; el resto de resultados de la consulta se descartó. El contrato del hueco y cómo se rellena están en
[`RAG-REPOSITORIOS.md`](../RAG-REPOSITORIOS.md).
## Enlaces

- [CSV `precios-empresa`](../../datasets/csv/precios-empresa.csv)
- [Ficha del dataset](../../datasets/FICHAS-NUEVOS-2026-11-05.md)
- [Manifiesto del dataset](../../datasets/datasets-nuevos-2026-11-05.json)
- [P56 · Backtest de media móvil](p56-backtest-de-media-movil.md) — el mismo CSV, la otra mitad del
  trabajo.
- [Código ejecutable de P49](../p49-empresa-y-sector-con-ratios/codigo/README.md) y
  [ZIP descargable](../p49-empresa-y-sector-con-ratios/p49-empresa-y-sector-con-ratios-codigo.zip) —
  los siete pasos comentados y la puerta del proyecto.
- [Índice de las fichas del lote](README.md)
