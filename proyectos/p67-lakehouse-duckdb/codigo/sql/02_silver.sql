-- Paso 3 · Tipa silver y audita lo que no convierte
-- Por qué: los tipos se deciden aquí, no en bronze; y antes de filtrar se cuentan las filas que
--          fallarían. Sin esa auditoría, un WHERE puede borrar filas en silencio.
-- Salida esperada: "silver: ventas 180 filas · sensores 240 filas · filas malas 0 y 0"
-- Si falla: Conversion Error → mira `silver.auditoria`; si hay filas malas, el detalle está en el
--            recuento de la vista, no en un error a mitad de la carga.
CREATE SCHEMA IF NOT EXISTS silver;

-- Ventas: fecha, entero y decimal. La clave natural `fecha` sigue siendo única.
CREATE OR REPLACE TABLE silver.ventas AS
SELECT CAST(fecha AS DATE) AS fecha,
       CAST(tienda AS VARCHAR) AS tienda,
       CAST(unidades AS INTEGER) AS unidades,
       CAST(ingresos AS DECIMAL(10, 2)) AS ingresos
FROM 'lakehouse/bronze/ventas.parquet'
WHERE try_cast(fecha AS DATE) IS NOT NULL
  AND try_cast(unidades AS INTEGER) IS NOT NULL
  AND try_cast(ingresos AS DECIMAL(10, 2)) IS NOT NULL;

-- Sensores: hora entera, magnitudes decimales y estado dentro de la enumeración observada.
CREATE OR REPLACE TABLE silver.sensores AS
SELECT CAST(hora AS INTEGER) AS hora,
       CAST(temperatura AS DECIMAL(5, 2)) AS temperatura,
       CAST(presion AS DECIMAL(4, 2)) AS presion,
       CAST(estado AS VARCHAR) AS estado
FROM 'lakehouse/bronze/sensores.parquet'
WHERE try_cast(hora AS INTEGER) IS NOT NULL
  AND try_cast(temperatura AS DECIMAL(5, 2)) IS NOT NULL
  AND try_cast(presion AS DECIMAL(4, 2)) IS NOT NULL
  AND estado IN ('marcha', 'parada', 'averia');

-- Auditoría de bronze: cuántas filas de cada fuente no habrían pasado el filtro de silver.
CREATE OR REPLACE VIEW silver.auditoria AS
SELECT 'ventas' AS fuente,
       count(*) AS filas_malas
FROM 'lakehouse/bronze/ventas.parquet'
WHERE try_cast(fecha AS DATE) IS NULL
   OR try_cast(unidades AS INTEGER) IS NULL
   OR try_cast(ingresos AS DECIMAL(10, 2)) IS NULL
UNION ALL
SELECT 'sensores',
       count(*)
FROM 'lakehouse/bronze/sensores.parquet'
WHERE try_cast(hora AS INTEGER) IS NULL
   OR try_cast(temperatura AS DECIMAL(5, 2)) IS NULL
   OR try_cast(presion AS DECIMAL(4, 2)) IS NULL
   OR estado NOT IN ('marcha', 'parada', 'averia');
