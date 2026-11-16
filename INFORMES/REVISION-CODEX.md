La revisión se basa en los tres HTML locales. No he modificado ficheros ni ejecutado comandos de escritura. Los problemas principales afectan a la coherencia de las cifras y al alcance de las conclusiones.

**1. [La factura de la luz](/F:/Proyectos/data-school/INFORMES/_revision-finanzas.html:32)**

**Qué sobra**

- «Qué he hecho» repite casi íntegramente «El proceso»: descarga, validación, agregación y simulación. Conviene unirlos.
- La pregunta sobre *cuándo* consumir aparece en la entradilla, «La pregunta» y «Qué he hecho». Basta formularla una vez.
- «Buscar la causa en la producción solar y eólica» figura como paso del proceso, pero después se reconoce que no se ha estudiado. Debe salir de los pasos realizados.
- Las huellas y las explicaciones de reproducibilidad se repiten. Pueden concentrarse en una nota técnica.

**Qué falta**

- **Resolver abril:** el análisis declara cubrir enero–marzo de 2024, pero la gráfica mensual incluye abril, con 55,34 €/MWh. Hay que aclarar qué periodo alimenta cada resultado.
- **Explicar la simulación junto al ahorro:** los 30,28 → 22,20 € corresponden a valorar los 270 kWh al precio medio general o al precio medio de las 4:00. Es un escenario teórico que desplaza todo el consumo, no un ahorro doméstico demostrado. La exclusión de potencia e impuestos debe acompañar esa cifra.
- Indicar la zona horaria y cómo se trataron los cambios de hora. Contar 2.184 filas no demuestra por sí solo que no existan huecos o duplicados.
- Enlazar los datos horarios y el cálculo. El HTML contiene resultados agregados, pero no la serie original necesaria para reproducirlos.
- Añadir un enlace a las condiciones de reutilización: «Datos públicos de REE» no identifica una licencia concreta.

**Qué no se entiende o induce a error**

- **Las barras muestran euros sin denominador:** «88,86 €» debería ser «88,86 €/MWh», o llevar una unidad común claramente visible.
- «Hora más barata: 4:00» puede interpretarse como una regla diaria. Debe decir «hora con menor precio medio durante el periodo».
- «La media y la mediana están cerca […] la distribución no tiene colas enormes» no se deduce de esas dos cifras. Harían falta percentiles o una distribución.
- «Los datos […] van dentro del propio HTML» y «cualquiera puede repetir el cálculo» prometen más de lo que contiene la página.
- «Cuándo gastarla» tiene un referente confuso: se consume electricidad, no la factura.

**2. [¿Cuánto se gana adelantando?](/F:/Proyectos/data-school/INFORMES/f1.html:32)**

**Qué sobra**

- «Un piloto que gana posiciones desde la parrilla, ¿termina mejor de lo que salió?» es una pregunta circular: ganar posiciones ya significa terminar más arriba.
- «¿Cuántas veces se pierde la carrera en la salida?» abre una pregunta que el análisis no contesta; la propia página reconoce que no mide la primera vuelta.
- La explicación de que no existe un paquete instalable y se escribió un cliente propio interrumpe la divulgación. Encaja en documentación técnica.
- «Qué he hecho» vuelve a contar las cifras, el proceso y el hallazgo.

**Qué falta**

- **Definir las dos medidas con una fórmula y un ejemplo.** ¿Movimiento significa diferencia absoluta entre salida y llegada? ¿Cómo se reordenan los supervivientes? Sin esto, 5,33 y 1,97 puestos no son interpretables.
- Explicar qué significa «llegar» y cómo se tratan abandonos, descalificaciones y salidas sin posición válida. Tener `positionOrder` no explica por sí solo quién terminó la carrera.
- Justificar el paso de **26.313 filas a 25.958 salidas comparables**: desaparecen 355 registros y solo se mencionan 89 filas especiales, sin una conciliación completa.
- Indicar fecha de extracción y última carrera incluida en 2026. «77 temporadas» no aclara si la última está completa.
- Enlazar la API, el repositorio, los datos y las condiciones de reutilización. La dirección de jolpica está presentada como código, sin enlace.
- Acompañar los circuitos con número de carreras y periodo analizado. Veinticinco participaciones de pilotos no ofrecen la misma base que cientos repartidas entre muchas carreras.

**Qué no se entiende o induce a error**

- **El título promete adelantamientos, pero se mide cambio de posición.** También pueden intervenir abandonos, paradas, sanciones o errores. Reordenar a quienes terminan tampoco identifica adelantamientos en pista.
- «La mitad de la remontada era abandono ajeno» atribuye una proporción que no se demuestra con las medidas publicadas.
- «+3,2 puestos a favor de todo el mundo, lo cual es imposible» es engañoso: la media de un subconjunto de supervivientes sí puede ser positiva respecto de la parrilla original. Hay que explicar qué población se compara.
- La tabla parece juntar cinco circuitos con mucho movimiento y cinco con poco, pero no lo señala. «Salidas» tampoco aclara que cuenta participaciones de pilotos, y «% que gana» puede confundirse con victorias.
- Las dos gráficas de épocas utilizan máximos distintos para sus barras. Esa diferencia de escala dificulta comparar visualmente las magnitudes.

**3. [El gol en el fútbol de Castilla y León](/F:/Proyectos/data-school/INFORMES/futbol.html:32)**

**Qué sobra**

- Las tres preguntas aparecen en la entradilla, en el párrafo siguiente y otra vez en negrita. Puede quedarse una sola formulación.
- «Preguntas incómodas», «ganan sin jugar bien» y «la distancia entre jugar y sumar, medida» añaden énfasis, pero equiparan resultados y calidad de juego sin medir esta última.
- Las referencias al «servidor de David», los datos «en casa» y los 4,5 millones de eventos no utilizados aportan poco al lector.
- «Qué he hecho» y «Qué he aprendido» repiten buena parte del proceso y las conclusiones.

**Qué falta**

- **Conciliar la tabla de categorías con el total:** sus partidos suman **317.316**, frente a los **321.326** anunciados. Quedan **4.010 partidos** sin explicación.
- Definir «edición», «grupo», «núcleo sólido» y «edición completa». También indicar la fecha de corte y la cobertura por temporada y modalidad.
- Explicar cómo se calculan los tercios: sobre el calendario previsto o sobre las jornadas recolectadas; y si las medias ponderan por partidos o por grupos. Es esencial con tanta cobertura parcial.
- Mostrar también los tres tramos de la base y sus tamaños de muestra. La gráfica solo presenta aficionados, aunque la conclusión se extiende al conjunto.
- Precisar cuántos equipos quedan después del requisito de 20 partidos, con cuáles se ajusta la recta y cómo se eligen las cuatro filas mostradas.
- Enlazar fuentes, consultas, CSV y clasificaciones utilizadas. La única salida enlazada es la propia página publicada.

**Qué no se entiende o induce a error**

- **«Los goles no bajan al final» es demasiado rotundo:** en la base pasan de 6,69 a 6,48 entre inicio y final, una bajada aproximada del **3,1 %**. Los aficionados sí presentan otro patrón. La conclusión debe distinguirlos.
- «Comprobar que no hay huecos» contradice el aviso de grupos con jornadas sin recolectar. Debe aclararse si se habla de campos vacíos o de partidos ausentes.
- La entradilla dice «de alevines a aficionados», pero se incluyen benjamines y prebenjamines. Además, se mezclan fútbol y fútbol sala sin desglosarlos: las diferencias de goles no pueden atribuirse solo a la categoría.
- «Ventaja local» necesita la unidad **goles por partido** en la cabecera. «Esperados» y «Exceso/partido» deberían decir **puntos estimados por el modelo** y **puntos por partido**.
- «Ganó los partidos igualados» no queda demostrado por los puntos y goles agregados de Langa; requiere resultados partido a partido.
- «Salirse de +0,7 es raro de verdad, no ruido» confunde rareza con evidencia estadística. La dispersión publicada no demuestra que el exceso sea estable o atribuible al equipo.
- La tabla no sigue un orden evidente: el equipo con +0,89 aparece después del de +0,80. Debe indicarse si son ejemplos o un ranking.

**Cambios recomendados, por prioridad**

**Contenido**

1. **Luz:** resolver la presencia de abril y confirmar el periodo de todos los resultados.
2. **F1:** definir las medidas y ajustar título y conclusiones a cambios de posición, evitando atribuciones no demostradas a adelantamientos o abandonos.
3. **Fútbol:** conciliar los 4.010 partidos y explicar cobertura, modalidades y muestras empleadas.
4. **Fútbol:** reformular la conclusión sobre el final de temporada y retirar «no ruido» salvo que se aporte evidencia.
5. **Luz:** presentar el 26,7 % como escenario teórico sobre el componente calculado y retirar la inferencia sobre las colas de la distribución.
6. **F1:** explicar las exclusiones hasta llegar a 25.958 casos, el criterio de llegada y el corte temporal.
7. **Las tres:** añadir enlaces directos a fuentes, datos, métodos y condiciones de reutilización; ajustar las promesas de reproducibilidad a lo disponible.

**Forma**

8. Unificar unidades, denominadores y nombres de columnas; identificar qué población representa cada porcentaje.
9. Aclarar escalas, orden y selección de gráficas y tablas, incluyendo tamaño de muestra cuando condiciona la comparación.
10. Fusionar las secciones repetidas y trasladar huellas, infraestructura y detalles de descarga a una nota técnica breve.
