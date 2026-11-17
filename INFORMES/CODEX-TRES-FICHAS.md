No he editado archivos. Hay problemas que afectan a las conclusiones, además del estilo.

- **Finanzas:** el 18 % corresponde al coste total simulado de 103,84 €, no a «esos 2 kWh». Frente al consumo uniforme de 92,34 €, ahorrar 7,15 € supone un **7,7 %**. Se cambian los denominadores mientras se promete comparar contra una misma referencia. «Factura plana» también confunde: es consumo repartido uniformemente, no una tarifa contratada. Comparar MAE con desviación típica no permite concluir que «la mitad de la variación» venga del viento o la demanda. Ridge tampoco es «la logística». Los datos llegan al 1 de abril, con una sola hora ese día; no son exactamente el primer trimestre y ese día incompleto entra en la simulación como otro día de 9 kWh. El [análisis](/F:/Proyectos/data-school/proyectos/finanzas/analisis.py) usa particiones aleatorias: entrenar con horas futuras no valida la capacidad de anticipar precios.

- **F1:** «explica casi todo» no se deduce del log loss. La logística apenas mejora la referencia: 0,25353 frente a 0,25397. El boosting sí mejora el Brier; afirmar que los complejos no mejoran requiere precisar la métrica. Cambiar simultáneamente algoritmo y variables tampoco demuestra que circuito y escudería perjudiquen. El [código](/F:/Proyectos/data-school/proyectos/f1-adelantamientos/analisis_podio.py) calcula gráfico y calibración con **XGBoost**, aunque destaca como ganadora la logística. Además, incluye temporadas hasta 2026, no 2024. «Nunca podio» acertaría aproximadamente el 86,4 % de las filas útiles, no el 76 %.

- **Fútbol:** la reducción del log loss frente a Elo y la ventaja sobre Poisson en las cuatro temporadas sí aparecen en el JSON. Pero la [validación](/F:/Proyectos/data-school/proyectos/clasificacion-simulada/evaluar.py) elige semivida evaluando una temporada incluida en el entrenamiento. Además, el indicador de entrenador consulta el último cambio de toda la temporada y admite diferencias negativas: incorpora información futura. Poisson usa jornadas anteriores, sin garantizar fechas anteriores en aplazados. «Sin decaimiento» es inexacto: permanece la semivida entre temporadas. Faltan métricas por clase para sostener el diagnóstico sobre empates.

Los titulares plantean preguntas y las entradillas responden: conservaría ambos. Sobra buena parte del apartado «La pregunta y la respuesta corta», que repite la entradilla. Suenan a plantilla «El ahorro teórico no se cobra», «El acierto esconde el desastre» y «se publica así». «Sin una casa de por medio» resulta incomprensible.

Tres sustituciones concretas:

1. «ahorra 18,0 % sobre esos 2 kWh» → «reduce el coste total simulado de 103,84 a 85,19 €».
2. «la posición de salida explica casi todo el podio» → «la logística apenas supera la frecuencia por bloque en log loss».
3. «gana “sin decaimiento” en las cuatro» → «se selecciona no aplicar decaimiento por jornada en las cuatro temporadas; se mantiene el decaimiento entre temporadas».
