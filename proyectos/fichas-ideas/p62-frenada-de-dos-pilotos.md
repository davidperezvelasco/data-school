# P62 · Frenada de dos pilotos en la misma curva

| Campo | Valor |
| --- | --- |
| ID | P62 |
| Ruta | datos |
| Nivel | avanzado |
| Roles | ingeniero de datos, científico de datos |
| Tiempo | 12 h |
| Dataset local | `frenadas-f1` (1200 filas × 8 columnas, CC0-1.0) |
| API real | `openf1` (sin clave; uso educativo y no comercial, sin reclamar la propiedad de los datos de F1) |
| Entregable | repo con la comparación de frenadas y las gráficas por curva |

## Qué demuestra

Que comparas dos pilotos en condiciones equivalentes —misma carrera, misma curva, misma rejilla de
medida— en vez de poner dos curvas al lado. Que estimas una magnitud continua (el punto de frenada) a
partir de diez muestras discretas y declaras la resolución de 20 m que tiene. Y que contrastas un CSV
sintético con una fuente real de F1 sin confundir una con otra.

## Enunciado

El CSV trae 1200 filas: diez carreras, seis curvas, dos pilotos (A y B) y diez muestras de la
aproximación al ápice por combinación. Construye una comparación del **punto de frenada**, la
velocidad de entrada y la agresividad de los dos pilotos **en la misma curva y la misma carrera**, y
cierra con una gráfica por curva en la que se vea la frenada de A frente a la de B.

El detalle que decide la dificultad es que no hay ninguna columna «punto de frenada». Las muestras
están a 210, 190, …, 30 m del ápice: diez posiciones fijas, una cada 20 m. El punto de frenada se
estima —por ejemplo, la primera distancia con `freno_pct` por encima de un umbral— y el umbral hay
que declararlo: en el CSV hay muestras previas con freno del 1–2 % que no son frenada. Cambiar el
umbral mueve el resultado una muestra, es decir 20 m; el informe dice cuánto.

La otra trampa es comparar escenarios. La curva 4 se entra a 265 km/h y la 5 a 160: sus frenadas no
son comparables. La curva 1 es la de referencia del generador (entrada nominal 245 km/h, ápice 95,
frenada de referencia a 190 m) y las demás cambian de una carrera a otra. Por eso toda comparación
declara la misma carrera y la misma curva, y la comprobación automática es esa: cero pares cruzados.

Los datos son locales, sintéticos, con semilla fija y CC0-1.0: no son telemetría de ningún coche. El
contraste real se hace con `openf1` (sin clave; uso educativo y no comercial; OpenF1 no reclama la
propiedad de los datos de F1), y es cualitativo: su rejilla no es esta. El portal no descarga nada en
ejecución.

## Datos y preparación

- **Fichero:** `frenadas-f1.csv`, **1200 filas** y **8 columnas**: `carrera` (R01–R10), `curva` (1–6),
  `piloto` (A, B), `distancia_m`, `velocidad_kmh`, `acelerador_pct`, `freno_pct` y `marcha`.
- **Estructura:** 10 carreras × 6 curvas × 2 pilotos × 10 muestras = 1200 filas; 120 grupos de
  exactamente 10 filas. Clave natural `(carrera, curva, piloto, distancia_m)`, única.
- **Rejilla de medida:** 210, 190, 170, 150, 130, 110, 90, 70, 50 y 30 m al ápice. Es fija: no existe
  una muestra a 200 m ni a 25 m, y no se puede interpolar sin declararlo.
- **Curvas (nominales del generador):** la 1 es la de referencia, 245/95/190; la 2, 205/78/165; la 3,
  180/70/150; la 4, 265/110/205; la 5, 160/62/135; la 6, 230/88/178. La 1 tiene el mismo perfil
  nominal en las diez carreras; comparada entre carreras, las diferencias son del orden del ruido por
  fila, así que no se exige igualdad exacta y la comparación se hace siempre dentro de una carrera.
- **Pilotos:** A frena más tarde (su frenada nominal empieza 12 m más cerca del ápice) y más fuerte
  (freno máximo en torno a 98–99); B frena antes y más suave (74–78). La velocidad de entrada también
  difiere. En una rejilla de 20 m, 12 m no se leen exactos: se ven como un escalón de una muestra.
- **Rangos medidos:** velocidad 83–275 km/h; `freno_pct` 0–99; `acelerador_pct` 0–100; `marcha` 3–8.
  Antes de la frenada el acelerador va al 98–100 %.
- **Lo que no trae:** número de vuelta, tiempo de sesión, neumático, combustible, telemetría continua,
  estado de pista ni clima. No se puede reconstruir la curva entera, solo la ventana muestreada.
- **API real — OpenF1:** <https://api.openf1.org/v1/>. Sin clave. Uso educativo, aprendizaje personal,
  investigación y afición no comercial; otros usos hay que hablarlos con el proyecto. Da vueltas y
  canales reales, pero con otra rejilla: el contraste es cualitativo y se declara.

## Código y lecciones por paso

El proyecto completo está en
[`p62-frenada-de-dos-pilotos/codigo/`](../p62-frenada-de-dos-pilotos/codigo/README.md) y se descarga
entero en
[`p62-frenada-de-dos-pilotos-codigo.zip`](../p62-frenada-de-dos-pilotos/p62-frenada-de-dos-pilotos-codigo.zip).
El README trae instalación, ejecución, verificación y el fallo típico de cada paso; `python verificar.py`
deja el proyecto en verde con **19 comprobaciones** y la salida real está en
`resultados/ejemplo-salida.txt`. El código no descarga nada: el CSV de 1200 muestras viaja en
`datos-ejemplo/` y el contraste con OpenF1 queda documentado con su licencia.

| Paso del código | Qué hace | Lección del temario |
| --- | --- | --- |
| 1 · Cargar y validar | Rejilla, claves y recuentos de un panel largo | [Pandas: fundamentos](../../conceptos/f03/pandas-fundamentos.md) |
| 2 · Declarar el grano | Qué es una fila y qué identifica una vuelta | [Pandas: agrupaciones y joins](../../conceptos/f03/pandas-agrupaciones-y-joins.md) |
| 3 · Misma carrera y curva | Comparar en condiciones equivalentes | [Tests no paramétricos](../../conceptos/f02/tests-no-parametricos.md) |
| 4 · Punto de frenada | Estimar una magnitud con resolución declarada | [Precisión y error numérico](../../conceptos/f01/precision-y-error-numerico.md) |
| 5 · Contaminación del umbral | Por qué «freno > 0» no es una frenada | [Series temporales en pandas](../../conceptos/f03/series-temporales-en-pandas.md) |
| 6 · Agresividad | Separar frenar tarde de frenar fuerte | [Visualización estadística](../../conceptos/f03/visualizacion-estadistica.md) |
| 7 · Contraste real | Citar una API con licencia sin fingir la descarga | [APIs y peticiones HTTP](../../conceptos/f03/apis-y-peticiones-http.md) |

## Roadmap de 3 fases

| Fase | Objetivo | Entregable |
| --- | --- | --- |
| 1 · Datos | declarar el grano y filtrar carrera y curva | tabla por piloto y curva |
| 2 · Comparar | medir punto de frenada y velocidad | comparación de los dos pilotos |
| 3 · Contraste | cotejar con OpenF1 y declarar el límite | informe con el contraste real |

## Hitos

| Hito | Título | Criterio de cierre |
| --- | --- | --- |
| H1 | Declarar el grano | dice qué es una fila y qué identifica la vuelta |
| H2 | Comparar en la misma curva | las vueltas comparadas son de la misma carrera y curva |
| H3 | Medir la frenada | da el punto de frenada y la velocidad de entrada por piloto |
| H4 | Contrastar con OpenF1 | cita la fuente real y declara el límite del CSV sintético |

## Criterios de terminado

> **Criterio del catálogo:** «El repo compara el punto de frenada de los dos pilotos en la misma curva
> y la comprobación de que las vueltas son de la misma carrera sale 0 con el CSV local.»

- [ ] `verificar.py` comprueba 1200 filas, 8 columnas, 10 carreras, 6 curvas, 2 pilotos y 10 muestras
      por grupo, con clave `(carrera, curva, piloto, distancia_m)` única; devuelve 0 solo si cuadra.
- [ ] El grano está declarado: una fila es una muestra de la aproximación, no una vuelta ni una
      frenada completa.
- [ ] Toda comparación entre A y B usa la misma carrera y la misma curva; el script cuenta los pares
      cruzados y el recuento es 0.
- [ ] El punto de frenada se estima desde `freno_pct` y `distancia_m` con un umbral declarado, y el
      informe dice la resolución de 20 m y cuánto cambia el resultado al mover el umbral.
- [ ] La agresividad se mide con freno máximo y velocidad de entrada, separada del punto de frenada:
      frenar más tarde no es frenar más fuerte.
- [ ] La comparación cubre al menos la curva 1 de referencia y una curva de las que varían, con la
      tabla por piloto y la gráfica por curva.
- [ ] El contraste con OpenF1 cita la URL, la licencia y el límite del CSV sintético, sin presentar el
      resultado como telemetría oficial.
- [ ] `README.md` reproduce todo con comandos; reejecutar da las mismas tablas y las mismas gráficas.

## Entregables

- Código: `cargar.py`, `frenadas.py`, `comparar.py`, `contraste-openf1.py` y `verificar.py`.
- `data/frenadas-limpio.csv` con el punto de frenada estimado por grupo, su umbral y su resolución.
- `resultados/por-curva.csv` (A frente a B, misma carrera y curva), `resultados/agresividad.csv` y
  `resultados/contraste-openf1.md`.
- Gráficas estáticas por curva: velocidad, freno y acelerador contra la distancia al ápice.
- `README.md` con comandos, umbral, resolución, fuente real y límites.

## Rúbrica

| ID | Criterio | Peso | % | Cómo se comprueba |
| --- | --- | --- | --- | --- |
| R1 | compara la frenada de los dos pilotos | 3 | 25 % | autoevaluado: la tabla por curva trae A y B con el mismo escenario y la diferencia en metros |
| R2 | sitúa la curva y la distancia | 3 | 25 % | autoevaluado: cada fila del resultado lleva carrera, curva y distancia al ápice en metros |
| R3 | mira velocidad y acelerador | 3 | 25 % | autoevaluado: la comparación incluye velocidad de entrada, deceleración y acelerador a la salida |
| R4 | comprueba la misma carrera | 3 | 25 % | automático: el script cuenta los pares A–B de carreras distintas y falla si no es 0 |

## Riesgos típicos

- **Comparar curvas distintas:** la 4 se entra a 265 km/h y la 5 a 160; sus frenadas no son
  comparables aunque las dos tengan freno y ápice.
- **Comparar carreras distintas:** solo la curva 1 tiene perfil nominal fijo; el resto cambia con la
  carrera, y mezclarlas convierte una diferencia de pilotos en una diferencia de escenario.
- **Umbral de frenada sin declarar:** con `freno_pct > 0` se cuelan muestras del 1–2 % que no son
  frenada; el punto estimado se va una muestra y nadie lo nota.
- **Leer 12 m exactos:** la rejilla es de 20 m; presentar diferencias de metros que el dato no
  resuelve es precisión inventada.
- **Confundir tarde y fuerte:** medir solo el punto de frenada deja fuera la agresividad, y A es más
  tarde y más fuerte a la vez.
- **Tratar las diez muestras como telemetría continua:** no hay datos entre muestras; la curva no se
  reconstruye y cualquier gráfica lo debe decir.
- **Presentar OpenF1 como si fueran estas filas:** el contraste es cualitativo y con otra rejilla; no
  es una validación numérica.
- **Ignorar neumático y pista:** no están en el CSV; cualquier conclusión sobre estilo de pilotaje
  lleva ese límite escrito.

## Repositorios que te sirven para esto

Consulta documentada (RAG local de Inforepositorios, 2026-11-06):
`python F:\Inforepositorios\consultar.py "telemetría de Fórmula 1 y frenadas" -n 5 --json` · o `node tools/sugerir-repos.mjs P62`.

- **F1ReplayTiming** (<https://github.com/adn8naiagent/F1ReplayTiming>) — visualización de telemetría sincronizada con repeticiones de F1: referencia de datos y de interfaz para situar la frenada en su curva. Licencia MIT; límite: desde el 2026-10-15 su README avisa de que F1 exige suscripción F1 TV; ficha automática, sin clonar, instalar ni probar.

Solo se pega lo que sirve; el resto de resultados de la consulta se descartó. El contrato del hueco y cómo se rellena están en
[`RAG-REPOSITORIOS.md`](../RAG-REPOSITORIOS.md).
## Enlaces

- [CSV `frenadas-f1`](../../datasets/csv/frenadas-f1.csv)
- [Ficha del dataset del lote](../../datasets/FICHAS-NUEVOS-2026-11-05.md)
- [Manifiesto del dataset](../../datasets/datasets-nuevos-2026-11-05.json)
- Ficha del portal (solo lectura, no viaja al repositorio):
  `aprender/docs/fichas-proyecto/frenadas-f1.md` — de ahí salen las curvas nominales y los pilotos.
- [P63 · Ventana de undercut: pérdida en boxes y degradación](p63-ventana-de-undercut.md) — el otro
  proyecto de F1 del lote, con la misma fuente real.
