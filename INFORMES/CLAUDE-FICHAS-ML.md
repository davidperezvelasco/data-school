**Airbnb Madrid**

**(1) Qué sobra y qué falta.**
- **Sobra:** el gráfico de MAE, que repite la tabla tal cual. También el párrafo «no hay fuga temporal porque el conjunto es un corte único», que no aclara nada.
- **Falta:**
  - Cuántas filas se pierden por nulos y cuántas por el filtro 15–1.500 €.
  - La dispersión entre particiones.
  - Una validación agrupada por anfitrión. Los anfitriones con muchos anuncios caen en entrenamiento y prueba a la vez, y eso infla el resultado.
  - Una tabla de error por segmento. El texto dice que publicarla «es lo que evita prometer precisión que no existe», pero no la publica.

**(2) Gráficos.** El de precio por tipo aporta. El de MAE es decorativo. El de importancias engaña: está en unidades de log-precio, no en euros, y se calcula sobre los mismos datos de entrenamiento.

**Fallo técnico en las dos fichas:** los atributos SVG usan coma decimal (`x="78,2"`, `height="168,0"`, `cx="54,0"`). No es SVG válido: lo más probable es que las barras no se dibujen y que la línea horaria de taxis salga deformada. Hay que abrirlas en un navegador para confirmarlo.

**(3) Comparación de modelos.** No convence. Los tres modelos de árboles quedan en 52,00, 52,74 y 53,17 €, sin desviación entre particiones y sin ajuste de hiperparámetros. Es un empate, no una victoria de XGBoost.

Hay además un error en el código: se entrena con `np.log` y se deshace con `np.expm1`, así que todas las predicciones (también las de la referencia) salen alrededor de 1 € por debajo. El texto repite ese error al decir «se vuelve a euros con expm1».

**(5) Afirmaciones que no se sostienen.**
- «empeora el error en más de 0,12 €»: esa cifra está en log, no en euros.
- «Casi todo el poder predictivo viene de… capacidad, distancia y tipo»: en el gráfico de importancias, `min_noches` empata en primer lugar y no se menciona.
- «el precio se desploma al salir del centro y luego se aplana» y «capacidad × tipo × distancia»: no hay ningún análisis que lo muestre.
- Toda la sección 6 · Dónde falla (lujo, hoteles, disponibilidad cero): el código no calcula errores por segmento.

---

**Taxis NYC**

**(1) Qué sobra y qué falta.**
- **Sobra:** el gráfico de MAE, que repite la tabla.
- **Falta:**
  - La demanda media por zona-hora (el código la calcula en `media_por_zona_hora`, unos 38 viajes). Sin ella, «6,4 viajes» no se puede interpretar.
  - Un error relativo, porque el MAE absoluto crece con el volumen.
  - Una validación con varios cortes.

**El fallo de fondo:** las horas sin viajes no existen en el panel, y por eso `shift(1)` y `shift(168)` son la fila observada anterior, no la hora anterior. En las zonas tranquilas, «lag_168h» puede caer meses atrás. Además, solo se evalúa donde hubo al menos un viaje, lo que equivale a saber de antemano que habrá demanda. Por último, la prueba cubre noviembre y diciembre, y `mes=12` no aparece nunca en el entrenamiento.

**(2) Gráficos.** El de error por hora aporta, pero solo muestra horas pares y no indica el volumen de cada hora.

**(3) Comparación de modelos.** El ganador no está justificado. XGBoost gana en MAE (6,44 frente a 6,56), pero HistGradientBoosting gana en RMSE (15,23) y en R². Ridge sale perjudicado de partida porque recibe `zona` como un entero ordinal.

**(5) Afirmaciones que no se sostienen.**
- «filas de panel 8615 × 233» contradice «1.046.090 horas-zona».
- «El error máximo está a las 21:00»: el gráfico no muestra esa hora y su pico visible es a las 18h (9,61).
- Los aeropuertos son las peores zonas en error absoluto por volumen; «llegan vuelos» es una explicación sin comprobar.
- «la diferencia no compensa el coste de ajustar el primero»: no se midió ningún tiempo.

---

**(4) Tres cambios concretos**

1. **Taxis.** Cambiar «El mejor modelo no es el más caro», que contradice los KPI (calculados con XGBoost), por: «XGBoost y HistGradientBoosting empatan; se usa el más simple».
2. **Airbnb.** Cambiar «XGBoost baja el error a 52,00 €; el bosque aleatorio se queda a 1.16 €» por: «Los tres modelos de árboles empatan dentro de ~1 € (± X entre particiones)». De paso, unificar la coma decimal: «1.16», «11.90» y «9.0» usan punto.
3. **Taxis.** Retitular «Cuántos taxis habrá en cada zona» como «Cuántas recogidas habrá…», porque se predicen viajes, no coches. Y en las dos fichas, corregir los pies de código: «Construcción de variables: precio a número…» acompaña a un fragmento que empieza con `return df` a medias y muestra `modelos()`, no la construcción de variables.
