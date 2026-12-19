# Data School · Verificación independiente de Astra · Ola 2 · V18

**19 de diciembre de 2026 · NO-GO para cerrar la Ola 2 en `1f92d23`.** Las **17 puertas** y las **593 comprobaciones de regresión** pasan. Encontré **nueve bloqueantes, tres P0 y seis P1**, agrupados por operación. En ambos perfiles se puede perder actividad con cuota real, sustituir el historial completo al fallar una lectura y dejar una entrega pendiente sin borrador que impide importar y exportar. Los casos concretos de V17 mejoran en los nueve frentes. Las variantes siguientes dejan abiertos B1 y su coordinación con B3.

Revisé `v2/ola-1@1f92d23dfb03ac2f43e5dcc8eb24fcb6bb1bf79e` frente a `0529612f3024edd7f2ace5504edfec6f58eda71d`, [V17](REVISION-ASTRA-OLA2-V17.md) y las [correcciones declaradas](OLA-2-ASTRA-CORRECCIONES.md) en documentación `main@4e64aa896bf4cd188b59a28c92669bbaee19fbb7`. Las referencias §1–9 de la última columna son hallazgos de V18. La clasificación incluye comportamientos anteriores que siguen presentes en el candidato.

| Frente de V17 | Resultado de la reproducción original | Qué impide cerrar en V18 |
|---|---|---|
| 1 · Prueba del intento | Corregido en Inmediata, Interactiva y Lección con cinco vistas y dos tipos de corte. | El escritor común de Repaso sigue pudiendo reemplazar el mapa antes de detectar el recorte (§1). |
| 2 · Actividad ajena | Tras liberar a 600 y 900, la base pasa a 1 y el total a 3. | Si falla anotar la base, incluso por un carácter de cuota, se absorbe actividad (§2). |
| 3 · Lecturas de Lección | Conserva los dos intentos y ambas tarjetas. Ante dos fallos aplaza. | El mismo fallo en Repaso sigue siendo destructivo (§1). |
| 4 · Cierre y reapertura | Se eliminó la tercera lectura de comprobación. Un fallo al escribir el diario permite editar y entregar [2,1]. | Fallar al verificar el diario o al reabrir deja un descarte incoherente (§3). |
| 5 · Lección parcial | Revierte con márgenes 190/260 y con fallo puntual en cualquiera de las escrituras. Se puede reintentar. | En Repaso hay escrituras partidas (§4). Lección duplica si falla su reversión (§5). El cambio de cola puede borrar el borrador (§9). |
| 6 · Rescate | A 600, una vez liberada la cuota, resuelve y restaura. Sin liberar, marca y bloquea. | El rescate acepta una respuesta inmediata o interactiva incompleta (§4). Un pendiente huérfano bloquea las copias ordinarias (§3). |
| 7 · Descarte sin nota | Con registro descartado, Entregar en la vista anterior explica el descarte sin nota. | Sin corte previo o al pulsar Anterior aún dice «Examen ya entregado» (§8). |
| 8 · Confirmación vigente | Reintenta la lectura privada y reconfirma cambios de cantidad o de opción en la compartida. | Si coexisten la compartida y una privada más nueva, confirma una respuesta y borra dos (§6). |
| 9 · Marca privada | Un fallo al verificar la marca ya escrita concluye el cambio. Fallar su escritura conserva la elección. | Si solo cabe la marca se pierde la elección y el modo sigue en Diferida (§7). |

## Reproducción común

Sondas propias con Playwright y Chromium sobre la compilación limpia por HTTP local, con service worker bloqueado y Web Locks disponibles. Cada combinación usa un contexto nuevo. A, B y C comparten origen. Las parejas de identificadores siguen el orden **invitado / Ana**. Muestro seis caracteres y contrasté los identificadores completos. Salvo indicación, repetí cada caso en ambos perfiles y recargué dos veces antes de evaluar el estado final.

- Sin `aprender.perfil` para invitado y con valor `ana` para Ana. Los nombres de clave abreviados llevan `aprender.v1.` delante y, para Ana, `.ana` al final. `sesion` es de `sessionStorage`, las demás de `localStorage`.
- Inicializar `progreso = {"sql-select-y-filtros":{"visto":true}}` y `pref = {"repasoDia":20,"objetivoDia":20,"modoRespuesta":"diferida"}`. En `#/repaso`, [2,2] significa elegir 2 en #0, Siguiente pregunta, 2 en #1 y verificar ambas elecciones en `borrador`. Las claves de pregunta son `sql-select-y-filtros#0` y `#1` del mismo concepto. Lección usa `#/c/sql-select-y-filtros` y Progreso, `#/progreso`. Actividad es la suma de `dias`.
- Para conservar B en Inmediata o Interactiva, abrirla antes que A y seleccionar ese modo. Abrir A, seleccionar Diferida y responder [2,2]. Para cinco vistas abrir B2–B5 después de cambiar B1 y antes de abrir A.
- Margen N significa hallar por bisección entre 0 y 6 000 000 el máximo M que admite `localStorage.setItem("aux.relleno","x".repeat(n))` y dejar M − N. Medir de nuevo en cada llenado. Cortar significa pulsar Entregar con ese margen, esperar al fallo, retirar solo el relleno y verificar el estado intermedio sin recargar. A 400 queda `repaso.entregas` pendiente con `a="00000"` y sin efectos. A 600 queda `10000` con el primer intento. A 900 queda `11000` con la primera tarjeta y diario. El último bit es el de actividad.
- En las inyecciones, envolver el método de `Storage.prototype` en la vista indicada justo antes de la acción. Contar desde 1 solo la clave completa y lanzar antes de llamar al original en el ordinal indicado. Delegar el resto con el receptor original. Leer el diagnóstico por propiedad sin consumir los ordinales. Para simular una interrupción, copiar todos los bytes de `localStorage` justo después de la escritura nativa indicada, restaurar esa instantánea y cerrar la vista que escribía. Estas simulaciones se distinguen de los ensayos con cuota nativa.

## 1 · P0 · Inmediata e Interactiva reemplazan los datos de un examen completo ante una sola lectura fallida

1. Preparar B en el modo elegido y A con [2,2]. Entregar en A sin corte. Verificar `completa`, los dos ids de examen, dos tarjetas con un acierto cada una y actividad 2.
2. En B fallar únicamente el primer `getItem` de la clave de la tabla al elegir 2 en #0. Repetir con un contexto nuevo por clave y modo.
3. Recargar A dos veces. El examen sigue completo. No se muestra aviso de guardado en B. Con espacio libre y un solo fallo hay **12/12 pérdidas**.

| Clave | Id de examen en Inmediata | Id en Interactiva | Persistencia tras recargar |
|---|---|---|---|
| `intentos` | 0f3ed9 / 911abb | fd5db8 / 56d29b | Solo el nuevo intento en #0. Desaparecen los dos del examen. |
| `srs` | 0e3714 / 85c6a7 | 404fa7 / 128b91 | Tres intentos pero solo #0 con un acierto. Falta #1 y el acierto previo de #0. |
| `dias` | 155ff8 / dad559 | cec98f / cbdf9f | Tres intentos y tres aciertos, actividad 1 en vez de 3. |

[El lector común](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:210) devuelve el valor por defecto ante excepción. [El historial](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:3911), [la programación](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:4248) y [el día](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:470) reconstruyen cada mapa desde ese vacío. La [protección del recorte](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:3930) no ve lo perdido. Extender la lectura comprobada a los tres mapas antes de escribir y aplazar el conjunto si alguno sigue siendo incierto.

## 2 · P0 · La base pendiente pierde un incremento aunque la respuesta inmediata se guarde entera

**Cuota real, métodos nativos.** Preparar B en Inmediata y A con [2,2]. Antes de entregar, guardar en `dias` la fecha local de hoy como única clave con valor 9. Cortar A a 600 o 900. Verificar `diasBase=9`. Volver a medir M en B, dejar el segundo margen de la tabla, contestar 2 en #0 y liberar. B guarda intento, tarjeta y actividad 10 sin aviso. El registro sigue con base 9. Al recargar A quedan tres intentos y tres aciertos nuevos, una entrega completa y **11 en vez de 12**. Con un carácter adicional queda base 10 y actividad 12.

| Corte A | Segundo margen B, invitado / Ana | Exámenes con pérdida | Control con un carácter más |
|---|---|---|---|
| 600 | 353 / 357 | f90a6d / a98af5 | 354 / 358, ambos 12 |
| 900 | 197 / 197 | 0ddcf4 / 8630d3 | 198 / 198, ambos 12 |

En estas ejecuciones el intento añadió 196 caracteres, la tarjeta 156 / 160 a 600 y cero a 900. Pasar de 9 a 10 en `dias` añadió uno. El otro carácter necesario era el del cambio de base. Si varía el tamaño del intento, medir primero el incremento conjunto de nombres y valores de `intentos`, `srs` y `dias` en un control sin relleno.

**Con actividad inicial cero.** Tras liberar a 600 o 900, fallar en B solo el primer `getItem(repaso.entregas)` o el primer `setItem` de esa clave al responder. En los ocho casos hay actividad 1 y base 0 antes de recuperar y 2 en lugar de 3 después. Ids a 600, 0248d4 / 8802ff y 276322 / eb9bd7. A 900, 3c8ed7 / b2ee3f y 921164 / 73796e. La instantánea justo después de guardar `dias` reproduce la pérdida en otros cuatro casos.

[La anotación](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:474) escribe el día y después [intenta aumentar la base](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:477). Si la lectura falla retorna y si la escritura falla [absorbe el error](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:493). El [máximo de recuperación](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:3148) confunde el incremento externo con el propio. Registrar de forma recuperable qué operación causó cada incremento o completar primero la entrega pendiente. Repetir los controles a ambos lados del cambio de dígito.

## 3 · P0 · Verificar mal el diario de descarte retira las elecciones y deja un pendiente que bloquea las copias

1. En C exportar una copia válida de Progreso antes del examen. Abrir A con [2,2] y B con Empezar de cero visible. Cortar A a 400.
2. En B dejar que se escriba `repaso.descarte` y fallar **solo la primera lectura posterior de esa misma clave**. Es el tercer `getItem(repaso.descarte)` desde Empezar de cero o el cuarto desde Inmediata aceptando el diálogo. Son claves distintas de `repaso.entregas` y `repaso.descartadas`.
3. B comunica fallo del descarte. En el cambio de modo sigue Diferida. Verificar [2,2], registro reabierto a `pendiente` y diario presente con `de="0|0"`. Recargar B dos veces. La época avanza a 1, se marca el id y desaparece el borrador. El registro sigue pendiente a cero, sin calificación ni Continuar.
4. En C importar la copia anterior y confirmar. Se bloquea por pendiente. Recargar A dos veces tampoco lo resuelve. **4/4** en reinicio ce8be3 / 3b5a7f y modo d74bff / a39fe2. En la repetición del cambio de modo completé además otro examen y probé la exportación ordinaria. El pendiente anterior siguió bloqueándola.

[El diario](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:2630) devuelve fallo si la relectura lanza después de escribir. [La retirada](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:3511) falla, [reiniciar](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:9210) o [cambiar de modo](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:15348) reabre la entrega y [el diario superviviente](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:3248) retira luego su borrador. [La recuperación](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:3203) omite entregas sin efectos y [las copias](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:3216) se detienen por cualquier pendiente.

**También falla la reversión.** Tras el corte a 400 dejar margen 1 al cambiar de modo y fallar el tercer `getItem(repaso.entregas)`. Cabe pasar a `descartada`, falla el diario por cuota y la lectura impide reabrir. Liberar y recargar elimina [2,2] pese al aviso de cancelación, f5f3a5 / 4f9d09. Sin esa excepción a margen 1 se conserva. Con espacio, fallar el primer `setItem(repaso.descarte)` y el segundo `setItem(repaso.entregas)` desde la acción también deja un registro terminal. Reconciliar diario, registro y época antes de anunciar el resultado. Si se completa el descarte, retirar también el pendiente sin efectos. Si se cancela, verificar la reapertura y retirar el diario que lo invalidaría.

## 4 · P1 · Repaso confirma respuestas parciales y el rescate permite restaurarlas

1. Abrir Repaso con `modoRespuesta` inicial `inmediata` o `interactiva`, sin datos de estudio aparte del progreso y las preferencias iniciales. Medí M de 5 220 481 / 5 220 523 y 5 220 479 / 5 220 521, respectivamente. Dejar el margen indicado, elegir 2 en #0 y liberar. Usar un contexto nuevo por prueba.
2. En los doce casos aparece el aviso genérico de almacenamiento junto con «Bien», la afirmación de que el repaso se ha programado y Siguiente pregunta. Recargar dos veces. El estado sigue partido.

| Margen real | Invitado, en ambos modos | Ana, en ambos modos |
|---|---|---|
| 190 | Sin intento, tarjeta con un acierto y actividad 1 | Sin intento, tarjeta con un acierto y actividad 0 |
| 260 | Intento, sin tarjeta ni actividad | Igual |
| 400 | Intento y tarjeta, actividad 0 | Intento, sin tarjeta, actividad 1 |

3. Repetir a 260 con C ya abierta en Progreso. Liberar y pulsar Descargar copia desde el aviso. La descarga tiene `rescate:true`, `entregaPendiente:false` y solo progreso, preferencias e intentos. Tras dos recargas, #0 se vuelve a ofrecer. Contestarla otra vez deja dos ids y solo un acierto en la tarjeta y actividad 1.
4. En C importar esa descarga y confirmar. Anuncia tres claves restauradas. Tras recargar vuelve exactamente el primer intento, sin tarjeta y con actividad cero. **4/4 rescates parciales admitidos**, decaff / 6360a9 en Inmediata y 719fc6 / 2ee3bc en Interactiva. El reemplazo de claves ausentes es el comportamiento previsto de importación. El defecto está en dejar exportar como íntegra la respuesta que quedó partida.

Con espacio, fallar solo el primer `setItem(srs)` también deja intento y actividad 1 sin tarjeta en los cuatro casos. [El escritor](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:3933) devuelve el intento aunque falle el guardado. [Programar](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:4296) continúa con el día y [la vista](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:9382) da por programada la respuesta. [El rescate](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:291) solo busca pendientes en el registro de entregas diferidas y [Progreso](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/v2/vistas/progreso.js:310) acepta el fichero sin marca de incompleto. Verificar la operación entera y conservar una prueba recuperable de cualquier escritura parcial. Mantener la compatibilidad con las copias legítimas de pocas claves.

## 5 · P1 · Si Lección no consigue revertir, reintentar duplica el intento

1. Abrir directamente Lección con el perfil inicial y sin historial. Dejar margen 260. Fallar solo el primer `removeItem(intentos)` al elegir la primera opción de #0. La cuota permite el intento y rechaza la tarjeta. La excepción afecta exclusivamente a la reversión.
2. Liberar. Lección indica «No se ha dado la pregunta por respondida» y pide reintentar. Ya existe un intento sin tarjeta. Repetir el clic y recargar dos veces. En invitado quedan **5f6cbf y ee4cef** y en Ana **545876 y 354706**. Hay dos fallos en el historial y uno en la tarjeta.
3. Con espacio, la instantánea justo después del primer `setItem(intentos)`, seguida de reapertura y respuesta, deja db047e y 7b3a59 / 2e2d35 y 49d86d. También se reproduce si fallan las lecturas segunda y tercera de `srs` y el primer borrado de `intentos`.

[Restaurar](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/v2/vistas/leccion.js:168) devuelve si pudo revertir. [La ruta del fallo](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/v2/vistas/leccion.js:285) ignora el resultado y [el reintento](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/v2/vistas/leccion.js:228) asigna un id nuevo. Distinguir la reversión confirmada de la respuesta pendiente de reconciliar. Recuperar o retirar el primer id antes de aceptar un segundo registro. El caso de cuota sin fallo de reversión sí pasa.

## 6 · P1 · El cambio de modo confirma la copia compartida aunque la pestaña tenga más respuestas

1. En A elegir 2 en #0 con espacio y avanzar a #1. Llenar a M, aquí 5 220 034 / 5 220 072, elegir 2 en #1 y liberar. Comprobar `borrador=[2]` y `sesion=[2,2]`, mismo examen y `sinCompartir:true` en la pestaña. La interfaz dice «Todo respondido».
2. Pulsar Inmediata. El único diálogo cuenta **una respuesta**. Aceptar. Se guarda Inmediata, avanza la época a 1 y se retiran ambas copias. Tras dos recargas no queda ninguna elección ni calificación, ids 6e8fb5 / 9ee3b0.
3. Repetir recargando antes de cambiar de modo. Se pierde igualmente la segunda elección, 9b0fae / 6a3afd. **4/4 con cuota real y métodos nativos.** Como control, cancelar, recargar dos veces y entregar sí recupera y califica las dos, 3c5863 / 1d8137. También se entregan las dos directamente tras liberar.

[Guardar](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:3464) deja la revisión más reciente en la pestaña. [El montaje](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:8522) la utiliza al entregar. [El selector](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:15254) solo consulta la privada cuando falta una compartida coincidente. [La segunda comprobación](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:15327) compara dos firmas de la compartida y omite la respuesta local. Reconciliar las dos copias antes de contar y volver a comprobar la revisión que se va a retirar.

## 7 · P1 · Hay espacio para la marca de descarte pero no para el cambio de modo

1. Llenar a M antes de la primera elección de A, pulsar 2 y liberar. Verificar que la única copia es privada, [2] y `sinCompartir:true`. Volver a llenar dejando **70 caracteres en invitado y 74 en Ana**. Es la longitud de la clave completa de `repaso.descartadas` más la de `JSON.stringify([id])` con UUID de 36 caracteres.
2. Pulsar Inmediata y aceptar la confirmación de una respuesta. La marca cabe. El cambio de `diferida` a `inmediata` requiere un carácter más. La vista y la preferencia siguen en **Diferida**, pero la elección ya se eliminó. Liberar y recargar dos veces. No hay Continuar ni copia activa. Ids 7df62a / 341399.
3. Sin el segundo llenado, fallar solo el primer `setItem(pref)` tras aceptar produce el mismo desenlace, 7839ba / a49349. Con margen 76 el cambio culmina para ambos perfiles. Con fallo del primer `setItem(repaso.descartadas)` sí se cancela conservando [2].

[La rama privada](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:15302) marca y retira la copia antes de [guardar la preferencia](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:15387). Se ignora el resultado de esa escritura. Coordinar ambos cambios para que el descarte condicionado al cambio de modo solo se haga definitivo cuando la preferencia pueda persistir. Comprobar también el estado después de recargar.

## 8 · P1 · Un descarte ordinario aún se titula «Examen ya entregado»

1. A tiene [2,2]. Abrir B con el mismo examen. **Sin intentar entregar antes y sin forzar errores**, en B pulsar Empezar de cero o confirmar el paso a Inmediata. En A pulsar Entregar.
2. El título es «Examen ya entregado» y el cuerpo dice que otra pestaña lo descartó o reinició. La época es 1, el id está marcado y no hay intentos, tarjetas, actividad ni resumen. **4/4** en reinicio 5c044a / 8a85ee y modo 31ff00 / 51fda3.
3. Con corte a 400, reiniciar en B y en A pulsar **Anterior** también muestra «Examen ya entregado», 557cfb / 3d88ba, pese al registro explícito `descartada`. En este escenario pulsar Entregar o cambiar una opción sí muestra «Examen descartado».

[El título](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:8676) presupone entrega salvo indicación expresa. [El cambio de época](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:8848) y [Anterior](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:9393) omiten esa indicación. **La nota ficticia de V17 está corregida**. Queda una afirmación falsa de entrega. Reservar ese título para un registro completo y distinguir descarte de pérdida de vigencia.

## 9 · P1 · Recalcular la cola elimina respuestas de un examen sin entregar

1. En A guardar [2,2] sin pulsar Entregar. En B abrir Lección y pulsar la primera opción de #0. Verificar que solo se registra el fallo de Lección y que ambas copias de A aún contienen [2,2]. No hay cuota ni excepciones.
2. Recargar A. Ahora la cola contiene solo #1. Desaparecen las dos elecciones, incluida la de #1 que sigue en la cola. Avisa «lo que hayas respondido sigue en tu historial». Solo existe el fallo de Lección en #0. #1 queda sin selección y sin intento. Se marca el id y se pasa a época 1. La segunda recarga no recupera nada, f4fd0e / 1fcbed.
3. Abrir una tercera vista de Repaso después del paso 1 también retira el borrador, 181f1d / 4ea204. Con B en Inmediata y un acierto en #0 antes de recargar A ocurre lo mismo, 443ba1 / d0645e. Como control, entregar en A antes de recargar después de Lección conserva el fallo y añade ambas respuestas del examen, 2697b8 / 41d00b. Si ya existe un registro pendiente a 400, la recarga conserva [2,2].

[La invalidación por huella](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:3819) es deliberada y anterior a este cambio. [V7](REVISION-ASTRA-OLA2-V7.md) ya documentaba el cambio de lista y su aviso. Aquí el temario, los ids y las opciones siguen intactos. Solo cambió el vencimiento de #0. [La recomposición](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:8385) compara el borrador con la lista de hoy y [la retirada](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:8431) elimina las elecciones sin que exista el historial prometido. Clasifico como bloqueante la pérdida comprobada de trabajo recuperable. Validar la cola guardada frente al contenido vigente o conservarla para revisión y solicitar confirmación antes de descartarla. Evitar trasladar respuestas a preguntas de otra revisión.

## Controles independientes de V17

- **[§1 · Recorte](F:/Proyectos/ProyectoServidor/aprender-v2/scripts/comprobar-ola2-regresiones.mjs:5315).** En cinco B de Inmediata o Interactiva, A cortada a 600 con el segundo `setItem(repaso.entregas)` fallido deja un intento de examen, `00000`, sin tarjeta ni diario. Repetí con instantánea de la primera escritura de intentos sin relleno. En ambos cortes, elegir 2 en #0 en orden en B1–B5 deja cinco ids posteriores, bit `10000`, cinco aciertos y actividad 5. Recuperar A o abrir Repaso y recargar dos veces conserva esos cinco ids en orden. Quedan seis aciertos en #0, uno en #1 y actividad 7. **8/8**. En cinco Lecciones abiertas antes de entregar, cinco fallos en #0 sobreviven con los cinco ids y se añade un acierto por pregunta, actividad de Repaso 2. **4/4**.
- **Orden de escrituras.** Al fallar el primer `setItem(repaso.entregas)` de la quinta B, los tres escritores aplazan el recorte. Al reintentar observé `10000` en el almacén al entrar en `setItem(intentos)`, **6/6**. Contrasté [la acreditación común](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:3872), [Lección](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/v2/vistas/leccion.js:240) y [la consulta de pruebas al recuperar](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:3065). La [inserción propia de la entrega diferida](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:3086) aún recorta directamente. No reproduje dos entregas diferidas distintas que expulsaran así la última prueba una de otra.
- **[§2 · Actividad](F:/Proyectos/ProyectoServidor/aprender-v2/scripts/comprobar-ola2-regresiones.mjs:5402).** Con un solo B inmediato y sin fallo en B, cortar a 600 o 900, liberar y elegir 2 deja actividad 1 y base 1. Dos recargas conservan tres intentos, tres aciertos y actividad 3, 9af5c5 / 6040ec y 3d222d / b6c465. La regresión inyecta el fallo en el segundo intento de A, sin interrumpir la actualización de la base en B.
- **[§3 · Lecturas](F:/Proyectos/ProyectoServidor/aprender-v2/scripts/comprobar-ola2-regresiones.mjs:5455) y [§5 · escrituras de Lección](F:/Proyectos/ProyectoServidor/aprender-v2/scripts/comprobar-ola2-regresiones.mjs:5610).** Abrir Lección antes de entregar [2,2] y fallar después el primer `getItem(intentos)` o `getItem(srs)` al elegir 1. Se conservan el examen completo y el fallo nuevo. Si fallan las dos primeras lecturas, la primera escritura o ambas lecturas de verificación de cualquiera de los mapas, se conservan los datos anteriores y el reintento añade un solo fallo. Sin entregar A, con M de 5 219 912 / 5 219 946 y márgenes 190 y 260, queda el borrador y ningún intento ni tarjeta antes de reintentar, tres opciones habilitadas y sin `data-respondida="1"`. El reintento guarda un intento y una tarjeta. Véanse [lectura](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/v2/vistas/leccion.js:142) y [veredicto](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/v2/vistas/leccion.js:348).
- **[§4 · Cierre](F:/Proyectos/ProyectoServidor/aprender-v2/scripts/comprobar-ola2-regresiones.mjs:5497) y [§7 · presentación](F:/Proyectos/ProyectoServidor/aprender-v2/scripts/comprobar-ola2-regresiones.mjs:5757).** A 400 con B abierta antes del corte, el tercer `getItem(repaso.entregas)` de Empezar de cero **no llegó a ejecutarse**. [El cierre](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:2960) suprimió la comprobación. El resultado sí fue coherente, con registro descartado, época 1 y sin borrador. El guion arma el fallo pero no comprueba que salte. Fallar el primer `setItem(repaso.descarte)` al cambiar de modo reabre el pendiente. B edita a [2,1], A confirma la revisión actualizada y entrega una vez con un acierto, 01cb33 / 44987c. Sin inyección, reinicio y modo seguidos de Entregar en A muestran «Examen descartado», sin nota, intentos, tarjetas ni actividad, **4/4**.
- **[§6 · Emergencia](F:/Proyectos/ProyectoServidor/aprender-v2/scripts/comprobar-ola2-regresiones.mjs:5668).** C en Progreso, A a 600. Liberar y descargar desde el aviso produce `rescate:true`, `entregaPendiente:false` y cinco claves. Restaurarlas deja dos intentos, dos tarjetas, actividad 2 y registro completo, 3a7b8f / b4fea6. Sin liberar antes de descargar se obtienen tres claves y `entregaPendiente:true`. Liberar e importar no ofrece confirmación, avisa del rescate pendiente y mantiene intacto `10000`. Recargar A completa la entrega, e14a2b / b06171.
- **[§8 · Confirmación](F:/Proyectos/ProyectoServidor/aprender-v2/scripts/comprobar-ola2-regresiones.mjs:5799).** Con la única respuesta privada creada a margen cero, la primera lectura fallida muestra el diálogo y cancelar conserva [2]. Con dos fallos se avisa y se conserva la continuación. En otro contexto, mientras A tiene abierto el aviso de una respuesta, B añade la segunda. Aceptar el primero abre otro de dos. Cancelarlo mantiene [2,2] y aceptarlo renueva una vez. Cambiar solo el valor de #0 en B también obliga a reconfirmar aunque el recuento siga en uno.
- **[§9 · Marca](F:/Proyectos/ProyectoServidor/aprender-v2/scripts/comprobar-ola2-regresiones.mjs:5884).** Al fallar la segunda lectura de `repaso.descartadas` con [2] solo en la pestaña se conserva la marca, el modo cambia y no reaparece la copia, ba632f / 03120e. Al fallar la primera escritura de la marca se conserva la continuación, 397f3d / 5dc513.

## Revisión transversal

Las series históricas se ejecutaron con los guiones del candidato. Las cifras siguientes cuentan aserciones con el prefijo de cada versión, no escenarios diferentes. Las sondas de esta revisión se ejecutaron por separado.

| Antecedente | Cobertura confirmada |
|---|---|
| [V5](REVISION-ASTRA-OLA2-V5.md) y [V6](REVISION-ASTRA-OLA2-V6.md) · 66 de V6 | Cierre sin duplicación, agotamiento, seguridad y recorte. Entrega compartida en ambos órdenes y simultánea, copia anterior y confirmación de modo. |
| [V7](REVISION-ASTRA-OLA2-V7.md) · 13 y [V8](REVISION-ASTRA-OLA2-V8.md) · 23 | T34 separado, navegación, migración, vistas en blanco, elección visible e identidad posterior. El descarte por cambio de lista tiene el límite de §9. |
| [V9](REVISION-ASTRA-OLA2-V9.md) · 18 y [V10](REVISION-ASTRA-OLA2-V10.md) · 21 | Envíos solapados, migración entre perfiles, adopción, colas incompatibles, revalidación y reserva alternativa. |
| [V11](REVISION-ASTRA-OLA2-V11.md) · 15 y [V12](REVISION-ASTRA-OLA2-V12.md) · 18 | Diálogos, reinicio, lectura de migración, cuota, descartes concurrentes, reserva caducada y entrega heredada. |
| [V13](REVISION-ASTRA-OLA2-V13.md) · 9 y [V14](REVISION-ASTRA-OLA2-V14.md) · 50 | Lecturas SRS y de época, diario, recorte, sesión sin id, congelación, T34 al desmontar y primera copia privada. |
| [V15](REVISION-ASTRA-OLA2-V15.md) · 54 y [V16](REVISION-ASTRA-OLA2-V16.md) · 48 | Pruebas embebidas, reinicio, importación y exportación con entrega pendiente, época única, T34 y traslado privado. §3 identifica otro punto de fallo. |
| [V17](REVISION-ASTRA-OLA2-V17.md) · 48 | Pasan los nueve grupos incorporados en el candidato. Los límites de lectura, cuota, reversión y confirmación se detallan arriba. |

- **B1.** Pasan el intercambio ordinario Lección–Repaso, seguridad por id, historial de cinco, fallos intermedios de Interactiva y cierre. Siguen abiertos los fallos de integridad, descarte y representación de esta revisión.
- **B2 y B3.** Cambié `aprender.perfil` a Pepe desde otra vista y guardé su preferencia. Con invitado o Ana ya fijados, las copias ordinarias de seis y dos claves y la de emergencia resuelta de cinco coinciden exactamente con las cadenas del perfil de origen. Se restauran en ese perfil y la preferencia de Pepe queda intacta. Tampoco se filtran T34 ni los diarios. Pasan la validación de claves, tipos y fechas, las seis lecturas fallidas de emergencia, la reversión de 200 fichas bajo cuota y el Plan con 0,5, 1 y 1,5 horas. B2 se mantiene. B3 sigue abierto por §§3–4.
- **B4, B6 y B7.** Pasan las respuestas tardías de SQL y CSV, SQL → Varianza → SQL, cierre y reapertura de Python, excepción de Worker, limpieza al desmontar, foco de importación y veredicto, paginación y Avanzado con 199 conceptos incluidos los expertos.
- **B5 y [D-055](F:/Proyectos/data-school/DECISIONES.md:138).** Contrasté la [ficha](F:/Proyectos/ProyectoServidor/aprender-v2/contenido/f03/sql-select-y-filtros.md:100) con el [ejercicio](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/v2/vistas/leccion.js:520). Ejecuté dos veces cada uno de los cinco editores en la misma página por perfil, 20/20 en `listo`. Antes y después, `SELECT id, cliente, importe, fecha, ciudad FROM pedidos WHERE ciudad IS NULL ORDER BY fecha, id` dio Correcto con Luis, fecha 2024-01-06, ids 2 y 5, importes 80 y 45,25 y ciudad nula. Las [negativas](F:/Proyectos/ProyectoServidor/aprender-v2/scripts/comprobar-ola2-regresiones.mjs:1379) rechazan `= NULL`, orden inverso en el empate, columna omitida, cero filas, importe no numérico y fecha con sufijo.
- **[Rutas](F:/Proyectos/ProyectoServidor/aprender-v2/scripts/comprobar-rutas.mjs:224).** La prueba con huecos marca SQL en el tronco y Calidad de datos en Analista. Los primeros pendientes son Cómo estudiar y SQL subconsultas y CTE. Al desmarcar NumPy coinciden botón y fila. La puerta incluye perfiles simultáneos y móvil.
- **Miniaturas.** Forcé la decodificación en seis páginas de catálogo y en los 63 detalles en cada perfil. URL y ancho coinciden en 63/63 pares por perfil, con 50 recursos, mínimo 683 px. P54, P58, P62 y P73 miden 1029, 741, 914 y 1077 px, respectivamente.
- **Contenido.** Comparé ruta y bytes de 467/467 fichas de F00–F12 entre archivo y producto. El [manifiesto](F:/Proyectos/ProyectoServidor/aprender-v2/.verificacion/manifiesto.json) contiene 981 scripts distintos para 465 conceptos. Existen los scripts en ambos árboles y las 981 salidas documentales. Solo difieren dos tildes en un [comentario SQL](F:/Proyectos/ProyectoServidor/aprender-v2/.verificacion/sql-select-y-filtros--03.sql:16) al comparar por líneas. Quedan sin evidencia ejecutada `fuentes-y-canales` y `rutas-de-aprendizaje`. El validador cuenta 13 fases, 37 fichas en F11, 817 pares competencia-ficha, 1239 preguntas y 1499 bloques. Los 63 ZIP pasan la verificación CRC de todas las entradas.

## Puertas y procedencia de la compilación

Ejecuté en serie las 17 puertas sobre una extracción temporal de `git archive 1f92d23` fuera de ambos repositorios, descomprimida con `tarfile` en UTF-8 y con las dependencias enlazadas desde el directorio padre temporal. Node 24.19.0, Python 3.12.10, Playwright 1.64.1 y Chromium 160.0.8195.19. **17/17 con código de salida 0**.

| Comando | Resultado |
|---|---|
| `npm run build` | 369 figuras, 23 conjuntos, inventario offline resellado |
| `node generar.mjs --validar` | 467/467, contenido válido |
| `python -I F:/Proyectos/data-school/tools/cifras.py .` | 467/465 en ambos árboles y 63 ZIP |
| `npm test` | Sesión, API aislada 142/142 y 9 recursos HTTP |
| `npm run test:ola2-regresiones` | 593/593, incluidas 48 de V17 |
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

El diff `0529612..1f92d23` cambia cuatro ficheros, 1011 inserciones y 138 eliminaciones. Revisé aplicación, Lección, Progreso y regresiones. Tanto `git diff --check 0529612..1f92d23` como `git diff --check` salieron con 0. Antes de compilar cotejé los 5258 ficheros extraídos con sus blobs. Coinciden 5253 exactamente y cinco scripts PowerShell tras normalizar los CRLF de [la regla de extracción](F:/Proyectos/ProyectoServidor/aprender-v2/.gitattributes:11). El árbol del producto quedó limpio.

| Fichero | Blob Git | Orígenes cotejados |
|---|---|---|
| [Aplicación](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js) | `66b8c0087eef8534e7452bf1dc3342b0a92707ed` | Git, árbol local, extracción, compilación, publicación y [Pages](https://davidperezvelasco.github.io/data-school-site/assets/app.js) |
| [Lección](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/v2/vistas/leccion.js) | `e03136f1e63427ea6dfebef56bb346677e010ed3` | Los mismos seis orígenes, incluido [Pages](https://davidperezvelasco.github.io/data-school-site/v2/vistas/leccion.js) |
| [Progreso](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/v2/vistas/progreso.js) | `b8a72ed943ffe740a81f56d7c759a6355515acab` | Los mismos seis orígenes, incluido [Pages](https://davidperezvelasco.github.io/data-school-site/v2/vistas/progreso.js) |
| [Regresiones](F:/Proyectos/ProyectoServidor/aprender-v2/scripts/comprobar-ola2-regresiones.mjs) | `85d67dbbaac99eadf0362ec496538d6b916845e1` | Git, árbol local y extracción ejecutada |
| [Paquete cargado por el índice](F:/Proyectos/ProyectoServidor/aprender-v2/web/index.html:152) | `33d934ae1775184699e7d17d8fac76c3dd375b8a` | Compilación, publicación y [Pages](https://davidperezvelasco.github.io/data-school-site/assets/paquete.js). Contiene exactamente una vez los bytes de la aplicación |

## Publicación comprobada en lectura

La punta remota de `main` coincidía con [data-school-site@c33660e](https://github.com/davidperezvelasco/data-school-site/commit/c33660e1185209f2eb88bf80e1ebce0373e824a0). La [ejecución de Pages](https://github.com/davidperezvelasco/data-school-site/actions/runs/50496544751) y sus trabajos `build`, `deploy` y `report-build-status` terminaron en `success` para ese SHA. Obtuve HTTP 200 y el blob publicado en **7/7** descargas, los cuatro JavaScript de la tabla, [índice](https://davidperezvelasco.github.io/data-school-site/index.html), [inventario](https://davidperezvelasco.github.io/data-school-site/datos/offline.js) y [service worker](https://davidperezvelasco.github.io/data-school-site/arbol-servicio.js).

**583/583** archivos del `web/` local coinciden con el árbol publicado, que añade `.gitattributes`, `.nojekyll` y `README.md`. La compilación limpia coincide en **577/583**. Las hojas de Lección, Progreso, Rutas y Temario coinciden al normalizar los finales de línea. Cambian también el inventario y el service worker. Verifiqué tamaño y SHA-256 de las 473 entradas de cada inventario. Solo difieren las cuatro entradas CSS y la versión, `5cbcaec42740032d58d8` en la extracción y `3eb69e6b6e8620f2b897` en la publicación. La publicación corresponde al candidato con esa salvedad de reproducibilidad.

## Avisos no bloqueantes y decisión

- El rescate incompleto se distingue en el JSON y al intentar importarlo. [La descarga](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:296) vacía el mensaje y utiliza el nombre habitual. Conviene explicar su limitación antes de que el usuario dependa de ese fichero.
- La compilación advierte de campos pendientes del titular. Las pruebas de miniaturas comprueban presentación técnica y correspondencia de archivos, sin valoración temática.
- Alcance independiente limitado a Chromium. No probé otros motores, lectores de pantalla, la carga completa de Pyodide desde CDN ni la reejecución de los 981 scripts. Los cortes por instantánea simulan el estado persistido entre escrituras. La comparación completa del despliegue fue contra el árbol publicado y siete descargas directas de Pages.

**Decisión final · NO-GO.** Priorizar las lecturas destructivas, la contabilización de actividad y la reconciliación del diario de descarte. Incorporar las variantes de §§1–9 a las regresiones de ambos perfiles y comprobar el estado tras recargar, reintentar y restaurar. Las puertas en verde acreditan los casos que cubren. Las pérdidas reproducidas impiden cerrar la Ola 2.
