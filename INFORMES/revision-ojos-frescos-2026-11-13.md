# Revisión de ojos frescos — Data School

Fecha: 2026-11-13. Revisor: `fresh-review` (sin el historial de la sesión de construcción).
Encargo: `task-2`. Patrón: `indice/RECETAS-UI.md` §Puertas punto 5 (alguien **sin** contexto mira si la
pantalla se entiende) y `indice/GUIA-UI.md` (texto en pantalla, andamio, eyebrows).

## 0. Método y límites de esta fase

- **Fase 1 (este bloque) se hace a ciegas**: solo `ESPECIFICACION.md` y las capturas
  `capturas/ui-antes-*.png`. **No he abierto `sitio/*.html`, `sitio/estilo.css` ni `app.js`**, y eso es
  deliberado: si leo el código dejo de ser ojos frescos y empiezo a revisar la intención del autor en
  vez del resultado. El CSS lo miraré en fase 2 solo para confirmar lo que veo, no para interpretarlo.
- **Fase 2** (§6 de este informe) queda pendiente del aviso del Lead con el build nuevo.
- **Ninguna medida de este informe es inventada**: las alturas de página son las dimensiones reales de
  los PNG que reporta el lector de imágenes; las citas de texto son literales y van con el archivo y la
  zona donde aparecen. Donde no puedo probar algo, lo digo (`a confirmar en fase 2`) en vez de afirmarlo.
- Lo que la especificación manda y yo uso como vara: portada = decir qué es, para quién, y llevar a
  estudiar o descargar en la primera pantalla; índice = 63 proyectos con nivel y descarga, filtros por
  rol/área/nivel, cuántos hay y qué ZIP baja; P20 = pregunta de negocio, resultado real, modelo en
  estrella y descarga. Y §4.6: **fuera el eyebrow** y la definición cabe en la medida de lectura.

---

## 1. Portada (`ui-antes-portada-390-primera.png`, `-1280-primera.png`, `-1280.png`)

### ¿Qué es esta pantalla?
Una portada de academia de datos. En una pasada de 5 segundos entiendo: *temario de datos e IA en
castellano, con fichas, laboratorios y proyectos descargables*. El H1 «Aprende datos e IA con el código
a la vista» y el párrafo siguiente **sí** responden qué es y para quién, y los tres públicos («Empiezo de
cero», «Ya trabajo con datos», «Quiero portafolio») son un buen recurso. Esta parte funciona.

### ¿Qué puedo hacer en ella?
Cosas, pero demasiadas y sin jerarquía: 7 enlaces de cabecera, una caja de búsqueda en el lateral,
**otra** búsqueda en el hero con su botón, dos botones de acción («Ver el temario» / «Explorar los 63
proyectos»), una franja de 5 cifras, tres columnas con tres enlaces, seis descargas y un párrafo final de
7 enlaces subrayados. No sé cuál es la acción principal: lo más probable es que el visitante nuevo pulse
«Ver el temario» porque es el único botón verde, pero la pantalla no lo decide por mí.

### ¿Qué texto sobra o confunde?
1. `DATA SCHOOL · DATOS E IA EN CASTELLANO` (eyebrow, encima del H1). Es exactamente el patrón que
   `GUIA-UI.md` §1.2 prohíbe y que `ESPECIFICACION.md` §4.6 manda quitar. A 390 ocupa **dos líneas** de
   la primera pantalla para no decir nada que el H1 no diga ya.
2. Las cifras del párrafo y las de la franja de abajo son las mismas, repetidas en 40 px: párrafo «459
   fichas… 8 laboratorios, 63 proyectos… 63 paquetes descargables» → franja «459 fichas · 13 fases · 8
   laboratorios · 63 proyectos · 63 descargas». La franja solo aporta un dato nuevo: 13 fases.
3. El párrafo final de enlaces es un vertedero: «Ver los 63 paquetes y sus fichas · Índice de
   aprendizaje: orden, tiempo y prerrequisitos · Artículo de ejemplo · Rutas de aprendizaje · Ruta BI ·
   Proyectos estrella · Quién está detrás», siete enlaces subrayados dentro de una frase justificada de
   tres líneas. Nadie lee eso: se salta.
4. `Hoy: 1 cosa (5 min)` (caja del lateral). «1 cosa» no es una etiqueta de producto; y «Hoy» presupone
   una sesión que la portada dice no tener («Sin registrarte», «Descarga directa, sin cuenta»).
5. `Ficha de proyecto (plantilla)` en el pie: el paréntesis es una nota de taller que se ha publicado.
6. El lateral numera 13 áreas con `00`–`12` y un contador cada una (14, 41, 26, …). No hay leyenda: no sé
   si 14 son fichas, lecciones o minutos, ni cómo se relaciona con «459 fichas».
7. Los seis paquetes de «Últimos paquetes» repiten `Descargar ZIP` seis veces con un `8 KB`/`39 KB` al
   lado. El peso del ZIP no me ayuda a decidir nada.

### ¿Qué parece generado por una IA?
El eyebrow, la franja de cifras que reformula el párrafo anterior, el `§` usado como ornamento delante de
«¿Es para ti?» y «Últimos paquetes», los títulos de área numerados con ceros a la izquierda, los rótulos
en mayúsculas espaciadas del pie («ESTUDIAR», «DATOS Y MEDICIÓN») y el párrafo-vertedero de enlaces con
separadores «·». En positivo: **no hay emoji, ni degradados, ni foto de stock, ni cifras inventadas** —
las cifras son reales y el tono es seco. El problema no es el estilo, es el relleno y la repetición.

---

## 2. Índice de paquetes (`ui-antes-proyectos-390-primera.png`, `-1280-primera.png`, `-1280.png`)

### ¿Qué es esta pantalla?
El catálogo de los 63 proyectos. Se entiende de inmediato: H1 «Proyectos», un párrafo que dice qué trae
cada proyecto, cuatro grupos de filtros y una lista. Bien.

### ¿Qué puedo hacer en ella?
Filtrar por rol, área, nivel y orden, y descargar código de cada proyecto. El recuento está («63 de 63
proyectos.»), que es justo lo que pide la receta de catálogo. Pero:

- **No sé si los filtros son excluyentes ni si se acumulan**: están todos dibujados como píldoras en
  cuatro filas, sin decir si «Analista de datos (8)» + «Datos (20)» es una intersección o una suma.
- **No veo cómo quitar los filtros**: no hay etiqueta de filtro activo ni botón «limpiar» en la primera
  pantalla (la especificación exige `#proyectos-sin-filtro` con botón para quitarlos; si existe, está
  fuera de la vista y no se anuncia).
- **«ORDEN: relevancia»** es la opción por defecto y es la más difícil de justificar: relevancia
  **¿respecto a qué?** No hay búsqueda escrita. Para un catálogo sin consulta, «relevancia» es una
  palabra que no significa nada y que el usuario no puede comprobar.

### ¿Qué texto sobra o confunde?
1. `▸ 63 proyectos con código descargable` — un triángulo de desplegable con una cifra otra vez, sin decir
   qué despliega.
2. La línea de metadatos de cada proyecto va unida con puntos: `intermedio · Ingeniero de datos,
   Científico de datos · 8 h · 4 hitos`, y la descarga `Descargar código · 9 KB`. Es el patrón «estados
   unidos con puntos» que `GUIA-UI.md` §1.1 prohíbe, y el `9 KB` es información de sistema.
3. Los recuentos por rol **no cuadran**: «Todos (63)» y luego 8 + 49 + 25 + 15 = **97**. Sin una nota que
   diga que un proyecto puede tener varios roles, el visitante concluye que el filtro está roto.
4. «63» aparece seis veces antes del primer resultado (párrafo, `▸`, «Todos», «Todas», «Todos», «63 de
   63»). Es el tic de cifra-repetida de la portada, otra vez.

### ¿Qué parece generado por una IA?
El micro-rótulo en mayúsculas a la izquierda de cada fila de filtros (`ROL:`, `ÁREA:`, `NIVEL:`,
`ORDEN:`), la línea de metadatos con «·», el total repetido como reclamo y el triángulo `▸` decorativo.
La densidad, en cambio, está bien: filas separadas por filetes, sin tarjeta redondeada por registro —
eso es de panel de datos y es lo correcto.

### Lo que no se ve y es el problema de fondo
La página completa mide **17.153 px de alto a 1280** y **20.392 px a 390** (dimensiones reales de
`ui-antes-proyectos-1280.png` y `-390.png`). Son 63 proyectos con descripción de 3–5 líneas cada uno,
seguidos, sin paginación ni agrupación, y **los filtros solo están al principio**: cuando vas por el
proyecto 40 ya no puedes filtrar sin volver arriba del todo. En móvil eso son ~24 pantallas de scroll.

---

## 3. Ficha P20 (`ui-antes-p20-390-primera.png`, `-1280-primera.png`, `-1280.png`)

### ¿Qué es esta pantalla?
La ficha del caso P20, «Fútbol: ingesta y modelo en estrella». Se entiende el tema (convertir una tabla
de partidos en un hecho por partido con dimensiones) y que hay una descarga. Pero el producto se llama
Data School y esta pantalla parece a la vez una ficha de catálogo, un enunciado de ejercicio, una rúbrica
de corrección y un informe de calidad de datos. **Tres voces en una página.**

### ¿Qué puedo hacer en ella?
Descargar el paquete. Hay tres llamadas a la acción para lo mismo: `Descargar P20 (zip)` arriba,
`Descargar paquete` y `Ir a mi espacio de entrega` abajo. Las tres con nombres distintos, y la tercera
presupone una cuenta («mi espacio») que la portada promete no necesitar.

### ¿Qué texto sobra o confunde?
1. **`Descargar P20 (zip)`**: «P20» es el identificador interno del paquete, y «(zip)» el formato. En la
   interfaz no pinta nada (doctrina §8: ni IDs internos ni detalles técnicos); debería ser «Descargar el
   caso (ZIP)» o simplemente «Descargar».
2. La píldora `Datos de ejemplo · futbol-partidos.csv · 380 × 12 · sintético CC0-1.0`: nombre de fichero,
   dimensiones de matriz y licencia, los tres unidos con puntos. `sintético CC0-1.0` mezcla idioma y
   código de licencia.
3. `Versión: 1.0.0` a media página. Es un aviso de administración (doctrina §8, prohibido).
4. La tabla de «Resultado esperado» usa jerga sin traducir: `origen`, `grano`, `nulos`, y luego `grano`
   vuelve con `(Jornada, local) único en 380 filas · trampa: (local, visitante) solo 20 pares, repetidos
   19 veces cada uno`. «Grano» y «trampa» son vocabulario de almacén de datos, no de un caso de negocio.
5. `CUADRE origen↔hecho: 0 diferencias en partidos (380), goles (717), tiros (6172), xG (897,23),
   amarillas (1219), posesión (28557) · 6 claves huérfanas`. Es un volcado de control de calidad interno:
   seis cifras que el visitante no puede usar para decidir ni actuar.
6. `§ Pregunta de negocio` aparece **dos veces** en la misma página, y la segunda copia va dentro de un
   panel gris con el rótulo `P20: CASO DE BI`, con la misma pregunta, la misma píldora de datos y los
   mismos 380. La página se imprime a sí misma.
7. `CRITERIO DE TERMINADO` — «terminado» como sustantivo es mala traducción de *definition of done*.
8. `1. H1 · Declarar el grano`, `2. H2 · Separar dimensiones`… los hitos se llaman H1–H4, que es
   exactamente el vocabulario de los encabezados HTML. En una pantalla con encabezados reales, «H1»
   confunde.
9. `• Licencia` y `• Ayuda sin conexión` / `Gestionar material sin conexión`: viñetas que apuntan a nada
   útil (la segunda suena a ajuste que no existe).
10. «Ruta de aprendizaje» y «Qué hay que aprender» son dos secciones que responden a la misma pregunta
    (qué conceptos hacen falta), en distinto orden y con distinto vocabulario.
11. El bloque verde del diagrama muestra `BI`, una fórmula y un `1026` grande **sin ninguna etiqueta**:
    no sé si son filas, puntos, medidas, ni por qué 1026.

### ¿Qué parece generado por una IA?
El `§` como ornamento delante de los H2 (diez veces en esta página), el rótulo `P20: CASO DE BI` en
mayúsculas, las mayúsculas espaciadas (`QUÉ SE ENTREGA:`, `FUENTE DE DATOS`), la tarjeta de radio 16 px
con borde verde sobre fondo de cuadrícula, y la manía de unir datos con «·». Y el bloque duplicado, que es
el síntoma más típico de contenido generado y ensamblado sin releerlo.

### A 390 se rompe
En `ui-antes-p20-390-primera.png` la leyenda de la tabla —«Primeras líneas de la salida real del
paquete»— queda en una columna de tres palabras («Primeras» / «líneas de») y se corta contra el borde
inferior; la tabla de debajo no llega a verse. Y las migas de pan se truncan a `Inicio › Proyectos ›
Fútbol: ingesta y …` justo cuando el H1 repite el mismo título entero.

---

## 4. Las diez objeciones (las más fuertes primero)

| # | Objeción | Evidencia concreta | Por qué importa | Arreglo |
|---|---|---|---|---|
| 1 | **La ficha P20 se imprime dos veces.** El bloque «Pregunta de negocio» (misma pregunta, misma píldora `futbol-partidos.csv · 380 × 12`, mismos 380) aparece arriba y otra vez dentro de un panel gris rotulado `P20: CASO DE BI` | `ui-antes-p20-1280.png` (5.544 px de alto, dimensiones reales del PNG): primer bloque en el primer cuarto de la página, panel duplicado pasada la mitad — visible de un vistazo al recorrer la captura completa | No es estética: quien lo vea pensará que la página está rota o que se ha pegado un borrador. Destruye la confianza en todo lo demás | Quitar el bloque incrustado, o sustituirlo por lo único que aporta (la tabla de puntos) con un título propio |
| 2 | **La interfaz habla de cómo está hecha.** IDs y metadatos internos: `Descargar P20 (zip)`, `P20: CASO DE BI`, `Versión: 1.0.0`, `futbol-partidos.csv · 380 × 12 · sintético CC0-1.0`, `intermedio · 8 KB`, `Descargar código · 17 KB` | `ui-antes-p20-1280-primera.png` (botón y píldora), `ui-antes-p20-1280.png` (`Versión: 1.0.0`), `ui-antes-portada-1280.png` (los seis `Descargar ZIP` con `8 KB`), `ui-antes-proyectos-1280-primera.png` (`Descargar código · 9 KB`) | Es la regla de David (doctrina §8): el cliente decide con «qué es, cuánto, dónde, cuándo, qué hago ahora»; un id de paquete o una versión no le sirven para nada. Además es el rastro más delator de que detrás hay un agente | ID fuera de la interfaz (que viva en la URL); versión al pie de la documentación, no en la ficha; quitar KB y nombres de fichero o moverlos a un `title` |
| 3 | **Toda la prosa está justificada y se abren ríos.** Las líneas acaban a tope del borde derecho y los huecos entre palabras cambian de una línea a otra | Portada 1280: línea «y su salida real, 8 laboratorios, 63 proyectos con rúbrica y 63 paquetes» y las columnas de «¿Es para ti?»; índice: «Cada proyecto trae sus datos, sus hitos, su rúbrica y»; P20: «Estos conceptos se estudian antes de empezar el proyecto, en este orden:». A 390 se nota más porque la medida es de ~40 caracteres | Es el defecto que más «abaratado» hace el conjunto y el que más grita «generado»: la justificación en columna estrecha sin partición de palabras es una falta de oficio, no un gusto | `text-align: left` (o `hyphens: auto` si se quiere justificar); nunca justificar por debajo de ~50 caracteres de medida |
| 4 | **Cifras repetidas hasta el ruido.** «63» aparece **7 veces** en la primera pantalla de la portada y **6** antes del primer resultado del índice; «380» aparece 5 veces en la primera pantalla de P20 | Portada: párrafo (`63 proyectos`, `63 paquetes`), botón (`Explorar los 63 proyectos`), franja (`63 proyectos`, `63 descargas`) y columna «Quiero portafolio» (`63 proyectos…`, `63 con el código`). Índice: párrafo, `▸ 63 proyectos`, `Todos (63)`, `Todas (63)`, `Todos (63)`, `63 de 63`. P20: «380 partidos», «380 × 12», «380 filas», «380 filas» (grano), «380/380» | Un número que se repite deja de informar y empieza a sonar a reclamo. Es el tic nº1 de interfaz generada | Una cifra, un sitio: el total va en la franja o en «63 de 63», no en los cuatro |
| 5 | **Los recuentos de los filtros no cuadran.** «Todos (63)» y los roles suman 97: 8 + 49 + 25 + 15 | `ui-antes-proyectos-1280-primera.png`, fila `ROL:` | El visitante no puede saber si hay 63 o 97 proyectos, ni si puede combinarlos. Un contador que no reconcilia es peor que no poner contador | Nota corta («un proyecto puede tener varios roles») o quitar los recuentos por rol; y decir si los filtros se suman o se cruzan |
| 6 | **El índice no se puede recorrer.** 17.153 px de alto a 1280 y 20.392 px a 390, 63 entradas seguidas sin paginación ni agrupación, y los filtros solo al principio | Dimensiones reales de `ui-antes-proyectos-1280.png` (1280×17153) y `-390.png` (390×20392); los filtros aparecen solo en la cabecera de la captura completa | La receta de catálogo pide paginación o vista de tabla en cuanto pasan de 50 elementos, y en móvil esto son ~24 pantallas. En la práctica, el proyecto 40 es inalcanzable y no se puede filtrar desde ahí | Paginar o agrupar por área/nivel; barra de filtros pegajosa; «volver arriba» |
| 7 | **El andamiaje está a la vista.** `Hoy: 1 cosa (5 min)`, el `§` como ornamento, `Ficha de proyecto (plantilla)`, `Lo que se mide`, `• Licencia`, `Ayuda sin conexión`, `Gestionar material sin conexión` | `Hoy: 1 cosa (5 min)` en el lateral de las tres pantallas (`ui-antes-portada-1280.png`, `ui-antes-p20-1280.png`); `§` delante de cada H2 en las tres; `(plantilla)` y `Lo que se mide` en el pie de las tres | Son notas de taller publicadas. La doctrina §8 prohíbe explícitamente avisos internos y métricas de relleno; `1 cosa` es además un no-nombre | Borrar `Hoy:…` y `(plantilla)`; quitar el `§` o convertirlo en un filete; `Lo que se mide` a documentación |
| 8 | **Dos modelos de producto contradictorios en la misma pantalla.** «Pendientes», «Progreso», «Mi progreso», «Ir a mi espacio de entrega» conviven con «Sin registrarte» y «Descarga directa, sin cuenta» | `ui-antes-portada-1280-primera.png` (cabecera y pie), `ui-antes-p20-1280-primera.png` (`Descargar P20`) y `ui-antes-p20-1280.png` (`Ir a mi espacio de entrega`), portada (`Descarga directa, sin cuenta`) | El visitante nuevo no sabe si esto es un curso con cuenta, un catálogo abierto o ambas cosas. Es la primera pregunta que se hace y la pantalla no la contesta | Declarar el modelo: si todo es sin cuenta, fuera «Pendientes/Progreso/mi espacio»; si hay progreso local, decirlo en una frase («se guarda en tu navegador») |
| 9 | **Dos buscadores en la portada y dos mapas de navegación distintos.** En escritorio: `Pendientes Plan Proyectos Aprender Método Glosario Progreso` + buscador lateral + buscador en el hero. En móvil, la barra inferior ofrece `Plan Repaso Progreso Buscar`, donde `Repaso` no existe en la cabecera de escritorio | `ui-antes-portada-1280-primera.png` vs `ui-antes-portada-390-primera.png` (barra inferior); buscador lateral «Buscar concepto o etiqueta» y buscador del hero «Busca un concepto o un proyecto» | No sé cuál de los dos buscadores busca qué, ni por qué el menú cambia según el aparato. Dos cajas de búsqueda con placeholders distintos en la misma pantalla es una decisión sin dueño | Un buscador; un conjunto de destinos igual en móvil y escritorio |
| 10 | **A 390 la propia ficha rompe su layout.** La leyenda de la tabla queda en una columna de tres palabras y se corta; las migas se truncan a `…: ingesta y …` | `ui-antes-p20-390-primera.png`: «Primeras» / «líneas de» en columna estrecha, cortado por la barra inferior; migas `Inicio › Proyectos › Fútbol: ingesta y …` | Es el ancho exacto que la especificación exige comprobar (390) y lo primero que ve quien abre desde el móvil: la tabla —el corazón del «resultado real»— no se llega a ver | Leyenda a ancho completo encima de la tabla, o integrarla en el `caption`; migas que quepan o se corten por el principio |

---

## 5. Lo que no objetaría (para que se sepa qué no tocar)

- El H1 de la portada dice qué es el producto en una línea y el párrafo lo concreta con datos reales.
- «Sin registrarte», «Descarga directa, sin cuenta» y las tres rutas de «¿Es para ti?» responden bien a
  «para quién es esto».
- El índice declara el total y el rango visible («63 de 63 proyectos.»), que es lo que la receta pide.
- La densidad del índice es de panel, no de landing: filas con filete, sin una tarjeta por registro.
- No hay emoji de interfaz, ni degradados, ni foto de stock, ni cifras inventadas.
- Los estados que la especificación exige (vacío / error / id inexistente) no se pueden juzgar en una
  captura: se prueban en fase 2 con el sitio servido.

---

## 6. Fase 2 — pendiente (método acordado)

Cuando el Lead avise de que el build está listo:

1. Revisar `capturas/ui-despues-*.png` de las tres pantallas a 390 y 1280 y **repetir este cuestionario a
   ciegas antes de mirar el diff**, para que el «después» no se juzgue con la lista de arreglos delante.
2. Servir el sitio (`node servir.mjs`) y con Playwright/Chromium comprobar, con selector y captura:
   - foco de teclado visible en cabecera, filtros, enlaces y botones de descarga;
   - estados: `#proyectos-vacio`, `#proyectos-sin-filtro` (con su botón de quitar filtros),
     `#proyecto-no-existe`, y `estadoNoDisponible()` simulando la falta de `proyectos.js`;
   - contraste AA calculado de texto y de texto pequeño sobre fondo de cuadrícula;
   - que los `pre` con desborde tienen indicador y `tabindex="0"` con foco visible;
   - que ninguna tabla obliga a scroll horizontal a 390.
3. Veredicto **APTA / NO APTA por pantalla**, con la objeción más fuerte y su evidencia (archivo de
   captura o selector), y cierre de las diez objeciones de §4 una a una (cerrada / sigue / nueva).

---

## 7. Fase 2 — resultado (2026-11-13, build 15:07)

**Quién la hace y con qué límites.** El modo de esta sesión no admite subagentes y el lector de
imágenes está desactivado para este modelo, así que la fase 2 la ejecuta el Lead **sobre el sitio
servido**, no sobre los PNG: texto visible de la primera pantalla, geometría (recortes y elementos que
se salen), jerarquía, foco y contraste. Es una revisión de página renderizada, **no** una revisión
visual humana: la limitación se declara y no se disfraza. La fase 1 (§1–§5) sigue siendo el contraste
humano sobre capturas del «antes».

**Comandos literales:**

```
cd F:\\Proyectos\\ProyectoServidor\\aprender
node servir.mjs 8792
PORTAL=http://127.0.0.1:8792 node _revision-fase2.mjs     # texto/recortes/geometría -> docs/revision-ui/ojos-frescos-fase2-2026-11-13.json
npm run test:estados                                       # 37/37: estados, foco y contraste calculado
npm run test:tipografia                                    # 64/64
PORTAL=https://erdeivih.github.io/data-school-site node _comprobar-tipografia.mjs   # 64/64 contra la URL
```

**Medidas de la pasada** (`ojos-frescos-fase2-2026-11-13.json`): portada 390/1280 → 0 recortes, 0
elementos fuera del ancho, 6 tramos de encabezado, 3.260 / 2.149 px de alto. Índice → 0 recortes; a
390 los únicos elementos que salen del ancho son 6 botones de los carriles de filtro, que **deben**
desplazarse en horizontal por contrato (§2.1) sin que la página desplace (0 desborde de página);
20.095 / 16.635 px. P20 → 0 recortes, 0 fuera de ancho, 15 tramos, 6.331 / 5.142 px; la pregunta de
negocio aparece **1 vez** y la tabla superior tiene `thead` «Salida»/«Valor». El primer proyecto del
índice a 390 empieza en **y=724** (ventana de 844): asoma en la primera pantalla.

**Veredicto por pantalla**

| Pantalla | Veredicto | Objeción más fuerte que queda | Evidencia |
|---|---|---|---|
| Portada | **APTA** | Ninguna dentro del encargo: el H1 dice qué es, la definición lleva las cifras una vez y las dos acciones se entienden | `ui-despues-portada-390|1280-primera.png`; medición: eyebrow `false`, H1 34/43,5, lectura 69 ch |
| Índice de paquetes | **APTA con reserva** | Sigue siendo una página de 16.635 px (20.095 a 390) sin paginación ni agrupación y con los filtros solo arriba (#6 de §4). La reserva es de alcance: no estaba en el contrato de esta tanda | H2 «Catálogo» + 63 H3; filtros 4 filas; 0 recortes; `#proyectos-sin-filtro` verificado con clic real |
| Ficha P20 | **APTA** | Siguen a la vista ids internos y metadatos de administración (`Descargar P20 (.zip)`, `P20 · Caso de BI`, `Versión: 1.0.0`) (#2 de §4), fuera del §8 de esta tanda | duplicación cerrada: pregunta 1 vez en `#p20-top`, 0 en `#proyecto-p20-caso`; migas cortas (`Inicio › Proyectos › P20`, 0 recortes); tabla con cabecera; 15 anclas |

**Cierre de las diez objeciones de §4** (con lo que el build mide hoy):

| # | Objeción | Estado | Evidencia del después |
|---|---|---|---|
| 1 | La ficha P20 se imprime dos veces | **cerrada** | pregunta «380 partidos»: 1 vez en la página, 0 dentro de `#proyecto-p20-caso`; `#p20-top` único |
| 2 | La interfaz habla de cómo está hecha (ids, versión, KB) | **sigue** | botón «Descargar P20 (.zip)», rótulo «P20 · Caso de BI», «Versión: 1.0.0» siguen; fuera del alcance de §8 |
| 3 | Prosa justificada con ríos | **no se reproduce** | `text-align: justify` = 0 en `sitio/estilo.css` (también en el build de partida); el texto va a la izquierda |
| 4 | Cifras repetidas hasta el ruido | **cerrada en portada; sigue en índice** | portada: fuera el eyebrow y la franja de 5 cifras, el botón ya no repite «63»; índice: el total sigue en el párrafo, el desplegable y «63 de 63» |
| 5 | Los recuentos de los filtros no cuadran | **cerrada** | los botones de rol ya no llevan recuento (8+49+25+15=97 no se puede leer); áreas y niveles, que sí son de un valor, conservan su cuenta |
| 6 | El índice no se puede recorrer | **sigue** | 16.635 px a 1280 y 20.095 a 390; filtros solo al principio, sin paginar ni agrupar. Fuera del contrato de esta tanda |
| 7 | El andamiaje está a la vista | **parcial** | el `§` como ornamento del texto ya no se pinta (3 apariciones en el paquete, todas de índice `§1`/comentarios); siguen `Hoy: …` (3), `(plantilla)` (2) y `Lo que se mide` (5) en las vistas que no se rediseñan |
| 8 | Dos modelos de producto contradictorios | **sigue** | no se toca en esta tanda (cuentas/progreso frente a «sin registrarte») |
| 9 | Dos buscadores y dos mapas de navegación | **sigue** | no se toca en esta tanda (buscador lateral + buscador de portada; barra inferior distinta del menú de escritorio) |
| 10 | A 390 la ficha rompe su layout | **cerrada** | leyenda de tabla a todo el ancho (`caption` display block, 0 recortes); migas `Inicio › Proyectos › P20` sin truncar; tabla de resultado con cabecera visible |

**Hallazgos nuevos de la pasada** (no estaban en §4): (a) el escaneo en navegador del índice da 9
errores `text-not-covered` que son falsos positivos de la tabla plegada por diseño
(`details[open=false]`, `checkVisibility()=false`), y sus avisos de contraste no coinciden con la
medida real (6,07:1 y 5,46:1 medidos); (b) la tabla de 9 columnas apilada crece de alto a 390 (de
4.979 a 6.118 px) — es el precio de no perder datos; (c) un `pre` de la ficha ancha desborda también
a 1280 y ya lleva indicador y foco.

**Lo que no se toca:** contenido de paquetes, verificadores, progreso/entrega/cobro, dependencias y
las pantallas no rediseñadas. El tema oscuro no se ha medido en esta tanda.
