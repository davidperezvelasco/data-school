La base funciona para leer con calma: tipografía agradable, columna contenida, cifras destacadas y una estructura común. **Para entenderlas en cinco segundos y enseñarlas, falta elegir un hallazgo protagonista por página.** El problema principal es la competencia entre mensajes y algunas conclusiones más rotundas que la evidencia mostrada.

He revisado los tres HTML, las seis capturas de primera pantalla y el código al final de las capturas completas. No he modificado ficheros. La comprensión en cinco segundos es una valoración visual; no se ha probado con usuarios.

**Finanzas: la más fácil de entender, pero promete demasiado.**  
[Ver HTML](F:/Proyectos/data-school/INFORMES/finanzas.html)

- **Jerarquía:** título claro y contraste barato/caro fácil de recordar. Sin embargo, introducción, cuatro cifras iniciales y tarjetas del apartado 4 repiten información. El **26,7 %** tiene atractivo, pero debería llevar al lado «simulación del coste de energía», desde la primera pantalla.
- **Explicación:** «la hora más barata» debería decir **«la hora con menor precio medio del trimestre»**. La página puede hacer pensar que consumir a las 4:00 será siempre la mejor opción. Mover los 270 kWh mensuales a una hora es un escenario extremo, no una recomendación doméstica.
- **Código:** dos bloques de 9 y 8 líneas; la extensión es adecuada. La URL, el redondeo con `Decimal` y los comentarios alineados a la derecha ocupan demasiado espacio visual. El primer bloque titula «Descargar y validar», pero muestra una URL y comprobaciones, sin la descarga ni la creación de `filas` y `por_mes`.
- **Conclusión:** conservaría «En una frase», cambiando el texto por: **«En este trimestre, el precio medio a las 20:00 fue 2,1 veces el de las 4:00; el ahorro doméstico dependerá del consumo que puedas desplazar».** «Casi tanto como cuánto se consume» no está demostrado por esa comparación.
- **Sobra / falta:** sobran repeticiones de media, mediana y número de filas. Falta una representación compacta del perfil de 24 horas, destacando mínimo y máximo. También hay que conciliar «91 días completos, sin huecos» con la explicación posterior del cambio horario: contar filas no demuestra por sí solo continuidad. La cercanía entre media y mediana tampoco permite concluir que no existan colas grandes.

**F1: el mejor contraste didáctico, con un título que induce otra expectativa.**  
[Ver HTML](F:/Proyectos/data-school/INFORMES/f1.html)

- **Jerarquía:** la distinción entre cambiar de posición y adelantar es interesante y aparece pronto. Pero **51 %, 1,97, 52,3 % y 26.313** tienen el mismo peso visual. El volumen de datos debería pasar a segundo plano.
- **Explicación:** «¿Cuánto se gana adelantando?» promete medir adelantamientos. Propondría **«¿Acabar más arriba significa adelantar?»**. El valor 1,97 necesita conservar siempre «cambio **absoluto** medio entre clasificados»; no representa una ganancia media.
- **Código:** bloques de 9 y 7 líneas. El segundo concentra la idea importante en comprensiones de hasta **98 caracteres**. Para aprender, conviene separar ordenar, asignar posiciones y restar. El comentario sobre esperar ante un 429 explica el motivo, pero el fragmento no muestra cómo tratar esa respuesta.
- **Conclusión:** «En una frase» aporta una distinción útil. Cambiaría «la mitad del movimiento lo regalan los coches que no acaban» por **«El 52,3 % de la suma de cambios absolutos corresponde a coches que no acaban; ese porcentaje no cuenta adelantamientos».** La contribución al indicador y la causa del movimiento son afirmaciones diferentes.
- **Sobra / falta:** los rankings de circuitos distraen del hallazgo principal, especialmente convertidos en diez tarjetas móviles. Dejaría unos ejemplos visibles y el resto desplegable. Falta llevar arriba la comparación **6,31→3,98 entre todos / 1,81→2,12 entre clasificados**. Además, 20 salidas pueden corresponder a una sola carrera: el ranking necesita hacer visible esa fragilidad.

**Fútbol: el caso más rico y el que más necesita edición.**  
[Ver HTML](F:/Proyectos/data-school/INFORMES/futbol.html)

- **Jerarquía:** plantea tres investigaciones: evolución del gol, ventaja local y rendimiento respecto al modelo. La cabecera mezcla una media, una diferencia de goles, un equipo y una medida de cobertura. En cinco segundos se reconoce el tema, pero cuesta identificar qué se ha descubierto.
- **Explicación:** pondría como protagonista **«La caída aparente de goles se atenúa al comparar dentro de los grupos»**. Ventaja local y puntos esperados pueden seguir como resultados secundarios dentro de los nueve apartados.
- **Código:** el SQL tiene 14 líneas y el cálculo de puntos, 5. El SQL muestra bien la idea de dividir por grupos, pero **no incluye el filtro de aficionados** al que corresponde la nota con 3,78→3,77→3,97. También usa la máxima jornada observada: con cobertura parcial, debe explicarse cuándo representa realmente el final de temporada.
- **Conclusión:** «no un cambio del juego» es demasiado categórico. La propia explicación conserva una bajada del 3,1 % en fútbol base. Mejor: **«La caída agregada exagera el descenso: en aficionados no aparece y en fútbol base se reduce al 3,1 %».**
- **Sobra / falta:** sobra presentar todos los resultados como igualmente importantes. Falta una comparación visual directa entre el patrón agregado y el de cada grupo. «El local gana +0,435 goles» debería ser **«el local marca, de media, 0,435 goles más»**. La mezcla de fútbol y fútbol sala necesita una etiqueta visible junto a los indicadores afectados.

**En conjunto, mantendría los nueve apartados y distinguiría mejor sus funciones.**

«El proceso» debería explicar las decisiones del análisis; «Qué he hecho», la aportación concreta del autor; «Qué he aprendido», una enseñanza transferible. Ahora se repiten descargas, validaciones, agregaciones y resultados entre esas secciones. Para enseñar, ayudaría que cada caso incluyera una pregunta breve al lector antes de revelar la comparación clave.

Los bloques de código **no son demasiado largos**. El contraste calculado entre texto y fondo es aproximadamente **15,2:1**, por lo que no hace falta reforzarlo. La dificultad está en:

- **Letra de 13 px** y líneas largas que se parten dentro de identificadores, cadenas y comentarios.
- Comentarios que, al continuar en otro renglón, parecen instrucciones nuevas.
- Igual peso visual para preparar datos, redondear y realizar el cálculo central.
- Variables y funciones cuyo origen queda fuera del fragmento.

Cada bloque necesita una pequeña secuencia: **qué entra → qué operación importa → qué resultado sale**. Los fragmentos pueden seguir siendo breves, acompañados de un enlace real al código completo y los datos. Las rutas escritas como texto no permiten repetir el caso desde la página.

**«En una frase» sí; «Con un dato más», separado y con otra función.**  
El primero orienta y sirve para recordar. El segundo plantea investigación futura: lo movería a «Siguiente pregunta». No bastan para sustituir límites y aprendizaje, ni necesitan resumir todos los hallazgos. En F1, los tiempos por vuelta ayudarían a investigar, pero no garantizan por sí solos separar adelantamientos, abandonos y estrategia. En fútbol, el minuto del gol abre otra pregunta —el ritmo dentro del partido— en lugar de resolver la comparación entre temporadas.

**Cambios priorizados**

1. **Corregir el alcance de las afirmaciones:** medias horarias y ahorro energético en finanzas; cambios de posición en F1; efecto atenuado y cobertura parcial en fútbol.
2. **Elegir un mensaje principal por cabecera:** una frase de resultado, una cifra protagonista y como máximo dos apoyos. Trasladar tamaño de muestra y cobertura a una ficha secundaria visible.
3. **Mostrar una prueba visual en la primera pantalla:** perfil horario, comparación de las dos medidas de F1 y comparación agregada/por grupos en fútbol.
4. **Hacer corresponder cada fragmento con su resultado:** incluir filtros, definir entradas y distinguir código ilustrativo de código ejecutable.
5. **Reformatear el código para móvil:** 15 px, llamadas divididas con intención, comentarios largos encima de la operación y sin alineaciones mediante espacios.
6. **Añadir acceso directo a código y datos:** fichero completo, requisitos, comando y salida esperada; en fútbol, una muestra utilizable fuera del servidor.
7. **Conservar «En una frase» y trasladar «Con un dato más»:** conclusión breve junto al hallazgo y siguiente investigación en un bloque independiente.
8. **Reducir repeticiones entre apartados:** mantener los nueve, asignando una función distinta a proceso, aportación, límites y aprendizaje.
9. **Compactar las comparaciones secundarias y mejorar el índice:** tablas completas desplegables en móvil, acceso a los nueve apartados y enlaces del índice más cómodos de pulsar.

La tabla combina medidas del HTML y del [registro existente](F:/Proyectos/data-school/proyectos/ui-casos/data/mediciones-antes2.json). **El “después” es un objetivo de aceptación pendiente de implementar y comprobar.**

| Métrica | Antes | Después esperado |
|---|---|---|
| Comprensión en 5 segundos | Sin prueba con usuarios | ≥4 de 5 personas identifican el hallazgo y su alcance por página |
| Cifras destacadas en cabecera | 4 por página | 1 principal + máximo 2 apoyos |
| Primera pantalla con prueba visual del hallazgo | 0 de 6 capturas | 6 de 6 |
| Tamaño del código | 13 px | 15 px |
| Longitud máxima de línea de código | Finanzas 91; F1 98; fútbol 94 caracteres | ≤78 en fuente y 0 identificadores partidos automáticamente a 390 px |
| Contraste del código | ≈15,2:1 | Mantener ≥7:1 |
| Bloques con entrada y salida explícitas | 0 de 6 con ambas identificadas | 6 de 6 |
| Acceso directo al código completo desde el apartado 9 | 0 de 3 páginas | 3 de 3 |
| Apartados enlazados desde el índice | 5 de 9 | 9 de 9, mediante índice desplegable |
| Desbordamiento horizontal del documento | 0 de 6 vistas | Mantener 0 de 6 |
