He leído las tres páginas enteras sin cambiar nada. No he podido renderizarlas de nuevo porque no tenía permiso para ejecutar scripts. Las cifras de "antes" salen de leer el HTML y de la captura `codigo-f1-movil.png`. Esa captura puede ser anterior al CSS actual, que ya parte las líneas largas en lugar de cortarlas.

---

# Revisión de las tres páginas de casos

## Problemas comunes a las tres páginas

- **El índice no sigue el orden de la página.** Tiene 5 enlaces para 9 apartados y empieza por "Resultado", que es el apartado 4. Faltan Pregunta, Qué he hecho, Qué no he hecho y Conceptos. En F1, "Cómo se calculó" lleva a un apartado que se llama "El proceso".
- **Se repite lo mismo varias veces.** El apartado 3 (Proceso) y el 5 (Qué he hecho) cuentan lo mismo en las tres páginas. "Huella del fichero" y "Reproducibilidad" aparecen igual en los Conceptos de las tres. La cifra principal sale muchas veces: 82,22 sale 7 veces en finanzas, 321.326 sale 8 en fútbol y 52,3 % sale 5 en F1.
- **El recuadro de conclusión llega tarde y repite la entradilla.** Está al final del apartado 4, después de que la entradilla y el resumen ya hayan dicho lo mismo.
- **Formato de los bloques de código:**
  - **Contraste:** muy bueno, texto claro (#e9f0ea) sobre fondo casi negro (#101b16).
  - **Comentarios:** tienen el mismo color que el código, así que no se distinguen.
  - **Tamaño de letra:** el código va a 13 px y el texto a 17 px.
  - **En móvil (390 px):** caben unos 40 caracteres por línea. Unas 30 de las aproximadamente 46 líneas de código pasan de esa medida. La más larga, en F1, tiene unos 104 caracteres. Las líneas largas se parten sin sangría y pierden la estructura.
  - **Tildes:** faltan en los comentarios ("dias", "Electrica", "maximo", "pagina", "ultima", "entre si"), y el resto de la página sí las lleva.
- **El código no se entiende sin saber programar.**
  - Son trozos sueltos que usan variables que no se definen en ningún sitio: `filas`, `por_mes`, `horas`, `get`, `carreras`, `llegan`, `ajustar`, `equipos`. No se indica que son extractos.
  - Hay construcciones opacas: `lambda`, `enumerate`, `Decimal.quantize`, `group by 1`, `using`, alias de una letra.
  - Falta lo más útil para enseñar: una frase en lenguaje normal antes de cada bloque y lo que devuelve, por ejemplo "sale: 4:00 → 82,22".
- **Los pies de página no coinciden.** Finanzas enlaza la ruta `#/caso/finanzas` y la URL del fichero. F1 y fútbol muestran la ruta del repositorio (`aprender/web/casos/...`).

---

## Finanzas: "La factura de la luz"

**1. Comprensión en 5 segundos.** Es la mejor de las tres. El título dice el tema y la entradilla da el hallazgo con dos cifras. El resumen tiene 4 cifras que se leen de un vistazo. Pegas:
- "Sin cambiar lo que se gasta" es ambiguo: no se sabe si habla de kWh o de euros. Mejor decir "sin consumir menos kWh".
- El gráfico de 24 barras no marca la hora más barata ni la más cara.
- En el gráfico por mes, la barra "2024-04-01" es **una sola hora**, pero pesa visualmente igual que un mes entero. Es un error visual aunque la nota lo explique. Además, la etiqueta no cabe en la columna de 3,4 rem del móvil.

**2. Código.**
- El bloque 1 se titula "Descargar y validar", pero no descarga nada: solo muestra la URL.
- El comentario `# 2.184 filas, 0 duplicados` está en la línea equivocada. La comprobación de duplicados es la línea siguiente.
- En el bloque 2, la mediana se redondea con `Decimal(...).quantize(..., ROUND_HALF_UP)` y la media no se redondea. Además, `barata[1]` no dice qué es el `[1]`.
- Los comentarios con el resultado (`# 30,28 EUR/mes`, `# 26,7 %`) son lo mejor del código: hay que mantenerlos y extenderlos.

**3. Conclusión.**
- "En una frase" **exagera**. "Mueve la factura casi tanto como cuánto se consume" no está demostrado. El 26,7 % supone llevar **todo** el consumo a las 4:00, y eso no es realista. Mejor: "Pasar el consumo de las 20:00 a las 4:00 abarata la energía a menos de la mitad".
- "Con un dato más" (producción solar y eólica) tiene sentido. Pero el paso 5 del Proceso dice "Buscar la causa en la producción solar…" como si se hubiera hecho, y "Qué no he hecho" dice que no se hizo. Hay que quitar ese paso 5.

**4. Qué sobra y qué falta.**
- **Sobra:** "Qué he hecho" (repite el Proceso), la huella repetida en Conceptos y la barra de abril como barra.
- **Falta:** una cifra en euros que se entienda. Por ejemplo: "una lavadora de 1 kWh cuesta X € a las 20:00 y Y € a las 4:00". También falta un escenario realista, como mover el 30 % del consumo.

---

## F1: "¿Cuánto se gana adelantando?"

**1. Comprensión en 5 segundos.** El título pregunta algo que la página **no contesta con una cifra**: la respuesta real es "menos de lo que parece, porque la mitad son abandonos". La entradilla es buena. Pegas:
- En el resumen, "1,97 puestos de cambio medio" no dice que es en valor absoluto, ni con qué se compara.
- En las tablas de circuitos entran circuitos con **1 carrera** (Donington, Madring). Con una sola carrera, ese ranking es ruido.
- La columna "Movimiento" no dice ni la unidad ni qué medida usa.
- Madring tiene el menor movimiento y a la vez el mayor "% que sube" (68,2 %). Sin explicación, eso desconcierta.
- Las etiquetas de las barras ("1950–99 · todos") no caben en una columna de 4,4 rem, y en móvil son 3,4 rem.

**2. Código.**
- El bloque 1 (paginación) se entiende bastante bien gracias a sus dos comentarios. El comentario del 429 explica el **porqué**, que es lo que más vale.
- `datos["MRData"]["RaceTable"]["Races"]` no le dice nada a un principiante.
- En el bloque 2, `bruto = parrilla - orden_meta` es perfecto. Las dos líneas siguientes, de unos 76 y 104 caracteres con `enumerate`, `sorted` y `lambda`, son ilegibles para quien no programa. Conviene partirlas en tres pasos con nombre: `ordenar_por_salida`, `ordenar_por_meta`, `restar`.

**3. Conclusión.**
- "En una frase" es buena: es el hallazgo de verdad. Pero repite casi palabra por palabra la entradilla.
- "Con un dato más" **contradice** el apartado 6. La conclusión pide tiempos de vuelta, y "Qué no he hecho" dice "no uso tiempos de vuelta: no hacen falta".

**4. Qué sobra y qué falta.**
- **Contradicción de método:**
  - La nota de la línea 128 dice que "las dos medidas suman cero por construcción".
  - La nota del código dice que "la primera suma el efecto de las retiradas".
  - "Qué he aprendido" habla de "+3,2 puestos" contando solo a los que llegan, una tercera medida que no aparece en ningún otro sitio.
  - Esto hay que resolverlo: una página para enseñar no puede contradecirse en su punto central.
- **Sobra:** el aviso de la primera vuelta, que aparece 2 veces.
- **Falta:** un gráfico del ejemplo de 3 coches, porque es la mejor explicación de la página y ahora es texto corrido.

---

## Fútbol: "El gol en el fútbol de Castilla y León"

**1. Comprensión en 5 segundos.** Es la más floja:
- El título es un tema, no un hallazgo.
- La página tiene **tres preguntas** y la entradilla mezcla tres mensajes.
- El resumen junta cifras que no tienen relación entre sí. Una de ellas es un aviso (23,8 % de cobertura) y otra es el **segundo** equipo del ranking (Langa) sin contexto.

**2. Código.**
- El SQL es lo más legible de las tres páginas para alguien que no programa: `select … from … where` se lee casi como texto. Pero los alias de una letra (`m`, `pg`, `md`, `g`, `j`) y `group by 1` lo hacen opaco.
- **La consulta no separa por categoría**, y la nota dice que da "3,78 → 3,77 → 3,97", que son cifras **solo de aficionados**. El código mostrado no produce la cifra publicada.
- En el bloque Python hay nombres a medias en inglés (`gf`, `ga`, `ppg`). `ajustar()` no se explica.

**3. Conclusión.**
- "En una frase" **exagera**: dice "no un cambio del juego". La entradilla dice "sobre todo", y el texto admite que en las categorías de base los goles bajan un 3,1 %. Además, la frase solo responde a 1 de las 3 preguntas.
- "Con un dato más" (minuto de cada gol) puede ser falso. El apartado 6 dice que no se usaron las actas, con 4,5 millones de eventos. Si las actas traen el minuto, el dato ya existe. Hay que comprobarlo antes de publicar.

**4. Qué sobra y qué falta.**
- **Incoherencia grave:** la página da una media de 6,07 goles por partido, pero el análisis por jornadas va de 3,96 a 3,49. No se dice a qué subconjunto corresponde ese análisis, y el lector concluye que hay un error.
- **Tres recuentos sin conciliar:** 46.933 comparaciones, 30.886 que cuadran y 16.431 equipos-temporada evaluados. Falta una cadena tipo "A − B = C", como la que sí tiene F1.
- **Origen de los datos opaco:** "en el servidor de David" y "Fondo Popular/FACYLF" no le dicen nada a un lector externo, y no se puede reproducir.
- La temporada 2026-27 está en curso y no se avisa. F1 sí lo avisa.
- **Sobra:** la tabla de 6 columnas por 8 categorías. En móvil son 48 filas apiladas. Bastaría con "gana local" en barras.
- **Falta:** las barras de las categorías de base en el gráfico por tercios, porque solo se dibujan las de aficionados.

---

## Las 8 prioridades

1. **Corregir contradicciones e incoherencias de cifras.** F1: decir qué medida suma cero y quitar o explicar el +3,2. Fútbol: decir a qué subconjunto corresponden el 3,96→3,49 frente al 6,07, y añadir el filtro de categoría a la consulta SQL o cambiar la nota. Finanzas: quitar el paso 5 del Proceso.
2. **Rehacer "En una frase" para que no exagere y ponerla justo debajo del título**, en lugar de la entradilla actual. Se quita la repetición y la conclusión pasa a verse en los primeros 5 segundos.
3. **Cambiar "Con un dato más" para que no contradiga "Qué no he hecho"** (F1: tiempos de vuelta; fútbol: actas). Debe nombrar un dato que de verdad no se tiene.
4. **Añadir antes de cada bloque de código una línea "Qué hace, en una frase"** y después una línea "Qué sale" con la cifra. Marcar los bloques como extractos.
5. **Legibilidad del código:**
   - partir las líneas para que ninguna pase de 60 caracteres;
   - poner los comentarios en otro color (por ejemplo #9fc3b0, en cursiva);
   - subir la letra a 14 px;
   - poner tildes en los comentarios;
   - cambiar los alias de una letra por nombres completos;
   - convertir las comprensiones de F1 en 3 pasos con nombre.
6. **Unir "Proceso" y "Qué he hecho" en un solo apartado**, de 9 a 8 apartados. Hacer que el índice enlace todos los apartados y siga su orden.
7. **Arreglar los gráficos:** marcar en color la hora más barata y la más cara, quitar la barra de abril (dejarla solo en la nota), y ensanchar las etiquetas o ponerlas encima de la barra en móvil.
8. **Fútbol, centrar la página:**
   - un título con el hallazgo;
   - un resumen con 3 cifras de las preguntas (no el aviso de cobertura);
   - una cadena de conciliación 46.933 → 30.886 → 16.431;
   - un origen de datos entendible desde fuera;
   - un aviso de la temporada en curso;
   - un mínimo de carreras en las tablas de F1.

## Antes y después esperado

| Métrica (medible en el HTML o con `medir.py`) | Antes | Después |
|---|---|---|
| Contradicciones internas detectadas (finanzas / F1 / fútbol) | 2 / 3 / 3 | 0 / 0 / 0 |
| "En una frase" visible sin desplazarse a 390 px | 0 de 3 | 3 de 3 |
| Veces que aparece la cifra principal (82,22 / 52,3 % / 321.326) | 7 / 5 / 8 | ≤ 3 cada una |
| Enlaces del índice / apartados | 5 de 9, desordenados | 8 de 8, en orden |
| Líneas de código de más de 60 caracteres (aprox., en las tres) | ~25 | 0 |
| Línea de código más larga | ~104 caracteres (F1) | ≤ 60 |
| Tamaño de letra del código | 13 px | 14 px |
| Comentarios que se distinguen del código por color | no | sí |
| Bloques con "qué hace" y "qué sale" en lenguaje normal | 0 de 6 | 6 de 6 |
| Variables sin definir y sin explicar en los bloques | ~8 | 0 (o marcadas como "viene del paso anterior") |
| Comentarios de código sin tilde | ≥ 6 | 0 |
| Apartados por página | 9 | 8 |
| Filas de tabla apiladas en móvil (fútbol, categorías) | 48 | 0 (pasa a barras) |
| Circuitos con menos de 3 carreras en las tablas de F1 | 4 de 10 | 0 |
| Pie de página con el mismo formato en las tres | no | sí |

Para cerrar la tabla con datos reales hace falta volver a pasar `proyectos/ui-casos/medir.py` sobre las páginas cambiadas. Yo no lo he podido ejecutar. Las cifras marcadas con "~" son conteos hechos leyendo el HTML.
