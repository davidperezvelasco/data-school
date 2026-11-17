# Veredicto de la ronda de aprobación

No he podido leer `app.js` porque el permiso no se concedió. El porfolio lo he juzgado solo por su captura.

**Finanzas: MEJORAR**
1. **Imprescindible.** En `finanzas.html`, el gráfico «Precio medio por hora del día» pone las horas en orden de texto (0h, 11h, 14h, 17h, 2h…). La curva sale revuelta. Hay que ordenarlas 0 a 23.
2. **Imprescindible.** En el gráfico de barras, «Consumo uniforme» aparece con 98,41 €. Esa cifra es el perfil de casa; el consumo uniforme es 91,85 €.
3. **Imprescindible.** «ahorra 18,65 € (16,4 % de la factura)» mezcla dos bases distintas: 18,65 € sale de comparar con 100,89 €, y el 16,4 % de comparar con 98,41 €. Hay que usar una sola base. Además, «un 18,5 % de esos 2 kWh» está mal: es el 18,5 % de la factura de 100,89 €.
4. **Imprescindible.** La entradilla dice «el 39 % teórico» y la tercera decisión dice «el 34,9 % teórico». Hay que dejar 39,4 %.
5. **Opcional.** El encabezado dice «Tres decisiones» pero hay cuatro. Al mapa de calor le falta la leyenda de color. Al KPI «285 €» le falta «/MWh».

**F1: MEJORAR**
1. **Imprescindible.** El pie de tabla dice «prueba: temporadas 2014-2024», pero los datos llegan a 2026. Hay que cuadrar las fechas.
2. **Imprescindible.** «la posición de salida explica casi todo el podio» no se sostiene: la mejora sobre la referencia es del 2 %. Mejor apoyarlo en el AUC de 0,92.
3. **Imprescindible.** En el gráfico de log loss, todas las barras dicen «0,25»/«0,26» y no se distingue nada. Hay que mostrar 4 decimales o la diferencia frente a la referencia.
4. **Opcional.** En «añadir circuito, escudería y época empeora», aclarar que el Brier sí mejora (0,0745). Corregir «banda 0.5-0.6» a «0,5-0,6».

**Fútbol: MEJORAR**
1. **Imprescindible.** «el intervalo no toca el cero» no da el intervalo. Hay que publicarlo.
2. **Imprescindible.** «de 2012-13 a 2026-27»: la temporada 2026-27 está a medias. Hay que decirlo o excluirla.
3. **Imprescindible.** «Siempre gana el local» (2,34) aplasta la escala del gráfico. Hay que quitarlo del SVG.
4. **Opcional.** La frase «no lo usaría para apostar sin una casa de por medio: la ganancia sobre Elo es del 6,3 %» confunde log loss con dinero. Mejor comparar con las cuotas de las casas de apuestas.

**Airbnb Madrid: MEJORAR**
1. **Imprescindible.** «El centro… más caros y con menos anuncios por celda» contradice el mapa: las celdas del centro son las más grandes, es decir, las que tienen más anuncios.
2. **Imprescindible.** La entradilla dice «Capacidad y distancia pesan más», pero la variable que más pesa es `min_noches` (13,49 €). Hay que nombrarla y explicar por qué pesa.
3. **Opcional.** «con 4.600 anuncios en el cuartil alto» choca con «son pocos». «Los hoteles… tampoco son su problema» es ambiguo. «en las diez primeras» no cuadra con un gráfico que muestra ocho. La tabla de segmentos está en inglés.

**Taxis NYC: MEJORAR**
1. **Imprescindible.** «261 zonas × 8.784 horas» da 2.292.624 celdas, no 2.248.776; esa cifra corresponde a unas 256 zonas.
2. **Imprescindible.** «Sobre una demanda media de 18,0 recogidas, es un error del 18,0 %»: en realidad 3,1 / 18,0 es un 17,3 %. Hay que aclarar que el porcentaje usa la media del periodo de prueba.
3. **Opcional.** «JFK… una de las de mayor error» no lleva cifra. Añadir el error por zona.

**Porfolio: MEJORAR**
1. **Imprescindible.** «Problemas reales resueltos con datos sintéticos» es falso: F1, Airbnb, taxis y la luz usan datos reales.
2. **Imprescindible.** «los textos legales y el tema oscuro siguen en obras» sobra en un escaparate.
3. **Imprescindible.** La tarjeta de F1 dice «0,2535 de log loss», que es la logística. El mejor resultado de la ficha es 0,2489.
4. **Imprescindible.** La tarjeta de la luz dice «18 % de ahorro realista», pero la ficha da 16,4 % sobre la factura. La de fútbol dice «6,31 %» y la ficha, 6,3 %.
5. **Imprescindible.** Para quien no es técnico, el log loss no sirve para elegir. Cada tarjeta necesita la respuesta en lenguaje llano, por ejemplo: «salir primero acaba en podio 8 de cada 10 veces».
6. **Opcional.** El título de la tarjeta «¿De qué depende el precio de un Airbnb?» no coincide con el de la ficha. Añadir una etiqueta de nivel o tiempo de lectura.

**Valoración general.** Las fichas son originales: preguntas concretas, decisiones explicadas y fallos reconocidos. Lo que impide aprobarlas es el rigor de las cifras y tres gráficos que engañan (el de horas de la luz, el log loss de F1 y el mapa de Airbnb).
