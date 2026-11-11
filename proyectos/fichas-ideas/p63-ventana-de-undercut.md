# P63 · Ventana de undercut: pérdida en boxes y degradación

| Campo | Valor |
| --- | --- |
| ID | P63 |
| Ruta | ciencia |
| Nivel | avanzado |
| Roles | científico de datos, ingeniero de datos |
| Tiempo | 12 h |
| Dataset local | `telemetria-f1` (180 filas × 10 columnas, CC0-1.0) |
| API real | `openf1` (sin clave; uso educativo y no comercial), `jolpica-f1` (CC BY-NC-SA 4.0, sin clave) |
| Entregable | calculadora de la ventana de undercut con degradación y pérdida en boxes |

## Qué demuestra

Que conviertes una serie temporal de vueltas en dos parámetros de estrategia —lo que cuesta parar y lo
que se degrada un neumático— midiéndolos en vez de citarlos. Que expresas el resultado en vueltas, no
en una opinión. Y que reconoces el confusor del CSV: el compuesto cambia en la misma vuelta que la
parada, así que degradación, tramo y combustible no se separan del todo.

## Enunciado

El CSV trae 180 vueltas: tres carreras, dos pilotos y treinta vueltas por piloto. Cada piloto hace una
parada; `parada = 1` marca la vuelta de entrada a boxes. Construye una calculadora que devuelva la
**pérdida en boxes**, la **degradación por vuelta de cada compuesto** y la **ventana de undercut en
vueltas**.

Primero, la pérdida. Por cada carrera y piloto, resta el tiempo de la vuelta de parada a la mediana de
las vueltas verdes del mismo tramo. Los seis valores medidos están entre 22,40 y 22,68 s; el de la
vuelta de parada va de 107,01 a 115,24 s y la vuelta verde mediana entre 84,41 y 92,78 s según el
circuito. La pérdida no se copia de una tabla: sale de esas restas y se publica con la mediana y el n.

Segundo, la degradación. Ajusta tiempo de vuelta contra edad del neumático con las vueltas verdes de
cada compuesto. Con los datos medidos sale **0,024 s/vuelta** en el medio y **0,028 s/vuelta** en el
duro, con un rango por carrera de 0,016 a 0,035 s/vuelta. El CSV está confundido: el medio es el
primer tramo y el duro el segundo, así que el compuesto cambia a la vez que el combustible y la fase
de carrera. El modelo de degradación se justifica y su límite se declara.

Tercero, la ventana. Modelo obligatorio, con los supuestos escritos: tú ruedas detrás del rival a una
diferencia inicial de **1,0 s** (supuesto declarado) y paras; él para N vueltas más tarde. Mientras no
para, ganas `g = d · (edad de su neumático − 1)` por vuelta. La ventana es el menor N con `N · g > 1,0`
y se da en vueltas; con las edades 10–18 y las degradaciones medidas sale entre 2 y 5 vueltas. Al
lado, el estudio de coste: `L / g` dice cuántas vueltas harían falta para pagar la parada entera solo
con degradación, y ese número supera las 30 de la carrera. Se publica tal cual: el undercut de este
CSV no se paga con degradación, y decirlo es parte del resultado.

Cierra con el contraste real: paradas y vueltas de OpenF1, resultados de Jolpica F1, y la declaración
de que el CSV es sintético. El portal no descarga nada en ejecución.

## Datos y preparación

- **Fichero:** `telemetria-f1.csv`, **180 filas** y **10 columnas**: `carrera` (bahrein, monza,
  suzuka), `piloto` (A, B), `vuelta` (1–30), `compuesto`, `edad_neumatico`, `sector1_s`, `sector2_s`,
  `sector3_s`, `tiempo_vuelta_s` y `parada` (0/1).
- **Estructura:** 3 carreras × 2 pilotos × 30 vueltas; 6 grupos de 30 filas, clave
  `(carrera, piloto, vuelta)` única, sin nulos. Exactamente una parada por grupo.
- **Paradas:** A para en la vuelta 18 y B en la 22, en las tres carreras. La vuelta de parada cuesta
  entre 107,01 y 115,24 s; frente a la mediana de las verdes del tramo, la pérdida medida está entre
  **22,40 y 22,68 s**. Es el número que el informe usa como `L`.
- **Compuestos:** el primer tramo va con medio y el segundo con duro; `edad_neumatico` vuelve a 1 tras
  la parada. Compuesto, tramo y carga de combustible cambian a la vez: la degradación se estima y se
  declara el confusor, no se presenta como un efecto puro del neumático.
- **Degradación medida:** 0,024 s/vuelta en el medio (edades 1–21) y 0,028 en el duro (1–12); por
  carrera, entre 0,016 y 0,035 s/vuelta. La deriva total del tramo es de 0,93 s en el medio y 0,34 s
  en el duro.
- **Sectores:** `sector1_s + sector2_s + sector3_s` reconstruye `tiempo_vuelta_s` con una diferencia
  máxima de 0,001 s. Son un desglose del mismo dato, no tres predictores independientes.
- **Lo que no trae:** combustible, tráfico, safety cars, temperatura, coches rivales ni neumático
  real. No hay degradación aislable ni datos entre vueltas.
- **API real — OpenF1:** <https://api.openf1.org/v1/>. Sin clave. Uso educativo, aprendizaje personal,
  investigación y afición no comercial; OpenF1 no reclama la propiedad de los datos de F1. Da vueltas
  y paradas reales para contrastar la ventana.
- **API real — Jolpica F1:** <https://api.jolpi.ca/ergast/f1/>. Sin clave. Datos bajo CC BY-NC-SA 4.0
  (uso no comercial, atribución y compartir igual); el código del proyecto es Apache-2.0. Sirve para
  resultados y contexto de carrera.

## Código y lecciones por paso

El proyecto completo está en
[`p63-ventana-de-undercut/codigo/`](../p63-ventana-de-undercut/codigo/README.md) y se descarga entero en
[`p63-ventana-de-undercut-codigo.zip`](../p63-ventana-de-undercut/p63-ventana-de-undercut-codigo.zip).
El README trae instalación, ejecución, verificación y el fallo típico de cada paso; `python verificar.py`
deja el proyecto en verde con **19 comprobaciones** y la salida real está en
`resultados/ejemplo-salida.txt`. El código no descarga nada: el CSV de 180 vueltas viaja en
`datos-ejemplo/` y el contraste con OpenF1 y Jolpica F1 queda documentado con su licencia.

| Paso del código | Qué hace | Lección del temario |
| --- | --- | --- |
| 1 · Cargar y validar | Claves, grupos y recuentos de un panel largo | [Pandas: fundamentos](../../conceptos/f03/pandas-fundamentos.md) |
| 2 · Estructura y sectores | Sectores como desglose, no como predictores | [Pandas: agrupaciones y joins](../../conceptos/f03/pandas-agrupaciones-y-joins.md) |
| 3 · Pérdida en boxes | Aislar el coste de la parada de la degradación | [Series temporales en pandas](../../conceptos/f03/series-temporales-en-pandas.md) |
| 4 · Degradación por compuesto | Una pendiente en s/vuelta y su n | [Regresión lineal](../../conceptos/f06/regresion-lineal.md) |
| 5 · Ventana de undercut | Igualar pérdida y ganancia con un supuesto escrito | [Optimización con restricciones](../../conceptos/f01/optimizacion-con-restricciones.md) |
| 6 · Estudio de coste | Cuándo una parada no se paga con degradación | [Frecuencia y agregación temporal](../../conceptos/f05/frecuencia-y-agregacion-temporal.md) |
| 7 · Contraste real | Citar dos APIs con licencia sin fingir la descarga | [APIs y peticiones HTTP](../../conceptos/f03/apis-y-peticiones-http.md) |

## Roadmap de 3 fases

| Fase | Objetivo | Entregable |
| --- | --- | --- |
| 1 · Parámetros | estimar pérdida en boxes y degradación | tabla de parámetros por compuesto |
| 2 · Ventana | calcular cuándo compensa parar antes | ventana de undercut en vueltas |
| 3 · Contraste | comparar con las paradas reales de OpenF1 | informe con el contraste y el límite |

## Hitos

| Hito | Título | Criterio de cierre |
| --- | --- | --- |
| H1 | Estimar la pérdida en boxes | la pérdida sale de las vueltas de parada del CSV |
| H2 | Estimar la degradación | da una degradación por compuesto con su unidad |
| H3 | Calcular la ventana | la ventana de undercut se expresa en vueltas |
| H4 | Contrastar con lo real | compara con OpenF1 y declara el límite |

## Criterios de terminado

> **Criterio del catálogo:** «La calculadora da la ventana de undercut con la pérdida en boxes y la
> degradación del CSV local, y el resultado se contrasta con las paradas reales de OpenF1.»

- [ ] `verificar.py` comprueba 180 filas, 10 columnas, 6 grupos de 30 vueltas, clave única y una
      parada por grupo; devuelve 0 solo si todo cuadra.
- [ ] La pérdida en boxes se calcula por carrera y piloto desde la vuelta de parada y la mediana de
      las verdes del tramo; las seis combinaciones están en la tabla con su n.
- [ ] La degradación se da en s/vuelta por compuesto, con su ajuste, su n y el confusor
      compuesto–tramo–combustible escrito.
- [ ] La ventana de undercut sale en vueltas, con el modelo escrito y el supuesto de diferencia
      inicial declarado; se presenta la sensibilidad a ese supuesto.
- [ ] El estudio de coste `L / g` está y dice si la parada se paga o no dentro de la carrera.
- [ ] El contraste con OpenF1 y Jolpica F1 cita URL y licencia, compara con paradas reales y declara
      que el CSV es sintético.
- [ ] La calculadora es un programa con parámetros de entrada: cambiando `L` o `d` devuelve otra
      ventana sin tocar el código.
- [ ] `README.md` reproduce todo con comandos; reejecutar da los mismos parámetros y la misma ventana.

## Entregables

- Código: `cargar.py`, `boxes.py` (pérdida en boxes), `degradacion.py`, `undercut.py` (ventana y
  coste), `contraste.py` y `verificar.py`.
- `data/vueltas-limpias.csv` con la marca de parada y el compuesto por tramo.
- `resultados/parametros.csv` (L y d por compuesto y carrera), `resultados/ventana.csv` (ventana por
  edad y compuesto) y `resultados/contraste-openf1.md`.
- Gráficas estáticas: ritmo contra edad del neumático y ventana frente a la diferencia inicial.
- `README.md` con comandos, supuestos, fuentes reales y límites.

## Rúbrica

| ID | Criterio | Peso | % | Cómo se comprueba |
| --- | --- | --- | --- | --- |
| R1 | calcula la ventana de undercut | 3 | 28 % | autoevaluado: la ventana sale en vueltas, con el modelo escrito y el supuesto de entrada declarado |
| R2 | mide la pérdida en boxes | 3 | 27 % | autoevaluado: la tabla trae las seis restas de la vuelta de parada contra la mediana del tramo |
| R3 | estima la degradación por vuelta | 3 | 27 % | automático: el script ajusta tiempo contra edad con las vueltas verdes y devuelve s/vuelta por compuesto |
| R4 | contrasta con el dato real | 2 | 18 % | autoevaluado: el informe cita OpenF1 y Jolpica F1 con su licencia y declara el límite del sintético |

## Riesgos típicos

- **Incluir la vuelta de parada en el ritmo:** una vuelta de 115 s dentro de una mediana de 92 s
  desplaza el resultado más de 20 s; la pérdida se calcula aparte y no contamina la degradación.
- **Compuesto y tramo confundidos:** el medio siempre es el primer tramo; atribuir toda la diferencia
  al neumático es leer el combustible y la fase de carrera como si fueran goma.
- **Un solo tramo por compuesto:** con una parada por piloto y carrera, la degradación se estima con
  pocas vueltas y sin repetición; el intervalo y el n se escriben.
- **Ventana sin supuesto:** dar un número de vueltas sin declarar la diferencia inicial ni la edad del
  rival convierte una cuenta en una frase.
- **Ignorar el coste:** presentar la ventana como «parar antes es mejor» sin comprobar que la pérdida
  en boxes se paga; con la degradación medida, no se paga dentro de la carrera.
- **Sectores como predictores:** usar `sector1_s`, `sector2_s` y `sector3_s` para «predecir» el tiempo
  de vuelta es aritmética, no un modelo.
- **Contraste fingido:** presentar OpenF1 como si fueran estas vueltas o estas vueltas como telemetría
  oficial; el contraste es cualitativo y con otra resolución.
- **Supuestos de coste a cero:** si la parada no cuesta nada o la degradación es gratis, la ventana
  sale infinita; los dos parámetros son medidas, no constantes de conveniencia.

## Repositorios que te sirven para esto

Consulta documentada (RAG local de Inforepositorios, 2026-11-06):
`python F:\Inforepositorios\consultar.py "estrategia de paradas y undercut en Fórmula 1" -n 5 --json` · o `node tools/sugerir-repos.mjs P63`.

- **F1ReplayTiming** (<https://github.com/adn8naiagent/F1ReplayTiming>) — telemetría sincronizada con la repetición de la carrera: sirve para localizar la vuelta de la parada y leer el ritmo antes y después. Licencia MIT; límite: no calcula undercut ni degradación; exige F1 TV desde el 2026-10-15 según su README.

Solo se pega lo que sirve; el resto de resultados de la consulta se descartó. El contrato del hueco y cómo se rellena están en
[`RAG-REPOSITORIOS.md`](../RAG-REPOSITORIOS.md).
## Enlaces

- [CSV `telemetria-f1`](../../datasets/csv/telemetria-f1.csv)
- [Ficha del dataset](../../datasets/FICHAS.md) — procedencia, checksum y preguntas que permite.
- [Manifiesto del dataset](../../datasets/datasets.json)
- [Catálogo de los datasets](../../datasets/CATALOGO.md)
- [Ficha hermana del CSV](../fichas/telemetria-f1.md) — ritmo, compuesto y parada en tres carreras.
- [P62 · Frenada de dos pilotos en la misma curva](p62-frenada-de-dos-pilotos.md) — el otro proyecto
  de F1 del lote, con la misma fuente real.
