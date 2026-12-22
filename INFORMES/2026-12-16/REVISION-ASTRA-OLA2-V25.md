# Data School · Verificación independiente de Astra · Ola 2 · V25

**22 de diciembre de 2026 · NO-GO en `b349339`**

**No cerrar la Ola 2.** Pasan las 17 puertas, incluidas 649/649 regresiones y tres ejecuciones de la puerta offline. Las pruebas adicionales detectan cuatro grupos de bloqueantes en B1 y B3. Con una base de 8 y dos aciertos, Progreso permite restaurar 8, 9 u 11 según el punto de interrupción. «Siguiente» lanza una excepción en ambos modos cuando falla la comprobación del intento. Una pestaña interrumpida puede bloquear las copias indefinidamente. Una instalación que usó V24 todavía puede generar una copia que el propio portal rechaza.

| [V24](REVISION-ASTRA-OLA2-V24.md) | Resultado en V25 | Decisión |
|---|---|---|
| §1 · Reservas | El objetivo ajustado y la devolución pueden descontar la misma reserva. Un corte entre operaciones y días también deja actividad de más. | **P0 abierto** |
| §2 · Vistas y avance | Funcionan el primer reintento de alta, el reloj desplazado y la falta de renovación. Se pierde la elección si se agotan las altas. Falla el manejador de «Siguiente». | **P1 abierto** |
| §3 · Rescate | Se conserva el id y se acredita la opción original tras intercalar B, fallar las lecturas 5 y 6 y cambiar la opción. Quedan mensajes incoherentes. | **Cerrado en los casos probados** |
| §4 · Copias tras abandono | El cierre ordinario nuevo funciona. Sigue exportándose una lista vacía heredada y una vista sin baja puede impedir ambas operaciones. | **P0 abierto** |
| §5 · Importación y migración | La importación ordinaria conserva el total restaurado. Hay un corte con estado mixto y la migración V23 puede sumar dos veces. V20 queda pendiente. | **P0 abierto** |

## Alcance y método

Revisé el [diff completo](https://github.com/davidperezvelasco/muestra/compare/204ad38...b349339) entre `204ad38c7aba22ca3fb14e103978b840cfaade8c` y `b349339ed9523ae493ceac24d086d7088b9e3c7f`, HEAD de `v2/ola-1` y de su referencia local de origen. Cambian [app.js](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js) y [progreso.js](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/v2/vistas/progreso.js), +150 y −91. `git diff --check` limpio. Contrasté V5–V24 y las [correcciones declaradas](OLA-2-ASTRA-CORRECCIONES.md) en `main@a77f4e1dfc4ac2b3cd85f2e21a342578e4b05190`.

Ejecuté el build, las puertas y las sondas en una extracción temporal de `git archive`. Verifiqué los 5258 ficheros contra el árbol de Git. Coinciden 5253 directamente y los cinco PowerShell al normalizar CRLF. Usé las dependencias instaladas, Node 24.19.0, Python 3.12.10 y Playwright con Chromium 160.0.8195.19. Reutilicé sondas de V24 y añadí variantes de corte, migración, alta, rescate e importación. Contexto aislado por caso, servidor local y service worker bloqueado en las sondas adicionales. La puerta offline sí utiliza el service worker y detiene su servidor.

**Cuatro cruces** significa Inmediata e Interactiva en invitado y Ana. Para Ana, `aprender.perfil=ana` y sufijo `.ana` en las claves `aprender.v1.*`. SQL visto, `repasoDia=objetivoDia=20`. En `sql-select-y-filtros`, la opción 2 acierta #0 y #1. A y B son vistas de Repaso del mismo perfil y C es Progreso. Base 8 el 22 de diciembre salvo indicación.

Un corte lógico captura las cadenas de localStorage en la frontera indicada y las repone tras cerrar al autor. Conserva su última marca de vista, como si no se hubiera procesado la baja. En la variante **con baja**, repongo las cadenas en el autor antes de cerrarlo. Los fallos lanzan excepciones por método, clave y ordinal dentro de la acción. En migración sustituyo solo el paquete de la pestaña antigua. «Restaurado» en las pruebas de corte significa dos recargas en C, descarga, importación confirmada y dos recargas más. Distingo de ese resultado la mera lectura del estado o un bloqueo de la descarga.

## 1 · P0 · La misma reserva puede descontarse dos veces o quedar sin devolver

**Reproducción.** Abrir C y B. En A cambiar a Diferida y entregar solo #0. Cortar justo antes de escribir `dias`. En B, abierta antes del cambio de modo, acertar #0. Cortar B tras el primer guardado de **E** (`repaso.entregas`) o de **O** (`estudio.operaciones`), antes de la tarjeta. Recuperar la entrega en C. En las filas con #1 abrir Repaso, volver al modo del cruce y acertar #1. Si se indica un segundo corte, interrumpir al devolver la reserva en ese clic, reabrir y responder #1. Cada fila usa un perfil limpio.

| Corte de B y continuación | Esperado | Resultado en los cuatro cruces |
|---|---|---|
| E, con baja y sin #1 | 9 | **8** restaurado, un acierto |
| O, con baja y sin #1 | 9 | 9 restaurado, un acierto |
| E, responder #1 sin otro corte | 10 | **9** restaurado, dos aciertos |
| E, cortar tras la primera escritura de días al devolver | 10 | **8** restaurado, dos aciertos |
| E, cortar tras la primera escritura de operaciones al devolver | 10 | **9** restaurado, dos aciertos |
| O, responder #1 sin otro corte | 10 | 10 restaurado |
| O, cortar tras la primera escritura de operaciones al devolver | 10 | **11** restaurado, dos aciertos |
| O, cortar tras escribir días o tras retirar la reserva de entregas | 10 | 10 restaurado en ambos recorridos |
| E, fallar la primera lectura de entregas al elegir #1 | 10 | Se ven 10 y dos aciertos, pero queda el pendiente de B y **se bloquea la exportación** |

**Por qué varía el resultado.** Tras E, el [objetivo efectivo](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:3387) ya baja de 10 a 9 al faltar `a:<id>.reservada`. La entrega completa sigue citando la reserva. Como tampoco existe `c:<id>`, [devolverReservaGlobal](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:3528) deduce otra unidad. En la traza `0f57b33a`, al cortar tras guardar días quedan 8 en días y en `__dias`, y la reserva sigue en entregas. Al reabrir se vuelve a restar y #1 solo devuelve el total a 8.

Tras O sí hay dos marcas. En la traza `cc692af1`, [la primera escritura](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:3536) quita `a:` y deja 9 en `__dias`, mientras `dias` aún vale 10. [La fusión por máximo](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:350) conserva 10 y la presencia de `c:` sin `a:` da la devolución por hecha. #1 eleva el total a 11.

**Abandono sin baja.** Conservar la marca de B y adelantar 61 s el reloj de C. Tras E se ve 9 y tras O se ve 10, ambos con un único acierto. En los ocho casos se bloquea la copia. Véase §4.

**Otra regresión.** Cortar B más tarde, tras SRS o días. Al exportar en C hacer fallar las lecturas 1 y 2 de `intentos`. La entrega alcanza 10 y la primera exportación queda bloqueada. Tras recargar, la copia restaura **11 con dos aciertos**. [La migración](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:3602) también interpreta como antigua una reserva creada por el candidato que tiene `c:` y `a:` sin `__dias`. Sin el fallo de lectura, el control tras SRS restaura 10. Con una entrega de dos preguntas y una respuesta adicional, la recuperación ordinaria restaura 11 en 8/8. Si se fuerza el orden inverso con las mismas dos lecturas fallidas, se restauran **12 en lugar de 11** en 16/16, incluso en la variante cuya entrega se inició con el [paquete de V18](https://github.com/davidperezvelasco/data-school-site/tree/c33660e).

Para cerrar, registrar por id si el objetivo llegó a incluir la reserva y si ya se devolvió. Recuperar tanto incrementos como decrementos ante un corte entre escrituras. No dar por resuelto un pendiente que sigue sin poder leerse.

## 2 · P1 · Siguiente lanza una excepción y una vista viva puede perder su id

**Excepción en los cuatro cruces.** Con seguridad activada elegir 2 en #0 y fallar las lecturas 1–4 de `intentos` desde el primer «Siguiente». El primer clic consume 1 y 2. El segundo consume 3 y 4. Ambos lanzan `ReferenceError: modo2 is not defined` en `assets/paquete.js:21432:15`. [modo2](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:10023) es local a otra función. El [manejador de Siguiente](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:10439) lo lee antes de limpiar la respuesta, mostrar el aviso y repintar. Quedan cero opciones habilitadas y no aparece el error previsto. En la repetición instrumentada el tercer clic sí avanza con el mismo id. Tras #1 se ven dos correctas de dos y se restauran 10 y dos ids. El recuento único funciona en esta recuperación.

**Alta.** Si falla solo el primer `setItem(vistas)`, A elige, B termina las dos preguntas y A declara y avanza. Se restauran 11 y tres aciertos en 4/4. Si fallan las tres primeras escrituras, en 3/4 B retira el intento de A antes de la renovación. En el otro caso llega a tiempo el temporizador. Inhibiendo las escrituras de alta y renovación de A se pierde en 4/4. B termina con dos ids, A recibe el error al declarar y «Siguiente» vuelve a lanzar la excepción. [El alta](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:149) agota tres intentos sin comunicarlo y [la consulta](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:171) confunde la ausencia de registro con una baja confirmada.

**Controles favorables.** Desplazar solo el reloj de B 61 s conserva A en 4/4. También la conserva inhibir la renovación tras el alta durante 31,5 s reales en invitado Inmediata. Con ventana clonada y finalización de las dos vistas se restauran 12 y cuatro ids. Con cinco Lecciones consecutivas acertando #0 antes de que A declare y termine, quedan cinco entradas y seis aciertos acumulados en #0, uno en #1 y actividad 10 en 4/4. Con seis vistas de Repaso y base cero, se restauran 7 y los mismos acumulados en 4/4.

## 3 · Rescate acreditado · Corregido en la matriz de V24

Sin tarjetas ni intentos previos, hacer fallar el primer `setItem(dias)` y el primer `removeItem(srs)` al acertar #0 en A. Exportar en C para recuperar y acertar #0 en B. Repetir en A, terminar #1 y restaurar.

- Sin fallo adicional, con la quinta lectura de operaciones fallida o eligiendo 1 en vez de 2 al repetir, se restauran 11, dos ids en #0 y uno en #1. El resumen muestra dos correctas de dos.
- Al fallar las lecturas 5 y 6 de `estudio.operaciones`, [la comprobación](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:10131) frena la creación de otra respuesta. En ese punto quedan 10, dos ids en #0 y tres opciones disponibles. Al volver a elegir 2 o cambiar a 1 y terminar #1, los ocho recorridos restauran 11, tres aciertos y la opción 2 acreditada. No se repite el cuarto incremento de V24.
- Con seguridad, el doble fallo al declarar «poco» en A y los fallos 1 y 2 de operaciones al declarar «mucho» en B permiten reintentar ambas declaraciones y terminar con 11. Si B mantiene la declaración pendiente, se bloquea la copia mientras sigue viva.

## 4 · P0 · Las listas vacías heredadas siguen saliendo en copias inválidas

**Instalación limpia.** Elegir 2 sin declarar seguridad. Cerrar la vista, navegar a Progreso o recargar dos veces. C exporta e importa su propio archivo en 12/12. Se conserva la base 8. La [limpieza](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:3745) ya elimina la propiedad cuando retira el último pendiente. También se puede importar una copia anterior tras cerrar la única vista pendiente en 4/4.

**Órdenes con otra sesión.** Si A cierra antes de que B termine o se sale y vuelve a Repaso en la misma vista, se restauran dos aciertos y actividad 2 desde cero en 8/8. Navegar de A a Progreso antes del final de B sin cerrar A conserva las dos respuestas de B y restaura 10 desde 8 en 4/4.

Si B termina primero y después se cierra A sin declarar, adelantar 61 s el reloj de C y recargar dos veces. En la primera serie, 3/4 copias se restauraron con 10. En invitado Inmediata permaneció el id `ce15f249` pendiente y se bloquearon tanto la exportación como la importación de la copia previa, sin inyectar errores de almacenamiento. Repetí registrando la clave de vistas, cuatro veces con el desfase y ocho sin él. En 12/12 se retiró la vista de A y se restauraron las dos respuestas de B. El primer fallo fue intermitente y no se registró la clave de vistas en esa ejecución. No atribuyo una causa concreta a ese caso.

**Actualización desde V24, sin excepciones inyectadas.** En A cargar el [paquete de V24](https://github.com/davidperezvelasco/data-school-site/tree/9c97258). Elegir 2 con seguridad activada, navegar a Progreso y exportar. Cerrar A. En C, con el candidato y el mismo perfil, recargar dos veces, descargar e importar el archivo nuevo. En **4/4** se anuncia «Copia exportada» y después «La copia tiene datos inválidos en aprender.v1.intentos.» o el equivalente de Ana. En ambos extremos se lee `{"sql-select-y-filtros#0":[]}`. El archivo que falla lo genera V25.

La limpieza condiciona el cambio a que varíe la longitud. Una lista que ya llega vacía sobrevive. [Exportar](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/v2/vistas/progreso.js:155) vuelca las cadenas del almacén sin aplicar [las reglas de importación](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/v2/vistas/progreso.js:243). Normalizar las listas vacías heredadas y comprobar el archivo final antes de anunciar el éxito.

**Vista cerrada que permanece registrada.** Descargar una copia válida en C. Con A y B abiertas, A elige #0 sin declarar. Inyectar fallos en las dos primeras escrituras de `vistas` a partir de ese momento y cerrar A de inmediato. Se conserva su entrada con ruta `#/repaso`. Adelantar C un día, recargar dos veces y exportar. Completar en B las dos preguntas, cerrar B e intentar importar la copia anterior en C. Repetir las recargas y la exportación. Las tres operaciones quedan bloqueadas en los cuatro cruces. Se ven 10 con dos aciertos de B y el pendiente de A. También se bloquea la exportación en 4/4 si se interrumpe una respuesta sin seguridad tras el primer guardado de operaciones antes de SRS y se adelantan 61 s.

[La baja](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:161) no garantiza la retirada en caso de error. Al suprimir la caducidad basta la última ruta guardada para que esa vista se considere activa indefinidamente. Hace falta una forma de reconciliar el pendiente cuando su autor ya no existe, que proteja a la vez a las vistas vivas sin renovación del §2.

## 5 · P0 · La importación ordinaria funciona, pero un corte y la migración aún alteran el total

**Caso ordinario corregido en 4/4.** Descargar en C con 8, sin tarjetas ni intentos. Acertar ambas preguntas en Repaso sin seguridad, cerrar y restaurar la copia inicial. [La importación](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/v2/vistas/progreso.js:334) retira `estudio.operaciones` del perfil. Tras dos recargas, exportar, importar y recargar dos veces se mantienen 8 y ningún intento ni tarjeta. El contrato externo conserva las seis claves posibles. Si el primer `removeItem(estudio.operaciones)` lanza una excepción, se informa del fallo y se recuperan 10 y ambas respuestas en 4/4.

**Corte en la sustitución.** Repetir el caso anterior capturando el estado justo antes de [retirar el registro interno](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/v2/vistas/progreso.js:367), tras sustituir los datos públicos. La instantánea tiene 8, ninguna tarjeta ni intento y `__dias` antiguo con 10. Arrancar desde ella y repetir el ciclo de copia. Se restauran **10 sin respuestas en 4/4**. Con el corte justo después de retirar el registro se restauran 8 en 4/4. Es una interrupción previa a la confirmación. La reversión por excepción sí funciona en el control anterior. Para que la sustitución sea atómica ante interrupciones, el arranque debe poder reconocer y terminar o revertir la importación.

**Cortes de actividad actuales.** En respuesta directa, declaración y rescate tras tarjeta, los tres cortes de V24 en la escritura de operaciones conservan 9 el día 22 en 12/12. Recuperar el día 23 tras escribir SRS o días mantiene 9 el día 22 en 8/8. Con B intercalada, B declara en #0 y elige #1, A declara en #0 y se corta tras SRS o días. Quedan 11 tanto al completar B primero como al recuperar A primero. Si B declara el 23, quedan 10 el día 22 y 1 el 23. Se restauran los totales esperados en 16/16. Las variantes con reservas se detallan en §1.

| Migración desde base 8 con una sola respuesta | Resultado tras recuperar con V25 |
|---|---|
| [V23](https://github.com/davidperezvelasco/data-school-site/tree/f3c6fe5), segundo guardado de operaciones antes de días | 8 pasa a 9, un acierto. Correcto en 4/4. |
| V23, primer guardado de días antes de limpiar el pendiente | 9 pasa a **10**, un acierto. La copia reimportada consolida el exceso en 4/4. |
| [V20](https://github.com/davidperezvelasco/data-school-site/tree/f0a7000), tras SRS o días, recuperación el mismo día o al siguiente | Permanecen 8 o 9 respectivamente. Exportación bloqueada en 16/16. |

En V23, tanto antes como después de escribir días hay `c:` y `a:` sin `__dias`. Por ejemplo, el id `48a5e6a7` ya tenía actividad 9. [completarActividad](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:3602) suma uno en ambos estados. Distinguir las reservas actuales y la actividad heredada ya aplicada. Cuando no haya prueba suficiente, conservar los datos y ofrecer una vía de resolución. En V20, el caso distinto de tarjeta huérfana tras doble fallo, cierre y nueva respuesta en B sí restaura un id y actividad 1 desde cero en 4/4.

En los cortes de V20 tras tarjeta o día, contestar también #1 en el candidato deja dos tarjetas y el total en 9 o 10 según el corte. Siguen bloqueadas la exportación y la importación de la copia previa en 8/8.

## Contraste con V5–V24 y revisión transversal

| Historial | Qué se volvió a comprobar |
|---|---|
| V5–V6 | Cierre, salida de Interactiva, huecos, rescate, entrega diferida concurrente, cambio de modo y restauración. |
| V7–V10 | Edición y migración de T34, dos vistas en blanco, elección simultánea, adopción, revisión visible y alternativa sin Web Locks. |
| V11–V14 | Diálogos, reinicios, reserva caducada, lecturas fallidas, época, entregas heredadas sin id, recorte y primera copia privada. |
| V15–V18 | Prueba del intento y los efectos, diario de descarte, actividad intercalada, reversión, restauración, títulos, colas y recuperación privada. Con V18 desde base cero, cortar antes o después del día y completar dos respuestas adicionales en B conserva cuatro aciertos y actividad 4 en 8/8. La nueva regresión del §1 también se reproduce con una entrega iniciada en V18. |
| V19–V24 | Casos específicos de B1 y B3. En V20 §5, con margen 400, reinicio a 1 o cambio a Inmediata a 2, lecturas 3 y 4 y segunda escritura del registro fallidas, reaparece `[2,2]`. Se entrega el mismo id con actividad 2 en 4/4. |

- **B1 y B3.** Pasan los recorridos ordinarios Lección ↔ Repaso, el rechazo de entradas inválidas y la reversión de la importación con cuota real. En §1 el margen medido hasta la escritura del día fue de 651 caracteres en invitado y 655 en Ana. Con uno menos se revierte B y A se recupera con 9. Con el margen medido o uno más quedan dos intentos y 10 en los cuatro cruces. Siguen abiertos los fallos de integridad detallados arriba.
- **B2.** Tras cambiar el selector global a Pepe desde otra pestaña, la copia normal y la de rescate con margen 600 conservan las cinco claves presentes del perfil inicial. Tras importar quedan las dos tarjetas y la actividad 2. Pepe y su preferencia 37 siguen intactos en 4/4. Pasan las preferencias del Plan de 0,5, 1 y 1,5 horas.
- **B4, B6 y B7.** Pasan SQL → Varianza → SQL, éxito y error tardíos, CSV lento, excepción síncrona de Worker, cierre, reapertura y desmontaje de Python, foco en importación, veredicto y paginación. Avanzado coincide con 199 conceptos incluidos los expertos.
- **B5 y [D-055](F:/Proyectos/data-school/DECISIONES.md:138).** Coinciden la [ficha](F:/Proyectos/ProyectoServidor/aprender-v2/contenido/f03/sql-select-y-filtros.md:100), el [script](F:/Proyectos/ProyectoServidor/aprender-v2/.verificacion/sql-select-y-filtros--03.sql) y el [ejercicio](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/v2/vistas/leccion.js:595). Ejecuté dos veces los cinco editores en los dos perfiles, 20/20 en `listo`. Antes y después, `WHERE ciudad IS NULL ORDER BY fecha, id` devuelve Luis, fecha 2024-01-06, ids 2 y 5, importes 80 y 45,25 y ciudad nula. Se rechazan `= NULL`, desempate inverso, columna omitida, cero filas y valores inválidos de importe y fecha.
- **Rutas.** Con huecos se cuentan SQL en el tronco y Calidad de datos en Analista. Los primeros pendientes son Cómo estudiar y SQL subconsultas y CTE. El desmarcado intermedio enlaza el hueco correcto. Pasan las dos pestañas y el recorrido móvil.
- **Miniaturas.** Forcé la decodificación en seis páginas y 63 detalles por perfil. URL y ancho coinciden en los 126 pares. Hay 50 recursos, mínimo 683 px. P54, P58, P62 y P73 miden respectivamente 1029, 741, 914 y 1077 px.
- **Contenido.** 467/467 fichas de F00–F12 con las mismas rutas y bytes. El [manifiesto](F:/Proyectos/ProyectoServidor/aprender-v2/.verificacion/manifiesto.json) contiene 981 scripts distintos para 465 conceptos con sus 981 salidas documentales. En la comparación de scripts aparecen diferencias de terminación y dos tildes en un comentario de SQL. Sin evidencia ejecutada quedan `fuentes-y-canales` y `rutas-de-aprendizaje`. Los 63 ZIP superan la prueba de integridad.

## Publicación

Comparé el árbol de [data-school-site@d7d2d36](https://github.com/davidperezvelasco/data-school-site/tree/d7d2d365b1d5dbcdd73a82140c9deba1eb1a93ea) con la salida local del producto. Coinciden 583/583 archivos generados. El repositorio de publicación añade `.gitattributes`, `.nojekyll` y `README.md`. En [GitHub Pages](https://davidperezvelasco.github.io/data-school-site/) comprobé por HTTP la portada, [aplicación](https://davidperezvelasco.github.io/data-school-site/assets/app.js), [paquete](https://davidperezvelasco.github.io/data-school-site/assets/paquete.js), [Lección](https://davidperezvelasco.github.io/data-school-site/v2/vistas/leccion.js), [Progreso](https://davidperezvelasco.github.io/data-school-site/v2/vistas/progreso.js), inventario y service worker. Los siete responden 200 y coinciden por hash con el commit. Los cuatro scripts de interfaz tienen blobs `3307e80`, `f75d014`, `9302bea` y `75d38e2` respectivamente.

La compilación del ZIP coincide en 577/583. Las hojas CSS de Lección, Progreso, Rutas y Temario coinciden al normalizar los saltos de línea. Cambian también el inventario y el service worker. Verifiqué tamaños y SHA-256 de las 473 entradas de cada inventario, versiones `0992d19204a1b8d97e6c` en la extracción y `040958a0f8431fa6502c` en publicación. El paquete contiene una vez los bytes de la aplicación en ambas compilaciones.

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
| `npm run test:offline` | 100/100 en tres ejecuciones |
| `npm run test:tipografia` | 69/69 |
| `npm run test:usabilidad` | 131/131 |
| `npm run test:interfaz` | 21/21 |
| `npm run test:estados` | 38/38 |
| `node scripts/comprobar-portada.mjs` | 48/48 |
| `node scripts/comprobar-rutas.mjs` | 131/131 |
| `node scripts/comprobar-proyectos.mjs` | 87/87 |

## Avisos no bloqueantes y límites

- En §3, al pulsar 1 durante el rescate con B, el DOM marca correctamente 2 con `aria-pressed=true` en 4/4. Sin embargo, permanecen a la vez el aviso de guardado fallido, «Bien» y «vuelve en 2026-12-22 días». [La rama de rescate](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:10150) pasa la tarjeta completa al [formateador del plazo](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:10396). Mostrar el intervalo y retirar el aviso cuando se haya confirmado la recuperación.
- No se añadieron regresiones en este diff. Incorporar las fronteras de escritura de §§1 y 5, los errores de página de §2 y una actualización desde datos reales de V24 en §4. Mantener el recorrido de descarga, importación y recargas. [La prueba offline](F:/Proyectos/ProyectoServidor/aprender-v2/scripts/probar-offline.mjs:204) excluye la clave exacta `aprender.v1.vistas` en ambos lados del cotejo de datos personales. La exclusión no cubre sufijos de perfiles nombrados.
- [Repaso](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:396) mantiene `idProtegido` sin usar y `slice(-0)` conserva el resto cuando hay cinco fijos. Conviene comprobar el límite al retirar pendientes y medir el crecimiento de las marcas por id y de las vistas sin baja.
- El build avisa de datos pendientes del titular. La correspondencia técnica de las imágenes no evalúa su idoneidad temática. No repetí todos los casos manuales de V5–V24 ni ejecuté de nuevo los 981 scripts. Usé perfiles sintéticos en Chromium, sin pruebas de otros motores, lectores de pantalla o descarga completa de Pyodide desde CDN.
- En las sondas adicionales se repitieron dos arranques de servidor que rechazaron la primera conexión y una espera agotada en el cruce entre pestañas V20 con seguridad. Pasaron las repeticiones con espera de arranque o margen de tiempo ampliado. En ocho recorridos de «Siguiente» la espera de una opción habilitada se agotó tras la excepción del §2. Repetí registrando los controles, las lecturas consumidas y el resultado del siguiente clic. Los guiones y registros de prueba se mantuvieron fuera de los repositorios.

**Decisión final · NO-GO.** Para cerrar, exigir una sola aplicación o devolución por id ante cada corte, un reintento sin excepciones que preserve el id vivo, recuperación de vistas huérfanas y copias válidas al actualizar. La importación y la migración deben conservar el total exacto tras recargar y volver a exportar. Mantener las 17 puertas.
