Conservaría los tres temas, pero reh haría su presentación y ampliaría el análisis. Hoy funcionan como exploraciones descriptivas; todavía no demuestran la profundidad de un porfolio de machine learning. He revisado HTML, fichas fuente y código. No he editado nada.

**1. Diagnóstico de los actuales**

- **[Finanzas](F:/Proyectos/ProyectoServidor/aprender/sitio/casos/finanzas.html).** «No quería una respuesta teórica» declara intención sin aportar evidencia y suena a introducción prefabricada. El título promete una factura, pero analiza precios y simula trasladar todo el consumo a las 4:00. Hay barras horarias y mensuales; faltan distribución, variación entre días y un perfil doméstico plausible. Existe una incoherencia temporal: el CSV incluye el 1 de abril a las 00:00; comprobar el reparto esperado de filas no demuestra que el trimestre esté delimitado correctamente. El código publicado contiene una URL con `...` y variables sin construir. Reharía el caso como decisión sobre consumo flexible, con varios años, evaluación temporal y ahorro bajo restricciones reales.

- **[F1](F:/Proyectos/ProyectoServidor/aprender/sitio/casos/f1.html).** «¿Cuánto se gana adelantando?» promete medir adelantamientos, pero compara parrilla y meta. «Para que no sea una anécdota» sustituye la justificación del umbral de tres carreras. Las cuatro barras ayudan; faltan una carrera explicada visualmente, evolución anual e incertidumbre por circuito. El 51,2 % atribuido a abandonos necesita fórmula y denominador explícitos: no demuestra qué movimiento causaron. Falta publicar cómo se define `clasificado`, cómo se resuelven duplicados y cómo se obtiene ese porcentaje. Cambiaría el título a «Cómo cambia la parrilla hasta la meta» o reconstruiría el análisis con posiciones por vuelta.

- **[Fútbol](F:/Proyectos/ProyectoServidor/aprender/sitio/casos/futbol.html).** «La diferencia […] hace inútil la media general» exagera: la media describe la mezcla, aunque no sirva para comparar categorías. Hay material valioso —321.326 partidos y conciliación oficial—, pero tres investigaciones compiten por atención. Faltan cobertura por temporada, gráfico antes/después del ajuste y dispersión de puntos frente a diferencia de goles. `ajustar(equipos)` oculta precisamente el cálculo central. Los «puntos esperados» son residuos descriptivos de una recta global, no predicciones validadas. Separaría modalidades y convertiría el núcleo en predicción prepartido, comparando Poisson, regresión y árboles con temporadas futuras reservadas.

**2. Estructura de una ficha que funcione**

Ordenaría cada caso así:

1. **Pregunta y respuesta breve:** decisión concreta, población, periodo, resultado principal y un gráfico protagonista.
2. **Datos y dificultades:** fuente, licencia, unidad de observación, tamaño y una muestra; balance visual de filas conservadas, corregidas y descartadas.
3. **Decisiones del análisis:** tres decisiones importantes, cada una con evidencia, alternativa descartada y consecuencia. Aquí van limpieza y selección de variables.
4. **Experimento:** objetivo, referencia sencilla, variables disponibles al predecir, particiones y métrica.
5. **Resultados:** comparación, errores y explicación del ganador.
6. **Conclusión:** qué haría con el resultado y cuándo dejaría de confiar en él.
7. **Reproducción:** descarga, versiones, comandos y código completo.

Dejaría visibles gráficos, resultados y fragmentos decisivos de código. Plegaría consultas largas, hiperparámetros y demostraciones. Las fórmulas irían junto al cálculo que explican, con símbolos definidos. Cada gráfico tendría una frase que diga qué permite concluir. Las imágenes deberían enseñar una observación, un mapa o un proceso.

**3. Dos proyectos nuevos**

**A. ¿Cuántas recogidas habrá en cada zona dentro de una hora?**  
Datos de taxis amarillos de [NYC TLC](https://www.nyc.gov/site/tlc/about/tlc-trip-record-data.page): alcance propuesto, 24 meses completos, millones de viajes en Parquet. Limpiar fechas imposibles, duplicados y zonas desconocidas; construir un panel zona–hora distinguiendo ceros de ausencia de datos. Comparar referencia de semana anterior, SARIMA, Ridge, bosque aleatorio y XGBoost. Variables: calendario y retardos disponibles; selección mediante ablación dentro del entrenamiento. Validación temporal progresiva; MAE principal y error en horas punta. Hipótesis: XGBoost captará interacciones, pero la referencia estacional podría bastar en zonas estables. Enseña procesamiento masivo, geografía, series temporales y diferencia entre recogidas observadas y demanda total.

**B. ¿Detectamos reseñas negativas de productos nuevos?**  
[Amazon Reviews 2023](https://amazon-reviews-2023.github.io/main.html), categoría Amazon Fashion: unos 2,5 millones de reseñas. Etiqueta inicial: 1–2 estrellas frente a 4–5; excluir y documentar las de tres. Limpiar duplicados, idioma y texto vacío; auditar manualmente contradicciones entre estrellas y contenido. Comparar TF-IDF con Naive Bayes, regresión logística y SVM lineal, más XGBoost sobre representación reducida. Ajustar vocabulario y selección exclusivamente en entrenamiento; reservar fechas posteriores y evaluar productos desconocidos. Métrica: macro-F1 y sensibilidad de negativas. Hipótesis: los modelos lineales competirán favorablemente en texto disperso. Enseña NLP, etiquetas imperfectas y generalización entre productos.

**4. Comparar modelos sin aburrir**

Una tabla breve: modelo, métrica de prueba, mejora sobre referencia y coste. Un gráfico de puntos con incertidumbre. Después, tres ejemplos de errores. El texto debe explicar cuánto gana, dónde pierde y si compensa su complejidad. Mismas particiones y presupuesto comparable; el ganador se decide después de medir.

**5. Tres errores que producen apariencia de IA**

- **Autobiografía genérica:** «aprendí que validar importa». Sustituirla por el fallo encontrado y su efecto cuantificado.
- **Cifras sin rastro:** acompañarlas de definición, denominador, gráfico y cálculo reproducible.
- **Conclusión demasiado perfecta:** mostrar resultados negativos, límites e incertidumbre. No añadir modelos —incluido RL— sin una pregunta que justifique usarlos.
