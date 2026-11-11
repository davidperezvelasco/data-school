# P42 · Ingesta incremental idempotente

| Campo | Valor |
| --- | --- |
| ID | P42 |
| Ruta | datos |
| Nivel | avanzado |
| Roles | ingeniero de datos |
| Tiempo | 12 h |
| Dataset local | `f1-clasificacion` (400 filas × 12 columnas, CC0-1.0) |
| API real | `openf1` (sin clave; uso educativo y no comercial), `jolpica-f1` (sin clave; CC BY-NC-SA 4.0 con atribución) |
| Entregable | repo con la ingesta incremental, el bruto y la prueba de repetición |

## Qué demuestra

Que defines el grano de una tabla antes de escribir la primera línea y que sabes convertir ese grano en
una clave de idempotencia. Que una segunda carga no cambia el total, que un 429 se reintenta con espera
declarada y no duplica, y que una respuesta con el esquema roto va a cuarentena en vez de entrar en la
tabla final. Es la pieza de portfolio que enseña ingesta de verdad: no «llamo a la API y guardo».

## Enunciado

El CSV local es una temporada sintética de F1: 20 carreras (`r01`–`r20`) con 20 pilotos cada una, con
tiempo de clasificación por sectores, compuesto, temperatura, puesto final y puntos. Construye una
ingesta que guarde el bruto inmutable, tipado en staging y un hecho por `(carrera, piloto)` que no se
duplique al recargar. Después repite la carga, simula un 429 y fuerza una respuesta con columnas de
menos.

La dificultad está en el incremental, no en leer el CSV. Una marca de agua ingenua —«la última carrera
ingerida»— falla si llega una carrera que no es la última: el CSV se ordena por `r01`…`r20`, pero la
fuente real no garantiza ese orden. Hay que decidir qué significa «nuevo», demostrar que una carrera
atrasada entra igual y que lo ya cargado no se relee. El reintento tiene el mismo problema al revés: si
la escritura no es por clave, el segundo intento duplica.

Lo local es de práctica: el CSV es sintético, con semilla fija y licencia CC0-1.0, y las carreras no
existen. El dato real sale de `openf1` y `jolpica-f1`: la parte de incremental y 429 se demuestra contra
la API o contra respuestas grabadas, y se dice cuál de las dos cosas se ha usado. El CSV se trata como
un snapshot de la forma del payload; no se afirma que venga de la API.

## Datos y preparación

- **Fichero:** [`f1-clasificacion.csv`](../../datasets/csv/f1-clasificacion.csv) — **400 filas** y
  **12 columnas**; sintético, semilla fija y CC0-1.0. Checksum y columnas en
  [`datasets.json`](../../datasets/datasets.json) y en [`FICHAS.md`](../../datasets/FICHAS.md).
- **Estructura:** 20 carreras × 20 pilotos. La clave natural `(carrera, piloto)` es única y no tiene
  nulos; es la clave de idempotencia del hecho. Cinco equipos con cuatro pilotos fijos cada uno: equipo
  y piloto van confundidos.
- **`posicion_quali` es derivada:** coincide con el rango de `vuelta_quali_s`, salvo dos parejas con
  tiempo idéntico (carreras `r01` y `r05`) donde el desempate es arbitrario. Ordenar por tiempo y
  comparar es una comprobación de la auditoría, no un cálculo del pipeline.
- **Sectores:** `sector1_s + sector2_s + sector3_s ≈ vuelta_quali_s` (milésimas de redondeo). Son un
  desglose del mismo dato, no tres campos independientes.
- **`posicion_final` no es una permutación:** hay puestos repetidos dentro de una carrera (hasta siete
  duplicados en algunas). En 11 carreras hay un único primero y en 9 no. El esquema tiene que admitir
  el empate sin romperse.
- **`puntos` es función determinista de `posicion_final`** (25-18-15-12-10-8-6-4-2-1, cero a partir del
  11.º). Validar esa relación es parte de la auditoría; no es una columna libre.
- **Lo que no hay:** paradas, vueltas de carrera, edad del neumático, tiempos por vuelta ni fecha de
  sesión. No hay campo de tiempo de ingesta: la marca de agua se construye con lo que sí existe.
- **API real — `openf1` (OpenF1):** <https://api.openf1.org/v1/>. Sin clave. Uso educativo, aprendizaje
  personal, investigación y afición no comercial; OpenF1 declara no reclamar la propiedad de los datos,
  marcas ni retransmisiones de F1. La ruta concreta de cada sesión se consulta en su documentación; el
  contrato de la ingesta se escribe contra la URL base.
- **API real — `jolpica-f1` (Jolpica F1):** <https://api.jolpi.ca/ergast/f1/>. Sin clave. Datos bajo
  CC BY-NC-SA 4.0: uso no comercial, atribución y compartir igual; el código del proyecto es Apache-2.0.
- **Ensayo del 429:** se hace con un servidor local o una respuesta grabada que devuelve 429, para que
  la prueba sea reproducible sin depender de la red ni del ritmo del proveedor. La política de espera y
  el máximo de reintentos se declaran en el README.

## Código y lecciones por paso

El proyecto completo está en
[`p42-ingesta-incremental/codigo/`](../p42-ingesta-incremental/codigo/README.md) y se descarga entero en
[`p42-ingesta-incremental-codigo.zip`](../p42-ingesta-incremental/p42-ingesta-incremental-codigo.zip).
`python verificar.py` deja **26 comprobaciones** en verde: primera carga de 400 filas, repetición con
0 nuevas, huecos con carrera atrasada, 429 con esperas `[1, 2]` y cuarentena por esquema roto. La salida
real está en `resultados/ejemplo-salida.txt`.

| Paso del código | Qué hace | Lección del temario |
| --- | --- | --- |
| 1 · Snapshot como texto | Lee el payload sin tipar y lo declara como forma | [ETL frente a ELT](../../conceptos/f04/etl-vs-elt.md) |
| 2 · Lotes por carrera | Agrupa por carrera, la unidad del incremental | [Ingesta incremental y CDC](../../conceptos/f04/ingesta-incremental-y-cdc.md) |
| 3 · Páginas y bruto | Recorre en páginas y guarda el bruto con `sha256` | [Arquitectura medallion](../../conceptos/f04/arquitectura-medallion.md) |
| 4 · Esquema y tipos | Contrato de 12 columnas y rechazo con motivo | [Contratos de datos](../../conceptos/f04/contratos-de-datos.md) |
| 5 · 429 y reintentos | Espera declarada y máximo de intentos | [Rate limit y caché de API](../../conceptos/f03/rate-limit-y-cache-de-api.md) |
| 6 · Dedupe y marca de agua | Clave `(carrera, piloto)` y huecos de la fuente | [Idempotencia y reintentos](../../conceptos/f04/idempotencia-y-reintentos.md) |
| 7 · Cuarentena | Guarda el payload roto y no avanza la marca | [Calidad y SLAs](../../conceptos/f04/calidad-y-slas.md) |
| 8 · Verificador | Recuentos y modo offline como contrato | [Registro de esquemas](../../conceptos/f04/registro-de-esquemas.md) |

## Roadmap de 3 fases

| Fase | Objetivo | Entregable |
| --- | --- | --- |
| 1 · Clave | definir el grano y la clave de idempotencia | contrato del grano con su clave |
| 2 · Ingesta | cargar solo lo nuevo y guardar el bruto | tabla incremental y bruto con fecha |
| 3 · Ensayo | repetir, simular un 429 y romper el esquema | prueba de repetición y cuarentena |

## Hitos

| Hito | Título | Criterio de cierre |
| --- | --- | --- |
| H1 | Definir la clave | dice qué columnas identifican una fila y por qué es idempotente |
| H2 | Cargar solo lo nuevo | usa una marca de agua para no releer lo ya cargado |
| H3 | Tratar el 429 | declara espera y máximo de reintentos sin duplicar |
| H4 | Mandar a cuarentena | una respuesta con columnas de menos no entra en la tabla final |

## Criterios de terminado

> **Criterio del catálogo:** «La segunda ejecución deja 0 filas nuevas, el reintento tras un 429 no
> duplica y la cuarentena registra lo que rompe el esquema.»

- [ ] El validador comprueba 400 filas, 12 columnas, 20 carreras, 20 pilotos y la clave
      `(carrera, piloto)` única; devuelve 0 solo si todo cuadra.
- [ ] El bruto se guarda inmutable, con fecha de descarga y `sha256`; el staging tipa las 12 columnas y
      rechaza un tipo que no encaja.
- [ ] La segunda ejecución deja **0 filas nuevas** y el total sigue en 400; el recuento por carrera
      coincide con el de la primera.
- [ ] El ensayo del 429 registra cada intento con su espera, se detiene en el máximo declarado y el
      total de filas no cambia.
- [ ] Una respuesta con columnas de menos acaba en cuarentena con el payload original guardado, y la
      tabla final no gana ni pierde filas.
- [ ] La marca de agua está escrita y probada con una carrera atrasada: entra una vez y no se relee.
- [ ] `README.md` reproduce las tres pruebas con comandos y reejecutar da los mismos recuentos.

## Entregables

- Código: `ingerir.py` (llamada, reintentos y escritura por clave), `staging.py` (tipado y validación),
  `cuarentena.py`, `verificar.py`.
- `data/raw/` con el bruto y su fecha, y `data/f1-clasificacion.csv` con el hecho limpio.
- `resultados/repeticion.json` (antes y después de la segunda carga), `resultados/429.json` (intentos y
  esperas), `resultados/cuarentena.json` (motivo y payload de cada rechazo).
- `resultados/auditoria.csv` con carrera, filas leídas, filas nuevas y resultado.
- `README.md` con comandos, contrato del grano, marca de agua, política de reintentos y licencias.

## Rúbrica

| ID | Criterio | Peso | % | Cómo se comprueba |
| --- | --- | --- | --- | --- |
| R1 | define una clave de idempotencia | 3 | 25 % | automático: la tabla sale con `(carrera, piloto)` única y el verificador recuenta duplicados a 0 |
| R2 | hace la carga incremental | 3 | 25 % | autoevaluado: hay marca de agua escrita y el ensayo con carrera atrasada demuestra qué entra |
| R3 | trata el 429 con reintentos | 3 | 25 % | autoevaluado: el registro del 429 enseña espera, número de intentos y total de filas sin cambios |
| R4 | usa cuarentena para el esquema roto | 3 | 25 % | autoevaluado: el payload roto está en cuarentena con su motivo y no en la tabla final |

## Riesgos típicos

- **Clave incompleta:** usar solo `carrera` o solo `piloto` como clave duplica o pisa filas; la clave es
  la pareja `(carrera, piloto)`.
- **Sobrescribir en vez de insertar:** un `INSERT OR REPLACE` sin clave declarada hace que el reintento
  parezca idempotente y destruya la fila buena con una respuesta parcial.
- **Marca de agua por el último lote:** si la fuente entrega una carrera atrasada, el filtro
  `> última` la descarta para siempre; el incremental tiene que admitir huecos.
- **Reintentar sin espera:** tres llamadas seguidas tras un 429 gastan cuota y agravan el bloqueo; la
  espera creciente y el máximo de intentos van declarados.
- **Cuarentena que pierde el original:** guardar solo el error impide reprocesar; se guarda el payload
  recibido y el motivo del rechazo.
- **Duplicar en el staging:** cargar el CSV dos veces en staging sin clave genera el doble de filas y el
  hecho parece correcto porque la clave lo absorbe; el recuento del staging también se comprueba.
- **Confundir el CSV con la API:** el CSV es la forma del payload; decir que viene de OpenF1 sin haberlo
  descargado es falso y se nota en el bruto.
- **Licencia de la fuente:** `jolpica-f1` es CC BY-NC-SA 4.0 y `openf1` no es comercial; atribuir y no
  revender forma parte del entregable.

## Repositorios que te sirven para esto

Consulta documentada (RAG local de Inforepositorios, 2026-11-06):
`python F:\Inforepositorios\consultar.py "ingesta incremental idempotente desde una API" -n 5 --json` · o `node tools/sugerir-repos.mjs P42`.

La consulta no devolvió repositorios que sirvan para este proyecto (2026-11-06). El catálogo de Inforepositorios
pesa hoy hacia herramientas de agentes e IA local, y aquí hace falta ingesta incremental e idempotente. Se deja la consulta para
repetirla cuando el catálogo crezca; no se rellena con ruido. El contrato del hueco está en
[`RAG-REPOSITORIOS.md`](../RAG-REPOSITORIOS.md).
## Enlaces

- [CSV `f1-clasificacion`](../../datasets/csv/f1-clasificacion.csv)
- [Ficha del dataset](../fichas/f1-clasificacion.md)
- [Manifiesto de los datasets](../../datasets/datasets.json)
- [Fichas por dataset](../../datasets/FICHAS.md)
- [P47 · DAG con reintentos](p47-dag-con-reintentos.md) — la otra mitad del oficio: orquestar y auditar.
- [Código y lecciones del proyecto](../p42-ingesta-incremental/codigo/README.md) ·
  [ZIP para descargar](../p42-ingesta-incremental/p42-ingesta-incremental-codigo.zip)
- [Plantilla de las fichas](../fichas-ideas/PLANTILLA.md)
