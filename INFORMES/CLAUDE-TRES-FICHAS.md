## Revisión de las tres fichas

### 1. Afirmaciones que los números no sostienen

**Finanzas**
- El «18 %» se mide contra el escenario de pico (103,84 €), no contra la factura plana. Eso contradice la decisión de la propia ficha («Comparar contra la factura plana»). Frente a la factura plana, la regla ahorra un 7,7 % (de 92,34 € a 85,19 €).
- «18,0 % sobre esos 2 kWh» es falso. Sobre esos 2 kWh, el ahorro es de 18,65 € sobre unos 32 € de coste en pico, es decir, cerca del 58 %.
- «la mitad de la variación viene de cosas que no están en la tabla»: comparar un error medio de 21,2 con una desviación típica de 49,7 no permite repartir la varianza. Para eso hace falta R². Además, «viento y demanda» no se mide en ningún momento.
- «la logística baja a 23,7»: el modelo es Ridge, no una logística.
- El gráfico por horas está ordenado alfabéticamente (0, 1, 10, 11…). Las etiquetas 11h, 14h y 2h caen en posiciones que no les corresponden.
- Hay 92 días y aparece un mes «4», pero el primer trimestre de 2024 tiene 91 días. Es probable que haya un desfase de zona horaria.

**F1**
- «un modelo que diga «nunca» acierta el 76 %»: el podio sale el 13,6 % de las veces, así que ese modelo acertaría el 85-86 %.
- De 1950 a 2024 hay 75 temporadas, no 77.
- La entradilla dice 25.997 filas y el KPI dice 26.313.
- «explica casi todo el podio»: no hay referencia sin información. Una predicción constante daría un log loss de unos 0,40.
- «los modelos complejos no mejoran»: HistGradientBoosting tiene el mejor Brier (0,0745).
- La calibración se queda corta en todas las bandas. El peor caso es 0,55 predicho frente a 0,75 observado, no el ejemplo que se cita.

**Fútbol**
- «Los empates son el agujero» y «el prior manda» no se apoyan en ninguna cifra.
- Antes de publicar, conviene confirmar si los datos son reales. La carpeta se llama `clasificacion-simulada`.

### 2. Relleno y tono de IA
- «El ahorro teórico no se cobra»
- «sin cambiar de vida»
- «Casi toda.»
- «referencia tonta»
- «El acierto esconde el desastre»
- «a un pelo»
- «y se publica así»
- «Y no lo usaría para apostar sin una casa de por medio: la ganancia sobre Elo es del 6,3 %»: no se sigue. Para apostar, la referencia sería la cuota de la casa, no Elo.
- La misma plantilla en las tres fichas («Tres decisiones / Dónde falla / Qué haría») suena a molde.

### 3. Titular y entradilla repetidos
En las tres fichas, la sección 1 repite las cifras de la entradilla, y los KPI las repiten una tercera vez.

El titular de F1 promete probabilidades por posición, pero la entradilla habla de log loss. El de fútbol pregunta «¿Se puede…?» y nunca responde en llano, por ejemplo con «acierta 6 de cada 10».

### 4. Errores de método
- **Finanzas:** usa `KFold(shuffle=True)` sobre una serie horaria, así que horas del mismo día caen en entrenamiento y en prueba. Hay que validar por bloques temporales.
- **Finanzas:** la variable `hora_barata` acumula en realidad el coste en pico, y los 7 kWh restantes se pagan a la media del día con el pico incluido.
- **F1:** las diferencias de 0,0005 se presentan sin intervalo. La sección 7 propone «entrenar por época», pero la época ya está en el modelo.
- **Fútbol:** el log loss de 2,34 de «siempre local» depende de cómo se recorten las probabilidades. Además aplasta la escala del gráfico, y las diferencias reales (0,90-0,96) no se ven.

### 5. Tres cambios concretos
1. **Finanzas:** cambiar «mover 2 kWh diarios del pico ahorra un 18 %» por «mover 2 kWh diarios del pico a la hora barata baja la factura de 92,34 € a 85,19 € (−7,7 %)». Borrar también «sobre esos 2 kWh».
2. **F1:** cambiar «la posición de salida explica casi todo el podio» por «la parrilla baja el log loss de ~0,40 (sin información) a 0,254, y ningún modelo supera a la frecuencia por bloque». Corregir el «76 %» al «86 %».
3. **Fútbol:** cambiar «Y no lo usaría para apostar… del 6,3 %» por «Para apostar habría que compararlo con las cuotas, no con Elo». Quitar del gráfico la barra de «Siempre gana el local».
