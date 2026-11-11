# P67 · Lakehouse local: bronze, silver y gold con DuckDB — código ejecutable

Un lakehouse pequeño y reproducible: los dos CSV sintéticos entran en **bronze** como parquet crudo, se
tipan y auditan en **silver**, y se agregan en **gold** con tres preguntas contestadas. Todo con DuckDB,
SQL y un runner de Python, y con un cuadro de recuentos que demuestra que no se ha perdido ninguna fila.
Es el código que acompaña a la ficha
[`../../fichas-guardados/p67-lakehouse-duckdb.md`](../../fichas-guardados/p67-lakehouse-duckdb.md).

## Requisitos

- **Python 3.10 o superior** (probado con Python 3.12.10).
- **DuckDB 1.5.6** (probado; cualquier versión `>=1.0` sirve). Se instala en un comando.
- Windows, Linux o macOS: no hay nada específico de la máquina. No hace falta red ni servicios externos.

## Instalación

```powershell
cd proyectos/p67-lakehouse-duckdb/codigo
python -m pip install -r requirements.txt
```

`requirements.txt` solo pide `duckdb` (licencia MIT). El resto es la biblioteca estándar.

## Orden de ejecución

El runner construye las capas en orden. La primera vez, todo de una vez:

```powershell
python lakehouse.py todo
```

Y paso a paso, que es como se aprende:

```powershell
python lakehouse.py bronze      # CSV -> parquet, sin tocar los datos
python lakehouse.py silver      # tipos, categorías y auditoría
python lakehouse.py gold        # tres tablas agregadas
python lakehouse.py recuentos   # cuadro bronze/silver/gold y sumas
python lakehouse.py medir       # EXPLAIN ANALYZE -> resultados/plan.txt
```

`python lakehouse.py limpiar` borra `lakehouse/` y deja la carpeta como recién descargada. Los parquet,
la base `.duckdb` y `resultados/plan.txt` se generan al ejecutar y **no viajan en el ZIP**.

## Cómo se verifica

```powershell
python verificar.py
```

La puerta reconstruye el lakehouse desde cero, ejecuta las cinco capas y comprueba el resultado de
verdad: 180 y 240 filas en bronze y silver, 0 filas malas en la auditoría, 3 tiendas / 6 meses / 3
estados en gold, junio con 29 días, sumas 14.295 unidades y 192.292,08 € iguales entre capas, y el plan
con `TABLE_SCAN` y `HASH_GROUP_BY`. No usa red. Termina en `RESULTADO: VERDE` (código 0) o
`RESULTADO: ROJO` (código 1). La salida real está en
[`resultados/ejemplo-salida.txt`](resultados/ejemplo-salida.txt).

## Datos de ejemplo

- `datos-ejemplo/ventas-mensuales.csv`: **180 filas × 4 columnas** (`fecha`, `tienda`, `unidades`,
  `ingresos`). Una fila es un día de una tienda; 3 tiendas en rotación; 2026-01-01 a 2026-06-29.
- `datos-ejemplo/sensores-planta.csv`: **240 filas × 4 columnas** (`hora`, `temperatura`, `presion`,
  `estado`). 240 horas consecutivas; `marcha` 144, `parada` 78 y `averia` 18.
- Los dos son sintéticos, deterministas y **CC0-1.0**. Son copia literal de
  [`datasets/csv/`](../../../datasets/csv/) del repositorio; los checksums y las definiciones están en
  [`datasets.json`](../../../datasets/datasets.json).

Basta con estos dos CSV: el proyecto se ejecuta sin descargar nada. Para usar datos propios, se copian
en `datos-ejemplo/` con los mismos nombres de columna (o se editan las rutas de `sql/01_bronze.sql`).

## Fuente real y licencia

- **No hay API**: el proyecto es local por diseño y la ficha declara `api: []`.
- Datos: sintéticos, generados con semilla fija por el portal del temario, licencia **CC0-1.0**. No
  proceden de personas ni de terceros; no sirven para conclusiones del mundo real.
- DuckDB: licencia **MIT** (`duckdb` en `requirements.txt`).

## Mapa paso → lección

| Paso del código | Qué se aprende | Lección del temario |
| --- | --- | --- |
| 1 · Base y carpetas | Qué guarda un fichero DuckDB y qué queda fuera | [`DuckDB y analítica local`](../../../conceptos/f04/duckdb-y-analitica-local.md) |
| 2 · Bronze con `COPY` | Parquet como formato de la capa cruda | [`Parquet, Avro y ORC`](../../../conceptos/f04/parquet-avro-orc.md) |
| 3 · Silver tipado y auditoría | Tipos, filtros y por qué se cuentan los rechazos | [`SQL: SELECT y filtros`](../../../conceptos/f03/sql-select-y-filtros.md) |
| 4 · Gold con agregados | `GROUP BY` y grano de una tabla agregada | [`SQL: agregaciones y GROUP BY`](../../../conceptos/f03/sql-agregaciones-y-group-by.md) |
| 5 · Recuentos entre capas | Qué significa que bronze, silver y gold cuadren | [`Arquitectura medallion`](../../../conceptos/f04/arquitectura-medallion.md) |
| 6 · Medir con plan | Leer `EXPLAIN ANALYZE` en vez de mirar un tiempo suelto | [`SQL: índices y planes`](../../../conceptos/f03/sql-indices-y-planes.md) |
| 7 · Verificador offline | Reproducibilidad y contrato de capas | [`Lakehouse y table formats`](../../../conceptos/f04/lakehouse-y-table-formats.md) |

## Estructura

```text
codigo/
├── lakehouse.py            # runner: bronze, silver, gold, recuentos, medición
├── sql/
│   ├── 01_bronze.sql       # COPY de CSV a parquet, todo como texto
│   ├── 02_silver.sql       # tipado, enumeración y vista silver.auditoria
│   ├── 03_gold.sql         # tres tablas agregadas
│   └── 04_recuentos.sql    # vista gold.recuentos
├── datos-ejemplo/          # los dos CSV (CC0-1.0)
├── verificar.py            # la puerta del proyecto
└── resultados/             # ejemplo-salida.txt y plan.txt (generado)
```

## Fallos típicos

- **`ModuleNotFoundError: duckdb`**: no has instalado las dependencias; ejecuta
  `python -m pip install -r requirements.txt` con el mismo Python que lanza el runner.
- **`FileNotFoundError` en el paso bronze**: falta un CSV de `datos-ejemplo/` o el runner no se ejecuta
  desde `codigo/`; `lakehouse.py` fija el directorio de trabajo, así que comprueba los nombres.
- **`Binder Error` en gold**: has lanzado gold sin silver; ejecuta `python lakehouse.py todo` o el orden
  completo.
- **`PermissionError` al limpiar**: otro proceso tiene abierta la base `.duckdb`; ciérralo y reintenta.
- **UnicodeEncodeError al imprimir el plan**: la consola `cp1252` no dibuja las cajas de DuckDB; el plan
  se escribe en `resultados/plan.txt` y se lee desde el fichero.
