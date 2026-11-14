# Vuelta de academia (2026-11-14)

Encargo de David, revisado por los dos CLI (`INFORMES/REVISION-CLI-2026-11-14.md`), especificado
antes de tocar código (`ESPECIFICACION.md`, mapa nuevo) y medido contra la URL publicada.

## Estado de los ocho puntos

| # | Lo que pidió David | Estado | Medición |
|---|---|---|---|
| 1 | Buscador en la navbar, no suelto | **Hecho** | campo en `#barra-superior` a 390 (**358 px**) y a 1280 (**454 px**); **0** buscadores en el lateral; el del héroe, retirado |
| 2 | Entrada con usuario | **Parcial, por diseño** | perfil local ya existente; **no** se finge una cuenta: sin backend no hay identidad ni recuperación. Declarado en la especificación |
| 3 | Portada con básico, medio y avanzado | **Hecho** | tres tarjetas con los temas contados del catálogo: **81 · 183 · 155**; `#/temario` con las tres secciones y **0** desbordamiento |
| 4 | Menos anglicismos | **Parcial** | navegación y portada en español (**Temario · Proyectos · Rutas · Mi progreso · Glosario**); los títulos de las 351 lecciones quedan para lotes con revisión |
| 5 | «Disponible sin conexión» rompe la lectura | **Hecho** | el panel pasa del índice **3** al **23 de 24**; **0** avisos entre el titular y el primer párrafo en P20 |
| 6 | Proyectos y temarios, un batiburrillo | **Pendiente, con motivo** | exige relación tema ↔ proyecto en los 63 proyectos; inferirla sería inventar |
| 7 | Mejorar el pie | **Hecho** | **4 grupos** con **4 · 4 · 5 · 5** enlaces (Academia, Tu progreso, Ayuda, Legal y privacidad); las páginas de muestra salen de la portada del pie |
| 8 | Que parezca una academia | **En curso** | portada con niveles y «por dónde entrar»; el resto depende de 2 y 6 |

## Qué se tocó

- `generar.mjs`: cabecera (menú de cinco, buscador dentro) y pie en cuatro grupos.
- `sitio/app.js`: ruta `#/temario` (alias del índice), tres tarjetas de nivel en la portada con
  conteo real, retirada del formulario de búsqueda del héroe y retirada del caso especial que subía
  el panel offline detrás de «Pregunta de negocio» en P20.
- `sitio/offline.js`: el panel se añade al final del contenido, no tras el titular.
- `sitio/estilo.css`: buscador de cabecera (segunda fila a 390, en la fila a 1280) y tarjetas de nivel.

## Puertas tras el cambio

```text
8/8 ficheros publicados coinciden byte a byte con el build local.
Escala real en la URL publicada: H1 > H2 > H3 en las tres pantallas.
Portada: los 5 criterios de la ronda de Codex en verde.
```

Publicado en `https://erdeivih.github.io/data-school-site/` (deploy verde, HTTP 200).

## Lo que queda dicho y no hecho

1. **Cuentas reales**: necesitan backend. Lo honesto es un perfil local que lo diga en pantalla.
2. **Relación tema ↔ proyecto**: trabajo editorial en 63 fichas; sin datos no se inventa.
3. **Traducción del contenido**: 351 títulos, por lotes y con revisión, para no romper la búsqueda
   por el término inglés.

Cada uno tiene su criterio de aceptación en `ESPECIFICACION.md`; no se han marcado como hechos.


## Paso 2 · Buscador con estados, portada sin lateral y etiquetas (2026-11-14)

**Buscador en la cabecera con sus cuatro estados**, probados en la URL publicada forzando la red:

| Estado | Texto que se ve | Cómo se provocó |
|---|---|---|
| Vacío (campo con foco) | «Escribe un concepto, una etiqueta o una fórmula.» | foco sin escribir |
| Cargando | «Cargando el índice completo… Mientras tanto, se busca por título.» | índice retrasado 2,5 s |
| Sin resultados | «Nada para «zzzqqqxxx».» + glosario y plan | consulta inventada |
| Error | «No se ha podido cargar el índice completo…» + **Reintentar** | petición de `datos/busqueda.js` abortada |

Medidas a **390×844**: cabecera **101 px** (≤112), campo **44 px** de alto y **358 px** de ancho,
**0** desbordamiento horizontal. A **1280×900**: cabecera **56 px**, desplegable **476 px** (≥28rem),
25 resultados. Además: `aria-live` en la caja, `role="combobox"` y `aria-expanded` en el campo, y un
contador de petición para que **una respuesta vieja no se pinte** como si fuera la consulta actual.

**La portada manda y el árbol se calla.** Medido a 1280: lateral **oculto** en `#/`, `#/temario` y
`#/proyectos`; **visible** dentro de la lección (`#/proyectos/P20`), donde sí sitúa. El contenido se
centra a 60rem para conservar la medida de lectura al ganar los 320 px del lateral: la puerta de
tipografía sigue en **70/70**.

**Anglicismos de etiquetas: 0.** Auditadas **51** etiquetas de interfaz (cabecera, pie, títulos de
sección y botones) en tres vistas: ninguna con término inglés. Los dos que aparecían eran títulos de
proyecto, y se han traducido: «scikit-learn: un proceso que no se autoengaña» y «Cuadro de mando de
cartera: asignación, riesgo y referencia».

**Puertas:** 8/8 byte a byte, HTTP 200, tipografía 70/70 y los 5 criterios de portada en verde.


## Sesión autónoma (2026-11-14, tarde) — cuatro piezas, cuatro commits

**1 · Buscador completo de teclado** (`df6eda1`). Los resultados pasan a `role="listbox"` con
`role="option"` y `aria-selected`; el campo lleva `aria-activedescendant`. Flechas ↑↓ mueven la
opción activa, `Enter` abre la activa (o la primera si no hay ninguna) y `Escape` cierra primero y
borra después. Con la lista abierta, `body.buscador-abierto` bloquea el scroll del fondo.

Medido a 390×844 en la URL: **25 opciones**, dos `ArrowDown` → `res-1` activo, `Enter` →
`#/c/pandas-fundamentos`, y el bloqueo se libera al navegar.

**2 · Pie con identidad y fecha** (`7955f46`). El pie dice qué es el sitio, de cuándo es el
contenido y enlaza «Quién está detrás»: «Data School · academia abierta de datos e IA · actualizado
el 14/11/2026». La fecha sale de **git** (fecha del commit, no del reloj), así que sigue siendo
reproducible: dos compilaciones del mismo commit dan el mismo HTML. Medido: 4 grupos, sin desborde.

**3 · Proyectos y temario, por fin relacionados** (`04f8c4d`). Cada tarjeta del índice de proyectos
dice con qué temas se practica y los enlaza, usando `rutaAprendizaje` (dato que ya existía y no se
mostraba). Medido: **63 de 63** tarjetas con enlace, **0** sin temas.

**4 · «Tu cuaderno»: entrada con usuario sin mentir** (`006b83a`). El enlace de cuenta se
**ocultaba** cuando no hay servicio de cuentas, así que «registrar lo que voy haciendo» no tenía
entrada. Ahora se llama **«Tu cuaderno»**, está siempre visible y lleva a una página que explica que
el progreso vive en este navegador, con «Ver mi progreso» y «Guardar una copia». Medido a 390:
enlace visible, `h1` «Tu cuaderno», 2 acciones, 0 desborde.

**Puertas después de cada paso:** 8/8 byte a byte contra el fuente, HTTP 200, tipografía **70/70** y
los 5 criterios de portada. Nada se publicó sin volver a medir.

### Lo que sigue, por orden

1. **Relación inversa**: cada tema debe decir «lo aplicarás en el proyecto X» (hoy está en una
   dirección, del proyecto al tema).
2. **Traducción por lotes** de los títulos de contenido, con sinónimos para no perder la búsqueda en
   inglés.
3. **Cuaderno con nombre y fechas**: el perfil local existe, pero la página todavía no enseña el
   historial con fechas.

**5 · Relación inversa tema → proyecto** (`09bf4d7` o el commit de esta pieza). La ficha del tema estrena «Lo aplicarás en», con hasta 4 proyectos que lo usan, leídos de `rutaAprendizaje`; «Relacionados» pasa a lista sin separadores. Cobertura medida y honesta: «Pandas: fundamentos» → **4 proyectos**; en una muestra de **12** conceptos tempranos, **0** tenían proyecto asociado, así que el bloque no aparece. No se inventa la relación que no está en los datos.


## Sesión autónoma 2 (2026-11-14) — tres piezas más

**6 · «Cómo funciona» y cada nivel a su nivel** (`a09b6d2`). La portada estrena tres pasos —
**Aprende → Practica → Demuestra**— con enlace a temario, laboratorios y proyectos. Las tarjetas de
nivel dejan de ir todas al mismo sitio: `#/temario/basico|intermedio|avanzado` salta a la sección de
ese nivel (la ruta va sin tildes y el id las lleva: `nivel-básico`).

Medido a 390×844: tres pasos visibles, tres `href` distintos, y al entrar por `#/temario/basico` la
sección queda en `top=152` con `scrollY=370`.

**7 · Seis títulos con inglés suelto, a español con glosa** (`bc6b15e`). Auditoría de **320** títulos
de proyecto: los que tenían término inglés sin explicar pasan a español con el original entre
paréntesis, que es la regla de la especificación: «Datos en flujo (streaming)», «Montar el flujo de
datos (pipeline)», «Entrenar el potenciado de modelos (boosting)», «Procesamiento de lenguaje (NLP)»,
«Clasificar con vectores semánticos (embeddings)», «Modelos de lenguaje por dentro (LLM)».
Resultado: **0** términos ingleses sin glosa real (el único que marca la regex es «tokenizador», que
ya es español).

**8 · El cuaderno recuerda con fechas** (`0fb4a44`). El progreso guardaba `ts` en cada escritura y no
se enseñaba: era un contador sin memoria. «Mi progreso» lista ahora las **5** últimas fichas con su
fecha, avisa de que se guarda en este navegador y, sin historial, lo dice en vez de quedarse en
blanco. Medido a 390: «Pandas: fundamentos · 14 nov 2026».

**Puertas tras cada paso:** 8/8 byte a byte, HTTP 200, tipografía **70/70** y portada **5/5**. Sin
`git diff` de binarios: solo `--stat` y comprobaciones de estado.

### Lo que queda, por orden

1. **Traducción del resto del contenido** (fases y conceptos): mismo criterio, por lotes y con
   sinónimos para no perder la búsqueda en inglés.
2. **Filtro por nivel en el temario** para quien llega sabiendo dónde está.
3. **Más relaciones tema ↔ proyecto**: donde hoy sale el hueco, es trabajo editorial, no un parche.


## Tres pasos verificados (2026-11-14, sesión 3)

Los tres estaban construidos en sesiones anteriores, así que el trabajo fue **medirlos contra la URL
y arreglar lo que no cumplía**. Lo que no cumplía, y se arregló:

### 1 · Buscador en la navbar

Estado medido: campo en `#barra-superior` en **5 rutas** (`#/`, `#/temario`, `#/proyectos`,
`#/proyectos/P20`, `#/progreso`), cabecera `sticky` y campo visible tras desplazarse (`top=72`).
Estados: vacío («Escribe un concepto, una etiqueta o una fórmula.»), carga (>300 ms), sin resultados
(«Nada para «x»» + glosario y plan) y error con «Reintentar».

**Lo que fallaba:** a 390 la marca partía en dos líneas y la cabecera medía **123 px** (el criterio
era ≤112). En móvil queda la sigla, con el nombre en `aria-label`: **101 px**, campo de **358 px** y
**0** desbordamiento. Commit `1b45d6f`.

### 2 · Portada por niveles

Estado medido: **Básico 81 · Intermedio 183 · Avanzado 155**, en ese orden; apiladas a 390 con la
primera sobre la pantalla y **en una fila** a 1280. Lateral `none` en `#/`, `#/temario` y
`#/proyectos`; `flex` dentro de la lección, donde sí orienta.

**Lo que faltaba:** las tarjetas decían cuántos temas había pero no invitaban a entrar, y las tres
iban al mismo sitio. Ahora cada una lleva a su nivel (`#/temario/basico`) y dice «N temas ·
Empezar →». Commit `7a8e438`.

### 3 · Pie y anglicismos

Estado medido: **cuatro grupos** (Academia 4, Tu progreso 4, Ayuda 5, Legal 5), identidad y fecha
(«actualizado el 14/11/2026», leída de git).

**Lo que fallaba:** a 390 el pie medía **1095 px** en una sola columna y quedaban cuatro etiquetas
con inglés sin glosa en el lateral. Arreglado: dos columnas a 390 (**610 px**), cuatro columnas a
1280, enlaces de **44 px** —la primera versión los dejó en 32 y **rompió la puerta del área táctil**;
se detectó midiendo y se corrigió—, y las fases **F06/F07** y tres títulos de contenido pasan a
español con el término entre paréntesis.

Auditoría final: **513** etiquetas, **3** con término inglés y **las 3 con glosa**, **0** sueltas.
Commit `43701aa`.

**Puertas tras cada paso:** 8/8 byte a byte, HTTP 200, tipografía **70/70** y portada **5/5**.


## Tres pasos, cuarta vuelta (2026-11-14) — lo que faltaba dentro

Los tres criterios ya estaban en verde; esta vuelta cerró lo que quedaba **dentro** de cada uno.

**1 · Buscador** (`d651b58`). Elegir un resultado con `ArrowDown` + `Enter` dejaba el foco en el
campo: con teclado o lector de pantalla se seguía «en la página anterior». Ahora, al cambiar de ruta,
el foco va a `#principal` con `preventScroll`. Medido a 390: `Enter` → `#/c/pandas-agrupaciones-y-join`
y `document.activeElement` es `#principal`; el estado vacío sigue igual.

**2 · Portada por niveles** (`b3a625c`). Se añade **«Continúa donde lo dejaste»**: lee el `ts` que ya
guarda el progreso y ofrece el último tema con actividad. Sin historial no se pinta. Medido:
ausente en navegador limpio, presente con «Pandas: fundamentos» al inyectar actividad, 0 desborde.

**3 · Pie y anglicismos** (`0390a51`). Diez títulos de contenido más pasan a español con glosa:
*web scraping*, *clustering*, *streaming*, *gradient boosting*, *embeddings* y *transformers*.
Auditoría de **459** títulos: **14** con término inglés y **los 14 con glosa**; el único que la regex
marca como «sin glosa» es «Tokenización», que ya es español. Comprobado en el lateral: los cinco
títulos muestreados aparecen.

**Aviso para el próximo que toque contenido:** `_olor/corpus-antes/f0x` **no es una copia congelada**,
son enlaces al directorio `contenido`. Un `git checkout` sobre esa ruta escribe *a través* del enlace
y revierte los títulos (pasó y está documentado en `f6d89be`).

**Puertas:** 8/8 byte a byte, HTTP 200 y tipografía **70/70** tras cada publicación.


## Bloque de práctica y proyectos (2026-11-14)

**1 · Práctica con tests para TAI** (`361567d`). Las dos revisiones están verbatim en
`REVISION-CLI-TESTS-2026-11-14.md`. Coinciden en lo estructural: **separar entrenamiento, repaso y
simulacro**; **corregir automáticamente solo lo verificable** y no fingir nota en lo abierto;
**seguimiento de fallos con denominador** (fallos por bloque sobre el total, no un porcentaje suelto).
Claude añade dos reglas que se adoptan: **compromiso antes de revelar** (escribir la respuesta, 40
caracteres, antes de ver la solución) y **calibración visible** (acierto según la seguridad
declarada). En repetición espaciada: Leitner ya existe; se añade el **tope por fecha de examen**
(ningún intervalo supera la mitad de los días que faltan). **Descartado:** un banco de 600 preguntas
de golpe sin revisión; se hará por lotes, como el resto del contenido.

**2 · Proyecto de F1 ejecutado** (`fb245e6`). `scripts/paneles.mjs` lee **1200 filas** de
`frenadas-f1.csv`, calcula medias por piloto y delta por curva, y escribe los datos del panel; corre
**después de compilar** (enganchado en `preparar-nube`), así que sobrevive a cada publicación. La
vista `#/paneles` pinta tres KPIs, doce barras y tres hallazgos, y la ficha del proyecto enlaza el
panel. Resultado ejecutado: **A 180,4 km/h frente a B 167,4**, freno **45,2 % vs 41,7 %**, ventaja en
**6 de 6 curvas**, con el `sha256` del CSV en pantalla. Sin una sola cifra escrita a mano.

**3 · Temario por niveles, rehecho** (`416614b`). Ya no es una lista: cada nivel (**81 / 183 / 195 =
459**) declara cuántos temas ha leído el alumno, con barra `<progress>` y el cuenta por fase; arriba,
dos entradas honestas a la práctica: **«Repasar lo que fallo»** (`#/repaso`, repetición espaciada) y
**«Hacer una prueba corta»** (`#/sesion`). El progreso sale del almacén local.

**Puertas:** 8/8 byte a byte, HTTP 200, tipografía 70/70, portada 5/5 y buscador 3/3. La prueba del
buscador estrena reintento único (`6753d7b`) para no confundir un CDN lento con una regresión.

### Lo que sigue, por orden

1. **Banco de preguntas TAI por bloques**, con cobertura declarada y preguntas hermanas por epígrafe.
2. **Paneles de los otros proyectos** (fútbol, app, finanzas) con el mismo patrón: calcular al
   compilar y pintar sin cifras a mano.
3. **Simulacro cronometrado** separado del entrenamiento, con resultado por bloque.


## Segundo bloque: práctica, paneles y niveles (2026-11-14, tarde)

**1 · Compromiso antes de revelar** (`bb2ecc2`). Es la primera regla que pedía Claude para la
práctica: en un supuesto abierto, leer la solución y decir «lo sabía» no demuestra nada. Cada
`:::practica` pide ahora **40 caracteres** antes de abrir la solución, guarda lo escrito en el
navegador y lo restaura al volver. Medido en `#/c/calidad-de-datos`: bloqueada a 0/40, el clic no
abre y avisa; con 40+ se desbloquea; tras recargar, el texto sigue ahí.

**2 · Segundo proyecto ejecutado: fútbol** (`4353ae1`). `scripts/paneles.mjs` calcula ahora también
`futbol-partidos` (380 filas): **717 goles, 1,89 por partido**, gana el local **174**, empate **114**,
visitante **92**, y **goles − xG** en el total; los seis equipos con más goles van en barras. La vista
`#/paneles` pinta los dos paneles y cada ficha enlaza el suyo. Medido a 390: 6 KPIs, 6 barras, 0
desborde.

**3 · Temario con objetivo y requisitos** (`dd490d3`). Cada nivel dice qué se aprende y qué hace
falta antes: *Básico* (81) → leer y escribir datos con SQL y pandas y medir si un dato es fiable;
*Intermedio* (183) → plantear una pregunta, elegir el método y comprobarlo; *Avanzado* (195) → llevar
un modelo a producción y defenderlo. El texto es criterio editorial; las cifras siguen saliendo del
catálogo.

**Fallo propio, para el registro:** al convertir `$$(".practica")` en el cableado, el reemplazo de
JavaScript interpretó `$$` como escape y dejó `$(".practica")`, que reventaba las fichas con
«`$(...).forEach is not a function`». Se detectó midiendo la página, no leyendo el cambio. Arreglado
con una función de reemplazo.

**Puertas:** 8/8 byte a byte, HTTP 200, tipografía 70/70 y portada 5/5.


## Tercer bloque: la app ejecutada y el tope por examen (2026-11-14)

**1 · Tercer proyecto ejecutado: embudo de la app** (`2b17462`). Con `eventos-app` (**2000 eventos, 500
usuarios**) el panel calcula el embudo completo: **visita 500 → registro 462 → activación 291 → compra
74** (14,8 % del total, 25,4 % desde activación), con **322 abandonos**. Por canal, la compra es
**orgánico 22,3 %**, **referido 18,5 %** y **pago 4,6 %**: pagar por adquirir es, con estos datos, la
peor forma de conseguir clientes que compran. Es el tercer panel de `#/paneles`, tras F1 y fútbol.

**2 · Del informe de tests, el tope por fecha de examen** (`22f0663`). Codex pedía que ningún intervalo
se pase de la mitad de los días que faltan para el examen. Implementado en `intervaloDe` y con un
campo opcional en «Mi progreso» que dice cuántos días quedan. Medido sobre la función pura: **sin
fecha 50 días, con 20 días 10, con 200 días 50**.

**El dato que justifica probar en vez de leer:** la primera versión parecía correcta y estaba rota.
`Number(null)` es **0**, no `NaN`, así que *sin* fecha puesta el tope se aplicaba igual y dejaba todo
el repaso en **1 día** — habría destruido la repetición espaciada de todos sin que nadie lo notara,
porque el síntoma es «vuelve mañana», que parece normal. Se vio extrayendo la función y llamándola
con tres casos.

**Lo que no se hizo, con motivo:** la **calibración visible** (acierto según la seguridad declarada)
no se puede construir todavía porque la seguridad es una preferencia («¿preguntar la seguridad?») y
**no se guarda por intento**. Mostrarla exigiría registrar un campo por respuesta; queda apuntado.

**Puertas:** 8/8 byte a byte, HTTP 200 y tipografía 70/70.


## Cuarto bloque: calibración y finanzas (2026-11-14)

**1 · Calibración visible** (`a96b0b2`). Era la decisión que quedaba pendiente del informe de tests
(Claude): enseñar el acierto real según la seguridad declarada. No hacía falta registrar nada nuevo
—cada intento ya guarda `seguro`—, así que «Mi progreso» pinta una tabla con respuestas, aciertos y
porcentaje por banda, más un estado vacío honesto cuando no hay datos. Medido a 390 con ocho intentos
inyectados: **Poco seguro 3/3 (100 %)** frente a **Seguro del todo 2/4 (50 %)** — exactamente el
autoengaño que la métrica existe para enseñar.

**2 · Cuarto proyecto ejecutado: finanzas** (`6089d2e`). Con `precios-empresa` (**4.000 filas, 8
empresas × 500 sesiones**) calcula el retorno del periodo (primer cierre → último) y la **volatilidad
anualizada** de los retornos diarios. Mejor: **EMP-B +68,5 %**; peor: **EMP-G −15,9 %**; la más
volátil sale por encima del 19 % anualizado. Es el cuarto panel, tras F1, fútbol y app.

**Con esto quedan los cuatro proyectos del encargo ejecutados**: F1 (1.200 frenadas), fútbol (380
partidos), app/WhatsApp (2.000 eventos) y finanzas (4.000 cotizaciones). Los cuatro se calculan al
compilar desde el CSV del portal y enseñan su `sha256`.

**Puertas:** 8/8 byte a byte, HTTP 200 y tipografía 70/70.


## Encargo grande: tres proyectos con ficha de portafolio (2026-11-14)

David elige tres proyectos de datos hechos de verdad, cada uno con la ficha que piden los
portafolios: **pregunta → datos y fuente → proceso paso a paso → hallazgo → qué he aprendido →
conceptos usados**. Se empieza por finanzas.

### 1 · Finanzas — cerrado (`4af174e`)

**Pregunta:** ¿cuánto pesa en la factura de la luz *cuándo* se gasta, y no solo cuánto?

**Datos:** `precios-luz.csv` (1.440 filas, 60 días × 24 h, licencia CC0-1.0), con precio, demanda,
viento y sol por hora. La ficha enseña el `sha256` del fichero.

**Proceso:** cargar y validar que son 60 × 24 horas → agregar por mes y por hora → comparar media y
mediana → simular ${270} kWh al mes a precio medio y a la hora más barata → buscar la causa en la
producción solar y eólica.

**Hallazgo:** precio medio **43,72** y mediana **44,28** EUR/MWh; hora más barata **13:00 (18,76)** y
más cara **20:00 (77,5)** — el precio se multiplica por **4,1** entre una y otra. Con 270 kWh, el
coste de energía pasa de **11,80** a **5,07 EUR**: **57 % menos** sin gastar un kilovatio menos. La
causa: correlación **−0,79** con el sol y −0,10 con el viento.

**Aprendizaje:** agregar no es sumar; la media necesita la mediana al lado; correlación no es causa;
y un resultado se cuenta con su límite (energía, no factura total).

**Ficha:** `#/caso/finanzas`, con los seis apartados y el panel dentro; enlazada desde `#/paneles`.

**Fallo propio:** la primera versión de la ficha usaba un `kpi()` que era local de la vista de
paneles, así que la página decía «No se ha podido cargar». Se detectó abriendo la ruta, no leyendo
el cambio.

### 2 y 3 · Pendientes, con los datos ya localizados

- **F1:** `telemetria-f1.csv` y `f1-clasificacion.csv` ya están en el portal; la ficha irá sobre
  tiempos, paradas y posiciones.
- **Fútbol:** los datos reales de Castilla y León están en **`F:/Proyectos/facylf`**
  (`metricas-facylf.json`), que es lo que pide el encargo para enlazar con el proyecto propio.


### Finanzas, segunda pasada: fuente, proceso y calculadora (`43cac10`)

La ficha existía; le faltaban las tres cosas que separan un ejercicio de un proyecto de portafolio.

**Fuente con trazabilidad.** El CSV no es histórico y ahora lo dice: lo genera `datos/generar-datasets.mjs`
con **semilla 20261108**, imita el mercado diario español y se avisa de que para decidir de verdad
haría falta el operador del mercado. Antes decía «conjunto de práctica del portal», que es cierto pero
no permite reproducirlo.

**Proceso descargable.** `scripts/proyecto-finanzas.mjs` lee el mismo CSV y imprime el paso a paso:
filas y días, media y mediana, hora barata y cara, coste de 270 kWh e correlaciones. Se publica en
`descargas/proyecto-finanzas.mjs` (**HTTP 200, 3.082 B**) y la ficha lo enlaza. El proceso no se
cuenta: se entrega.

**Dashboard que se puede tocar.** Calculadora de hora + kWh: a las 13:00 con 270 kWh son **5,07 EUR**
frente a **11,81 EUR** a precio medio (**57,1 %** de ahorro); a las 0:00 se paga de más.

**Fallo de coherencia, corregido:** el panel redondeaba la media **antes** de multiplicar y daba 11,80,
mientras el script descargable daba 11,81. Dos cifras del mismo dato huelen a error, así que el coste
se calcula ahora con la media sin redondear y panel, calculadora y script dicen lo mismo.


### Finanzas, tercera pasada: enseñar el dato y la ventana útil (`32f3ce4`)

Tres huecos que quedaban en la ficha, cerrados en un solo commit:

**Enseñar el dato, no solo enlazarlo.** La sección 2 incluye ahora las **cinco primeras filas** del CSV
en tabla y un **diccionario de las seis columnas** con su unidad, dentro de un desplegable. Antes había
que descargar el fichero para saber qué había dentro; un portafolio que pide «datos con fuente» debería
poder leerse sin descargar nada.

**Reproducirlo en tres pasos.** Descargar CSV y script → ejecutar `node proyecto-finanzas.mjs` sin
instalar nada → comparar con el `sha256` de la página. El proceso deja de ser una promesa y pasa a ser
una comprobación.

**La ventana que importa.** El hallazgo gana el dato práctico: las **tres horas consecutivas** más
baratas empiezan a las **12:00** y salen a **21,57 EUR/MWh**, un **50,7 %** por debajo de la media. Para
la lavadora no hace falta buscar la hora exacta: basta con caer en la franja.

Y la ficha ya se encuentra: la portada la enlaza desde el paso «Demuestra» («Un proyecto hecho, de
principio a fin»), no solo desde el índice de paneles.

**Puertas:** 8/8 byte a byte, HTTP 200, tipografía 70/70 y portada 5/5.


### Finanzas con dato real: PVPC de Red Eléctrica (`446a197`)

El proyecto deja de ser un ejercicio sobre datos sintéticos: ahora corre sobre **2.184 precios horarios
reales del PVPC** (primer trimestre de 2024), descargados de **apidatos.ree.es** en tramos de siete
días —la API rechaza rangos mayores—, con su fichero de fuente (URL, fecha de consulta, licencia y
recuento). Los valores no se tocan.

**Cifras reales:** media **112,14** y mediana **109,57** EUR/MWh; hora más barata **4:00 (82,22)** y más
cara **20:00 (175,31)**; con 270 kWh el coste de energía va de **30,28** a **22,20 EUR** (**26,7 %**); la
ventana de tres horas empieza a las **3:00** y sale un **25,8 %** por debajo de la media.

**Lo que el dato real obligó a corregir**, y es la parte más valiosa:

1. **Se cae la causa solar.** El CSV de REE trae fecha, hora y precio: **no** hay generación. La ficha
   afirmaba antes que «el precio se mueve con el sol (−0,79)», que era cierto en el conjunto sintético
   (construido con ese efecto) y **no se puede afirmar** con este. Ahora se dice que haría falta cruzar
   con la producción.
2. **Y la hora barata no es la misma.** En el sintético era a las 13:00; con dato real, a las **4:00**.
3. **La comparación se queda escrita:** el conjunto de práctica exagera (4,1× entre hora cara y barata,
   57 % de ahorro) frente al real (2,1×, 26,7 %). Eso también es una lección de portafolio.

**Puertas:** 8/8 byte a byte, HTTP 200, tipografía 70/70 y portada 5/5.


### 2 · Fórmula 1 — cerrado (`2ba8ffb`)

**Datos reales del Gran Premio de España 2024** (Barcelona, 23 de junio): 20 pilotos y **30 paradas**,
descargados de **Jolpica-F1** (espejo del proyecto Ergast), con fichero de fuente —URLs, fecha de
consulta y licencia— y los valores sin modificar. Dos CSV: resultados (parrilla, posición, puntos,
vueltas, estado) y paradas (vuelta y duración).

**Proceso:** descargar dos tablas del mismo GP → unirlas por piloto → calcular posiciones ganadas
(parrilla − final, excluyendo la salida desde el pit lane) → agregar paradas por piloto → comparar la
posición media según el número de paradas.

**Hallazgo:** gana **Verstappen desde la 2.ª plaza**, con podio de Norris y Hamilton. La parada más
rápida es la de **Pérez (21,464 s)** y la media del fin de semana es **22,73 s** —tiempo en el pit
lane, no el tiempo parado—. **Pérez gana 3 posiciones** y **Bottas pierde 4**. Los diez pilotos que
pararon una vez acabaron de media en la **8,7**; los diez que pararon dos, en la **12,3**: se presenta
como relación, no como causa, porque el coche rápido también es el que menos para.

**Ficha:** `#/caso/f1` con los seis apartados, muestra del dato, diccionario de columnas y script
descargable (`descargas/proyecto-f1.mjs`) que reproduce las cifras. Enlazada desde `#/paneles`.

**Lo que se corrigió al medir:** la media de paradas salía con tres decimales en el panel y la
duración se podía leer como «tiempo parado». Las dos cosas se arreglaron antes de cerrar.


### F1, segunda pasada: la serie de vueltas (`0922586`)

El encargo pedía «series temporales y contar una carrera»; lo que había era una foto (parrilla, final,
paradas) y no una serie. Ahora sí:

**Datos:** **1.309 tiempos de vuelta** con la posición de cada piloto en cada vuelta, del mismo GP de
España 2024 de Jolpica. La API pagina por *tiempos*, no por vueltas —100 tiempos por página, cinco
vueltas—, así que se descargó en 14 peticiones y se dedujo por número de vuelta.

**Cifras:** vuelta rápida de **Norris (77,115 s, vuelta 51)**, **5 cambios de líder** en 66 vueltas, y
el ganador con media **80,315 s** y desviación **3,33 s** (consistencia, no solo velocidad).

**Ficha:** gráfica SVG de la **posición del podio vuelta a vuelta**, con leyenda por nombre y no solo por
color; tres KPIs nuevos y el CSV de vueltas publicado y enlazado.

**Honestidad estadística:** los **204 cambios de posición** incluyen los que provoca una parada. Se dice
en la ficha: contarlos como adelantamientos sería atribuirse de más.

**Puertas:** 8/8 byte a byte, HTTP 200 y tipografía 70/70.


### F1, tercera pasada: el proceso se reconstruye desde la fuente (`c73f42d`)

Un portafolio no pide solo «datos y proceso»: pide que se pueda rehacer. El script del proyecto gana el
modo **`--descargar`**, que baja resultados, paradas y las catorce páginas de tiempos de vuelta de
Jolpica y escribe los tres CSV.

**La prueba, que es lo que vale:** después de re-descargar desde la API, los tres ficheros tienen el
**mismo `sha256`** que antes —resultados `551254758b0d`, paradas `de97f1e9c7d8`, vueltas
`f3ffc8733ba7`—. Es decir: el dato se reconstruye desde cero y sale idéntico, no una copia guardada.

**Dos cosas que hubo que resolver al hacerlo:** la API pagina por *tiempos* (100 por página, cinco
vueltas) y en algún offset devuelve una página sin carreras, así que el script usa acceso seguro y una
pausa de 200 ms entre peticiones.

**En la ficha:** el proceso pasa a **6 pasos** (incluye bajar la serie) y el aprendizaje suma dos
lecciones —cómo pagina una API y que «reproducible» se demuestra, no se promete—.


### Cierre del proyecto de finanzas con captura (`defc3aa`)

Captura del proyecto en `INFORMES/capturas-proyectos/`: **390 y 1280**, primera pantalla (con
`scrollY` comprobado a 0) y **ficha completa**. El script `scripts/capturar-proyecto.mjs` repite la
captura de cualquier proyecto, para que las tres se hagan igual y no a mano.

### F1 cerrado con captura (`1c4df2d`)

Cuatro PNG en `INFORMES/capturas-proyectos/` (390 y 1280, arranque y ficha completa), con la grafica de
posiciones del podio vuelta a vuelta.


## 3 · Fútbol — cerrado (`0618202`)

**Datos reales de Castilla y León** del proyecto **FACYLF** (`F:/Proyectos/facylf`, commit `78226b2`).
De los 9 dosieres de club, se usan **6 con grupo de Salamanca** y se excluyen 3 de otras federaciones
(el dosier grande, 1.064 goles, era de *Grup 7*). **Deduplicación:** el mismo gol aparece en el dosier
de los dos equipos, así que se descartan **86 repetidos** (partido + minuto + lado) y quedan
**162 goles en 35 partidos** con al menos un gol.

**Hallazgo:** **4,63 goles por partido**; **59,3 %** los marca el local; el tramo **60-75** es el que más
acumula (32 goles) y el **0-15** el que menos (20). Equipos: Villamayor y Unionistas «C», 24 cada uno.

**Sin datos personales:** solo equipo, minuto y lado; no se guardan nombres de jugadores.

**Tres honestidades en la ficha, y son la mitad del proyecto:** que el mismo gol venía dos veces (sin
deduplicar la cuenta salía un 53 % más alta), que **solo existen partidos con gol** (los 0-0 no están en
la fuente) y que **con 35 partidos no se generaliza**.

**Ficha:** `#/caso/futbol` con los seis apartados, muestra del dato, diccionario, CSV y script
descargables. Capturas a 390 y 1280 en `INFORMES/capturas-proyectos/`.

### Los tres proyectos, cerrados

| Proyecto | Datos | Hallazgo principal | Commit |
|---|---|---|---|
| Finanzas | PVPC de REE, 2.184 horas (Q1 2024) | mover el consumo a la hora barata: −26,7 % de energía | `446a197` |
| Fórmula 1 | GP de España 2024, 20 pilotos, 30 paradas, 1.309 vueltas | Verstappen desde la 2.ª; Norris, vuelta rápida; 5 cambios de líder | `2ba8ffb` + `0922586` |
| Fútbol | FACYLF, 162 goles de Salamanca | 4,63 goles por partido, 59,3 % del local, tramo 60-75 el más cargado | `0618202` |


## 4 · App de mensajería — cerrado (`a3387b0`)

Cuarto proyecto, el que faltaba de la lista de David. **Fuente declarada:** `eventos-app`, 2.000 eventos y
500 usuarios, conjunto sintético del portal (semilla **20261111**, licencia CC0), con muestra y
diccionario en la ficha.

**Hallazgo:** el embudo va **500 → 462 → 291 → 74** (14,8 % a compra). El golpe no está donde parece:
el registro retiene al **92,4 %**, la activación al **63 %** y la compra solo al **25,4 %** de los
activados. Por canal, **orgánico 22,3 %**, referido 18,5 % y **pago 4,6 %**; hay **322 abandonos**.

**Ficha:** `#/caso/app` con los seis apartados, panel de 7 barras, CSV y script descargables.
Capturas a 390 y 1280. Total acumulado: **16 PNG** en `INFORMES/capturas-proyectos/`.

## 5 · Ventas mensuales — abierto

Siguiente proyecto, ya empezado: **`ventas-mensuales.csv`** (3 tiendas × 6 meses, enero–junio de
2026). Primeros números para la pregunta «¿qué tienda crece y cuánto es tendencia frente a
estacionalidad?»: **centro** 65.280 € (ticket 13,34), **sur** 64.209 € (13,51), **norte** 62.804 €
(13,50); la variación de enero a junio es **+5,8 %**. La ficha y el panel quedan para la siguiente
sesión, con el mismo esqueleto.


## 5 · Ventas mensuales — cerrado (`0c3f6f0`)

**Pregunta:** ¿crecen las ventas? Y cuando una tienda parece caer, ¿cae de verdad?

**Datos:** `ventas-mensuales` (180 filas: 60 días × 3 tiendas, **con las tiendas en días distintos**),
sintético del portal con semilla **20261001** y CC0.

**Hallazgo, y es la razón del proyecto:** el total de enero a junio sube **5,8 %**, pero la **media por
día sube 13,1 %**. Y el centro «cae» un **−7,6 %** en total mientras **sube un +12,9 %** por día: junio
tiene menos días que enero y el total se lo come. Las otras dos tiendas crecen con las dos medidas
(sur +19,7 %, norte +7,5 %). Estacionalidad semanal clara: **sábado 34.618 EUR** frente a **martes
20.234**.

**Ficha:** `#/caso/ventas`, seis apartados, 9 barras y script descargable. Capturas a 390 y 1280
(**20 PNG** ya en `INFORMES/capturas-proyectos/`).

## 6 · Abandono de clientes — abierto

Siguiente ya empezado, **`clientes-churn`** (200 clientes, 5 columnas). Primeros números para la
pregunta «¿qué anticipa la baja?»: tasa de baja **47 %**; quien se va usa menos (**19,4** frente a
25,6) y reclama más (**1,9** frente a 1,0); la antigüedad **no** separa (25,0 frente a 25,5). La señal
es monotónica con las reclamaciones: **0 → 13 %**, 1 → 43 %, 2 → 54 %, **3 → 87 %**. La ficha y el
panel quedan para la siguiente sesión.


## 6 · Abandono de clientes — cerrado (`79255c6`)

**Pregunta:** ¿se puede saber quién se va a dar de baja antes de que se vaya, y basta una regla simple
para priorizar?

**Datos:** `clientes-churn`, **200 clientes** con antigüedad, uso mensual, reclamaciones y baja;
sintético del portal con semilla **20261002** y CC0.

**Hallazgo:** tasa de baja **47 %** (94 de 200). Las **reclamaciones** ordenan sin fallar un escalón —
**0 → 12,8 % · 1 → 42,6 % · 2 → 54 % · 3 → 86,7 %**— y el **uso** también —**0–15 → 63,3 % · 35+ → 28,9 %**—;
la **antigüedad no separa nada** (42,9 / 58,5 / 39,6 / 46,2: sin orden, ruido).

**La regla simple** («dos o más reclamaciones») marca 93 clientes y acierta 60: **precisión 64,5 %** y
**recall 63,8 %**. Se presenta como prioridad para llamar, **no como causa**.

**Ficha:** `#/caso/churn` con los seis apartados, 8 barras, CSV y script descargables. Capturas a 390 y
1280: **24 PNG** en total.

### Estado de los proyectos

| # | Proyecto | Datos | Hallazgo | Commit |
|---|---|---|---|---|
| 1 | Finanzas | PVPC de REE, 2.184 h | −26,7 % de energía moviendo la hora | `446a197` |
| 2 | F1 | GP España 2024, 1.309 vueltas | Verstappen desde la 2.ª · 5 cambios de líder | `2ba8ffb`/`0922586` |
| 3 | Fútbol | FACYLF, 162 goles | 4,63 goles/partido · 59,3 % del local | `0618202` |
| 4 | App | eventos-app, 2.000 eventos | embudo 14,8 % · pago 4,6 % | `a3387b0` |
| 5 | Ventas | 3 tiendas × 6 meses | total +5,8 % vs media/día +13,1 % | `0c3f6f0` |
| 6 | Abandono | 200 clientes | reclamaciones 0→13 %, 3→87 % · regla 65/64 | `79255c6` |

**Siguiente candidato:** `credito-empresas` (riesgo de impago) o `transacciones-fraude` (detección):
los dos admiten el mismo esqueleto con una matriz de confusión de verdad.


## 7 · Riesgo de crédito — cerrado (`4200c22`)

**Pregunta:** ¿se puede anticipar el impago con una sola variable y, sobre todo, qué significa «acierta
el 75 %»?

**Datos:** `credito-empresas`, **300 empresas** con apalancamiento, cobertura, liquidez, margen, tamaño
e impago; sintético del portal con semilla **20261116** y CC0.

**Hallazgo:** **27 impagos (9 % de tasa base)**. La tasa crece con el apalancamiento: **2,7 % / 1,8 % /
6,0 % / 21,8 %** por tramos de deuda/equity. Con el umbral elegido por F1 (**deuda/equity > 1,85**):
**TP 21 · FP 70 · FN 6 · TN 203** → precisión **23,1 %**, recall **77,8 %**, F1 **0,36** y exactitud
**74,7 %**… **peor que el 91 %** de decir que nadie impaga.

**La lección del proyecto:** con clases desbalanceadas, la exactitud premia no hacer nada. La regla es
útil (encuentra 21 de 27 impagos) y a la vez insuficiente (70 falsas alarmas): precisión y recall son
una decisión de negocio, no un número único.

**Ficha:** `#/caso/credito` con los seis apartados, **matriz de confusión** en tabla, 4 barras, CSV y
script descargables. Capturas a 390 y 1280: **28 PNG** en total.

### Los siete proyectos

| # | Proyecto | Datos | Hallazgo | Commit |
|---|---|---|---|---|
| 1 | Finanzas | PVPC de REE, 2.184 h | −26,7 % de energía moviendo la hora | `446a197` |
| 2 | F1 | GP España 2024, 1.309 vueltas | Verstappen desde la 2.ª · 5 cambios de líder | `2ba8ffb` |
| 3 | Fútbol | FACYLF, 162 goles | 4,63 goles/partido · 59,3 % del local | `0618202` |
| 4 | App | eventos-app, 2.000 eventos | embudo 14,8 % · pago 4,6 % | `a3387b0` |
| 5 | Ventas | 3 tiendas × 6 meses | total +5,8 % vs media/día +13,1 % | `0c3f6f0` |
| 6 | Abandono | 200 clientes | reclamaciones 0→13 % · 3→87 % | `79255c6` |
| 7 | Crédito | 300 empresas | exactitud 74,7 % < 91 % trivial · F1 0,36 | `4200c22` |


## 8 · Fraude con tarjeta — cerrado (`4d31bbe`)

**Pregunta:** si dejar pasar un fraude cuesta 100 € y cada aviso falso 5 €, ¿qué regla compensa?

**Datos:** `transacciones-fraude`, **3.000 transacciones y 69 fraudes (2,3 %)**, sintético del portal con
semilla **20261110** y CC0.

**Hallazgo:** con coste asimétrico (FN 100 € · FP 5 €), **no hacer nada cuesta 6.900 €** y la regla más
intuitiva —«importe > 200 €»— cuesta **8.005 €**: detecta el **96 %** del fraude pero genera **1.541**
avisos falsos. Combinar dos señales («importe > 200 € **y** 3+ intentos») baja a **4.540 €**, con recall
74 % y 548 falsos positivos: **ahorra 2.360 €**. Avisar de todo cuesta **14.655 €**.

**La lección:** el coste manda sobre la métrica. Una precisión del 9 % puede ser rentable si el falso
negativo es caro, y la regla con mejor recall puede ser peor negocio que no hacer nada.

**Ficha:** `#/caso/fraude` con los seis apartados, 10 barras (coste por regla y tasa por intentos), CSV y
script descargables. Capturas a 390 y 1280: **32 PNG** en total.

### Los ocho proyectos

| # | Proyecto | Hallazgo | Commit |
|---|---|---|---|
| 1 | Finanzas | −26,7 % de energía moviendo la hora | `446a197` |
| 2 | F1 | Verstappen desde la 2.ª · 5 cambios de líder | `2ba8ffb` |
| 3 | Fútbol | 4,63 goles/partido · 59,3 % del local | `0618202` |
| 4 | App | embudo 14,8 % · pago 4,6 % | `a3387b0` |
| 5 | Ventas | total +5,8 % vs media/día +13,1 % | `0c3f6f0` |
| 6 | Abandono | reclamaciones 0→13 % · 3→87 % | `79255c6` |
| 7 | Crédito | exactitud 74,7 % < 91 % trivial | `4200c22` |
| 8 | Fraude | la mejor alarma ahorra 2.360 €; la intuitiva pierde 1.105 € | `4d31bbe` |


## 9 · Tenis — cerrado (`8dcbe9e`)

**Pregunta:** ¿cuánto pesa el saque y existe la racha?

**Datos:** `tenis-puntos`, **600 puntos de 10 partidos** en tres superficies; sintético del portal con
semilla **20261107** y CC0.

**Hallazgo:** el sacador gana el **58,2 %** de los puntos (dura **60,8 %**, hierba 57,2 %, tierra
**55,6 %**). Y la racha **no aparece**: repetir el ganador del punto anterior ocurre el **48,8 %** de las
veces —menos que una moneda— y el sacador gana **más después de perder** un punto (**63,1 %**, n=198)
que después de ganarlo (**57,1 %**, n=282). Los puntos que se lleva el resto duran más (**8,09 s**
frente a 7,57).

**La lección:** una probabilidad condicionada sola no dice nada; 57 % y 63 % solo significan algo contra
el 58 % de base. Y el orden importa: sin agrupar por juego, «el punto anterior» no existe.

**Ficha:** `#/caso/tenis` con los seis apartados, 3 barras por superficie, CSV y script descargables.
Capturas a 390 y 1280: **36 PNG** en total.

### Los nueve proyectos

| # | Proyecto | Hallazgo | Commit |
|---|---|---|---|
| 1 | Finanzas | −26,7 % de energía moviendo la hora | `446a197` |
| 2 | F1 | Verstappen desde la 2.ª · 5 cambios de líder | `2ba8ffb` |
| 3 | Fútbol | 4,63 goles/partido · 59,3 % del local | `0618202` |
| 4 | App | embudo 14,8 % · pago 4,6 % | `a3387b0` |
| 5 | Ventas | total +5,8 % vs media/día +13,1 % | `0c3f6f0` |
| 6 | Abandono | reclamaciones 0→13 % · 3→87 % | `79255c6` |
| 7 | Crédito | exactitud 74,7 % < 91 % trivial | `4200c22` |
| 8 | Fraude | la mejor alarma ahorra 2.360 € | `4d31bbe` |
| 9 | Tenis | racha 48,8 %: menos que una moneda | `8dcbe9e` |


## 10 · Texto — cerrado (`b6ee276`)

**Pregunta:** ¿se distingue de qué tema habla un documento solo por el vocabulario? Y si el clasificador
acierta el 100 %, ¿es bueno el método o es fácil el problema?

**Datos:** `documentos-corpus`, **120 documentos** en 6 temas (20 cada uno) y 3 niveles; sintético del
portal con semilla **20261109** y CC0. **342** palabras de vocabulario, **43** palabras por documento.

**Proceso:** normalizar (minúsculas, sin tildes, sin palabras vacías) → vector de frecuencias → centroide
por tema → similitud coseno → **deja-uno-fuera** (el documento no cuenta en su propio centroide).

**Hallazgo:** **120 de 120 (100 %)** frente a un **16,7 %** de base al azar. La explicación está en la
tercera cifra: los temas comparten como máximo el **5,1 %** de su vocabulario (fútbol/finanzas). El
clasificador acierta porque el corpus es **demasiado fácil**, no porque el método sea brillante.

**Ficha:** `#/caso/texto` con los seis apartados, 14 barras (vocabulario por tema y palabras frecuentes),
CSV y script descargables. Capturas a 390 y 1280: **40 PNG** en total.

### Los diez proyectos

| # | Proyecto | Hallazgo | Commit |
|---|---|---|---|
| 1 | Finanzas | −26,7 % de energía moviendo la hora | `446a197` |
| 2 | F1 | Verstappen desde la 2.ª · 5 cambios de líder | `2ba8ffb` |
| 3 | Fútbol | 4,63 goles/partido · 59,3 % del local | `0618202` |
| 4 | App | embudo 14,8 % · pago 4,6 % | `a3387b0` |
| 5 | Ventas | total +5,8 % vs media/día +13,1 % | `0c3f6f0` |
| 6 | Abandono | reclamaciones 0→13 % · 3→87 % | `79255c6` |
| 7 | Crédito | exactitud 74,7 % < 91 % trivial | `4200c22` |
| 8 | Fraude | la mejor alarma ahorra 2.360 € | `4d31bbe` |
| 9 | Tenis | racha 48,8 %: menos que una moneda | `8dcbe9e` |
| 10 | Texto | 100 % de acierto = corpus demasiado fácil (solape 5,1 %) | `b6ee276` |


## 11 · Sensores — cerrado (`9c1c41c`)

**Pregunta:** ¿cómo se detecta una avería con sensores y basta un z-score?

**Datos:** `sensores-planta`, **240 horas** con estado **parada 78 · marcha 144 · avería 18**; sintético del
portal con semilla **20261004** y CC0. Temperatura media 71,44 °C, desviación 6,95.

**Hallazgo — tres detectores, tres respuestas, la misma temperatura:**

| Detector | Marca | Acierta avería | Precisión | Recall |
|---|---|---|---|---|
| \|z\| > 3 global | **8** | 8 | 100 % | **44,4 %** |
| temperatura > 85 °C | **18** | 18 | 100 % | **100 %** |
| \|z\| > 3 **por estado** | **0** | 0 | — | **0 %** |

El z-score global es preciso y encuentra menos de la mitad de la avería; el umbral físico las encuentra
todas; y el z-score **por estado** marca cero, porque al tratar la avería como su propia población se
vuelve «normal». **El detector define el hallazgo.**

**Ficha:** `#/caso/sensores` con los seis apartados, 6 barras, CSV y script descargables. Capturas a 390
y 1280: **44 PNG** en total.

### Los once proyectos

| # | Proyecto | Hallazgo | Commit |
|---|---|---|---|
| 1 | Finanzas | −26,7 % de energía moviendo la hora | `446a197` |
| 2 | F1 | Verstappen desde la 2.ª · 5 cambios de líder | `2ba8ffb` |
| 3 | Fútbol | 4,63 goles/partido · 59,3 % del local | `0618202` |
| 4 | App | embudo 14,8 % · pago 4,6 % | `a3387b0` |
| 5 | Ventas | total +5,8 % vs media/día +13,1 % | `0c3f6f0` |
| 6 | Abandono | reclamaciones 0→13 % · 3→87 % | `79255c6` |
| 7 | Crédito | exactitud 74,7 % < 91 % trivial | `4200c22` |
| 8 | Fraude | la mejor alarma ahorra 2.360 € | `4d31bbe` |
| 9 | Tenis | racha 48,8 %: menos que una moneda | `8dcbe9e` |
| 10 | Texto | 100 % de acierto = corpus demasiado fácil | `b6ee276` |
| 11 | Sensores | 8 / 18 / 0 según el detector | `9c1c41c` |


## 12 · Ciclismo — cerrado (`324ab69`)

**Pregunta:** ¿qué perfil de etapa separa más? Y antes: ¿se puede calcular la velocidad con estos datos?

**Datos:** `etapas-ciclismo`, **21 etapas × 20 corredores = 420 filas**; sintético del portal con semilla
**20261106** y CC0.

**Hallazgo doble.** Primero, la unidad: 161 km en 444 unidades daría **1.449 km/h**, así que el campo
`tiempo_s` **no son segundos reales**; no se calcula velocidad. Segundo, con lo que sí es comparable:
la **montaña separa más** —**36,1 %** de diferencia relativa con el último, frente al **26,4 %** del
llano y **27,4 %** del perfil medio—. La general, por suma de tiempos (válida porque comparten unidad):
**corredor-12 (9.788)** por delante de corredor-18 (9.910).

**La ficha lo dice en el paso 1 del proceso:** comprobar la unidad antes de derivar nada. No es un
detalle: un km/h inventado arrastra todo el análisis.

**Ficha:** `#/caso/ciclismo` con los seis apartados, 8 barras, CSV y script descargables. Capturas a 390 y
1280: **48 PNG** en total.

### Los doce proyectos

| # | Proyecto | Hallazgo | Commit |
|---|---|---|---|
| 1 | Finanzas | −26,7 % de energía moviendo la hora | `446a197` |
| 2 | F1 | Verstappen desde la 2.ª · 5 cambios de líder | `2ba8ffb` |
| 3 | Fútbol | 4,63 goles/partido · 59,3 % del local | `0618202` |
| 4 | App | embudo 14,8 % · pago 4,6 % | `a3387b0` |
| 5 | Ventas | total +5,8 % vs media/día +13,1 % | `0c3f6f0` |
| 6 | Abandono | reclamaciones 0→13 % · 3→87 % | `79255c6` |
| 7 | Crédito | exactitud 74,7 % < 91 % trivial | `4200c22` |
| 8 | Fraude | la mejor alarma ahorra 2.360 € | `4d31bbe` |
| 9 | Tenis | racha 48,8 %: menos que una moneda | `8dcbe9e` |
| 10 | Texto | 100 % de acierto = corpus demasiado fácil | `b6ee276` |
| 11 | Sensores | 8 / 18 / 0 según el detector | `9c1c41c` |
| 12 | Ciclismo | montaña 36,1 % vs llano 26,4 % · la unidad miente | `324ab69` |


## Correcciones de ficha y URL pública (2026-11-14)

**1 · Titular corto** (`c1a09a8`). El h1 de finanzas medía **156 px a 390** (cuatro líneas). Se añade
`tituloCorto` por proyecto y las fichas lo usan: medido en las **12**, entre **1 y 2 líneas**
(finanzas queda en «La factura de la luz»).

**2 · Reserva inferior** (`c1a09a8`). La barra mide **54 px** y el `body` reservaba **52**: pasa a
**64 px** más área segura. Verificado en las doce fichas al final del scroll: **0 elementos de texto
bajo la barra**. Nota honesta: el «Real Decreto…» que viste **no se reproduce** en la página viva
(medido, 0 elementos tapados); encaja con el artefacto conocido de las capturas de **página completa**,
donde la barra fija se pinta encima del contenido. La captura de 390×844 es de viewport y ahí tampoco
aparece.

**3 · URL pública y portfolio** (`9d27fe7`). Cada ficha tiene URL
`https://erdeivih.github.io/data-school-site/#/caso/<id>` con **HTTP 200** comprobado (/, /#/caso/finanzas,
/#/caso/f1, /#/portfolio). `#/portfolio` estrena la sección **«Proyectos de datos con ficha»** con los
doce enlaces, generada desde `PANELES`, y `PORTFOLIO.md` lista los doce ids con su hallazgo y su URL.

**4 · F1 con el mismo tratamiento** (`849f6e3`). Titular «Gran Premio de España 2024» en **2 líneas**
(78 px), **0 tapados**, capturas regeneradas y ficha enlazada desde el portfolio.


### F1 con el estándar de finanzas (`f780520`)

Las dos correcciones de finanzas siguen verificadas tras los cambios: h1 **1 línea** («La factura de la
luz»), **0 textos** bajo la barra y reserva de **64 px**; URL **HTTP 200** en `/#/caso/finanzas`.

F1 recibe el tratamiento completo:

- **«Reproducirlo en tres pasos»**: descargar el script, `node proyecto-f1.mjs --descargar`, y comparar
  los `sha256` de los tres CSV.
- **Análisis nuevo que no estaba**: lo que cuesta una parada en tiempo de vuelta. La vuelta de entrada
  pierde **4,9 s** y la de salida **18,7 s** frente a la mediana del piloto; **coste neto 23,6 s**, del
  mismo orden que los **22,73 s** de paso por el pit lane. Con 30 paradas y 1.309 vueltas.
- Titular en **2 líneas**, **0 tapados**, capturas regeneradas y ficha enlazada desde `#/portfolio`
  (`/#/caso/f1`, HTTP 200).


## URL pública del proyecto de finanzas y aviso al portfolio (`230108f`)

**URL**: https://erdeivih.github.io/data-school-site/#/caso/finanzas — **HTTP 200** (comprobado el
2026-11-14). Índice de los doce: https://erdeivih.github.io/data-school-site/#/portfolio — **HTTP 200**.

**Aviso al portfolio**, con las tres piezas que necesita para enlazarlo sin preguntar:

1. **Enlaces listos para copiar** en `PORTFOLIO.md` (bloque HTML y bloque Markdown).
2. **Lista máquina-legible** en `casos-urls.json` — id, título, URL, código HTTP y fecha de comprobación;
   copia en `INFORMES/casos-urls.json`.
3. **Comprobación reproducible**: `node scripts/comprobar-urls-casos.mjs` recorre las doce fichas y
   devuelve **12/12 en 200**; el mismo script regenera el JSON.

Y en el sitio, la sección **«Proyectos de datos con ficha»** de `#/portfolio` enlaza el de finanzas como
primero, con dos enlaces (título y «ficha completa»).


### Aviso al portfolio: finanzas, con boton propio (56d5c33)

En el indice de portfolio, la seccion «Proyectos de datos con ficha» estrena boton primario «Ver el proyecto de finanzas» (que abre la ficha «La factura de la luz») y secundario al de F1; la lista de los doce queda debajo. Comprobado en la URL publicada: el boton abre la ficha, la seccion tiene 3 enlaces al proyecto y las 12/12 fichas siguen en HTTP 200 (casos-urls.json regenerado).
