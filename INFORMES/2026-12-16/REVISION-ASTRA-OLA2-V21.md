# Data School · Verificación independiente de Astra · Ola 2 · V21

**22 de diciembre de 2026 · NO-GO en `c24b4d4`.** **17/17 puertas superadas**, incluida la ejecución íntegra de 649/649 regresiones. La prueba de nube requirió una repetición. **Cuatro bloqueantes P0 y uno P1** en B1 y B3. Persisten defectos de integridad en Repaso y en las copias de Progreso. El más fácil de reproducir solo requiere dos pestañas con seguridad declarada. Una de ellas confirma una declaración cuyo intento acaba de eliminar la otra.

Revisé el [diff de producto](https://github.com/davidperezvelasco/muestra/compare/0848730...c24b4d4) entre `0848730a23d3d16fdd3eeff2e259684d2ce7efa5` y `c24b4d46a84a8212c682edd08376dedc1167d00a` en `v2/ola-1`, [V20](REVISION-ASTRA-OLA2-V20.md), los informes V5–V19 y las [correcciones declaradas](OLA-2-ASTRA-CORRECCIONES.md) en `main@cc462a9`. Solo cambian [app.js](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js) y [leccion.js](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/v2/vistas/leccion.js), 173 líneas añadidas y 44 retiradas. El último commit sobre `8a8885d` retira una comprobación de error de Siguiente en Diferida. La suite versionada es la misma que en V20.

| Frente de V20 | Resultado en V21 |
|---|---|
| §1 · Actividad | Mejora la cuota y la migración desde V18. Una sola lectura fallida o un corte entre escrituras sigue permitiendo perder actividad. |
| §2 · Copias y seguridad | Los cortes simples del candidato se reparan en el mismo día. Hay pérdida de un intento entre pestañas, pendientes sin salida y defectos al recuperar otras versiones y fechas. |
| §3 · Tarjeta sin historial | Ahora se conserva el intento al fallar la retirada de la tarjeta. El reintento directo funciona. El rescate, la seguridad y las tarjetas huérfanas de V20 aún permiten duplicar aciertos. |
| §4 · Reversión en Lección | Corregido en los casos probados, incluida la restauración de una copia válida sobre mapas dañados. |
| §6 · Siguiente (quinto bloqueante) | Corregido el avance tras reintento en ambos modos. El recuento en los casos de §3 sigue siendo incorrecto. |
| §5 · Descarte (ya corregido) | Se conserva el borrador y se puede entregar con el mismo id. |

## Método reproducible

Extracción UTF-8 de `git archive c24b4d4` fuera de ambos repositorios, dependencias locales del producto desde el directorio padre, Node 24.19.0, Python 3.12 y Chromium 160.0.8195.19 con Playwright. Servidor HTTP local, un contexto nuevo por caso, sin service worker en las sondas. La puerta offline lleva su propio servidor. Registré 292 ejecuciones de sondas, sin excepciones de página. Cuatro recorridos se repitieron con el ajuste descrito en los avisos. Contrasté efectos persistidos, ids, controles visibles, descargas y restauraciones. Las parejas de ids abreviados indican invitado / Ana.

- Usar las claves `aprender.v1.` con sufijo vacío o `.ana` y, en este segundo caso, `aprender.perfil=ana`. Iniciar `progreso={"sql-select-y-filtros":{"visto":true}}`, `pref={"repasoDia":20,"objetivoDia":20,"modoRespuesta":"diferida"}`. Variar modo, `seguridadDeclarada` y total de hoy en `dias` según el caso. Las preguntas #0 y #1 de SQL se aciertan con la opción 2. C es Progreso del mismo perfil.
- El margen N es el máximo de caracteres admitido en `aux.relleno` por bisección menos N. Liberar retira solo ese relleno. Las excepciones se provocan en `Storage.prototype` por operación, clave y ordinal dentro de la acción. Los cortes reproducen el mapa exacto de cadenas justo antes o después de una escritura, cerrando la vista autora antes de reponerlo. No representan un ensayo de durabilidad física.
- Para cambiar de versión se sirve el paquete publicado de la versión antigua únicamente en la vista indicada. El resto de pestañas y la recuperación usan el paquete compilado de `c24b4d4`.

## 1 · P0 · Se confirma una entrega y se permite exportar con un incremento perdido

Abrir B en Inmediata o Interactiva y A en Diferida, con actividad 8. En A contestar solo #0, entregar aceptando la pregunta en blanco y cortar antes de escribir `dias`. El registro queda en `v=2`, `a="111"`, base 8, objetivo 9. Reponer y contestar 2 en #0 desde B, ya abierta. Recargar C dos veces y exportar.

| Variante de B | Resultado persistido |
|---|---|
| Sin fallo o corte después de escribir el registro actualizado | Dos intentos, dos aciertos y total 10. |
| Falla el primer `setItem(repaso.entregas)` | Se revierte B. Solo queda A y total 9. |
| Falla el primer `getItem(repaso.entregas)` o el segundo `getItem(dias)` | Dos intentos y dos aciertos, **9 en vez de 10**. La entrega figura completa y la copia se exporta. |
| Corte tras escribir `srs` o tras escribir `dias`, antes de actualizar el registro | También **9 en vez de 10** con dos aciertos y exportación permitida. |

Se reproduce en los dos modos y perfiles en las cuatro variantes de pérdida, 16/16. Ejemplos con la lectura del registro en Inmediata `31c94b` / `a55442` y en Interactiva `6c45e9` / `008ee4`. [La coordinación](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:565) devuelve `error:false, op:null` si la lectura falla. [El escritor](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:9859) pone el registro después del día. [El arranque](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:16224) resuelve primero la entrega y luego el intento. [Ambos](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:3314) [caminos](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:3409) pueden atribuirse el mismo incremento.

**Cuota real y V18.** En los cuatro cruces de modo y perfil los márgenes antiguos 262 y 263 ya no admiten B. Medí de nuevo el crecimiento hasta escribir el día. A 275 se revierte B y solo queda A con actividad 9. A 276 se conservan ambos intentos y actividad 10. En la actualización desde [V18](https://github.com/davidperezvelasco/data-school-site/tree/c33660e), entregar [2,2] en A, cortar antes o después del día con base 0 y responder dos veces en B da cuatro intentos, cuatro aciertos y actividad 4 tras recuperar en 8/8. Si se impide escribir el registro al responder en B, se conservan solo los dos efectos de A.

**Para cerrar**, distinguir una lectura fallida de la ausencia de entregas y acreditar la actividad por id y fecha antes de dar por completa la operación. Verificar los dos órdenes de recuperación y cada frontera de escritura.

## 2 · P0 · Dos respuestas iguales en pestañas vivas pierden una declaración

1. Abrir A y B con seguridad activada en el mismo modo, sin cuota ni fallos. Elegir 2 en #0 en ambas antes de declarar. Hay dos ids pendientes.
2. En A pulsar la primera declaración («poco seguro»). Desaparece del historial el id de B. En B pulsar la tercera («seguro del todo»). B confirma «Anotado» y calidad 5.
3. Tras dos recargas de C quedan **un intento con la declaración de A, dos aciertos, actividad 2 y una tarjeta cuyo último id ya no existe**. Se permite exportar. 4/4. En Inmediata se conservan `7c64da` / `7b7904` y se pierden `875f92` / `f623cd`. En Interactiva desaparecen `72c91c` / `b20b1f`.

[El filtro](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:9064) considera huérfana otra elección pendiente por coincidir en opción y veredicto. Si después no encuentra el id solicitado, [la programación](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:9071) sigue adelante. Como control, al ejecutar ambas vistas con V20 se conservan ambos ids con sus declaraciones `poco` y `mucho`. También se pierde la identidad en V21 si B omite declarar y pulsa Siguiente. Para cerrar, preservar los ids de otras vistas y comprobar que el id destinatario existe antes de programar o mostrar confirmación.

## 3 · P0 · La reconciliación deja que se vuelva a puntuar la misma respuesta

Repetir la reversión de V20 §3 con el perfil vacío. Al contestar #0 hacer fallar el primer `setItem(dias)` y el primer `removeItem(srs)`. [La reversión](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:281) se detiene ahora al fallar la retirada y conserva el intento junto a la tarjeta y la marca. Se evita generar una tarjeta aislada en este recorrido.

- **Reintento directo sin seguridad.** Repetir 2 y terminar #1 da 2/2, dos ids, un acierto por tarjeta, actividad 2 y marca retirada. Se puede exportar.
- **Descargar antes de reintentar.** El [rescate](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:363) completa el día y limpia el pendiente, pero la vista sigue ofreciendo contestar #0. Repetir 2 y terminar #1 muestra 2/2 con **tres ids, tres aciertos y actividad 3**. Se permite exportar. El [reintento](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:9784) solo reconoce una operación que aún conserve el estado pendiente.
- **Seguridad activada.** Elegir 2, provocar esos fallos al declarar y volver a declarar. [El manejador](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:10050) vuelve a programar el mismo id. Incluso sin descargar, volver a declarar o pulsar Siguiente y terminar #1 deja dos ids, tres aciertos y actividad 2. La copia se exporta e importa con el exceso de aciertos en ambos modos y perfiles. Si vuelvo a impedir la escritura del día durante el rescate, la copia parcial se rechaza, pero el siguiente reintento aún duplica el acierto. Al descargar antes del reintento quedan dos ids para toda la sesión pero tres aciertos y actividad 3.

**Tarjeta aislada real heredada.** Cargar A con [V20](https://github.com/davidperezvelasco/data-school-site/tree/f0a7000) y B con V21. Provocar el doble fallo en A y cerrarla. Comprobar cero intentos, un acierto, actividad 0 y marca de reconciliación. Elegir 2 en B. Tras recargar C, exportar, importar y recargar dos veces queda **un intento, dos aciertos, actividad 1 y ninguna marca**. [La limpieza](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:296) retira la marca al no encontrar pendientes en el historial, aunque no haya reparado la tarjeta. Se reproduce en 4/4. Los nuevos ids son `ac7ab1` / `9f0a89` en Inmediata y `22ef37` / `3dfa4d` en Interactiva.

**Para cerrar**, verificar por id si ya se aplicó la tarjeta antes de programar y sincronizar la vista de respuesta con el resultado del rescate. Exigir que reintentar, omitir, descargar y volver a abrir produzcan el mismo resultado final, incluida la copia restaurada.

## 4 · P1 · Seguridad pendiente y bloqueo de copias

Con la seguridad activada, descargar primero una copia válida en C. Elegir 2 en #0 y recargar dos veces sin declarar ni avanzar. Se ofrecen de nuevo las opciones y queda un id en `pendiente-repaso`. C bloquea las dos operaciones y recomienda terminar o recargar.

- Repetir las dos respuestas en el mismo modo y terminar restaura el acceso a ambas operaciones. También pasa al dejar margen 50 después de elegir, intentar declarar o saltar la declaración y avanzar, liberar, recargar y terminar. En estas ocho variantes se rechaza correctamente el rescate parcial.
- **Cambiar a Diferida después de recargar**, contestar [2,2] y entregar. Tras dos recargas de C quedan tres ids, dos aciertos, actividad 2 y el primer id pendiente. Exportar e importar la copia anterior siguen bloqueados en 4/4. Los ids iniciales son `e7d0cd` / `361c14` y `5408f6` / `911791`. También se reproduce si se acierta #0 en Lección, se recarga Repaso y se responde la pregunta restante. Basta el uso ordinario.

[La opción de limpieza](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:3401) no se activa en las llamadas actuales. Al arrancar y al preparar copias se pide `soloCompletados`. [La limpieza al terminar](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:9112) depende de que la tarjeta apunte a un intento conocido. Al recuperar, ofrecer continuar la elección pendiente o revertirla con prueba de que pertenece a una vista abandonada. No eliminar la de una pestaña aún activa.

## 5 · P0 · Un contador sin fecha ni prueba por id no acredita una copia

Partir de 8 actividades el 22 de diciembre. Acertar #0, capturar el estado en el instante indicado, cerrar la escritora y reponer las cadenas en C. Recargar C dos veces, exportar, importar y volver a recargar. Cada fila se reproduce en ambos modos y perfiles, 4/4. Para simular la recuperación al día siguiente, adelantar solo el reloj de C 24 horas antes de recargar.

| Origen y corte | Resultado de la copia restaurada |
|---|---|
| V20 tras `srs`, recuperar con V21 el mismo día | Se conserva un acierto y el total sigue en **8 en vez de 9**. El intento antiguo no tiene `diasBase`. |
| V21 tras `srs`, recuperar el día siguiente | El 22 queda en 8 y aparece 1 el 23 sin respuesta nueva. |
| V21 tras `dias`, recuperar el día siguiente | El 22 ya tenía 9 y se añade 1 el 23. **10 en vez de 9**, con un único intento. |

[La recuperación](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:3409) lee el día de recuperación y usa cero si falta `diasBase`. Da por probado el efecto cuando el contador de ese día supera la base. Debe conservar la fecha de la respuesta, distinguir los registros antiguos ambiguos y mantener la copia como incompleta mientras no pueda confirmar el efecto.

## Controles de V20 que sí pasan

- **Cortes y copias actuales.** En Inmediata e Interactiva, invitado y Ana, con y sin seguridad, repuse el estado justo después de escribir la tarjeta y justo después de escribir el día. En 16/16 se exporta, importa y recarga con un único intento, un acierto y actividad 1. También se admite la copia válida anterior. Con el doble fallo al declarar, el rescate simple completa el día antes de descargar y se restaura con actividad 1. El problema de §3 aparece si además se reintenta en la vista original.
- **Lección.** Acertar #0, descargar la copia, contestar #1 con margen 300, con fallo del primer `setItem(srs)` o con fallo de las lecturas segunda y tercera de `srs`. En 6/6 se conservan las cadenas exactas de `intentos` y `srs` antes y después de dos recargas. [La reversión](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/v2/vistas/leccion.js:330) vuelve a usar `raw`. Al sustituir solo el historial o ambos mapas por la cadena literal `[object Object]`, [Progreso](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:3487) permite restaurar las cinco claves y recuperar los bytes iniciales en 4/4.
- **Siguiente.** Con margen 260, liberar tras el fallo y volver a elegir 2. También probé el fallo de la primera escritura de tarjeta al declarar y declaración posterior exitosa. En ambos modos y perfiles se llega a #1 y se termina el 2/2 en la misma vista con dos ids, dos aciertos y actividad 2. [El éxito limpia el error](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:9880) y [Siguiente avanza](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:10080).
- **Descarte.** Corte de Diferida a 400, reinicio con margen 1 o cambio a Inmediata con margen 2. Fallan las lecturas tercera y cuarta y la segunda escritura del registro. Tras dos recargas en cada vista se conserva la sesión y se entrega una sola vez en 4/4.

## Revisión transversal

Contrasté las familias de defectos de V5–V20 con el diff, el código actual y las comprobaciones del candidato. Las reproducciones de los defectos y las sondas adicionales son independientes de las 649 comprobaciones incluidas en el producto. Conté 66, 13, 23, 18, 21, 15, 18, 9, 50, 54, 48, 48 y 56 comprobaciones con prefijos V6 a V18, respectivamente. No repetí manualmente cada combinación de las dieciséis revisiones.

| Antecedentes | Cobertura y límites |
|---|---|
| [V5](REVISION-ASTRA-OLA2-V5.md) y [V6](REVISION-ASTRA-OLA2-V6.md) | Cierre de sesión, agotamiento, huecos, lectura de rescate, entrega diferida concurrente, restauración y confirmación de modo. §3 identifica otra vía de doble cómputo. |
| [V7](REVISION-ASTRA-OLA2-V7.md) y [V8](REVISION-ASTRA-OLA2-V8.md) | T34, migración, examen en blanco, elección mostrada, descarte e identidad de la sesión posterior. |
| [V9](REVISION-ASTRA-OLA2-V9.md) y [V10](REVISION-ASTRA-OLA2-V10.md) | Envíos solapados, migración por perfil, adopción, colas, navegación y alternativa sin Web Locks. |
| [V11](REVISION-ASTRA-OLA2-V11.md) y [V12](REVISION-ASTRA-OLA2-V12.md) | Diálogos, reinicios, lecturas del registro, entregas parciales, cuotas, descartes simultáneos y reserva caducada. |
| [V13](REVISION-ASTRA-OLA2-V13.md) y [V14](REVISION-ASTRA-OLA2-V14.md) | SRS, época, diario, recorte, sesión sin id, congelación, desmontaje de T34 y primera copia privada. |
| [V15](REVISION-ASTRA-OLA2-V15.md) y [V16](REVISION-ASTRA-OLA2-V16.md) | Pruebas de efectos, reinicios, copias durante entregas, época única, edición y traslado privado. |
| [V17](REVISION-ASTRA-OLA2-V17.md) y [V18](REVISION-ASTRA-OLA2-V18.md) | Historial recortado, lecturas, actividad, reversión, diario, copias, modo, títulos y cola. §1 persiste en situaciones de lectura incierta. |
| [V19](REVISION-ASTRA-OLA2-V19.md) y [V20](REVISION-ASTRA-OLA2-V20.md) | Reproducciones dirigidas de actividad, declaración, copias, reversión, descarte y avance. Siguen sin casos propios dentro de la suite. |

- **B1 y B3.** Pasan los recorridos ordinarios Lección ↔ Repaso, el límite de cinco intentos y la validación de versión, tipos y claves de copia, incluida la reversión bajo cuota. Siguen abiertos por los defectos descritos arriba.
- **B2.** Con el perfil inicial fijado en la página, desde otra pestaña cambié el selector a Pepe y su preferencia a 37. Al exportar normalmente y al rescatar a margen 600, las cinco cadenas corresponden al perfil inicial. Tras importar quedan dos tarjetas y actividad 2, sin cambiar el selector ni la preferencia de Pepe. 4/4. Revisé también el Plan con 0,5, 1 y 1,5 horas.
- **B4, B6 y B7.** Navegación SQL → Varianza → SQL, éxito y error tardíos, CSV lento, excepción síncrona de Worker, cierre, reapertura y desmontaje de Python, foco de importación, veredicto, paginación y nivel Avanzado con 199 conceptos incluidos los expertos.
- **B5 y [D-055](F:/Proyectos/data-school/DECISIONES.md:138).** Coinciden la [ficha](F:/Proyectos/ProyectoServidor/aprender-v2/contenido/f03/sql-select-y-filtros.md:100), el [script](F:/Proyectos/ProyectoServidor/aprender-v2/.verificacion/sql-select-y-filtros--03.sql) y el ejercicio. Cinco editores dos veces por perfil, 20/20 en `listo`. Antes y después, `SELECT id, cliente, importe, fecha, ciudad FROM pedidos WHERE ciudad IS NULL ORDER BY fecha, id` devuelve Correcto con Luis, fecha 2024-01-06, ids 2 y 5, importes 80 y 45,25 y ciudad nula. La suite rechaza, entre otras, la comparación con `= NULL`, la omisión de columna, cero filas y el desempate inverso.
- **[Rutas](F:/Proyectos/ProyectoServidor/aprender-v2/scripts/comprobar-rutas.mjs:224).** Con huecos solo se cuentan SQL en el tronco y Calidad de datos en Analista. Los primeros pendientes son Cómo estudiar y SQL subconsultas y CTE. Al desmarcar NumPy coinciden fila y botón. Pasan también los perfiles simultáneos y móvil.
- **Miniaturas.** Forcé la decodificación de seis páginas y 63 detalles en cada perfil. Coinciden los 63 pares de URL y ancho en ambos, 50 recursos, mínimo 683 px. P54, P58, P62 y P73 miden respectivamente 1029, 741, 914 y 1077 px.
- **Contenido.** 467/467 fichas de F00–F12 con las mismas rutas y bytes. El [manifiesto](F:/Proyectos/ProyectoServidor/aprender-v2/.verificacion/manifiesto.json) contiene 981 scripts distintos para 465 conceptos, presentes en ambos árboles y con 981 salidas documentales. Al comparar líneas observé dos tildes en un comentario de SQL, además de diferencias de terminación de archivo. Sin evidencia ejecutada quedan `fuentes-y-canales` y `rutas-de-aprendizaje`. El validador cuenta 13 fases, 37 fichas en F11, 817 pares competencia-ficha, 1239 preguntas y 1499 bloques. Los 63 ZIP pasan CRC.

## Procedencia y publicación en lectura

De 5258 archivos de la extracción, 5253 coinciden directamente con los blobs de Git y cinco scripts PowerShell al normalizar CRLF. El árbol de [data-school-site@29f62d0](https://github.com/davidperezvelasco/data-school-site/commit/29f62d03a9302e967c0bfcda5a332d1c78a69f99) contiene los 583 archivos de `web/` del producto y tres archivos de publicación. Obtuve HTTP 200 y el blob correcto en 7/7 descargas del [sitio](https://davidperezvelasco.github.io/data-school-site/), incluidos índice, aplicación, paquete, Lección, Progreso, inventario y service worker. Se sirven la aplicación `f383787`, el paquete `dc46a07` y Lección `86e12e1`.

La compilación aislada coincide en 577/583. Las hojas CSS de Lección, Progreso, Rutas y Temario coinciden al normalizar finales de línea. Cambian también el inventario y el service worker. Verifiqué tamaños y SHA-256 de las 473 entradas de cada inventario, versiones `fb461632d1b7b97ca691` en la extracción y `aae23d02b6fc6c47be68` en publicación. El paquete contiene una vez los bytes de la aplicación en ambas compilaciones.

## Puertas ejecutadas

| Comando | Resultado |
|---|---|
| `npm run build` | 369 figuras, 23 conjuntos, inventario resellado |
| `node generar.mjs --validar` | 467/467, contenido válido |
| `python -I F:/Proyectos/data-school/tools/cifras.py .` | 467/465 en ambos árboles y 63 ZIP |
| `npm test` | Sesión, API aislada 142/142 y 9 recursos HTTP. Código 0 al repetir. |
| `npm run test:ola2-regresiones` | 649/649, código 0 en la primera ejecución completa |
| `npm run test:ola2` | 40/40 |
| `npm run test:v2` | 34/34 |
| `npm run test:ola1` | 23/23 |
| `npm run test:sql` | 24/24 |
| `npm run test:offline` | 100/100 |
| `npm run test:tipografia` | 69/69 |
| `npm run test:usabilidad` | 131/131 |
| `npm run test:interfaz` | 21/21 |
| `npm run test:estados` | 38/38 |
| `node scripts/comprobar-portada.mjs` | 48/48 |
| `node scripts/comprobar-rutas.mjs` | 131/131 |
| `node scripts/comprobar-proyectos.mjs` | 87/87 |

**Copia privada de Ana.** La ejecución íntegra registra 649 líneas de éxito y ninguna excepción. En ambos perfiles comprueba que la copia compartida tiene una respuesta, la privada dos y el diálogo avisa de las dos. En un diagnóstico aparte, al retener 350 ms el Web Lock del perfil, la opción pulsada tras Siguiente acabó en la segunda pregunta y la copia privada contenía dos respuestas en ambos perfiles. También con espera explícita de Anterior. [El guion](F:/Proyectos/ProyectoServidor/aprender-v2/scripts/comprobar-ola2-regresiones.mjs:6313) aún espera una opción visible que puede corresponder a #0, pero [la interfaz](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:9938) deshabilita las opciones anteriores antes de guardar. Para estabilizar la prueba conviene esperar directamente la identidad de #1.

## Avisos no bloqueantes y alcance

- El primer `npm test` imprimió el éxito funcional y después abortó al cerrar con una aserción de libuv en Windows (`UV_HANDLE_CLOSING`, código 3221226505). Repetí el comando completo sin cambios y salió con 0. Dos sondas de SQL y miniaturas de invitado arrancaron antes de que su servidor aceptara conexiones. Las repetí esperando disponibilidad. En Ana con seguridad y margen 260 dos sondas esperaron Siguiente en vano. Al inspeccionar los controles confirmé que el primer intento no cabía, se revirtió sin efectos y la copia de dos claves se restauró correctamente.
- `git diff --check 0848730..c24b4d4` señala una línea vacía adicional al final de [app.js](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:16375). El build avisa de datos del titular pendientes.
- Chromium y perfiles sintéticos. No probé otros motores, lectores de pantalla ni la descarga completa de Pyodide desde CDN. Comprobé carga y correspondencia técnica de las miniaturas, sin valoración temática. Revisé el inventario de evidencias sin volver a ejecutar los 981 scripts.

**Decisión final · NO-GO.** Antes de cerrar, exigir una sola aplicación de cada efecto por id y fecha, preservar los intentos vivos entre pestañas y recuperar o revertir de forma comprobable las elecciones abandonadas. Incorporar estas secuencias a la suite con comprobaciones del estado después de recargar, exportar e importar.
