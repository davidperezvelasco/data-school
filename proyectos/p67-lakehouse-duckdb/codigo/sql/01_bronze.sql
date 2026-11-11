-- Paso 2 · Carga bronze: lee los dos CSV como texto y los escribe a parquet
-- Por qué: bronze conserva el dato como llegó. Si aquí se adivinan tipos, un cambio de formato en el
--          origen se esconde y la capa deja de servir como copia íntegra del fichero.
-- Salida esperada: "bronze: ventas 180 filas · sensores 240 filas"
-- Si falla: FileNotFoundError → ejecuta `python lakehouse.py bronze` desde la carpeta `codigo/`;
--            las rutas de este SQL son relativas a ella.
COPY (
    SELECT * FROM read_csv('datos-ejemplo/ventas-mensuales.csv', header = true, all_varchar = true)
) TO 'lakehouse/bronze/ventas.parquet' (FORMAT PARQUET, COMPRESSION ZSTD);

COPY (
    SELECT * FROM read_csv('datos-ejemplo/sensores-planta.csv', header = true, all_varchar = true)
) TO 'lakehouse/bronze/sensores.parquet' (FORMAT PARQUET, COMPRESSION ZSTD);
