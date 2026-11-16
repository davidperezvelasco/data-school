# Cambios aplicados tras la revisión de Codex

Revisión completa: `INFORMES/REVISION-CODEX.md` (Codex CLI 0.165.0, 2026-11-16). Aquí está qué se
aplicó, qué no y por qué. **La revisión de finanzas no se puede aplicar desde aquí**: esa página vive
en otro repositorio (`aprender/web/casos/`) y la publicación la hace el chat de servidor. Se deja el
encargo escrito abajo.

## F1 · `INFORMES/f1.html` y `FICHA-F1.md`

| Sugerencia | Decisión | Qué se hizo |
|---|---|---|
| La pregunta era circular («ganar posiciones» = «terminar más arriba») | **Aplicada** | Se reformula: «¿cuánto cambia el orden de la parrilla desde la salida hasta la meta?». |
| «¿Cuántas veces se pierde la carrera en la salida?» no se contesta | **Aplicada** | Se quita; en su lugar, nota que no se mide la primera vuelta. |
| El detalle del paquete inexistente interrumpe | **Aplicada** | Pasa a nota técnica de una línea. |
| Definir las dos medidas con fórmula y ejemplo | **Aplicada** | Apartado «Las dos medidas, con un ejemplo» con la resta y un caso de tres coches. |
| Explicar quién «llega» | **Aplicada** | Clasificado = terminó o se le contó vuelta; fuera abandonos, descalificados y no salidos. |
| Conciliar 26.313 → 25.958 | **Aplicada** | Paso explícito: −89 filas de dos coches (años 50), −266 salidas desde boxes = 25.958. |
| Fecha de corte y última carrera | **Aplicada** | 8 de noviembre de 2026, GP de Brasil; la temporada 2026 está en curso. |
| Enlazar la API | **Aplicada** | `https://api.jolpi.ca/ergast/f1/` como enlace. |
| Circuitos con número de carreras y periodo | **Aplicada en parte** | Se añade la columna de carreras. El periodo por circuito exigiría otra consulta y queda como mejora. |
| «La mitad de la remontada era abandono ajeno» sin demostrar | **Aplicada** | Se cuantifica: **52,3 %** de todo el movimiento (suma de cambios en valor absoluto) lo producen coches que no acaban. |
| «+3,2 a favor de todo el mundo, imposible» | **Aplicada** | Se explica que es el efecto de quitar de la cuenta a los que abandonan, no una imposibilidad. |
| Dos gráficas con escalas distintas | **Aplicada** | Una sola gráfica de cuatro barras con la misma escala. |
| Título promete adelantamientos y se mide cambio de posición | **Aplicada** | El titular se mantiene como pregunta, pero el texto dice desde el principio que se mide cambio de posición, no adelantamiento en pista. |

## Fútbol · `INFORMES/futbol.html` y `FICHA-FUTBOL.md`

| Sugerencia | Decisión | Qué se hizo |
|---|---|---|
| Faltan 4.010 partidos en la tabla de categorías | **Aplicada** | Fila «sin categoría» (4.010 partidos, 4,10 goles) en la gráfica y en la tabla, con nota de cuadre. |
| «Los goles no bajan al final» es rotundo | **Aplicada** | Matizado: en aficionados no baja; en la base cae un 3,1 %, no un 12 %. |
| Definir edición y grupo | **Aplicada** | «Edición = una competición en una temporada»; los grupos se nombran al describir la base. |
| Cómo se calculan los tercios | **Aplicada** | Última jornada de cada grupo partida en tres, ponderando por partidos. |
| Mostrar también los tercios de la base | **Aplicada** | Añadidos 6,69 / 6,31 / 6,48 al texto. |
| Unidades en las cabeceras | **Aplicada** | «Ventaja local (goles/partido)» y «Puntos esperados (modelo)». |
| Orden de la tabla | **Aplicada** | Reordenada por exceso, con la Gª Segoviana primera. |
| «Ganó los partidos igualados» sin demostrar | **Aplicada** | Se sustituye por la comparación con el modelo: 25 puntos más de lo que suele valer ese balance. |
| «No es ruido» | **Aplicada** | Se cambia por «está en el 0,2 % más extremo de la distribución; eso lo hace raro, no demuestra que se repita». |
| Mezcla fútbol y fútbol sala sin desglosar | **Aplicada** | Se dice: 8.638 partidos de sala con 7,79 goles. |
| Enlazar fuentes, consultas y CSV | **No aplicada** | Las consultas y los CSV viven en el repositorio local, sin URL pública. Poner un enlace roto sería peor; queda anotado como pendiente cuando el proyecto tenga repo público. |

## Finanzas · `casos/finanzas.html` (publicada; **no se toca desde aquí**)

Cambios que el chat de servidor debería aplicar, por orden de importancia:

1. **Abril.** La página dice que analiza enero–marzo de 2024 (2.184 filas), pero la gráfica mensual
   incluye abril (55,34 €/MWh). O el análisis es de enero–abril, o la gráfica sobra. Hay que
   decidirlo mirando los datos y corregir el texto en consecuencia.
2. **Unidades.** Las barras de precio dicen «88,86 €»; deberían decir «88,86 €/MWh» o llevar la unidad
   en el rótulo.
3. **«Hora más barata: 4:00»** → «hora con menor precio medio del periodo».
4. **El 26,7 % de ahorro** es un escenario teórico (mover 270 kWh a la hora barata, sin potencia ni
   impuestos); decirlo junto a la cifra.
5. **«La media y la mediana están cerca, luego no hay colas»** no se deduce de dos cifras; quitar la
   inferencia o añadir percentiles.
6. Enlazar la consulta a REE y citar la licencia concreta.

No se ha modificado ningún fichero de `F:\Proyectos\ProyectoServidor`.
