# P64 · Fútbol: probabilidad de victoria y Monte Carlo del torneo

| Campo | Valor |
| --- | --- |
| ID | P64 |
| Ruta | ciencia |
| Nivel | intermedio |
| Roles | científico de datos, ingeniero de datos |
| Tiempo | 10 h |
| Dataset local | `futbol-partidos` (380 filas × 12 columnas, CC0-1.0) |
| API real | `statsbomb-open-data` (sin clave; datos para investigación y análisis con atribución a StatsBomb; el repositorio no declara licencia SPDX) |
| Entregable | repo con la probabilidad de victoria y el Monte Carlo del torneo |

## Qué demuestra

Que una probabilidad se construye y se comprueba: cada partido da un reparto que suma 1, cada equipo
tiene una probabilidad de ganar el torneo, y las dos cosas cuadran con el modelo. Que un Monte Carlo no
es una tirada: se simula diez mil veces con semilla, se comparan las frecuencias con el modelo y se
dice cuánto ruido cabe esperar. Y que distingues una simulación de un pronóstico.

## Enunciado

El CSV trae 380 partidos de una liga sintética de veinte equipos: goles, tiros, xG, posesión y
tarjetas. Construye la cadena completa. Primero, un modelo de partido: estima la fuerza de ataque y de
defensa de cada equipo con los goles (o con el xG) y traduce cada emparejamiento a tres probabilidades,
`P(1)`, `P(X)` y `P(2)`, que suman 1 con una tolerancia declarada. Compara ese reparto con la línea
base de frecuencias del CSV: 174 victorias locales, 114 empates y 92 victorias visitantes, es decir
45,8 %, 30,0 % y 24,2 %.

El detalle que decide la dificultad es que la tabla de probabilidades por equipo también suma 1. Define
un cuadro de torneo explícito y determinista —por ejemplo, eliminatorias a partido único entre los 16
equipos de mayor fuerza estimada, con los cuatro peores fuera y todos los partidos en campo neutral,
supuestos ambos declarados— y calcula en él la probabilidad de campeón de cada equipo. No vale mirar
las frecuencias de una simulación: la tabla analítica sale del modelo y suma 1 exacto; después se
compara con lo simulado.

El Monte Carlo cierra el trabajo: 10.000 torneos con semilla fija, sorteo de cada eliminatoria con las
probabilidades del modelo y recuento de campeones. Se comprueba que la misma semilla produce las mismas
frecuencias (salida idéntica al reejecutar), que las frecuencias suman 10.000, y que su diferencia con
la tabla analítica cabe dentro del error de Monte Carlo `2·√(p(1−p)/N)`. Si no cabe, el modelo o el
sorteo están mal.

Es local y sintético: los goles, el xG y el cuadro no son de ninguna competición real. El catálogo
asigna `statsbomb-open-data` para el contraste de datos de fútbol: StatsBomb libera eventos para
investigación y análisis con atribución, y su repositorio no declara una licencia SPDX, así que no se
redistribuye el crudo. El portal no descarga nada en ejecución.

## Datos y preparación

- **Fichero:** `futbol-partidos.csv`, **380 filas** y **12 columnas**: `jornada`, `local`, `visitante`,
  `goles_local`, `goles_visitante`, `tiros_local`, `tiros_visitante`, `xg_local`, `xg_visitante`,
  `posesion_local`, `amarillas` y `resultado`.
- **Estructura:** 38 jornadas × 10 partidos; clave `(jornada, local, visitante)` única y sin nulos.
  Los veinte equipos aparecen 38 veces cada uno.
- **La parrilla no es una liga:** solo hay **20 emparejamientos distintos**, cada uno repetido **19
  veces**; cada jornada tiene 16 equipos distintos, así que cuatro juegan dos veces. No se publica una
  clasificación por jornadas: no existe.
- **`resultado` es derivado:** coincide con los goles en las 380 filas (174 «1», 114 «X», 92 «2»). Se
  conserva como columna verificada, no como dato independiente.
- **`posesion_local`** es el porcentaje del local; el del visitante es `100 − posesion_local`.
  **`amarillas`** es el total del partido, no de cada equipo: no se reparte entre local y visitante.
- **xG frente a marcador:** el CSV suma 717 goles y 687,23 goles esperados; el xG va unos 30 goles por
  debajo del marcador. Esa diferencia es el objeto del trabajo, no un error a corregir.
- **Lo que no trae:** jugadores, tiros a puerta, xG por tiro, árbitro, estadio ni calendario real. La
  posesión, los tiros y las tarjetas son el único contexto.
- **API real — StatsBomb Open Data:** <https://github.com/statsbomb/open-data>. Datos liberados para
  investigación y análisis de fútbol con atribución a StatsBomb y su logo; el repositorio no declara
  licencia SPDX («Other»/NOASSERTION), así que no se redistribuye el crudo ni se usa comercialmente
  sin permiso. Se usa como contraste de estructura de datos de fútbol, no para simular este torneo.

## Código y lecciones por paso

El proyecto completo está en
[`p64-futbol-probabilidad-y-monte-carlo/codigo/`](../p64-futbol-probabilidad-y-monte-carlo/codigo/README.md)
y se descarga entero en
[`p64-futbol-probabilidad-y-monte-carlo-codigo.zip`](../p64-futbol-probabilidad-y-monte-carlo/p64-futbol-probabilidad-y-monte-carlo-codigo.zip).
El README trae instalación, ejecución, verificación y el fallo típico de cada paso; `python verificar.py`
deja el proyecto en verde con **23 comprobaciones** y la salida real está en
`resultados/ejemplo-salida.txt`. El código no descarga nada: el CSV de 380 partidos viaja en
`datos-ejemplo/` y StatsBomb Open Data se cita como contraste con su aviso de licencia.

| Paso del código | Qué hace | Lección del temario |
| --- | --- | --- |
| 1 · Cargar y validar | Claves y recuentos de una tabla de partidos | [Pandas: fundamentos](../../conceptos/f03/pandas-fundamentos.md) |
| 2 · Auditar la parrilla | Repetición de emparejamientos y pseudo-réplica | [Pandas: agrupaciones y joins](../../conceptos/f03/pandas-agrupaciones-y-joins.md) |
| 3 · Estimar fuerzas | Ataque y defensa como cocientes contra la media | [Estimadores y propiedades](../../conceptos/f02/estimadores-y-propiedades.md) |
| 4 · Probabilidades del partido | Dos Poisson y un reparto que suma 1 | [Distribuciones discretas](../../conceptos/f01/distribuciones-discretas.md) |
| 5 · Evaluar con línea base | Log loss y Brier contra frecuencias | [Métricas de clasificación](../../conceptos/f06/metricas-de-clasificacion.md) |
| 6 · Cuadro y DP exacta | Probabilidad condicional sobre un cuadro declarado | [Probabilidad condicional](../../conceptos/f01/probabilidad-condicional.md) |
| 7 · Monte Carlo | Simular 10.000 torneos y contar campeones | [Simulación de Monte Carlo](../../conceptos/f09/simulacion-de-monte-carlo.md) |
| 8 · Semilla y cuadre | Reproducibilidad y margen de Monte Carlo | [Aleatoriedad y muestreo](../../conceptos/f10/aleatoriedad-y-muestreo.md) |

## Roadmap de 3 fases

| Fase | Objetivo | Entregable |
| --- | --- | --- |
| 1 · Probabilidades | estimar la probabilidad de victoria por equipo | tabla de probabilidades |
| 2 · Simular | simular el torneo con semilla fija | frecuencias de campeón |
| 3 · Leer | cuadrar frecuencias y declarar el límite | informe con el Monte Carlo |

## Hitos

| Hito | Título | Criterio de cierre |
| --- | --- | --- |
| H1 | Estimar probabilidades | cada equipo tiene su probabilidad y suman 1 |
| H2 | Simular el torneo | 10.000 simulaciones con semilla fija |
| H3 | Cuadrar frecuencias | las frecuencias del campeón cuadran con el modelo |
| H4 | Declarar el límite | dice que simular no es pronosticar |

## Criterios de terminado

> **Criterio del catálogo:** «El repo da la probabilidad de victoria por equipo y simula el torneo
> 10.000 veces con semilla fija sobre el CSV local, con las frecuencias cuadrando.»

- [ ] `verificar.py` comprueba 380 filas, 12 columnas, 20 equipos, 38 jornadas, 10 partidos por jornada
      y clave única; devuelve 0 solo si cuadra.
- [ ] Cada partido produce `P(1) + P(X) + P(2) = 1` con error menor que 1e-9 y la tabla de campeón suma
      1 con el mismo error.
- [ ] El cuadro del torneo está escrito: qué equipos entran, cuántas rondas, qué pasa con los cuatro
      que quedan fuera y que se juega en campo neutral (supuestos declarados).
- [ ] El Monte Carlo son 10.000 simulaciones con una semilla escrita; dos ejecuciones con la misma
      semilla dan exactamente las mismas frecuencias y el total es 10.000.
- [ ] Las frecuencias de campeón se comparan con la tabla analítica y la diferencia entra dentro de
      `2·√(p(1−p)/N)` en todos los equipos; si alguno no entra, el informe lo explica.
- [ ] La línea base de frecuencias (45,8 % / 30,0 % / 24,2 %) está en la misma tabla que el modelo, con
      log loss o Brier y con la partición agrupada por emparejamiento declarada.
- [ ] El informe dice que una simulación no es un pronóstico: no ve lesiones, forma ni azar real, y el
      xG del CSV no es una probabilidad de resultado.
- [ ] `README.md` reproduce todo con comandos; reejecutar da las mismas tablas.

## Entregables

- Código: `cargar.py`, `fuerzas.py` (ataque y defensa por equipo), `partido.py` (P(1), P(X), P(2)),
  `torneo.py` (cuadro y probabilidad analítica), `montecarlo.py` y `verificar.py`.
- `data/partidos-limpios.csv` con equipos, goles y xG, y la partición por emparejamiento marcada.
- `resultados/fuerzas.csv`, `resultados/probabilidades.csv` (por equipo, sumando 1),
  `resultados/frecuencias.csv` (Monte Carlo) y `resultados/comparacion.csv` (analítico frente a
  simulado, con el margen de Monte Carlo).
- Figura estática: probabilidad de campeón por equipo, analítica y simulada.
- `README.md` con comandos, cuadro, semilla, supuestos y límites.

## Rúbrica

| ID | Criterio | Peso | % | Cómo se comprueba |
| --- | --- | --- | --- | --- |
| R1 | estima la probabilidad de victoria | 3 | 28 % | automático: la tabla por equipo está y suma 1 con error menor que 1e-9 |
| R2 | hace un Monte Carlo del torneo | 3 | 27 % | autoevaluado: hay 10.000 torneos simulados con el cuadro declarado y recuento de campeones |
| R3 | usa semilla y cuadra frecuencias | 3 | 27 % | autoevaluado: la semilla está escrita, el total es 10.000 y la diferencia con el modelo cabe en el margen |
| R4 | declara el límite del modelo | 2 | 18 % | autoevaluado: el informe separa simulación de pronóstico y nombra lo que el modelo no ve |

## Riesgos típicos

- **Una sola simulación:** contar el campeón de una tirada y llamarlo probabilidad; sin repeticiones no
  hay frecuencias ni nada que comprobar.
- **Semilla ausente o no reutilizada:** sin semilla el resultado no se reproduce; con la semilla
  cambiada en cada ejecución, las frecuencias se mueven y la comprobación no vale.
- **Probabilidades que no suman 1:** normalizar mal `P(1)`, `P(X)`, `P(2)` o dejar fuera el empate;
  la tabla de campeón delata el error porque tampoco suma.
- **Comparar con el marcador real:** las frecuencias del Monte Carlo se comparan con el modelo, no con
  los goles del CSV; el torneo es una construcción, no una temporada observada.
- **Pseudo-réplica:** partir al azar las 380 filas cuando solo hay 20 cruces repetidos 19 veces; la
  métrica se infla si el mismo emparejamiento cae en train y test.
- **Cuadro inventado sin decirlo:** elegir los 16 equipos que convienen o cambiar el cuadro según el
  resultado; el cuadro se fija antes de simular y se escribe.
- **Fuga por `resultado`:** usarlo como entrada del modelo de goles o de xG; es función del marcador.
- **Confundir simulación con pronóstico:** presentar el campeón más probable como predicción de una
  competición real, con lesiones, forma y azar que el modelo no ve.

## Repositorios que te sirven para esto

Consulta documentada (RAG local de Inforepositorios, 2026-11-06):
`python F:\Inforepositorios\consultar.py "probabilidad de victoria y simulación de torneos de fútbol" -n 5 --json` · o `node tools/sugerir-repos.mjs P64`.

La consulta no devolvió repositorios que sirvan para este proyecto (2026-11-06). El catálogo de Inforepositorios
pesa hoy hacia herramientas de agentes e IA local, y aquí hace falta modelos de resultado y simulación de torneos. Se deja la consulta para
repetirla cuando el catálogo crezca; no se rellena con ruido. El contrato del hueco está en
[`RAG-REPOSITORIOS.md`](../RAG-REPOSITORIOS.md).
## Enlaces

- [CSV `futbol-partidos`](../../datasets/csv/futbol-partidos.csv)
- [Ficha del dataset](../../datasets/FICHAS.md) — procedencia, checksum y preguntas que permite.
- [Manifiesto del dataset](../../datasets/datasets.json)
- [Catálogo de los datasets](../../datasets/CATALOGO.md)
- [Ficha hermana del CSV](../fichas/futbol-partidos.md) — modelo en estrella y xG frente al marcador.
- [StatsBomb Open Data](https://github.com/statsbomb/open-data) — contraste real, fuera del
  repositorio.
- [P63 · Ventana de undercut: pérdida en boxes y degradación](p63-ventana-de-undercut.md) — otro
  proyecto del lote que contrasta con dato real.
