# Data School · Verificación independiente de Astra · Ola 2 · V24

**22 de diciembre de 2026 · NO-GO en `204ad38`**

**No cerrar la Ola 2.** Las 17 puertas pasan, incluidas 649/649 regresiones y tres ejecuciones de la puerta offline. Hay cinco grupos de bloqueantes en B1 y B3. Dos se reproducen sin inyectar fallos. Basta con cerrar Repaso tras elegir una respuesta sin declarar la seguridad para que Progreso genere una copia que él mismo rechaza. Si se restaura una copia anterior a dos respuestas, al recargar reaparecen los dos incrementos aunque las tarjetas y los intentos hayan desaparecido.

| [V23](REVISION-ASTRA-OLA2-V23.md) | Qué pasa en V24 | Qué impide el cierre |
|---|---|---|
| §1 · P0 | El descarte ordinario devuelve la reserva. | El abandono deja actividad de más. Una segunda interrupción al devolverla descuenta dos veces. |
| §2 · P1 | Alta inicial, ventanas clonadas, cinco Lecciones y comprobación positiva al avanzar. | Una vista puede perder el intento si falta el alta o caduca. El reintento puede mostrar 3 correctas de 2 o dejar la pregunta sin controles. |
| §3 · P0 | Rescate simple, cambio de último intento y fallo de lectura al declarar. | Si falla la prueba del rescate **al reintentar**, se crea otro id y se puntúa dos veces. |
| §4 · P0 | Con otra sesión completa se desbloquean las copias en ambos órdenes. | Sin otra respuesta, la limpieza deja una lista vacía. La propia copia exportada es inválida. |
| §5 · P0 | El nuevo registro conserva el contador en los cortes de V23. | El contador persistente deshace la restauración de una copia anterior. Un corte heredado de V23 sigue admitiendo actividad de menos. |

## Alcance y método

Revisé el [diff completo](https://github.com/davidperezvelasco/muestra/compare/1890041...204ad38) desde `1890041230b4b6211fe069326134a2067ffb7192` hasta `204ad38c7aba22ca3fb14e103978b840cfaade8c`, HEAD de `v2/ola-1` y de su referencia local de origen. Tres archivos, +187 y −56, `git diff --check` limpio. Contrasté V5–V23 y las [correcciones declaradas](OLA-2-ASTRA-CORRECCIONES.md) en `main@3630631cb8c2b8f5434604599cb3d8d7defe8f32`.

Construí una extracción de `git archive` en un directorio temporal con las dependencias instaladas, Node 24.19.0 y Python 3.12.10. De 5258 ficheros, 5253 coinciden con los blobs de Git y los cinco PowerShell coinciden al normalizar CRLF. Pruebas sobre la extracción con Playwright y Chromium 160.0.8195.19. Usé los guiones auxiliares de V23 y añadí variantes de interrupción, abandono, reintento, migración y restauración. Contexto nuevo por caso, servidor local, service worker bloqueado en las sondas adicionales. La puerta offline usa perfiles persistentes y detiene su servidor.

Los **cuatro cruces** son Inmediata e Interactiva en invitado y Ana. Para Ana, `aprender.perfil=ana` y sufijo `.ana` en las claves `aprender.v1.*`. SQL marcado visto, `repasoDia=objetivoDia=20`. Las preguntas #0 y #1 de `sql-select-y-filtros` se aciertan con la opción 2. A y B son vistas de Repaso del mismo perfil, C es Progreso. Base 8 el día 22 salvo indicación.

Un corte captura localStorage en la frontera de escritura señalada, cierra al autor y repone las cadenas exactas en otra vista. Esto simula la interrupción lógica, incluida la última marca de la vista. Los fallos lanzan excepciones por clave, método y ordinal dentro de la acción. La cuota se llena por bisección. Para la migración se sustituye solo el paquete de la pestaña antigua. «Restaurada» significa dos recargas en C, descarga, importación confirmada y dos recargas más. Distingo las copias rechazadas y los ensayos en que se inspeccionó solo el estado.

## 1 · P0 · Devolver una reserva sigue dependiendo de la ruta y del punto de corte

**Control favorable.** A entrega solo #0 en Diferida. Cortar antes de escribir `dias`. B, abierta previamente, responde #0. Cortar tras la primera escritura de `repaso.entregas` en B. La entrega conserva la reserva por id y se completa en C. Si se responde #1 en Repaso antes de caducar la vista interrumpida, el resultado restaurado ya es 10 con dos aciertos en 4/4. Los controles tras `intentos`, `srs` y la recuperación inversa tras tarjeta o día también dan 10. En la entrega de dos preguntas con un acierto adicional, los seis recorridos del candidato y V18 restauran 11 con tres ids en 24/24.

**Variantes que fallan en los cuatro cruces.** Repetir el primer control cambiando únicamente la continuación indicada.

| Continuación tras el corte de B | Esperado | Restaurado |
|---|---|---|
| Adelantar 61 s el reloj de C y exportar sin responder #1. También si B se corta en la primera escritura de `estudio.operaciones`, antes de la tarjeta. | 9, un acierto | **10**, un acierto |
| Recuperar la entrega, entrar en Repaso para #1 y fallar la primera lectura de `repaso.entregas` al elegir. | 10, dos aciertos | **11**, dos aciertos |
| Al responder #1, cortar tras el primer `setItem(dias)` de la devolución, reabrir y responder #1. | 10, dos aciertos | **9**, dos aciertos |
| Cortar B en la primera escritura de operaciones. Al retirar, cortar tras actualizar `repaso.entregas`, antes de retirar la marca de reserva en operaciones. Reabrir y responder #1. | 10, dos aciertos | **9**, dos aciertos |

En los dos primeros recorridos el contador sube sin que exista un intento que lo justifique. La [limpieza por abandono](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:3701) filtra la entrada sin pasar por [devolverReserva](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:3517). Esta función puede continuar si no lee las entregas y termina en `return teniaReserva || true`. Al devolver sobre una entrega completa escribe primero el contador y después retira la reserva. En el caso `c15189` se ve el 9 con la reserva todavía presente. El siguiente intento vuelve a descontar antes de sumar #1. En la última variante queda además una segunda fuente para descontar en `a:<id>.reservada`. La retirada debe tener un único efecto recuperable por id en todos los caminos. Ante lectura incierta debe conservarse el pendiente.

## 2 · P1 · Siguiente ya frena el avance, pero se puede perder la elección o contarla dos veces

**Controles que pasan.** En ventanas independientes y con `window.open` desde A, la elección de A sobrevive a que B resuelva ambas preguntas. Quedan cuatro ids, cuatro aciertos y cuatro incrementos. También pasa al fallar la primera lectura de `vistas` en el último Siguiente de B y al fallar las tres primeras. Al invertir los papeles, la nueva ventana elige, la original termina con clics DOM consecutivos y la nueva declara y termina. Se restaura 12 en los cuatro cruces. En la repetición con espera de los controles por DOM, la original ya había terminado a los 543, 585, 588 y 623 ms de vida de la ventana nueva, respectivamente en invitado Inmediata e Interactiva y en Ana Inmediata e Interactiva. El [alta inicial](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:140) ya dispone de su clave.

Con A pendiente y cinco vistas consecutivas de [Lección](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/v2/vistas/leccion.js:325) acertando #0, A puede declarar y terminar. Quedan cinco entradas y seis aciertos acumulados en #0, un acierto en #1 y actividad 10 en 4/4. En seis vistas de Repaso, actividad 7 desde cero y los mismos acumulados en 4/4.

**Pérdida de una vista viva.** Hacer fallar solo el primer `setItem(vistas)` en A al abrir Repaso, elegir 2 y terminar las dos preguntas en B con clics DOM. En 3/4 se perdió la elección antes de poder declarar. En el cuarto caso el temporizador registró A a tiempo. El [registro](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:150) absorbe el fallo y la [limpieza](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:3705) interpreta la ausencia como cierre. También se pierde al adelantar solamente el reloj de B 61 s en los cuatro cruces. En otra prueba, tras el alta inhibí solo las escrituras posteriores de `vistas` de la ventana nueva y esperé 31,5 s reales. La original terminó y la nueva perdió su id. Es una simulación de falta de renovación. El intento de congelar la pestaña con CDP no detuvo las renovaciones y conservó el id.

**Prueba positiva y recuperación.** Si falta el id, [declarar](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:9299) falla y [Siguiente](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:10387) muestra el error sin avanzar. Es correcto. También frena al inyectar errores en las lecturas 1–4 de `intentos` a partir de ese clic. Las dos primeras se consumen al avanzar. En los dos perfiles persisten los fallos de V23 al recuperarse.

- En Inmediata se habilitan tres opciones. Volver a elegir 2, declarar «poco» y terminar #1 muestra **«2 de 2 respondidas · 3 correctas»**. La copia contiene dos ids y actividad 10. Se vuelve a [sumar el acierto](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:10198) al repetir la elección.
- En Interactiva quedan cero opciones habilitadas, sin declaración ni Siguiente. Recargar y resolver ambas preguntas recupera la sesión. Dos esperas agotadas al buscar la opción habilitada se repitieron midiendo los controles y recuperando tras la recarga.

## 3 · P0 · El reintento crea otro id si no puede leer la prueba del rescate

Sin tarjetas ni intentos previos, en A fallar el primer `setItem(dias)` y el primer `removeItem(srs)` al acertar #0. Quedan la tarjeta, el id y la reconciliación.

- **Rescate simple.** Descargar en A o exportar en C. Repetir 2 en A y terminar #1 ya muestra dos correctas y restaura 10 en 8/8.
- **Con B intercalada.** Tras exportar en C, acertar #0 en B antes del reintento de A. Si A repite 2 y termina #1 se restauran tres aciertos y 11 en 4/4. Lo mismo al fallar solo la quinta lectura de operaciones en el reintento.
- **Seguridad entre pestañas.** Elegir 2 en ambas, provocar el doble fallo al declarar «poco» en A y fallar las lecturas 1 y 2 de `estudio.operaciones` al declarar «mucho» en B. B no aplica su declaración. Si no reintenta, la copia se bloquea mientras B tiene un pendiente vivo. Repetir «mucho» en B, repetir «poco» en A y terminar #1 en A restaura «poco» y «mucho», tres aciertos y 11. El caso sin fallo de lectura también pasa. Con la tarjeta huérfana de [V20](https://github.com/davidperezvelasco/data-school-site/tree/f0a7000), cerrar A tras el doble fallo y responder en B restaura un id, un acierto y actividad 1 desde cero en 4/4.

**Duplicación reproducida en 4/4.** Repetir el rescate con B intercalada y hacer fallar las lecturas **5 y 6** de `estudio.operaciones` en el clic de A que vuelve a elegir 2. Se restauran **12 en lugar de 11**, tres aciertos e ids en #0 y uno en #1. En invitado, `ddd888` es el original, `3a8b4a` el de B y `f91ded` el reintento. Los dos intentos de lectura de [la comprobación del id anterior](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:10089) se agotan. La última tarjeta pertenece a B y se continúa hasta crear otro intento. El lector que falla al declarar ya se trata como incierto. Falta aplicar la misma regla al reconocer un rescate.

**Si cambia la opción, 4/4.** Con el mismo rescate y B intercalada, elegir 1 en A al reintentar en vez de 2, sin inyectar errores adicionales. La sesión termina con una correcta de dos y la copia conserva las tres respuestas correctas, todas con opción 2. [La rama de rescate](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:10098) combina el id anterior con el resultado del clic nuevo. Hay que reflejar la opción que realmente se acreditó.

## 4 · P0 · Progreso ofrece una descarga que no puede restaurar

**Sin fallos de almacenamiento y sin otra sesión.** En C descargar una copia válida. Activar seguridad, elegir #0 en A y no declarar. Cerrar A. Recargar C dos veces, exportar e importar el archivo recién descargado. Repetir sustituyendo el cierre por navegar de A a Progreso o recargar dos veces A sin responder de nuevo.

En 12/12 se anuncia «Copia exportada». El JSON de `aprender.v1.intentos` contiene `{"sql-select-y-filtros#0":[]}`. La importación se detiene con **«La copia tiene datos inválidos en aprender.v1.intentos.»** o su equivalente con sufijo `.ana`. La copia inicial sí se puede importar tras el cierre. El mismo defecto se observa al cortar una respuesta sin seguridad tras la primera escritura de operaciones, antes de SRS, y dejar caducar la vista en C.

[Preparar la copia](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:3734) limpia el pendiente, pero [asigna la lista vacía](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:3709) donde [el importador](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/v2/vistas/progreso.js:247) exige entre uno y cinco intentos. Hay que retirar la propiedad al quedar vacía y validar el resultado antes de anunciar que se ha exportado. Probar también el caso de solo una respuesta abandonada.

**Órdenes con otra sesión.** Pasan cerrar A y después terminar en B, terminar en B y después cerrar A, navegar a Progreso antes del final de B con y sin cierre posterior, y salir y volver a Repaso en la misma vista. Con dos respuestas completas se recuperan dos aciertos y dos incrementos. En el cierre tardío se adelantó 61 s el reloj de C. La presencia de otro intento en la misma pregunta explica por qué los recorridos originales de V23 dan archivos válidos.

## 5 · P0 · El contador recuperado sobreescribe una importación correcta

**Restauración ordinaria sin fallos, 4/4.** Exportar en C con actividad 8, sin tarjetas ni intentos. Resolver las dos preguntas en Repaso sin seguridad. Cerrar Repaso e importar la copia inicial en C. La confirmación indica tres claves restauradas. Inmediatamente se observan 8 y ningún intento ni tarjeta. Tras dos recargas se ven **10 sin intentos ni tarjetas**. Volver a exportar e importar consolida ese 10.

[Progreso](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/v2/vistas/progreso.js:12) sustituye las claves previstas del perfil. [La importación](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/v2/vistas/progreso.js:353) deja en el registro interno `estudio.operaciones.__dias` el total anterior de 10. En el [arranque](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:16529) la [sincronización](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:327) elige el mayor contador. El problema afecta al estado del perfil después de una restauración que la interfaz ya confirmó. La sustitución debe invalidar o reconstruir el registro interno de ese perfil con la misma garantía de reversión que los datos importados. Mantener el contrato de las seis claves y comprobar el resultado tras recarga y tras otra exportación.

**Cortes del candidato.** Desde 8, capturar el segundo `setItem(estudio.operaciones)` en respuesta directa o declaración, o el primero durante el rescate tras cortar en `srs`. La prueba de actividad y el total viajan juntos. Las 12 restauraciones ya conservan 9 el día 22. Cortar tras tarjeta o día y recuperar el 23 también conserva 9 el día 22 en 8/8. Al cortar en la primera escritura de operaciones, sin tarjeta, no se suma actividad, pero se obtiene la copia inválida de §4 al caducar la vista.

**Concurrencia.** B declara «poco» en #0 y elige #1. A declara «mucho» en #0. Cortar A tras tarjeta o día y completar B antes de recuperar A, o recuperar A primero. Se obtienen 11 el 22. Si B declara el 23 quedan 10 el día 22 y 1 el 23. Pasan 16/16 restauraciones.

**Migración.** En el paquete de [V23](https://github.com/davidperezvelasco/data-school-site/tree/f3c6fe5), cortar en el segundo guardado de operaciones de #0. Hay marcas `c:` y `a:`, una tarjeta y 8 en días, sin `__dias`. El candidato [acepta la marca antigua](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:3585) y restaura **8 en vez de 9** en 4/4. En V20, sin marcas, se bloquea la exportación en 16/16, con 8 o 9 según se cortase tras tarjeta o día, incluso al día siguiente. Resolver #1 no desbloquea importación ni exportación en 8/8. Evitar la aceptación silenciosa de estados ambiguos y ofrecer una vía de resolución que conserve la historia.

## Revisión transversal

| Historial | Cobertura contrastada con los informes y la suite |
|---|---|
| V5–V6 | Cierre, salida de Interactiva, huecos, rescate, entrega diferida concurrente, cambio de modo y restauración. |
| V7–V10 | Ediciones y migración de T34, dos vistas en blanco, elección simultánea, adopción, revisión visible y alternativa sin Web Locks. |
| V11–V14 | Diálogos, reinicios, reserva caducada, lecturas fallidas, época, entregas heredadas sin id, recorte y primera copia privada. |
| V15–V18 | Prueba del intento y los efectos, diario de descarte, actividad intercalada, reversión, restauración, títulos, colas y recuperación privada. |
| V19–V23 | Pruebas adicionales de B1 y B3. En V20 §5, con margen 400, reinicio a 1 o cambio a Inmediata a 2, lecturas 3 y 4 y segunda escritura del registro fallidas, se reabre `[2,2]` y se entrega el mismo id con actividad 2 en 4/4. |

- **B1 y B3.** Pasan los recorridos ordinarios Lección ↔ Repaso, la validación de entradas inválidas y la reversión de la importación con cuota real. En §1 el crecimiento medido hasta el día es de 651 caracteres en invitado y 655 en Ana. Con uno menos se revierte B y A se recupera con 9. Con el margen medido o uno más quedan dos intentos y 10 en los cuatro cruces. En [V18](https://github.com/davidperezvelasco/data-school-site/tree/c33660e) con base 0, cortar una entrega de dos preguntas antes o después del día y añadir dos respuestas en B deja cuatro aciertos y actividad 4 en 8/8.
- **B2.** Al cambiar el selector global a Pepe desde otra pestaña, la copia normal y la de rescate con margen 600 conservan las cinco claves presentes del perfil inicial. Tras importar siguen las dos tarjetas y la actividad 2, Pepe y su preferencia 37 intactos en 4/4. Pasan las preferencias del Plan de 0,5, 1 y 1,5 horas.
- **B4, B6 y B7.** Pasan SQL → Varianza → SQL, éxito y error tardíos, CSV lento, excepción síncrona de Worker, cierre, reapertura y desmontaje de Python, foco en importación, veredicto y paginación. Avanzado coincide con 199 conceptos incluidos los expertos.
- **B5 y [D-055](F:/Proyectos/data-school/DECISIONES.md:138).** Coinciden la [ficha](F:/Proyectos/ProyectoServidor/aprender-v2/contenido/f03/sql-select-y-filtros.md:100), el [script](F:/Proyectos/ProyectoServidor/aprender-v2/.verificacion/sql-select-y-filtros--03.sql) y el [ejercicio](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/v2/vistas/leccion.js:595). Ejecuté dos veces los cinco editores en los dos perfiles, 20/20 en `listo`. Antes y después, `WHERE ciudad IS NULL ORDER BY fecha, id` devuelve Luis, fecha 2024-01-06, ids 2 y 5, importes 80 y 45,25 y ciudad nula. Se rechazan `= NULL`, desempate inverso, columna omitida, cero filas y valores inválidos de importe y fecha.
- **Rutas.** Con huecos se cuentan SQL en el tronco y Calidad de datos en Analista. Los primeros pendientes son Cómo estudiar y SQL subconsultas y CTE. El desmarcado intermedio enlaza el hueco correcto. Pasan las dos pestañas y el recorrido móvil.
- **Miniaturas.** Forcé la decodificación en seis páginas y 63 detalles por perfil. URL y ancho coinciden en los 126 pares. Hay 50 recursos, mínimo 683 px. P54, P58, P62 y P73 miden respectivamente 1029, 741, 914 y 1077 px.
- **Contenido.** 467/467 fichas de F00–F12 con las mismas rutas y bytes. El [manifiesto](F:/Proyectos/ProyectoServidor/aprender-v2/.verificacion/manifiesto.json) contiene 981 scripts distintos para 465 conceptos con sus 981 salidas documentales. En la comparación de scripts observé diferencias de terminación y dos tildes en un comentario de SQL. Sin evidencia ejecutada quedan `fuentes-y-canales` y `rutas-de-aprendizaje`. El validador cuenta 13 fases, 37 fichas en F11, 817 pares competencia-ficha, 1239 preguntas y 1499 bloques. Los 63 ZIP pasan CRC.

## Publicación comprobada en lectura

El árbol de [data-school-site@9c97258](https://github.com/davidperezvelasco/data-school-site/commit/9c97258987545b60bc27c44f2f4047621aa7aa62) coincide en los 583 blobs del directorio generado del producto, más tres ficheros propios de publicación. Obtuve HTTP 200 y blob correcto en 7/7 descargas del [sitio](https://davidperezvelasco.github.io/data-school-site/) para índice, aplicación, paquete, Lección, Progreso, inventario y service worker. Se sirven la aplicación `86777ba`, el paquete `d90b182` y Lección `9302bea`.

La compilación del ZIP coincide en 577/583. Las hojas CSS de Lección, Progreso, Rutas y Temario coinciden al normalizar los saltos de línea. Cambian también el inventario y el service worker. Verifiqué tamaños y SHA-256 de las 473 entradas de cada inventario, versiones `e76c71a962bef70cbdae` en la extracción y `e094fb973d0ea06f6f02` en publicación. El paquete contiene una vez los bytes de la aplicación en ambas compilaciones.

## Puertas ejecutadas · 17/17

| Comando | Resultado |
|---|---|
| `npm run build` | 369 figuras, 23 conjuntos, inventario resellado |
| `node generar.mjs --validar` | 467/467, contenido válido |
| `python -I F:/Proyectos/data-school/tools/cifras.py .` | 467/465 en ambos árboles y 63 ZIP |
| `npm test` | Sesión 17/17, API aislada 142/142 y 9 recursos HTTP |
| `npm run test:ola2-regresiones` | 649/649, código 0, 439 con prefijos V6–V18 |
| `npm run test:ola2` | 40/40 |
| `npm run test:v2` | 34/34 |
| `npm run test:ola1` | 23/23 |
| `npm run test:sql` | 24/24 |
| `npm run test:offline` | 100/100 en tres ejecuciones consecutivas |
| `npm run test:tipografia` | 69/69 |
| `npm run test:usabilidad` | 131/131 |
| `npm run test:interfaz` | 21/21 |
| `npm run test:estados` | 38/38 |
| `node scripts/comprobar-portada.mjs` | 48/48 |
| `node scripts/comprobar-rutas.mjs` | 131/131 |
| `node scripts/comprobar-proyectos.mjs` | 87/87 |

La [comparación offline](F:/Proyectos/ProyectoServidor/aprender-v2/scripts/probar-offline.mjs:204) excluye ahora también la clave temporal exacta `aprender.v1.vistas` en ambos lados. Conserva la comparación byte a byte de los datos personales al retirar material. Pasaron 1440 y 320 px en cada ejecución, con corte del servidor. No volvió a fallar en esta muestra. El sufijo de perfiles nombrados no está cubierto por esa exclusión.

## Avisos no bloqueantes y límites

- No cambió la suite de regresiones de Ola 2 respecto a V23. Incorporar las reproducciones anteriores con descarga e importación efectiva, incluida una copia antigua con un total menor. Comprobar el contenido después de recargar, además del mensaje de éxito.
- [Repaso](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:395) mantiene el parámetro `idProtegido` sin usar y `slice(-0)` conserva el resto cuando hay cinco fijos. Lección conserva hasta cinco completados además de los pendientes. Revisar la normalización del historial al retirar o completar pendientes y medir el crecimiento de las marcas por id.
- El build avisa de datos pendientes del titular. La correspondencia técnica de las imágenes no evalúa su idoneidad temática. No repetí todos los casos manuales de V5–V23 ni ejecuté de nuevo los 981 scripts. Usé perfiles sintéticos en Chromium, sin pruebas de otros motores, lectores de pantalla o descarga completa de Pyodide desde CDN.
- La matriz adicional comprende 436 recorridos seleccionados sin excepciones de página, incluidos los fallos funcionales descritos. Excluí las cuatro variantes de reintento de un primer guion y usé la repetición que registra los controles disponibles en ambos modos. Las sondas y los artefactos se mantuvieron fuera del producto durante la ejecución de las pruebas.

**Decisión final · NO-GO.** Para cerrar, exigir una sola aplicación o devolución por id, conservar las elecciones vivas y ofrecer una salida de reintento con el recuento correcto. Toda copia anunciada como válida debe poder restaurarse y conservar sus propios totales tras recarga. Verificar los cortes de V23 y V24, incluida la migración, sin perder las 17 puertas.
