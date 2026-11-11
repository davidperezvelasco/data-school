-- Paso 5 · Cuadra los recuentos y las sumas entre capas
-- Por qué: bronze y silver tienen que tener las mismas filas por fuente; gold tiene menos filas porque
--          agrega, así que su comprobación es de grupos y de sumas, no de recuento total.
-- Salida esperada: "recuentos ventas: bronze 180 · silver 180 · gold 3 · unidades 14295=14295 ·
--                   ingresos 192292.08=192292.08" y lo mismo con sensores (240 · 240 · 3).
-- Si falla: si bronze ≠ silver, hay filas rechazadas sin contar; si las sumas no cuadran, un GROUP BY
--           o un JOIN está duplicando importes.
CREATE OR REPLACE VIEW gold.recuentos AS
SELECT 'ventas' AS fuente,
       (SELECT count(*) FROM 'lakehouse/bronze/ventas.parquet') AS bronze,
       (SELECT count(*) FROM silver.ventas) AS silver,
       (SELECT count(*) FROM gold.ventas_por_tienda) AS grupos_gold,
       (SELECT sum(unidades) FROM silver.ventas) AS silver_unidades,
       (SELECT sum(unidades) FROM gold.ventas_por_tienda) AS gold_unidades,
       (SELECT sum(ingresos) FROM silver.ventas) AS silver_ingresos,
       (SELECT sum(ingresos) FROM gold.ventas_por_tienda) AS gold_ingresos
UNION ALL
SELECT 'sensores',
       (SELECT count(*) FROM 'lakehouse/bronze/sensores.parquet'),
       (SELECT count(*) FROM silver.sensores),
       (SELECT count(*) FROM gold.sensores_por_estado),
       CAST(NULL AS BIGINT),
       CAST(NULL AS BIGINT),
       CAST(NULL AS DECIMAL(18, 2)),
       CAST(NULL AS DECIMAL(18, 2));
