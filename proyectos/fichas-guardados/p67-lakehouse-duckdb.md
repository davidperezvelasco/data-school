# P67 · Lakehouse local: bronze, silver y gold con DuckDB

| Campo | Valor |
| --- | --- |
| ID | P67 |
| Ruta | datos |
| Nivel | avanzado |
| Roles | ingeniero de datos, científico de datos |
| Tiempo | 10 h |
| Dataset local | `ventas-mensuales` (180 filas × 4 columnas, CC0-1.0) y `sensores-planta` (240 filas × 4 columnas, CC0-1.0) |
| API real | Ninguna: solo el CSV local |
| Entregable | lakehouse con las capas bronze, silver y gold y un cuadro de recuentos entre capas |

## Qué demuestra

Que construyes un lakehouse pequeño y reproducible con una sola herramienta: DuckDB para leer, tipar y
agregar, y parquet como formato de la capa cruda. Que cada capa tiene un contrato —bronze guarda el dato
como llegó, silver lo tipa y audita, gold responde una pregunta— y que los recuentos entre capas se
comprueban con SQL, no con una impresión. Y que mides una consulta mirando el plan, no una cifra suelta.

## Enunciado

Monta un lakehouse local de dos fuentes con **DuckDB** y tres capas. **Bronze** guarda los dos CSV tal
como llegan, en parquet y con todas las columnas como texto. **Silver** los tipa (fecha, enteros,
decimales, categorías) y audita las filas que no convierten. **Gold** contiene tres tablas agregadas que
responden preguntas: ventas por tienda, ventas por mes y temperatura media por estado del sensor. Cierra
con un cuadro de recuentos entre capas y una consulta medida con su plan de ejecución.

La dificultad no está en escribir SQL: está en que las capas signifiquen algo. Un bronze que ya viene
tipado no es bronze: si el CSV cambia de formato, la carga se rompe. Un silver que filtra filas malas sin
contarlas pierde datos en silencio. Y un gold que no agrega no responde nada: la comprobación entre
capas no es «gold tiene las mismas filas que silver», porque por diseño tiene menos; es «los grupos son
los declarados y las sumas de gold coinciden con las de silver».

La segunda dificultad es que las dos fuentes **no se pueden unir**. Ventas tiene una fila por día y
tienda; sensores tiene una fila por hora desde el inicio, sin fecha. No hay clave común: unirlas por
posición o por número de fila multiplica registros y fabrica una relación que no existe. El lakehouse
las mantiene separadas y lo declara.

El dato es local, sintético y CC0-1.0: sirve para practicar el método, no para conclusiones de negocio.
No hay API: el lakehouse se construye **solo con el CSV local**.

## Datos y preparación

- **Fichero de ventas:** [`ventas-mensuales.csv`](../../datasets/csv/ventas-mensuales.csv) — **180 filas**
  y **4 columnas**; sintético, determinista y CC0-1.0. Checksum
  `sha256:afa71a0b0ae0189e863247ff5a25f4ebe1836742ac7686f929d6a42565ecf7f6`.
- **Columnas de ventas:** `fecha` (ISO 8601), `tienda` (texto), `unidades` (entero) e `ingresos`
  (decimal, EUR). Una fila es un día de una tienda; hay 3 tiendas en rotación y 60 filas por tienda.
  Rango del 2026-01-01 al 2026-06-29, con **junio incompleto** (29 días).
- **Totales medidos de ventas:** 14.295 unidades y 192.292,08 €. Por tienda: `centro` 4.892 unidades y
  65.279,56 €, `norte` 4.651 y 62.803,88 €, `sur` 4.752 y 64.208,64 €. Por mes: 6 filas, de enero a
  junio; junio suma 29 días y no es comparable con un mes completo.
- **Fichero de sensores:** [`sensores-planta.csv`](../../datasets/csv/sensores-planta.csv) — **240
  filas** y **4 columnas**; sintético, determinista y CC0-1.0. Checksum
  `sha256:151ed407852ef5ae874afeb18302fa9300a58f090f1302c876422f30732617aa`.
- **Columnas de sensores:** `hora` (entero, 0–239), `temperatura` (decimal, °C), `presion` (decimal, bar)
  y `estado` (texto). 240 horas consecutivas, sin fecha: la hora 0 es el inicio del registro, no una hora
  del día.
- **Rangos y estados medidos:** temperatura 62,89–94,13 °C (media 71,44) y presión 3,53–5,54 bar (media
  4,13). Estados: `marcha` 144 filas, `parada` 78 y `averia` 18. La avería ocupa 18 horas consecutivas
  (150–167), con temperatura media 91,15 °C y presión media 5,29 bar, frente a 69,82 °C y 4,06 bar en
  marcha.
- **Lo que no hay:** en ventas, producto, precio unitario, cliente ni costes; en sensores, fecha,
  identificador de equipo ni varias plantas. Y no hay **ninguna clave común** entre las dos tablas.
- **Manifiesto y fichas:** checksums y definiciones en [`datasets.json`](../../datasets/datasets.json) y
  [`FICHAS.md`](../../datasets/FICHAS.md); ambos conjuntos son sintéticos y no admiten conclusiones del
  mundo real.
- **Sin API:** el catálogo no asigna fuente externa a este proyecto; las dos fuentes son CSV locales y
  el lakehouse se construye **solo con el CSV local**.

## Cómo se hace, paso a paso

**Paso 1 · Fija el inventario y el contrato de capas.** Antes de escribir SQL, una tabla en
`DECISIONES.md`: qué fuente entra, en qué formato queda en cada capa, con qué grano y qué pregunta
responde el gold. Sin esa tabla, las capas se llenan de tablas que nadie sabe para qué están.

```text
fuente       bronze (parquet crudo)     silver (tipado)      gold (agregado)              filas gold
ventas       bronze/ventas.parquet      silver.ventas        ventas_por_tienda             3
                                                             ventas_por_mes                6
sensores     bronze/sensores.parquet    silver.sensores      sensores_por_estado           3
```

```powershell
python -m pip install duckdb
New-Item -ItemType Directory -Force lakehouse\bronze, lakehouse\silver, lakehouse\gold | Out-Null
```

Salida esperada: `Successfully installed duckdb-…` y los tres directorios creados. **Fallo típico:**
instalar DuckDB en un Python distinto del que ejecuta el proyecto; se nota en un `ModuleNotFoundError` al
lanzar el runner.

**Paso 2 · Carga bronze con `COPY`, sin transformar nada.** Bronze conserva el dato como llegó: todas
las columnas se leen como texto (`all_varchar = true`) y se escriben a parquet. Los tipos se deciden en
silver, no aquí. El runner se ejecuta desde la carpeta del proyecto, dos niveles por debajo de la raíz
del repositorio; por eso los CSV quedan en `../../datasets/csv/`.

```sql
-- sql/01_bronze.sql
COPY (SELECT * FROM read_csv('../../datasets/csv/ventas-mensuales.csv',
                             header = true, all_varchar = true))
  TO 'lakehouse/bronze/ventas.parquet' (FORMAT PARQUET, COMPRESSION ZSTD);

COPY (SELECT * FROM read_csv('../../datasets/csv/sensores-planta.csv',
                             header = true, all_varchar = true))
  TO 'lakehouse/bronze/sensores.parquet' (FORMAT PARQUET, COMPRESSION ZSTD);
```

```powershell
python lakehouse.py bronze
```

Salida esperada: `bronze: ventas 180 filas · sensores 240 filas`. **Fallo típico:** olvidar
`all_varchar = true` y dejar que DuckDB adivine los tipos; el bronze deja de ser crudo y una columna con
un valor raro tumba la carga entera.

**Paso 3 · Tipa silver y audita lo que no convierte.** Primero se cuentan las filas que fallarían; si el
recuento es 0, el filtro del silver no pierde nada. Sin esa auditoría, un `WHERE` puede borrar filas en
silencio.

```sql
-- sql/02_silver.sql
CREATE SCHEMA IF NOT EXISTS silver;

CREATE OR REPLACE TABLE silver.ventas AS
SELECT CAST(fecha AS DATE) AS fecha,
       tienda,
       CAST(unidades AS INTEGER) AS unidades,
       CAST(ingresos AS DECIMAL(10, 2)) AS ingresos
FROM 'lakehouse/bronze/ventas.parquet'
WHERE try_cast(fecha AS DATE) IS NOT NULL
  AND try_cast(unidades AS INTEGER) IS NOT NULL
  AND try_cast(ingresos AS DECIMAL(10, 2)) IS NOT NULL;

SELECT count(*) AS filas_malas
FROM 'lakehouse/bronze/ventas.parquet'
WHERE try_cast(fecha AS DATE) IS NULL
   OR try_cast(unidades AS INTEGER) IS NULL
   OR try_cast(ingresos AS DECIMAL(10, 2)) IS NULL;
```

Salida esperada: `filas_malas = 0` y `silver.ventas` con 180 filas. Se repite con sensores
(`hora` entero, `temperatura` y `presion` decimales, `estado` en `('marcha', 'parada', 'averia')`) y la
salida esperada es 240 filas. **Fallo típico:** escribir `CAST` en vez de `try_cast` y no llegar a contar
nada, o fiarse de que la categoría se llama igual y perder en silencio las filas con tilde.

**Paso 4 · Construye el gold con una tabla por pregunta.** Cada tabla responde una pregunta concreta y
su grano se declara: tienda, mes y estado. Nada de un gold con la misma granularidad que silver.

```sql
-- sql/03_gold.sql
CREATE SCHEMA IF NOT EXISTS gold;

CREATE OR REPLACE TABLE gold.ventas_por_tienda AS
SELECT tienda, count(*) AS dias, sum(unidades) AS unidades, sum(ingresos) AS ingresos
FROM silver.ventas GROUP BY tienda ORDER BY tienda;

CREATE OR REPLACE TABLE gold.ventas_por_mes AS
SELECT date_trunc('month', fecha) AS mes, count(*) AS dias,
       sum(unidades) AS unidades, sum(ingresos) AS ingresos
FROM silver.ventas GROUP BY 1 ORDER BY 1;

CREATE OR REPLACE TABLE gold.sensores_por_estado AS
SELECT estado, count(*) AS horas,
       round(avg(temperatura), 2) AS temperatura_media,
       round(avg(presion), 2) AS presion_media
FROM silver.sensores GROUP BY estado ORDER BY estado;
```

Salida esperada: `ventas_por_tienda` con 3 filas y los totales de arriba (centro 4.892 unidades y
65.279,56 €), `ventas_por_mes` con 6 filas y junio en 29 días, y `sensores_por_estado` con `averia`
18 horas y 91,15 °C de media frente a 69,82 °C en `marcha`. **Fallo típico:** sumar `ingresos` en
`FLOAT` y comparar con `==`; el total baila céntimos. Se usa `DECIMAL` y se compara redondeado a 2
decimales.

**Paso 5 · Cuadra los recuentos y las sumas entre capas.** El cuadro tiene dos comprobaciones distintas:
bronze y silver deben tener el mismo número de filas en cada fuente; gold debe tener los grupos
declarados y sus sumas deben coincidir con silver.

```sql
SELECT 'ventas' AS fuente,
       (SELECT count(*) FROM 'lakehouse/bronze/ventas.parquet') AS bronze,
       (SELECT count(*) FROM silver.ventas) AS silver,
       (SELECT count(*) FROM gold.ventas_por_tienda) AS grupos_gold
UNION ALL
SELECT 'sensores',
       (SELECT count(*) FROM 'lakehouse/bronze/sensores.parquet'),
       (SELECT count(*) FROM silver.sensores),
       (SELECT count(*) FROM gold.sensores_por_estado);

SELECT (SELECT sum(unidades) FROM silver.ventas)          AS silver_unidades,
       (SELECT sum(unidades) FROM gold.ventas_por_tienda) AS gold_unidades,
       (SELECT sum(ingresos) FROM silver.ventas)          AS silver_ingresos,
       (SELECT sum(ingresos) FROM gold.ventas_por_tienda) AS gold_ingresos;
```

Salida esperada: `ventas 180 180 3` y `sensores 240 240 3`; en la segunda consulta, 14.295 unidades y
192.292,08 € a los dos lados. **Fallo típico:** exigir que gold tenga 180 filas, que es imposible por
diseño, o comparar solo recuentos y no las sumas: el recuento puede cuadrar con un `JOIN` que duplica
importes.

**Paso 6 · Mide una consulta, con plan.** Abre la base, ejecuta `EXPLAIN ANALYZE` y lee el plan: qué
fichero o tabla se escanea y dónde se agrupa. Con 180 filas, el tiempo es de milisegundos; lo que se
aprende es el plan, no la cifra.

```powershell
python lakehouse.py medir
```

Salida esperada: un plan con `TABLE_SCAN` sobre `silver.ventas` y un `HASH_GROUP_BY` por tienda, con el
tiempo total en milisegundos (en la prueba del 2026-11-06, 0,0285 s para 180 filas). **Fallo típico:**
medir la primera consulta después de abrir la conexión (incluye el arranque); presentar los milisegundos
de 180 filas como si fueran un benchmark; o imprimir el plan lleno de caracteres de caja en una consola
`cp1252`, que revienta con `UnicodeEncodeError`; se guarda a un fichero UTF-8 y se cita el fichero.

**Paso 7 · Cierra con un verificador y documenta.** `verificar.py` repite los recuentos, las sumas y la
existencia de las tres capas, y devuelve 0 solo si todo cuadra. Es lo que permite repetir el lakehouse
desde cero sin depender de la memoria.

```powershell
python verificar.py
```

Salida esperada: `bronze ventas 180 · silver 180 · gold 3/6`, `bronze sensores 240 · silver 240 · gold
3`, `sumas: 192292.08 = 192292.08`, `OK` y código de salida 0. **Fallo típico:** un verificador que solo
cuenta filas; el recuento de silver cuadra aunque las sumas estén mal por un `JOIN` o un `GROUP BY`
duplicado.

## Código y lecciones por paso

El proyecto completo está en [`p67-lakehouse-duckdb/codigo/`](../p67-lakehouse-duckdb/codigo/README.md)
y se descarga entero en
[`p67-lakehouse-duckdb-codigo.zip`](../p67-lakehouse-duckdb/p67-lakehouse-duckdb-codigo.zip). El README
trae instalación, orden de ejecución y el fallo típico de cada paso; `python verificar.py` deja el
lakehouse en verde con 14 comprobaciones y la salida real está en `resultados/ejemplo-salida.txt`.

| Paso del código | Qué hace | Lección del temario |
| --- | --- | --- |
| 1 · Base y carpetas | Abre el `.duckdb` y prepara bronze, silver y gold | [DuckDB y analítica local](../../conceptos/f04/duckdb-y-analitica-local.md) |
| 2 · Bronze con `COPY` | CSV a parquet, todas las columnas como texto | [Parquet, Avro y ORC](../../conceptos/f04/parquet-avro-orc.md) |
| 3 · Silver tipado | Tipos, categorías y auditoría de rechazos | [SQL: SELECT y filtros](../../conceptos/f03/sql-select-y-filtros.md) |
| 4 · Gold con agregados | Tres tablas que responden tres preguntas | [SQL: agregaciones y GROUP BY](../../conceptos/f03/sql-agregaciones-y-group-by.md) |
| 5 · Recuentos entre capas | Bronze = silver y sumas de gold = silver | [Arquitectura medallion](../../conceptos/f04/arquitectura-medallion.md) |
| 6 · Medir con plan | `EXPLAIN ANALYZE` y lectura del plan | [SQL: índices y planes](../../conceptos/f03/sql-indices-y-planes.md) |
| 7 · Verificador offline | La puerta reconstruye y comprueba el contrato | [Lakehouse y table formats](../../conceptos/f04/lakehouse-y-table-formats.md) |

## Roadmap de 3 fases

| Fase | Objetivo | Entregable |
| --- | --- | --- |
| 1 · Bronze | cargar los dos CSV en parquet sin tocar los datos | dos parquet con 180 y 240 filas |
| 2 · Silver | tipar, validar y auditar las filas que no convierten | tablas silver con 180 y 240 filas y 0 rechazos |
| 3 · Gold y medida | agregar por tienda, mes y estado, cuadrar y medir | tres tablas gold, cuadro de recuentos y plan de una consulta |

## Hitos

| Hito | Título | Criterio de cierre |
| --- | --- | --- |
| H1 | Inventario y contrato de capas | cada fuente y cada capa tienen ruta, grano y pregunta declarada |
| H2 | Bronze sin transformar | los dos parquet conservan 180 y 240 filas con las columnas como texto |
| H3 | Silver tipado y auditado | cada columna tiene tipo y la auditoría de `try_cast` da 0 filas malas |
| H4 | Gold con preguntas | las tres tablas tienen 3, 6 y 3 filas y sus totales cuadran con silver |
| H5 | Recuentos y medición | bronze = silver por fuente, sumas de gold = silver y una consulta medida con su plan |

## Criterios de terminado

> **Criterio del catálogo (lote de guardados):** «El lakehouse se recrea desde cero con un comando; bronze
> conserva las filas originales, silver las tipa sin perder ninguna y gold responde con agregados; el
> cuadro de recuentos cuadra y una consulta se mide con su plan.»

- [ ] `lakehouse/lakehouse.duckdb` y los parquet de bronze se regeneran desde cero con un comando, sin
      pasos manuales ni ficheros intermedios a mano.
- [ ] Bronze conserva las 180 y 240 filas con todas las columnas como texto; el contrato de tipos está en
      silver, no en bronze.
- [ ] La auditoría de `try_cast` da 0 filas malas en las dos fuentes y el recuento está guardado.
- [ ] Silver tiene 180 filas de ventas y 240 de sensores, con fecha, enteros y decimales correctos.
- [ ] Gold tiene 3 tiendas, 6 meses y 3 estados; la tabla de meses advierte de que junio tiene 29 días.
- [ ] El cuadro de recuentos cuadra bronze = silver por fuente y las sumas de gold igualan a silver
      (14.295 unidades y 192.292,08 €), también tras reejecutar.
- [ ] Una consulta se mide con `EXPLAIN ANALYZE`; el informe separa plan de tiempo y no presenta 180
      filas como benchmark.
- [ ] `verificar.py` devuelve 0 y `README.md` reproduce el lakehouse con comandos y límites.

## Entregables

- `lakehouse.py` (runner de las capas) y `sql/01_bronze.sql`, `sql/02_silver.sql`, `sql/03_gold.sql`.
- `lakehouse/bronze/ventas.parquet` y `lakehouse/bronze/sensores.parquet` (capa cruda).
- `lakehouse/lakehouse.duckdb` con los esquemas `silver` y `gold`.
- `resultados/recuentos.csv` (bronze, silver, grupos de gold y sumas por fuente) y `resultados/plan.txt`
  con la salida de `EXPLAIN ANALYZE`.
- `DECISIONES.md` con el contrato de capas y `README.md` con comandos, versiones y límites.

## Rúbrica

| ID | Criterio | Peso | % | Cómo se comprueba |
| --- | --- | --- | --- | --- |
| R1 | carga bronze sin transformar | 3 | 23 % | autoevaluado: los parquet de bronze tienen 180 y 240 filas y todas las columnas como texto |
| R2 | tipa silver sin perder filas | 3 | 23 % | autoevaluado: cada columna tiene tipo y la auditoría de `try_cast` da 0 rechazos |
| R3 | construye gold con agregados | 2 | 15 % | autoevaluado: hay tres tablas gold con grano declarado y 3, 6 y 3 filas |
| R4 | cuadra recuentos entre capas | 3 | 24 % | automático: el verificador compara recuentos y sumas y devuelve 0 solo si cuadran |
| R5 | mide y documenta una consulta | 2 | 15 % | autoevaluado: `plan.txt` trae un `EXPLAIN ANALYZE` y el informe lee el plan, no solo el tiempo |

## Riesgos típicos

- **Bronze tipado de más:** dejar que el CSV se lea con tipos adivinados convierte bronze en silver y
  rompe la carga cuando el formato cambia.
- **Silver que pierde filas en silencio:** filtrar con `WHERE` sin contar las filas descartadas deja un
  lakehouse que cuadra consigo mismo y no con el origen.
- **Gold sin agregar:** copiar silver en gold no responde ninguna pregunta y hace creer que la capa
  existe.
- **Comparar filas de gold con silver:** gold tiene menos filas por diseño; la igualdad se comprueba en
  los grupos y en las sumas, no en el recuento total.
- **Unir las dos fuentes:** ventas y sensores no comparten clave; un `JOIN` por número de fila cruza 180
  con 240 y multiplica registros.
- **Céntimos en `FLOAT`:** sumar importes como coma flotante y comparar con igualdad produce diferencias
  de céntimos que parecen un error de datos.
- **Base sucia entre ejecuciones:** añadir tablas sin `CREATE OR REPLACE` deja restos de la ejecución
  anterior y los recuentos dejan de ser reproducibles.
- **Medir la primera consulta:** incluye apertura de conexión y caché fría; se mide después de calentar y
  se repite.

## Repositorios que te sirven para esto

Consulta al RAG local de Inforepositorios (2026-11-06):
`python F:\Inforepositorios\consultar.py "lakehouse local con DuckDB y capas bronze silver gold" -n 5 --json` · o `node tools/sugerir-repos.mjs P67`.

La consulta no devolvió repositorios que sirvan para esta lección. Los cinco candidatos fueron
herramientas de escritorio o de memoria para agentes, un servicio que convierte SQL en endpoints REST
(FSL-1.1-MIT), un espacio de trabajo local con ontología que declara Windows sin probar y descarga varios
GB, y un guardado de TikTok sobre lakehouse que no es un repositorio. Ninguno enseña el patrón
bronze/silver/gold con DuckDB; para eso sirve la documentación oficial de `read_csv`, `COPY TO` y parquet,
que no es un repositorio. El contrato del hueco está en [`RAG-REPOSITORIOS.md`](../RAG-REPOSITORIOS.md).

## Enlaces

- [CSV `ventas-mensuales`](../../datasets/csv/ventas-mensuales.csv) ·
  [CSV `sensores-planta`](../../datasets/csv/sensores-planta.csv)
- [Fichas de los 10 datasets](../../datasets/FICHAS.md) ·
  [Manifiesto de los datasets](../../datasets/datasets.json)
- [P68 · GitHub como fuente de datos](p68-github-fuente-de-datos.md) — la otra forma de llenar una capa
  bronze: una API con paginación y cuota.
- [Código y lecciones del proyecto](../p67-lakehouse-duckdb/codigo/README.md) ·
  [ZIP para descargar](../p67-lakehouse-duckdb/p67-lakehouse-duckdb-codigo.zip)
- [Índice del lote](README.md)
