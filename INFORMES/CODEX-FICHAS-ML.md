No las publicaría todavía: ambas presentan conclusiones más firmes que sus pruebas.

**Airbnb — [ficha](/F:/Proyectos/data-school/INFORMES/airbnb-madrid.html:88).** Sobran las repeticiones entre entradilla, indicadores y sección 1. Falta cuantificar los errores por segmento que la propia ficha reclama: «Los errores grandes se concentran en anuncios de lujo […] hoteles» (156–159) no está respaldado por cálculos en el análisis.

La comparación tiene una referencia razonable y particiones comunes. XGBoost gana numéricamente, pero aventaja solo **0,73 €** a HistGradientBoosting; sin variación entre particiones no convence como ganador concluyente. «La lineal pierde porque […] el precio se desploma al salir del centro» (145–147) necesita una curva o un experimento específico.

Hay errores sustantivos:

- «0,12 €» (150–151) es falso: la permutación mide MAE sobre **log-precio**, además sobre entrenamiento ([análisis, 104–108](/F:/Proyectos/data-school/proyectos/airbnb-madrid/analisis.py:104)).
- «Casi todo el poder predictivo […] tres cosas» (103–105) carece de ablación y omite `min_noches`, primera importancia registrada. «El texto […] aporta poco» generaliza desde longitudes, sin analizar contenido.
- «Eso el modelo no lo sabe» sobre disponibilidad cero (158) contradice que `disponibilidad` entra como variable; «haría falta disponibilidad […] que este corte no trae» (166) también.

**Taxis — [ficha](/F:/Proyectos/data-school/INFORMES/taxis-nyc.html:87).** Sobra reiterar cifras iniciales y faltan predicciones frente a observaciones, errores relativos por zona y una evaluación temporal repetida. El título «Cuántos taxis habrá» promete disponibilidad de vehículos; se predicen **recogidas**.

El defecto principal está en «la misma hora de ayer y de la semana pasada» (124): el código utiliza `shift(24/168)` sobre un panel sin horas vacías ([análisis, 50–57](/F:/Proyectos/data-school/proyectos/taxis-nyc/analisis.py:50)). Son observaciones anteriores, no necesariamente horas. La referencia estacional y la mejora del 60 % quedan mal interpretadas; excluir ceros tampoco demuestra rendimiento para todas las zonas y horas.

XGBoost gana MAE; HistGradientBoosting gana RMSE y R² (138). «La diferencia no compensa el coste» (144) no tiene tiempos medidos. Además, se recomienda implícitamente histogramas mientras los errores mostrados corresponden a XGBoost. Los 40.381.207 «viajes procesados» son posteriores al descarte por retardos: el panel bruto contiene 41.023.463.

**Gráficas.** Las medianas por alojamiento aportan contexto; las barras de MAE duplican las tablas; el perfil horario podría explicar cuándo falla. Pero hay un fallo común: coordenadas como `x="78,2"` y rutas como `M54,0,94,1` corrompen los SVG ([generador, 55 y 79](/F:/Proyectos/data-school/proyectos/ui-casos/fichas_ml.py:55)). La importancia de Airbnb añade una unidad incorrecta.

**Tres cambios prioritarios:**

1. Fusionar entradilla, indicadores y respuesta corta; titular taxis «Predecir recogidas por zona y hora».
2. Sustituir «Por qué gana» por «Qué mejora y cuánto»: diferencias, incertidumbre y criterio explícito de elección.
3. Reemplazar los bloques de código fragmentarios por enlaces y una evidencia central por ficha: errores por segmento en Airbnb; observaciones frente a predicciones en taxis. Retirar las explicaciones no demostradas.
