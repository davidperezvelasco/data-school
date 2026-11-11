-- Paso 4 · Construye el gold: una tabla por pregunta
-- Por qué: gold responde preguntas con un grano declarado (tienda, mes, estado). No es una copia de
--          silver: si tuviera las mismas filas, no habría agregado nada.
-- Salida esperada: "gold: tiendas 3 · meses 6 · estados 3 · junio con 29 días"
-- Si falla: Binder Error → la capa silver no existe o se llama distinto; ejecuta antes `silver`.
CREATE SCHEMA IF NOT EXISTS gold;

-- Pregunta 1: ¿cuánto vende cada tienda y en cuántos días?
CREATE OR REPLACE TABLE gold.ventas_por_tienda AS
SELECT tienda,
       count(*) AS dias,
       sum(unidades) AS unidades,
       sum(ingresos) AS ingresos
FROM silver.ventas
GROUP BY tienda
ORDER BY tienda;

-- Pregunta 2: ¿cómo evoluciona la venta por mes? Ojo: junio llega al día 29 y no es un mes completo.
CREATE OR REPLACE TABLE gold.ventas_por_mes AS
SELECT date_trunc('month', fecha) AS mes,
       count(*) AS dias,
       sum(unidades) AS unidades,
       sum(ingresos) AS ingresos
FROM silver.ventas
GROUP BY 1
ORDER BY 1;

-- Pregunta 3: ¿cómo se comporta el sensor en cada estado?
CREATE OR REPLACE TABLE gold.sensores_por_estado AS
SELECT estado,
       count(*) AS horas,
       round(avg(temperatura), 2) AS temperatura_media,
       round(avg(presion), 2) AS presion_media
FROM silver.sensores
GROUP BY estado
ORDER BY estado;
