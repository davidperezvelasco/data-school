Ya he leído las tres fichas. Te escribo la crítica.

**Aviso:** no tuve permiso para abrir `ProyectoServidor/.../casos/`. La crítica se basa en las fichas de `INFORMES/`, que generan esas páginas. No he editado nada.

## 1. Diagnóstico

**Problemas comunes.** Las tres usan la misma plantilla (pregunta, hallazgo, método, límites), el mismo CSS y la misma frase de cierre ("Sin JavaScript y sin peticiones externas", que al lector no le importa). Los gráficos son barras hechas con `<li>` y no hay ningún gráfico real, ninguna imagen, ninguna muestra de los datos ni diccionario de variables. El código va escondido en un `<details>` y es lo trivial: `min()`, `mean()`, un bucle de paginación. Lo difícil no aparece. Y no hay ningún modelo: son estadística descriptiva.

**Finanzas.** El titular, "26,7 % de ahorro", sale de pasar todo el consumo a las 4:00, y la propia ficha admite en "límites" que eso no es realista. El dato principal se desmiente a sí mismo. La nota dice "la última barra es una sola hora", pero el gráfico solo tiene tres barras (enero a marzo). La explicación de las 2.184 filas confunde: 91 días × 24 h ya dan 2.184. Frases como "No quería una respuesta teórica" son relleno. La pregunta interesante, por qué sube a las 20:00, se deja fuera en "no tengo datos de solar". Precisamente eso es lo que habría que añadir.

**F1.** El lector tiene que descifrar los KPI: "el 51,2 % del movimiento lo producen los abandonos" necesita releerse dos veces. El hallazgo bueno queda enterrado y sin comentar: desde 2000, entre los que terminan, hay *más* reordenación que antes (2,18 frente a 1,81). La tabla de circuitos pone Phoenix, con 3 carreras, al lado de Indianápolis. Falta el gráfico obvio: la probabilidad de ganar o de puntuar según la posición de salida.

**Fútbol.** Abre con una media, 6,07, que el propio texto declara inútil dos frases después. La entradilla "ocultaba diferencias importantes" no dice cuáles. El "no del 12 %" aparece sin haberlo calculado antes delante del lector. La sala va mezclada con el fútbol y se menciona en "límites" en vez de separarla. Tienes 321.000 partidos propios, un activo único, y lo más avanzado que se les hace es una recta de puntos frente a diferencia de goles con cuatro equipos en la tabla.

## 2. Estructura ideal de una ficha

1. **Titular con la respuesta y una cifra** ("Las renovables explican el 60 % de la variación del precio de las 20:00").
2. **Un gráfico principal** que se entienda sin leer nada más.
3. **Los datos:** fuente, periodo, filas × columnas, unas cuantas filas reales de muestra y un diccionario de variables.
4. **Limpieza:** qué se rompió y cómo se arregló, con recuentos antes y después.
5. **Exploración:** de dos a cuatro gráficos, cada uno con una frase que diga lo que demuestra.
6. **Modelos:** la tabla comparativa (punto 4) y por qué gana cada uno.
7. **Errores del modelo ganador:** dónde falla, con ejemplos concretos.
8. **Decisión:** qué haría alguien con este resultado.
9. **Código clave visible** (feature engineering y validación) y enlace al repositorio.
10. **Límites:** dos o tres, solo los que cambian la conclusión.

## 3. Dos proyectos nuevos

**A. Previsión del precio de la luz para el día siguiente**
- **Fuentes:** ESIOS/REE (precio, demanda, previsión eólica y solar, hidráulica), AEMET OpenData (temperatura en 5 capitales), MIBGAS (gas) y calendario de festivos. ESIOS y AEMET piden un token gratuito.
- **Tamaño:** de 2015 a 2025 son unas 96.000 horas con 25 a 40 variables.
- **Proceso:** unir fuentes con distintas zonas horarias y cambios de hora, imputar los huecos de AEMET, crear retardos (24 h y 168 h), medias móviles, hora × día de la semana, ratio renovable/demanda. Validación con backtest de origen móvil, nunca un split aleatorio.
- **Modelos:** naive estacional (misma hora de la semana anterior), SARIMA/ETS, Ridge con retardos, Random Forest, XGBoost/LightGBM y, si da tiempo, una red recurrente sencilla.
- **Métricas:** MAE en €/MWh, sMAPE y error por hora del día. Diebold-Mariano para comparar con el baseline.
- **Conclusión esperable:** el boosting gana porque capta la interacción "mucha solar a mediodía → precio hundido". SARIMA solo aguanta a horizonte muy corto. Además, cierra el límite que dejó abierto la ficha de finanzas.

**B. Predecir el resultado 1X2 en el fútbol de Castilla y León y agrupar equipos por estilo**
- **Fuente:** tu propia base de 321.000 partidos y 15 temporadas, con las actas si se puede. Separar fútbol y sala desde el principio.
- **Variables:** Elo calculado partido a partido, forma de los últimos 5 partidos, goles a favor y en contra móviles, categoría, local/visitante, jornada relativa y descanso.
- **Fugas de datos:** todo se calcula solo con información anterior al partido. Esta es la parte de limpieza que merece enseñarse.
- **Modelos:**
  - baseline "gana el local" (48,6 %);
  - Naive Bayes;
  - regresión logística multinomial;
  - Poisson/Dixon-Coles sobre goles;
  - Random Forest;
  - XGBoost.
  
  Aparte, k-means/GMM sobre perfiles de equipo (goles, varianza, empates, rendimiento en casa) para encontrar arquetipos.
- **Validación:** entrenar con temporadas antiguas y probar con las dos últimas.
- **Métricas:** log-loss, RPS (penaliza menos acertar la dirección que fallar del todo) y calibración. El acierto solo como dato secundario.
- **Conclusión esperable:** Poisson y la logística compiten con XGBoost porque la señal casi toda está en el Elo. Naive Bayes falla en los empates porque supone variables independientes, y Elo y forma están correlacionados.

## 4. Cómo presentar las comparaciones

- **Primera fila, el baseline tonto.** Si no se le gana, se dice así.
- **Una tabla con:** modelo, métrica media ± desviación entre folds, mejora sobre el baseline y tiempo de entrenamiento.
- **Un gráfico de error desagregado** (por hora, por categoría o por horizonte). Ahí se ve por qué gana cada uno, y casi nunca gana el mismo en todo.
- **Calibración** para los clasificadores e **importancia SHAP** del modelo ganador.
- **El "por qué" ligado a la estructura de los datos** ("hay interacciones no lineales", "pocas variables y muy correlacionadas"), no a "XGBoost es potente".
- **Decir explícitamente cuándo el modelo simple es preferible.**

## 5. Señales de que un caso suena a IA

- Frases que anuncian sin decir: "ocultaba diferencias importantes", "No quería una respuesta teórica", "Quería comprobar…".
- Las mismas secciones en el mismo orden en todos los casos, con listas de "límites" como ritual.
- Un titular que el propio texto desmiente (el 26,7 %).
- Medias con dos decimales sin intervalo y sin cuenta de casos por grupo.
- Notas al pie que explican el gráfico porque el gráfico no se explica solo ("misma escala para las cuatro barras").
- Ninguna decisión personal: no se ve dónde dudaste, qué probaste y descartaste o qué te sorprendió.
- Código pulido, trivial y sin un solo error real de limpieza.
- Hablar de la técnica de la página en vez del resultado.

Lo más eficaz contra esa sensación es contar un problema real de limpieza con su recuento, por ejemplo: "2.300 partidos tenían el local y el visitante invertidos, lo detecté porque…". Ninguna IA inventa eso de forma convincente.
