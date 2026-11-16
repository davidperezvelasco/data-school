# Revisión de UI de Codex

**Qué se le pidió.** Revisar las tres páginas de casos a 390×844 y a 1280×800 (jerarquía,
legibilidad, qué sobra y qué falta para que se entienda sin explicación), con las capturas del
estado anterior adjuntas y el HTML a la vista; sin editar ficheros.

**Qué devolvió.** El texto que sigue, tal cual, el 16/11/2026 (Codex CLI 0.165.0). Lo aplicado y lo
descartado está en `INFORMES/UI-MEDICIONES.md`, con medición antes/después.

---

Las tres páginas permiten reconocer el tema, pero **ninguna muestra el hallazgo en cinco segundos**. El titular presenta el asunto; la entradilla destaca el volumen de datos; después llegan pregunta, fuente y proceso. La respuesta queda enterrada.

La base visual funciona: fondo tranquilo, buen contraste y una columna cómoda para leer. La mejora principal es editorial: **respuesta primero, evidencia después y método accesible para estudiar**.

Revisión basada en las capturas y en el HTML/CSS, sin modificar archivos. Los comentarios sobre contenido situado fuera de las capturas proceden del marcado; no he vuelto a renderizar las páginas.

**Evaluación del conjunto**

| Aspecto | Diagnóstico y corrección |
|---|---|
| **Jerarquía · las tres · ambos tamaños** | Los números de cobertura —2.184 precios, 1.169 carreras, 321.326 partidos— reciben atención antes que las conclusiones. Mantenerlos en una línea secundaria de alcance y colocar un resumen del resultado inmediatamente después del `h1`. |
| **Orden · las tres · ambos tamaños** | Las ocho secciones funcionan como memoria del trabajo, pero retrasan la comprensión. Proponer: cabecera → resumen → resultados → explicación → método y fuentes → aprendizaje. Conservar el contenido didáctico, accesible mediante enlaces internos. |
| **Longitud de línea · las tres · escritorio** | Los aproximadamente **664 px útiles** de columna funcionan bien. No ensanchar los párrafos para acomodar tablas. Dar a estas un contenedor propio si necesitan más espacio. |
| **Texto · las tres · móvil** | Los **17 px y el interlineado 1,6**, con 350 px útiles, son adecuados. La sensación de densidad viene principalmente de los párrafos largos y de repetir información. Separar ideas y añadir subtítulos descriptivos antes de aumentar tamaños. |
| **Contraste · las tres · ambos tamaños** | El texto principal tiene aproximadamente **14,5:1** y las notas **5,5:1** contra el fondo. El contraste cromático es bueno; las notas pierden presencia por sus **13,6 px** y por contener información importante. Usar 15–16 px para explicaciones necesarias. |
| **Escaneabilidad · las tres · ambos tamaños** | “La pregunta”, “El proceso” y “El hallazgo” orientan sobre el documento, pero no cuentan nada del resultado. Sustituirlos por encabezados informativos: “La hora cambia el precio”, “Qué cambia al excluir abandonos”, etc. |
| **Cifras · las tres · ambos tamaños** | Las etiquetas de KPI son de **11,5 px**, monoespaciadas; el número crece, pero su significado queda pequeño. Subir etiquetas a 14–16 px, usar una tipografía de lectura y reservar monoespaciada para códigos. Aplicar `font-variant-numeric: tabular-nums` a cifras comparables. |

**Finanzas — `_revision-finanzas.html`**

- **Jerarquía · 390×844 y 1280×800.** “La factura de la luz” identifica el tema, pero no la conclusión. En escritorio, “El hallazgo” apenas aparece al pie de la captura; en móvil todavía se está entrando en el proceso. Propondría un titular como **“La hora de consumo cambia el coste de la luz”**, seguido del resultado cuantificado y su periodo. Mover el bloque de resultados antes de fuente y proceso.

- **Contexto del ahorro · ambos tamaños.** “Ahorro al mover el consumo: 26,7 %” puede leerse como ahorro sobre la factura completa. La aclaración sobre potencia e impuestos llega después de las gráficas. Colocar junto a esa cifra: **“Simulación: 270 kWh/mes concentrados a las 4:00; solo coste de energía”**. Mostrar también **8,08 €/mes**, diferencia entre 30,28 y 22,20 €. El supuesto debe estar dentro del bloque del resultado, no como nota distante.

- **Coherencia del periodo · ambos tamaños.** La entradilla y la fuente anuncian enero–marzo de 2024, pero la gráfica mensual incluye **abril**. Antes de destacar cifras, conciliar periodo, muestra y resultados. En HTML, hacer que entradilla, leyenda y pie de figura compartan el mismo alcance validado.

- **Unidades · ambos tamaños, contenido inferior.** Las barras muestran “88,86 €”, aunque representan **€/MWh**. Cada gráfica necesita `figure` y `figcaption` con variable, unidad, periodo y forma de agregación. Puede indicarse la unidad una vez en un encabezado inequívoco; “€” a secas induce a interpretar un coste total.

- **Gráficas · especialmente 390×844.** Las columnas fijas de `6rem` y `4.5rem` dejan unos **166 px para la barra**. La etiqueta horaria ocupa espacio innecesario. Para esta página, usar algo próximo a `3rem minmax(0,1fr) max-content`; indicar que todas las horas comparten escala. Destacar 4:00 y 20:00 con texto y tratamiento visual, y resumir primero su comparación antes de las 24 filas.

- **Qué sobra · ambos tamaños.** “La factura de la luz con datos reales” repite el titular; las 2.184 filas reaparecen varias veces; “El proceso” y “Qué he hecho” cuentan casi lo mismo. Fusionar la explicación metodológica. Llevar huella, consulta y detalles de reproducción a un bloque específico. Corregir también el doble punto tras “valores”.

**F1 — `f1.html`**

- **Promesa del titular · ambos tamaños.** “¿Cuánto se gana adelantando?” promete medir adelantamientos, pero el análisis mide cambios de posición entre parrilla y meta. El propio texto reconoce que no distingue adelantamiento de error. Propuesta: **“Los abandonos cambian cómo interpretamos el movimiento de la parrilla”**. La entradilla puede destacar que **el 52,3 % del movimiento corresponde a coches que no acaban**, definiendo “movimiento” al lado.

- **Entrada · 390×844.** La entradilla enumera tres tamaños de muestra y termina con “dos cosas que se suelen mezclar”, sin decir cuáles. Después se repite la pregunta. Sustituir esa intriga por una explicación directa: comparar toda la parrilla y comparar únicamente a los clasificados produce lecturas distintas. Dejar carreras y temporadas en una línea secundaria.

- **Medidas · ambos tamaños, contenido inferior.** El texto define una resta con signo y luego presenta **5,33 y 1,97 “puestos de media”**, mientras afirma que las medidas suman cero. Falta explicitar el paso al **valor absoluto** usado para medir movimiento. Nombrar el KPI “Cambio absoluto medio de posición” y distinguirlo de “puestos ganados”. Incluir una definición breve junto a las cifras y dejar el ejemplo desarrollado debajo.

- **KPI · ambos tamaños.** El tamaño de muestra ocupa el mismo nivel que la comparación central. Además, el grid actual genera **tres tarjetas y una segunda fila en escritorio**, y dos por fila en móvil. Diseñar un bloque específico de comparación: dos cifras con etiquetas paralelas y una explicación compartida. En móvil, apilarlas si la etiqueta o la unidad se parten.

- **Tabla · 390×844.** El desbordamiento indicado concuerda con una tabla de cinco columnas sin contenedor adaptable. Envolverla en una región con `max-width:100%; overflow-x:auto`, nombre accesible y aviso visible de desplazamiento. Mantener los nombres legibles, alinear números a la derecha y evitar reducir toda la tabla para hacerla caber. El desplazamiento debe afectar a la tabla, no al documento.

- **Contexto de la tabla · ambos tamaños.** Se pasa de circuitos con mucho movimiento a otros con poco sin separar los bloques. Añadir `caption`, `thead`, `tbody`, encabezados con `scope` y dos grupos: “Mayor movimiento” y “Menor movimiento”. Especificar **puestos, población y periodo**. La presencia de circuitos con una sola carrera debe quedar cerca del título como advertencia de muestra pequeña.

- **Qué sobra · ambos tamaños.** “No existe paquete instalable con ese nombre”, paginar de cien en cien y los detalles del JSON interrumpen la lectura divulgativa. Llevarlos a “Cómo reproducirlo”, con enlace real al repositorio. La limitación sobre la primera vuelta aparece dos veces: concentrarla en la definición inicial y en el apartado metodológico.

**Fútbol — `futbol.html`**

- **Jerarquía · ambos tamaños.** El titular anuncia un campo de estudio y la entradilla ofrece tres preguntas; ninguna respuesta aparece en pantalla. Convertirlas en **tres conclusiones breves con enlaces a su evidencia**: evolución de goles, ventaja local y equipos por encima del modelo. El total de partidos debe acreditar el alcance, no sustituir al resultado.

- **Negritas · especialmente 390×844.** El párrafo de preguntas está completamente en negrita y la fuente acumula cifras, fechas y nombres destacados. Se forman bloques oscuros que compiten con los encabezados. Reservar `strong` para el resultado o término que se quiera localizar; presentar procedencia, periodo y cobertura como una lista breve de metadatos.

- **Matiz del hallazgo · ambos tamaños, contenido inferior.** “Los goles no bajan al final: lo parece” es demasiado general: en aficionados pasan de **3,78 a 3,97**, mientras que en la base bajan de **6,69 a 6,48**. Propuesta: **“La caída aparente se reduce al comparar dentro de cada grupo”**, seguida de ambos casos. La cabecera debe anticipar ese matiz.

- **Cobertura · ambos tamaños.** El aviso de que solo el **23,8 % de las ediciones** tiene todos sus grupos completos es relevante para interpretar el estudio, pero aparece como nota pequeña dentro de una fuente extensa. Mostrar junto al resumen una frase breve sobre cobertura parcial y enlazar la explicación. Aclarar también qué resultados incluyen fútbol sala.

- **Tablas · 390×844.** Ambas tablas tienen seis columnas y necesitan tratamiento propio. Aplicar desplazamiento local, encabezados semánticos y cifras alineadas. Para enseñar la conclusión sin recorrer horizontalmente la tabla, colocar antes una síntesis: ventaja local por categoría y equipo destacado, respectivamente. Conservar las tablas completas para estudiar.

- **Ranking · ambos tamaños.** La tabla comienza con **Gª Segoviana “B”, +0,89 puntos por partido**, pero el relato destaca al C.D. Langa. Elegir un protagonista coherente o explicar por qué se usa otro ejemplo. Añadir al `caption` los filtros —mínimo de partidos y conciliación con clasificación— y aclarar que “esperados” procede de un modelo de diferencia de goles, no de ocasiones de gol.

- **Precisión y redundancia · ambos tamaños.** “Comprobar que no hay huecos” puede confundirse con cobertura completa cuando se refiere a registros con marcador. Cambiarlo por una descripción precisa. La nota “Suma de partidos de la tabla” aparece bajo unas barras: sustituir “tabla” por el elemento correcto y aclarar la relación entre 317.316 y los 4.010 sin categoría.

**Qué falta para verlas, estudiarlas y enseñarlas**

En las tres introduciría la misma estructura reconocible:

1. **Cabecera:** tema, respuesta principal, periodo y límite esencial.
2. **Resumen:** dos o tres resultados con unidad y contexto.
3. **Navegación breve:** “Resultados · Cómo se calculó · Fuentes y límites”.
4. **Evidencia:** cada gráfica o tabla con título que explique qué buscar y pie que defina medida, población y periodo.
5. **Método y aprendizaje:** conservar el contenido docente, eliminando repeticiones.

Un `<nav aria-label="Contenido">` con enlaces a `id` de sección basta; no necesita JavaScript ni una barra fija. Los detalles técnicos pueden ir en `<details>`, pero las limitaciones necesarias para entender una conclusión deben permanecer visibles.

En las barras de F1, las etiquetas largas dentro de una columna de `6rem` también merecen revisión: en móvil, colocar etiqueta y valor encima de la barra evita comprimir el gráfico. Mantendría Georgia para lectura y ajustaría primero estructura y tamaños secundarios.

**Cambios priorizados**

1. **P0 — Resolver ambigüedades:** periodo de finanzas; cambio neto frente a absoluto en F1; conclusión por categoría en fútbol.
2. **P0 — Subir la respuesta:** resumen inmediatamente después del titular, antes de fuente y proceso.
3. **P0 — Contener las tablas móviles:** desplazamiento horizontal local en F1 y fútbol, sin desbordamiento de página.
4. **P0 — Unir cifra y significado:** unidad, periodo, población y supuesto junto a cada resultado principal.
5. **P1 — Reescribir titulares y entradillas:** comunicar la conclusión; reducir la enumeración inicial de tamaños de muestra.
6. **P1 — Rediseñar los KPI según cada historia:** comparación en F1, escenario en finanzas y tres respuestas en fútbol.
7. **P1 — Añadir títulos y pies autosuficientes:** `figure/figcaption`, `caption`, encabezados semánticos y contexto de muestras pequeñas.
8. **P1 — Mejorar lectura secundaria:** etiquetas de KPI y notas mayores; menos negritas; cifras alineadas.
9. **P2 — Añadir navegación interna y consolidar método:** facilitar tanto exposición rápida como lectura detenida.
10. **P2 — Limpiar repeticiones y metadatos:** huellas y detalles de descarga en reproducción, enlaces descriptivos al repositorio y `overflow-wrap:anywhere` para URLs largas.

**Antes/después esperado**

Los objetivos siguientes son criterios de aceptación propuestos; no resultados medidos.

| Métrica | Antes observado | Después esperado |
|---|---|---|
| Hallazgo identificable en la primera pantalla | Ninguna página lo presenta explícitamente | Las tres muestran una respuesta y su contexto |
| Comprensión tras cinco segundos | Se reconoce el tema; falta la conclusión | En una prueba, al menos 4 de 5 lectores explican el resultado principal |
| Acceso al resultado principal | Exige atravesar fuente y proceso | Disponible antes del primer desplazamiento |
| Desbordamiento del documento a 390 px | Indicado en F1 y fútbol | **0 px**; desplazamiento limitado a tablas |
| Etiquetas de KPI | 11,5 px | 14–16 px y asociación clara con su cifra |
| Interpretación de unidades | “€” ambiguo; “movimiento” sin definición suficiente | Cada cifra principal tiene unidad y medida inequívocas |
| Lectura autónoma de figuras y tablas | Contexto repartido en párrafos | Cada elemento identifica medida, alcance y lectura principal |
| Navegación para estudiar | Sin índice interno | Método y fuentes accesibles con un enlace |
| Consistencia editorial | Periodos, formulaciones y protagonistas desalineados | Ninguna contradicción entre resumen, evidencia y explicación |
