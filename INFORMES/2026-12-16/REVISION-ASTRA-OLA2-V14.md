# Data School · Verificación independiente de Astra · Ola 2 · V14

**18 de diciembre de 2026 · NO-GO para cerrar la Ola 2 en `b61b174`.** Pasan las **17 puertas** y las **393 regresiones**. Quedan **siete bloqueantes, tres P0 y cuatro P1**. B1 sigue abierto. Con cuota real, una sola pestaña puede guardar la nueva respuesta, recargar y recibir la nota de la respuesta anterior. También confirmé la expulsión de un intento reciente y la doble entrega del borrador sin id. Esta última exige un formato que ya no crea el candidato, pero que sí escribió una versión publicada.

| Frente de [V13](REVISION-ASTRA-OLA2-V13.md) | Qué se ha corregido | Qué impide cerrar |
|---|---|---|
| 1 · Entregas parciales | Los 20 cortes sin actividad intermedia acaban con el estudio íntegro. Ya no se revierten los efectos de una confirmación persistida. | Se reinserta un intento antiguo, se duplica un examen heredado y se pueden perder o bloquear cambios tras una entrega parcial (§1–3). |
| 2 · SRS y época | La segunda lectura de SRS conserva la tarjeta. Una vista con borrador vigente sobrevive a la lectura fallida de época al montar. | Una vista en blanco con época desconocida se apropia de la generación siguiente (§4). |
| 3 · Descartes | Pasan los fallos aislados de retirada y de escritura principal. Si fallan las dos escrituras de época, se puede reintentar en los casos probados. | Una lectura final fallida permite dos avances. Si fallan retirada y marca, se recupera y califica lo descartado (§5). |
| 4 · T34 y elección sin guardar | Con el formulario montado se conserva la edición. Entregar vuelve a guardar la elección tras liberar cuota y rechaza el fallo de escritura compartida. | Salir del formulario tras guardar permite que el envío borre el texto nuevo (§6). Recargar elimina la primera elección privada (§7). |

## Preparación y alcance de las reproducciones

Repetí cada caso en **invitado y Ana**, en contextos nuevos de Chromium, sin service worker para las sondas. Origen HTTP en `127.0.0.1`, con Web Locks salvo donde indico lo contrario. En invitado dejé ausente `aprender.perfil`. En Ana usé `ana` y sufijo `.ana`. Las claves abreviadas de estudio llevan `aprender.v1.` delante. T34 usa claves globales.

En `#/repaso` partí de `progreso = {"sql-select-y-filtros":{"visto":true}}` y `pref = {"repasoDia":20,"objetivoDia":20,"modoRespuesta":"diferida"}`. Elegir 2, Siguiente pregunta, 2. Comprobar el id y las dos respuestas de `borrador`. SQL #0 y #1 designan las dos preguntas de esa ficha. Verifiqué los mapas persistidos, la sesión privada y el resultado tras recargar. Los identificadores de los ejemplos muestran sus seis últimos caracteres.

**Corte por cuota real.** Después de preparar las pestañas, buscar por bisección entre 0 y 6 000 000 el máximo `M` de caracteres ASCII que admite `localStorage.setItem("aux.relleno", "x".repeat(n))`. Dejar `M − 900` y pulsar Entregar. Comprobar antes de continuar que hay un registro pendiente con detalle [2,2], un intento y una tarjeta de #0, sin #1 ni actividad. Retirar únicamente `aux.relleno`. El margen puede variar por navegador. En estas pruebas no se interceptó ningún método de almacenamiento. Para reproducir el mismo corte de forma determinista, lanzar una excepción solo en el segundo `setItem(intentos)` desde el clic. En las sondas de fallos se delegaron los demás accesos a los métodos nativos.

## 1 · P0 · La recuperación expulsa uno de los cinco intentos más recientes

1. Antes del corte, abrir además cinco pestañas en `#/c/sql-select-y-filtros` y esperar a que estén disponibles sus cuestionarios. Así no se ejecuta otro arranque durante la recuperación.
2. Provocar el corte por cuota en Repaso y liberar el espacio. En cada lección ya abierta, pulsar en orden la primera opción de #0. Leer los cinco ids. El intento del examen ya salió del historial y la tarjeta conserva `ultimaEntrega`, un acierto y cinco fallos.
3. Recargar Repaso dos veces. El registro queda `completa`, #1 se aplica una vez y la actividad es 2. Se ha perdido el primero de los cinco ids de Lección y el intento antiguo vuelve al final.

| Perfil | Cinco ids de #0 antes de recuperar | Después de recuperar y recargar |
|---|---|---|
| Invitado | 28b140, 98dd2e, ad8a00, 1db7a0, 3cbab3 | 98dd2e, ad8a00, 1db7a0, 3cbab3, examen 2a820c |
| Ana | 4dc384, 91a3c0, 7f7de8, 25dca6, 56cee6 | 91a3c0, 7f7de8, 25dca6, 56cee6, examen 699ac0 |

**4/4 pérdidas** entre cuota real y fallo del segundo intento. En la variante real, `M` fue 5 219 926 y 5 219 960. Todos los intentos proceden de la interfaz. [Lección](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/v2/vistas/leccion.js:182) retiene los cinco últimos. [La recuperación](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:2727) confunde la ausencia de `e:<id>:<pregunta>` en esa ventana con un intento nunca aplicado. [Añadirlo y recortar](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:3343) desplaza una respuesta posterior. La [marca de la tarjeta](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:2748) sí evita sumar otro acierto en este caso.

**Cierre.** Conservar prueba de aplicación por sesión, pregunta y efecto hasta resolver el pendiente, independiente de la lista limitada. Comprobar igualdad de los cinco ids y su orden con actividad intercalada, también si se interrumpió antes de escribir la tarjeta.

## 2 · P0 · Un examen diferido heredado recibe dos ids y dos calificaciones

**Caso preparado.** Crear [2,2] en el candidato, eliminar solo la propiedad `id` del JSON compartido y cerrar la pestaña creadora. Abrir A y B en Repaso antes de entregar. En A fallar solo el segundo `setItem(intentos)`. Sin recargar A, entregar en B y recargar B dos veces. **2/2 duplicaciones**. A dejó una entrada pendiente y B añadió otra completa. En la primera recarga también se completa la de A.

**Comprobación de procedencia.** Repetí la creación de [2,2] sirviendo en la pestaña inicial el paquete con la aplicación de `2d2931a`. Verifiqué que el blob de ese paquete es idéntico al de [la publicación anterior `d4b50af`](https://github.com/davidperezvelasco/data-school-site/commit/d4b50afb460fb46030e79e8bec4849500d42d565), `284634b713397e4bada844260155aab252cecf35`. Su `sitio/app.js:2564` guarda la fecha y `sitio/app.js:7441` escribe el examen sin id. Cerré la pestaña, sin editar ninguna clave del examen. Ambas pestañas siguientes cargaron el paquete actual. Repetí el fallo inyectado y el corte real, liberando espacio antes de entregar en B.

| Origen del borrador | Corte | Resultado tras recargar en invitado y Ana |
|---|---|---|
| Actual, id quitado expresamente | Segundo intento | 2/2 dobles |
| Anterior, generado por la app | Segundo intento y cuota real | 4/4 dobles |
| Actual, id intacto | Segundo intento y cuota real | 4/4 íntegras, un único id, dos intentos y una actualización por tarjeta |

Con cuota real, los pares de ids heredados fueron **eb4ee7 / c5a651** y **63bf60 / 95eced**. Cada perfil acaba con dos entradas completas de 2/2, dos intentos por pregunta, **tres aciertos en #0 y dos en #1**, actividad 2. B cambia la marca de #0. Al recuperar A se vuelve a programar esa tarjeta. La segunda recarga conserva la corrupción.

[Al montar](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:7896) cada vista genera su propio id y considera existente el borrador. [La comparación](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:8198) acepta el id compartido vacío y [la escritura previa](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:8286) se omite. Es distinto del caso de V13 en que falla la primera reserva y aún no hay borrador. **Bloquea por compatibilidad con datos reales de la versión anterior**. Asignar y verificar una única identidad compartida bajo la reserva antes de aplicar efectos, también al migrar. Si no se puede, conservar el original y aplazar la calificación.

## 3 · P0 · Una edición aceptada tras el corte se pierde o impide reintentar

Una sola pestaña del candidato, con cuota real y sin alterar los datos de estudio. Tras el corte común y después de liberar espacio, repetir por separado.

- **Editar #1 y recargar sin pulsar Entregar de nuevo.** Seleccionar 1 en la segunda pregunta. Verificar [2,1] en `borrador` y en `sessionStorage`, con [2,2] en el registro pendiente. Recargar. **2/2** veces se borran las dos copias y se confirma [2,2] con dos aciertos. Sesiones b8f558 y e3e505. La pregunta editada ni siquiera tenía un intento cuando se guardó el cambio.
- **Editar #0 y reintentar.** Pulsar Anterior, elegir 1 y entregar. El detalle pasa a [1,2], con un acierto previsto. El intento ya escrito sigue en 2 y su tarjeta conserva el acierto. Aparece «el intento guardado no coincide con la entrega». Recargar y volver a entregar reproduce el error, sin actividad ni #1. **2/2** con cuota real, sesiones 3f2be5 y 508ed3. También **2/2** con el fallo aislado del segundo intento.

[El editor](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:8555) sigue guardando. [Al arrancar](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:14692) se completa el [detalle anterior y se limpia el borrador](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:2827). En cambio, [al reintentar](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:8123) se reemplaza el detalle antes de [contrastar el intento existente](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:2741). Impedir cambios desde que se hayan aplicado efectos o preservar la nueva revisión por separado. Ambos caminos deben resolver la misma entrega sin borrar una edición aceptada.

## 4 · P1 · Una vista antigua sin época conocida crea un examen tras el descarte

**Control de V13.** Guardar una elección, recargar, pulsar Empezar de cero, contestar [2,2] y recargar con una excepción única en el primer `getItem(repaso.epoca)` del montaje. En ambos perfiles se entrega el id vigente con 2/2 y dos intentos. El fallo se consumió durante el montaje.

**Variante en blanco.** Abrir A y B sin responder. Solo en B lanzar esa misma excepción al montar. No tocar B todavía. Completar [2,2] en A, recargar A, descartar y comprobar que la época pasó de 0 a 1. Recargar A, elegir 1 desde la antigua B y volver a cargar A. **2/2** veces B creó un examen y A recuperó su 1, ids b8682d y 6afce9. En los dos controles sin excepción B fue rechazada y no hubo borrador.

[El montaje conserva el desconocimiento](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:7932), pero [la primera escritura](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:7973) adopta la época actual, incluso si cambió desde el montaje. Con un borrador identificado se puede contrastar la identidad. Una vista en blanco no tiene esa prueba. Revalidar la vista antes de admitir elecciones si la lectura inicial falló.

## 5 · P1 · Retirada, marca y renovación todavía pueden quedar descoordinadas

Abrir [2,2], recargar para mostrar Empezar de cero e instalar los fallos en A justo antes del clic. Contar solo accesos a la clave indicada. Las recargas posteriores recuperan los métodos nativos. Cada fila dio el mismo resultado en ambos perfiles.

| Fallo | Estado observado |
|---|---|
| Solo `removeItem(borrador)` | La marca y la época 1 bloquean a la vista antigua. El borrador físico desaparece al recargar. |
| Solo `setItem(repaso.epoca)` | La alternativa avanza una vez, época compuesta `0\|1`. Vista antigua bloqueada. |
| Ambas escrituras de época | Avisa y restaura el mismo id [2,2]. Tras recargar y descartar de nuevo queda `1\|0`. B queda bloqueada. |
| **Solo la cuarta lectura de la época principal** | La escritura ya avanzó a 1. Avisa de fallo, repone [2,2] y deja la marca vacía. Tras recargar y reintentar el mismo descarte se llega a **2**. |
| **Retirada y `setItem(repaso.descartadas)`** | La interfaz se reinicia sin error. Quedan época 1 y el borrador anterior sin marca. Al recargar vuelve Empezar de cero. Entregar califica ese mismo id con 2/2 y avanza a 2. |

La cuarta lectura corresponde a [la lectura final](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:2703), después de la comprobación previa, la lectura del contador y la verificación de escritura. En otra serie abrí B con el mismo [2,2] antes del descarte. Tras esa única excepción pulsé Entregar en B. [La rama de época distinta](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:8185) retiró la copia que A acababa de restaurar, sin calificación, con época 2 en los dos perfiles.

[La limpieza](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:2987) acepta que la retirada falle si la época avanza. [Guardar la marca](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:2578) silencia el error. Por tanto, ni el éxito ni el error garantizan un estado recuperable. Registrar qué descarte está en curso y terminarlo una sola vez. Verificar que la sesión anterior no puede reaparecer antes de anunciar el reinicio.

## 6 · P1 · T34 sobrescribe un borrador guardado si se desmonta el formulario

1. Abrir `#/proyecto`. Mantener ocupado `navigator.locks.request("aprender.v1.t34", …)` mediante una promesa controlada. Enviar `analisis.md` y `original`.
2. Unos 700 ms después cambiar a `nuevo.md` y `nuevo texto sin enviar`. Pulsar Guardar borrador. Verificar `#/proyecto/guardado` y el nombre y texto nuevos en `aprender.v1.entrega-borrador`.
3. Ir a `#/temario`, esperar a que desaparezca `#form-proyecto` y liberar la reserva. El envío devuelve la página a `#/proyecto/entregado`. Leer el historial y el borrador, recargar y comprobar ambos campos.
4. Repetir sin Web Locks, haciendo que `navigator.locks` no esté disponible y dejando en `aprender.v1.bloqueo.t34` un token ajeno con caducidad a 2 400 ms. Navegar antes de que caduque.

**4/4 pérdidas** sin fallos de lectura ni escritura. La versión 1 es correctamente la original. El borrador guardado también vuelve al original con fecha de escritura posterior. Tras recargar ya no existe el texto nuevo. [El guardado explícito](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:11130) sí lo había conservado. [La lectura de campos](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:11157) vuelve a los valores del clic cuando falta el formulario y [la salida de éxito](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:11200) los escribe. Contrastar la revisión del borrador antes de sustituirlo, sin depender de que el formulario continúe montado.

**Controles.** Sin navegar, con Web Locks, repetí éxito, fallo de lectura y fallo de escritura de `aprender.v1.entregas`. En 6/6 se conservan ambos campos nuevos al recargar. Solo en éxito se crea la versión original. Sin Web Locks y sin navegar también pasan los dos envíos tras la espera.

## 7 · P1 · Recargar borra la primera elección que solo se pudo guardar en la pestaña

- **Flujo exacto de V13, corregido.** Llenar hasta `M` antes de la primera o de la segunda elección, elegir 2, comprobar el aviso y retirar el relleno. Sin recargar, Entregar funciona en 4/4 con Web Locks. Cuando solo hay una elección, aceptar la pregunta en blanco deja un intento, una tarjeta y actividad 1. Con las dos se entrega 2/2. Si falla la segunda elección y se recarga tras liberar espacio, [2,2] también sobrevive en ambos perfiles.
- **Primera elección y recarga.** Llenar antes de elegir por primera vez. Verificar que falta el borrador compartido, pero `sessionStorage["aprender.v1.sesion" + sufijo]` contiene id y [2]. El aviso dice «Sigue en esta pestaña». Retirar solo el relleno y recargar la misma pestaña, o recargar primero y retirarlo después. **4/4 pérdidas**. Se elimina la copia privada y Entregar no encuentra ninguna respuesta. No hay registro, actividad ni intención de descarte en otra pestaña.
- **Fallo de reserva sin id inicial.** Sin Web Locks, fallar la primera escritura de `bloqueo.repaso`, elegir 2, recuperar la reserva y fallar solo la siguiente escritura de `borrador` al entregar. Aceptar la pregunta pendiente. En los dos perfiles queda una copia privada y ningún intento ni registro. Pulsar Entregar otra vez sin recargar completa una sola vez el mismo id con actividad 1. La [propagación del fallo](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:2958) funciona en ese camino.

[Al leer la sesión](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:2938) se elimina la copia privada si no hay compartida. Hace falta distinguir una escritura inicial pendiente de una sesión que otra vista ya retiró. Preservar el trabajo local y comprobar la época y la identidad antes de reintentar. No restaurar indiscriminadamente sesiones obsoletas.

## Controles de recuperación y de SRS

**Cortes después de cada escritura.** En una entrega correcta capturé el contenido de `localStorage` justo después de cada mutación nativa indicada. Reproduje cada captura en un contexto nuevo sin sesión privada, abrí Inicio, entré en Repaso, entregué si seguía el borrador y recargué dos veces. Son interrupciones simuladas mediante estados observados, sin matar el proceso.

| Punto de corte | Resultado en invitado y Ana |
|---|---|
| Registro pendiente, antes de aplicar efectos | 2/2 conservan [2,2] y permiten entregar una vez. |
| Intento #0, SRS #0, intento #1, SRS #1, actividad | 10/10 completan automáticamente, sin repetir efectos. |
| Registro completo | 2/2 mantienen resultados y retiran el borrador. |
| Retirada, escritura de época, marca de descarte | 6/6 mantienen el estudio. Tras cortar justo al retirar faltan época y marca. Tras cortar justo al renovar falta la marca. Las recargas no completan esos pasos. |

En **20/20** quedan una entrada completa, un intento por pregunta, una tarjeta con un acierto por pregunta y actividad 2. La integridad del estudio en estos controles no prueba la de la limpieza. También pasaron los seis cortes reales con márgenes 900, 1050 y 1200 sin trabajo intermedio. Con 900 faltaba el segundo intento. Con 1050 y 1200 faltaba la segunda tarjeta. Liberar y recargar completó las seis entregas.

**Relectura del registro.** Al fallar la primera verificación, queda pendiente sin efectos y se puede reintentar. En la variante de V13 que fallaba después de la segunda escritura y en la tercera escritura, ninguna de esas dos operaciones se ejecutó durante el clic. [La confirmación final](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:2788) escribe directamente después de aplicar los efectos. En los dos perfiles quedaron todos los resultados. El fallo del segundo intento tampoco requiere ya un `removeItem(intentos)` de reversión.

**Segunda lectura de SRS.** Precargar #0 con tres aciertos, un fallo, tres repeticiones, intervalo 5, factor 2,5, vencimiento 2026-01-01 y días 18–20 de diciembre de 2025. Desde Entregar hacer fallar solo el segundo `getItem(srs)`. Ambas excepciones se consumieron. Después de recargar quedan **4 aciertos, 1 fallo, 4 repeticiones, intervalo 13, cuatro días y vencimiento 2026-12-31**. [Se precarga el mapa](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:2707), [se programa con esa instantánea](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:3660) y [se reintenta la lectura de comprobación](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:222). Ya no vi el reinicio de la tarjeta de V13.

## Revisión transversal

Contrasté las [correcciones declaradas](OLA-2-ASTRA-CORRECCIONES.md) con las puertas del candidato. La tabla resume las regresiones ejecutadas. Las sondas adicionales se distinguen en los apartados anteriores y en las comprobaciones de SQL, miniaturas y contenido.

| Antecedente | Controles favorables y límites |
|---|---|
| [V5](REVISION-ASTRA-OLA2-V5.md) | Seguridad y cierre ordinario conservan los cinco ids. Interactiva permite avanzar al acertar o agotar. La recuperación diferida del §1 sigue otra ruta. |
| [V6](REVISION-ASTRA-OLA2-V6.md) | Con id estable hay entrega única en ambos órdenes y simultánea. Restaurar copia previa no reabre el examen. El cambio de modo pide confirmación. El §2 cubre datos anteriores a la introducción del id. |
| [V7](REVISION-ASTRA-OLA2-V7.md) | Separación de T34 y Repaso, primera elección, borrador vacío y navegación que respeta la edición remota. |
| [V8](REVISION-ASTRA-OLA2-V8.md) | T34 atrasado, migración, primeras elecciones compatibles, última opción explícita y protección de un examen posterior. |
| [V9](REVISION-ASTRA-OLA2-V9.md) | Envíos solapados, migración cruzada, fusión inicial, aviso de cambio y rechazo de colas incompatibles. |
| [V10](REVISION-ASTRA-OLA2-V10.md) | Cambios durante el aviso, reinicio, reintento de T34, conservación del origen de migración y coordinación breve sin Web Locks. |
| [V11](REVISION-ASTRA-OLA2-V11.md) | Lección y descarte durante el diálogo, dos reinicios, registro migrado y rechazo de operaciones sin reserva. |
| [V12](REVISION-ASTRA-OLA2-V12.md) | Cuota parcial sin ediciones posteriores, primeras lecturas, reserva caducada y descartes simultáneos. [La prueba de cuota](F:/Proyectos/ProyectoServidor/aprender-v2/scripts/comprobar-ola2-regresiones.mjs:3051) ahora admite efectos pendientes y verifica la recuperación al recargar. |

- **B1.** Pasan Lección → Repaso, las escrituras ordinarias en dos pestañas y la seguridad por id. Los fallos de persistencia y coordinación detallados arriba impiden el cierre.
- **B2 y B3.** Pasan el aislamiento de Ana y Pepe en Inicio, Proyectos y Progreso, la copia limitada a progreso, SRS, preferencias, días, último e intentos, las seis excepciones de lectura de emergencia y el reintento. El historial global de T34 y el registro de Repaso no forman parte de esas copias. Pasan el rechazo de tipos, fechas y destinos inválidos, la reversión con cuota real y 200 fichas, el ciclo de reimportación y el Plan de 0,5, 1 y 1,5 horas.
- **B4, B6 y B7.** Pasan la navegación SQL → Varianza → SQL, fase con error tardío y CSV lento. Python recupera foco, permite reabrir, trata la excepción síncrona de Worker y termina trabajadores al salir. Pasan el foco de importación, veredicto y paginación, los estados y el contraste. Avanzado cuenta 199 con expertos.
- **B5 y [D-055](F:/Proyectos/data-school/DECISIONES.md:138).** Coinciden [ficha](F:/Proyectos/ProyectoServidor/aprender-v2/contenido/f03/sql-select-y-filtros.md:100) y [comprobador](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/v2/vistas/leccion.js:425). Ejecuté dos veces cada uno de los cinco editores en una página, 10/10 en estado `listo`. Antes y después, `SELECT id, cliente, importe, fecha, ciudad FROM pedidos WHERE ciudad IS NULL ORDER BY fecha, id` dio Correcto, con Luis, fecha 2024-01-06, ciudad nula, ids 2 y 5 e importes 80 y 45,25. Las regresiones rechazan `= NULL`, orden inverso, columna omitida, cero filas, importe no numérico y fecha con sufijo.
- **[Rutas](F:/Proyectos/ProyectoServidor/aprender-v2/scripts/comprobar-rutas.mjs:207).** Con huecos solo se marcan SQL en el tronco y Calidad de datos en Analista. Los siguientes son Cómo estudiar y SQL subconsultas y CTE. Pasan coherencia de botón y fila, desmarcado intermedio, dos pestañas y móvil.
- **Miniaturas.** Forcé la decodificación de las seis páginas y de los 63 detalles. Coinciden URL y ancho natural en 63/63 pares, con 50 recursos distintos y un mínimo de 683 px. P54, P58, P62 y P73 dieron 1029, 741, 914 y 1077 px.
- **Contenido y paquetes.** Las 467 fichas coinciden por ruta y bytes. El [manifiesto](F:/Proyectos/ProyectoServidor/aprender-v2/.verificacion/manifiesto.json) contiene 981 ficheros distintos para 465 conceptos. Existen los 981 scripts en ambos árboles y sus 981 salidas documentales. Comparando por líneas, solo difieren dos tildes en el comentario de `sql-select-y-filtros--03.sql`, línea 16. Sin evidencia ejecutada quedan `fuentes-y-canales` y `rutas-de-aprendizaje`. El validador cuenta 13 fases, 37 fichas en F11, 817 pares competencia-ficha, 1239 preguntas y 1499 bloques. Los 63 ZIP compilados pasan la lectura y verificación CRC de todas las entradas.

## Puertas y reproducibilidad

**17/17 con código de salida 0** sobre la extracción temporal. Node 24.19.0, Python 3.12.10, Playwright 1.64.1 y Chromium 160.0.8195.19. Extraje `git archive b61b174` con Python y UTF-8 fuera de ambos repositorios. Usé las dependencias instaladas del producto desde el directorio padre temporal. Los ficheros regenerados por las puertas quedaron fuera del árbol de trabajo.

| Comando | Resultado |
|---|---|
| `npm run build` | 369 figuras, 23 conjuntos, inventario offline resellado |
| `node generar.mjs --validar` | 467/467 |
| `python -I F:/Proyectos/data-school/tools/cifras.py .` | 467/465 en ambos árboles y 63 ZIP |
| `npm test` | Sesión, API aislada 142/142 y 9 recursos HTTP |
| `npm run test:ola2-regresiones` | 393/393, nueve más que en V13 |
| `npm run test:ola2` | 40/40 |
| `npm run test:v2` | 34/34 |
| `npm run test:ola1` | 23/23 |
| `npm run test:sql` | 24/24 |
| `npm run test:offline` | 100/100, dos perfiles y corte real del servidor |
| `npm run test:tipografia` | 69/69 |
| `npm run test:usabilidad` | 131/131 |
| `npm run test:interfaz` | 21/21 |
| `npm run test:estados` | 38/38 |
| `node scripts/comprobar-portada.mjs` | 48/48 |
| `node scripts/comprobar-rutas.mjs` | 131/131 |
| `node scripts/comprobar-proyectos.mjs` | 87/87 |

Producto `v2/ola-1` y remoto en `b61b174820fea4dcc0b8bd5ae56a51c4b876035a`, padre `c9bd503cc112265a95ba90d11a7e7249781cd3bf`. Documentación `main` en `58701310595098ee9fe1349fbd32c52b8122275b`. Revisé el diff completo de [aplicación](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js) y [regresiones](F:/Proyectos/ProyectoServidor/aprender-v2/scripts/comprobar-ola2-regresiones.mjs:3324), 559 inserciones y 159 eliminaciones. Pasan `git diff --check c9bd503..b61b174` y `git diff --check`. Producto limpio. Este informe es el único cambio documental de la revisión. Sin commit, push ni despliegue.

## Publicación comprobada

El [script de publicación](F:/Proyectos/ProyectoServidor/aprender-v2/scripts/publicar-github-pages.ps1:17) compila y sincroniza `web/`, añade tres archivos y consulta el resultado de Pages. Consulté en lectura la rama remota `main` y los checks de [`data-school-site@1098004`](https://github.com/davidperezvelasco/data-school-site/commit/10980048b1ccceba62b3346e61a4152f84ff3302). Coinciden con el commit comunicado. `build`, `report-build-status` y `deploy` terminaron en `success`.

- El blob `a67454471d317561897bfe37f22e22c214521be7` coincide en Git, extracción, `web/assets/app.js`, commit publicado y [archivo servido](https://davidperezvelasco.github.io/data-school-site/assets/app.js).
- [El índice](F:/Proyectos/ProyectoServidor/aprender-v2/web/index.html:152) carga [`assets/paquete.js`](https://davidperezvelasco.github.io/data-school-site/assets/paquete.js). Contiene una vez los bytes de la aplicación. El paquete del build limpio, el commit publicado y la descarga de Pages tienen el mismo blob `88bd888e2bce0eb66ded1c1076b3985b52f0bd3d`.
- **583/583** archivos del `web/` local del producto coinciden byte a byte con el commit publicado, que añade `.gitattributes`, `.nojekyll` y `README.md`. El build desde archivo Git coincide en **577/583**. Las cuatro hojas de estilo de Lección, Progreso, Rutas y Temario solo difieren por finales de línea mixtos en el árbol Windows. Cambian por ello el manifiesto de `datos/offline.js` y el de `arbol-servicio.js`. Los inventarios difieren solo en esas cuatro entradas y la versión. Verifiqué los 473 SHA-256 del inventario publicado contra los archivos locales idénticos al commit.

La publicación corresponde al candidato con esa salvedad de reproducibilidad. Se comprobó el contenido servido de ambos JavaScript, sin descargar el sitio completo desde la CDN.

## Avisos no bloqueantes y decisión

- La [prueba de segunda lectura](F:/Proyectos/ProyectoServidor/aprender-v2/scripts/comprobar-ola2-regresiones.mjs:3363) fija el vencimiento en 2026-12-31. Conviene fijar también el reloj o calcular la fecha esperada desde el día del ensayo.
- El build avisa de datos pendientes del titular. La concordancia técnica de las imágenes no resuelve la relación temática indirecta de P58 y P62.
- No se probaron otros motores, lectores de pantalla, la carga completa de Pyodide desde CDN ni la reejecución de los 981 scripts. Para la prueba heredada descarté una primera intercepción de `app.js` que no cambiaba el código ejecutado. Los resultados del §2 proceden del paquete verificado.

**Decisión final · NO-GO.** Para cerrar, incorporar los siete casos como regresiones en ambos perfiles. Priorizar la conservación del historial, la identidad de los borradores heredados y la coherencia entre el detalle pendiente y la edición vigente. Verificar después la recuperación del descarte, el bloqueo de vistas antiguas y la persistencia de las ediciones al navegar o recargar. Repetir las 17 puertas sobre el siguiente candidato.
