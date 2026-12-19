# Data School · Verificación independiente de Astra · Ola 2 · V17

**19 de diciembre de 2026 · NO-GO para cerrar la Ola 2 en `0529612`.** Pasan las **17 puertas** y las **545 regresiones**, incluidas las 48 nuevas. Encontré **nueve bloqueantes, cuatro P0 y cinco P1**, agrupados por operación. En invitado y Ana, con cuota real y métodos nativos, se pierde actividad, Lección puede guardar solo la tarjeta o solo el intento y la copia de emergencia permite restaurar una calificación incompleta. También se puede presentar como entregado un examen descartado. Siguen abiertos B1 y la coordinación de B3 con Repaso.

Revisé `v2/ola-1@0529612f3024edd7f2ace5504edfec6f58eda71d` frente a su padre `6df3e8e463583d788e2e5efa98c53bd688920791`, [V16](REVISION-ASTRA-OLA2-V16.md) y las [correcciones declaradas](OLA-2-ASTRA-CORRECCIONES.md) en documentación `main@fbfebe7188c28577dc5d72120cce8b3692ef2317`. Los enlaces de producto se refieren al candidato. Los apartados §1–9 son de V17. Se indica cuándo un problema pertenece a una ruta que ya existía.

| Frente de V16 | Resultado del caso original | Qué impide cerrar |
|---|---|---|
| 1 · Prueba del intento | Lección acredita antes de expulsar y conserva los cinco ids en los tres cortes. | Inmediata sigue recortando sin acreditar (§1). Lección sustituye mapas cuando falla leerlos (§3) y confirma escrituras parciales (§5). |
| 2 · Reinicio con lectura fallida | Con un fallo se resuelve antes de reiniciar. Con dos se conserva el borrador. | Una respuesta inmediata entre corte y recuperación pierde actividad (§2). |
| 3 · Pendiente sin efectos | Reiniciar y cambiar de modo cierran `00000` y desbloquean la importación. La lectura incierta ya no califica. | El cierre puede quedar aplicado a pesar del aviso de fallo y aceptar ediciones que se pierden (§4). Una vista atrasada anuncia una nota ficticia (§7). |
| 4 · Exportación parcial | La descarga ordinaria de Progreso completa la entrega o se aplaza. | El aviso de emergencia permite reimportar la captura parcial como válida (§6). |
| 5 · Confirmación y legado | Se reintenta la lectura compartida. El legado avanza una sola época y B no califica. | Se omite la confirmación al fallar la lectura privada y se descartan respuestas añadidas durante el diálogo (§8). |
| 6 · Modo cancelado | Cuota agotada o excepción al escribir la marca conservan la única elección. | Una excepción al verificar la marca todavía la invalida (§9). |
| 7 · Época privada | Con dos fallos no se califica la copia obsoleta. Si falla el traslado o la comprobación, el original se conserva. | Sin bloqueo en los casos probados de este frente. |

## Entorno y reproducción común

Sondas propias de Playwright en Chromium sobre la compilación limpia por HTTP en `127.0.0.1`, con service worker bloqueado y Web Locks disponibles. Cada combinación usa un contexto nuevo. A, B y las demás vistas comparten origen. Las parejas de ids siguen el orden **invitado / Ana**. Muestro los seis primeros caracteres y comparé ids enteros. Cada resultado se reprodujo en ambos perfiles salvo indicación expresa.

- En invitado falta `aprender.perfil`. En Ana vale `ana`. Las claves abreviadas llevan `aprender.v1.` delante y, para Ana, `.ana` al final. `sesion` y `sesion.sinverificar` pertenecen a `sessionStorage`. El resto del estado de estudio se lee de `localStorage`.
- Guardar `progreso = {"sql-select-y-filtros":{"visto":true}}` y `pref = {"repasoDia":20,"objetivoDia":20,"modoRespuesta":"diferida"}`. Abrir `#/repaso`. [2,2] significa pulsar la opción 2, Siguiente pregunta y opción 2. Comprobar las dos respuestas en `borrador`. #0 y #1 son las preguntas de SQL en ese orden. La actividad es la suma de `dias`. Lección usa `#/c/sql-select-y-filtros`.
- Para dejar margen N, buscar por bisección entre 0 y 6 000 000 el máximo M que admite `localStorage.setItem("aux.relleno","x".repeat(n))` y dejar M − N. Recalcular en cada llenado. Para cortar una entrega, pulsar Entregar, esperar el error, retirar únicamente el relleno y verificar el estado intermedio. Salvo indicación se recarga dos veces tras la operación.
- Con margen 400 observé `repaso.entregas` pendiente con `a="00000"` sin efectos. Con 600 queda `10000` con el intento de #0. Con 900 queda `11000` con su tarjeta y diario. Cada par acredita intento y tarjeta. El quinto bit acredita actividad. **Un registro a cero también puede coexistir con un intento ya escrito**, como en §1.
- Para los fallos puntuales, en la vista indicada, envolver el método de `Storage.prototype`, contar desde 1 solo la clave completa y lanzar antes de llamar al original en los ordinales especificados. El resto delega con el receptor original. Instalar antes de la acción o al iniciar la recarga señalada. Leer el diagnóstico sin consumir ordinales. La instantánea reproduce el estado tras la primera escritura nativa de `intentos` copiando entonces `localStorage`, restaurando esos mismos bytes y cerrando A con las demás vistas abiertas. Es una simulación del punto de corte, sin matar Chromium.

## 1 · P0 · Inmediata expulsa la última prueba de un intento diferido

1. Abrir B1 en Repaso, seleccionar Inmediata y abrir B2–B5 también en Repaso. Abrir A, seleccionar Diferida y responder [2,2]. Las cinco vistas anteriores siguen en Inmediata.
2. En A fallar solo el **segundo** `setItem(repaso.entregas)` desde Entregar y cortar con margen **600**. Confirmar `00000`, un intento de examen en #0, sin tarjeta ni diario.
3. En B1–B5 pulsar la opción 2 de #0 una vez por vista y en orden. Hay cinco ids inmediatos, cinco aciertos y actividad 5. El bit sigue a cero y falta `repaso.intentos.aplicados`.
4. Recargar A dos veces. Aún se ofrece continuar. Entregar y recargar dos veces más. El examen se reinserta detrás de los cinco intentos posteriores y desplaza al primero.

| Perfil | Antes del reintento | Después |
|---|---|---|
| Invitado | 14bf62, ef1caf, 274879, 2da55a, af6dc0 | ef1caf, 274879, 2da55a, af6dc0, examen f607b9 |
| Ana | 36ad07, 22458f, 7667f2, af846a, 723640 | 22458f, 7667f2, af846a, 723640, examen e8a891 |

Repetí el paso 2 con la instantánea sin relleno y abrí otra vista de Repaso después del paso 3. Los exámenes 81a83f / 29b43a expulsaron efc519 / c60c0f. **4/4 pérdidas**. En los cuatro casos quedan seis aciertos en #0, uno en #1 y actividad 5 en vez de 7.

La [protección de Lección](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/v2/vistas/leccion.js:199) no alcanza a [la llamada de Inmediata](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:9215). [El recorte compartido con Interactiva](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:3819) sigue limitándose a cinco sin trasladar la prueba. Al faltar todos los testigos, [la recuperación vuelve a insertar](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:3010). Proteger el recorte en todos los escritores y aplazarlo si no se puede acreditar. En este apartado probé Inmediata.

## 2 · P0 · La recuperación absorbe actividad de otra vista

1. Repetir la preparación de §1 solo con B1 y A. Cortar A con margen **600** o **900**, sin inyectar excepciones. En estas ejecuciones M fue 5 219 952 / 5 219 990.
2. Tras liberar, responder 2 a #0 en B1. Verificar que se registra la respuesta y `dias` suma 1. Recargar A dos veces, sin pulsar Entregar otra vez.
3. Hay **tres intentos y tres aciertos, pero actividad 2 en vez de 3**. Con 600 los exámenes son 460fac / df5f01 y con 900 son 5f68ce / 0c7741. **4/4 con cuota real**. Sin corte, con las mismas vistas y orden, queda actividad 3 en ambos perfiles.

[Inmediata incrementa el día](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:449) mientras la entrega conserva [la base anterior](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:8643). El [máximo entre actividad actual y base más respuestas](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:3086) absorbe ese incremento. Coordinar también los escritores inmediatos o identificar qué incremento concreto se ha aplicado. Verificar que el reintento conserva actividad ajena y sigue siendo idempotente.

## 3 · P0 · Lección reemplaza el historial o las tarjetas ante una lectura fallida

1. Crear [2,2] y abrir una Lección en otra pestaña antes de entregar. Completar en A sin corte. Verificar un intento y una tarjeta con un acierto en cada pregunta, actividad 2 y registro completo.
2. En Lección fallar solo el primer `getItem(intentos)` desde el clic en la primera opción de #0. Se presenta la corrección normal. Tras dos recargas **desaparecen los dos intentos del examen**, incluso el de #1. Solo queda el nuevo fallo 4247f0 / aa8a8b. Los exámenes da5b31 / 3d0011 siguen completos.
3. Repetir fallando en su lugar el primer `getItem(srs)`. En d0e859 / e6655f sobreviven los tres intentos pero solo hay una tarjeta, #0 con cero aciertos y un fallo. La de #1 desaparece. **4/4 pérdidas con un único error de lectura y espacio disponible**.

En la variante de V16 con segundo `setItem(repaso.entregas)` fallido y quinta Lección a margen 5, fallar esa lectura de intentos en el quinto clic deja únicamente 043d58 / 510d59 y el examen 635a40 / 6d109d aún pendiente a cero. Si falla la lectura de SRS, la recuperación conserva los ids pero deja un solo fallo en vez de cinco en #0, exámenes 75b6b8 / 99f133.

[El lector de Lección](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/v2/vistas/leccion.js:72) devuelve el mismo objeto vacío para ausencia y excepción. [El historial](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/v2/vistas/leccion.js:183) y [las tarjetas](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/v2/vistas/leccion.js:143) se reconstruyen a partir de ese vacío. La comprobación de expulsiones ni siquiera ve los ids anteriores. Reintentar y verificar ambos mapas antes de escribir. Si siguen siendo inciertos, conservar el estado y ofrecer reintento.

## 4 · P0 · El cierre fallido admite una edición que luego destruye

1. Crear [2,2] en A, abrir B con Empezar de cero visible y cortar A a **400**. Comprobar `00000` sin intento, SRS ni actividad.
2. En B fallar el **tercer** `getItem(repaso.entregas)` desde Empezar de cero. Es la comprobación posterior a escribir `descartada`. Aparece «No se ha podido descartar la sesión de forma segura. Inténtalo de nuevo». Sigue el borrador [2,2], sin renovación de época, aunque el registro ya es terminal.
3. En B cambiar #1 a la opción 1. Verificar [2,1] tanto en el borrador compartido como en la copia de B. Pulsar Entregar en A y recargar. Desaparece la edición y no existe ninguna calificación. Ids 793efb / 0f1a1c.
4. Repetir sustituyendo el paso 2 por cambiar a Inmediata, aceptar y fallar el primer `setItem(repaso.descarte)`. El aviso asegura que no se ha cambiado el modo. Diferida acepta y guarda [2,1] y después lo pierde igualmente, ids 48a258 / 569b3f. **4/4 ediciones perdidas**. También basta recargar B tras el aviso para retirar el borrador original, sin intervenir desde A.

[El cierre](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:2905) hace terminal el registro antes de que [el reinicio](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:9070) o [el cambio de modo](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:15168) completen la retirada. [El análisis](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:2833) trata todo estado distinto de pendiente como ausencia y [guardar](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:8474) permite editar. [El montaje](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:8306) y [Entregar](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:8695) retiran después el borrador. Reconciliar el resultado de la escritura con el diario antes de anunciar el desenlace. Si el descarte ya se comprometió, cerrar la edición en todas las vistas. Si se cancela, mantener un borrador realmente reintentable.

## 5 · P1 · Con cuota real Lección da por respondida una pregunta guardada a medias

1. Preparar [2,2] en A, abrir Lección y dejar el examen sin entregar. En Lección medir M (5 219 912 / 5 219 946) y dejar margen **190**. Pulsar la primera opción de #0 y liberar. En ambos perfiles se crea la tarjeta con un fallo, sin intento.
2. En un contexto nuevo repetir con margen **260**. En ambos perfiles se guarda el intento 6e55ee / 2a8af4, sin tarjeta. Verificar el estado inmediatamente y tras dos recargas de A.
3. **4/4 escrituras partidas sin excepciones inyectadas.** En todos los casos aparece «Respuesta incorrecta. Revisa la explicación.», `data-respondida="1"` y cero opciones habilitadas de tres. Tras un examen completo, fallar solo el primer `setItem(intentos)` o `setItem(srs)` al responder en Lección reproduce las dos mitades.

[El escritor local](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/v2/vistas/leccion.js:79) absorbe excepciones. [Registrar el intento](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/v2/vistas/leccion.js:238) sigue hasta [programar y devolver éxito](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/v2/vistas/leccion.js:249) aunque falle una de las escrituras. Además, si falta el bit del examen y falla leer o actualizar `repaso.entregas` en la quinta Lección, se preservan los datos anteriores pero [los botones ya se deshabilitaron](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/v2/vistas/leccion.js:287) antes de pedir [«Inténtalo de nuevo»](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/v2/vistas/leccion.js:304). En el fallo de lectura de la prueba constaté 0/3 disponibles con espacio. Verificar ambas escrituras, conservar o revertir la operación incompleta y permitir reintentar sin duplicar la parte ya aplicada.

## 6 · P1 · La copia de emergencia restaura media calificación

1. Abrir C en `#/progreso` antes de entregar. En A preparar [2,2] y cortar a **600**. Liberar el relleno sin recargar. En A, desde el aviso «No se ha podido guardar», pulsar **Descargar copia** (`#bajar-copia`).
2. La descarga de versión 1 contiene progreso, preferencias e intentos. El único intento pertenece a #0 del examen aún pendiente. En C importar esa descarga real y confirmar. Se anuncian tres claves restauradas.
3. Recargar A dos veces. El registro queda **completo con dos aciertos**, pero hay **un solo intento, cero tarjetas y actividad cero**. No queda borrador ni pendiente. Ids 8b9159 / 0af585. **2/2 con cuota real**. Contrasté las seis claves y sus ausencias contra el fichero. Con margen 900 no apareció este enlace en mis dos pruebas.

[La descarga de emergencia](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:257) sigue leyendo directamente las seis claves. [Progreso protege su botón ordinario](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/v2/vistas/progreso.js:155), pero al [preparar la importación](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/v2/vistas/progreso.js:338) termina la entrega y después [reemplaza los datos](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/v2/vistas/progreso.js:349) por la captura anterior incompleta. El aislamiento del perfil funciona. Preservar el rescate cuando no se pueda guardar, comprobar primero si la entrega puede resolverse y distinguir expresamente un rescate incompleto de una copia lista para restaurar. Mantener la compatibilidad con los perfiles que legítimamente solo tienen parte de las seis claves.

## 7 · P1 · Un examen descartado aparece como entregado con nota

1. Preparar A y B como en §4. Cortar A a **400**. En B pulsar Empezar de cero, esta vez sin inyectar fallo alguno. Comprobar `descartada`, época 1 y ausencia de borrador.
2. En la vista original A pulsar Entregar sin recargar antes. Se muestra «Examen ya entregado», «Este examen ya se entregó en otra pestaña» y **«2 de 2 respondidas · 2 correctas»**. Tras dos recargas permanece `descartada`, sin intentos, tarjetas ni actividad. Ids 6354d1 / 21eedf.
3. Con cambio confirmado a Inmediata en B ocurre lo mismo, 416315 / 52478a. **4/4 notas aparentes con cuota real.** La persistencia sí impide calificar el examen descartado.

[El nuevo estado conserva el recuento provisional](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:2912). [La rama de Entregar](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:8695) interpreta como entregado cualquier estado distinto de pendiente y [pinta el resumen](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:8552). Distinguir cancelación de entrega completa antes de construir el resultado. Una cancelación debe explicar el descarte y omitir la nota.

## 8 · P1 · El cambio de modo puede descartar más respuestas de las confirmadas

**Única respuesta privada, sin diálogo.** Con A en Repaso antes de elegir, llenar a M, pulsar 2 y comprobar que falta `borrador` y que `sesion` contiene [2], `sinCompartir:true` y época `0|0`. Liberar y fallar solo el primer `sessionStorage.getItem(sesion)` desde el clic en Inmediata. **No hay diálogo**. Se guarda Inmediata, aparece la marca de descarte y desaparece la copia. Tras dos recargas no queda respuesta, ids 9731a8 / c3c6ac. La [lectura compartida](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:15094) se reintenta, pero [la privada](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:15104) convierte el error en ausencia y [la rama sin borrador](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:15179) borra la elección.

**Respuesta posterior al diálogo, sin fallos ni cuota.** Elegir 2 en #0 de A, abrir B con esa elección y pulsar Inmediata en A. Dejar abierto el aviso de **una** respuesta. En B avanzar y elegir 2 en #1. Comprobar [2,2] en el borrador compartido. Aceptar el aviso original en A. Sin otra confirmación se retiran las dos respuestas y se marca 2781a3 / 71d185. Tras dos recargas en B queda una copia de pestaña con `sinCompartir:false`, invalidada por la marca, sin posibilidad de continuar. [La confirmación](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:15118) precede a [la reserva](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:15126), donde se contrasta la identidad, pero se omite comparar la revisión o las elecciones con lo confirmado.

Bloquear el cambio si no se puede comprobar la copia privada. Si el mismo examen cambia durante el aviso, volver a presentar el recuento y confirmar la revisión vigente antes de retirarla.

## 9 · P1 · Al fallar la verificación de la marca se cancela el modo y se pierde la copia al recargar

1. Crear la única respuesta privada de §8 y liberar. Hacer fallar solo el **segundo** `getItem(repaso.descartadas)` desde el clic en Inmediata. Aceptar el diálogo de una respuesta. La escritura de la marca sí llega al almacén.
2. El aviso dice «No se ha podido descartar la sesión de forma segura. No se ha cambiado el modo». Permanecen Diferida, [2] en `sesion` y el mismo id en `repaso.descartadas`.
3. Recargar dos veces con métodos nativos. **2/2 pérdidas**, 325b12 / dda589. Ya no hay copia activa, apartada ni compartida, tampoco calificación. Si falla el primer `setItem` de esa clave en lugar de la verificación, se conserva la elección.

[Recordar el descarte](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:2602) devuelve falso al fallar la comprobación de una escritura ya aplicada. [La cancelación](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:15133) deja la copia físicamente presente, pero [la lectura posterior](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:3327) la elimina por la marca. Reconciliar la escritura antes de decidir y mantener coherentes el mensaje, la preferencia y la posibilidad real de continuar tras recargar.

## Controles independientes de los siete bloqueantes de V16

Los casos siguientes complementan las 48 comprobaciones incorporadas al [guion de regresiones](F:/Proyectos/ProyectoServidor/aprender-v2/scripts/comprobar-ola2-regresiones.mjs:4651). La columna de resultados refleja las sondas propias, además de la ejecución íntegra del guion.

| Caso | Comprobación en invitado y Ana |
|---|---|
| [1 · Historial](F:/Proyectos/ProyectoServidor/aprender-v2/scripts/comprobar-ola2-regresiones.mjs:4651) | Preparé [2,2], abrí cinco lecciones y respondí en ellas la primera opción de #0 en orden, la quinta a margen 5. Con 600 y el fallo programado para el tercer `getItem(intentos)` solo ocurre **una** lectura, por lo que ese fallo ya no se alcanza. El bit está a 1 desde el corte. Con 600 y fallo efectivo del segundo `setItem(repaso.entregas)` o con la instantánea sin relleno, antes del quinto clic hay `00000` y la traza muestra escritura del bit **antes** del recorte. **6/6** con `10000`, sin prueba externa, cinco ids intactos y ordenados tras recuperar, un acierto y cinco fallos en #0, un acierto en #1 y actividad 2. Ids de examen 1d9b30 / 82447e, d02cfc / 71ed9b y 727fb5 / f471d8. Fallar la primera escritura de intentos deja cero intentos y `00000`. |
| [2 · Reinicio](F:/Proyectos/ProyectoServidor/aprender-v2/scripts/comprobar-ola2-regresiones.mjs:4756) | B abierta antes del corte, fallo efectivo del primer `getItem(repaso.entregas)` desde Empezar de cero, márgenes 600 y 900, segundo [2,2] y dos recargas. **4/4** con dos completas, cuatro intentos, dos aciertos por tarjeta y actividad 4. Al fallar las dos primeras lecturas con 900 permanecen `11000`, la época y [2,2] sin retirar. |
| [3 · Descarte](F:/Proyectos/ProyectoServidor/aprender-v2/scripts/comprobar-ola2-regresiones.mjs:4824) | Descarga real previa de dos claves. Con margen 400, reinicio y cambio de modo confirmado dan **4/4** descartes con época 1 e importación exacta. Inyectar al recargar el primer fallo de lectura de `repaso.efectos` o `repaso.intentos.aplicados` después de descartar tampoco califica. Un registro ya cerrado puede evitar esas lecturas. Repetí con pendiente vivo y constaté la excepción efectiva en ambas claves por separado. Sigue pendiente hasta volver a entregar. Mientras está vivo se bloquea la importación y tras reintentar se desbloquea. Si falla escribir el cierre se puede entregar. Si falla verificarlo, véase §4. |
| [4 · Progreso](F:/Proyectos/ProyectoServidor/aprender-v2/scripts/comprobar-ola2-regresiones.mjs:4964) | Con Progreso abierto antes del corte, márgenes 600 y 900 o fallo del segundo `setItem(intentos)`, **6/6** descargas ordinarias restauradas con cinco claves presentes, `ultimo` ausente, dos intentos, dos tarjetas y actividad 2. Comparé las seis posiciones tras dos recargas. Sin liberar el margen 600 se aplaza con aviso en ambos perfiles, al liberar funciona. También comprobé el formato con las seis claves presentes y con solo dos. |
| [5 · Modo](F:/Proyectos/ProyectoServidor/aprender-v2/scripts/comprobar-ola2-regresiones.mjs:5031) | Creadora con paquete actual o con el [paquete publicado d4b50af](https://github.com/davidperezvelasco/data-school-site/commit/d4b50afb460fb46030e79e8bec4849500d42d565) servido solo en su petición de `assets/paquete.js`. Verifiqué el blob `284634b713397e4bada844260155aab252cecf35`, una aparición exacta de `2d2931a:sitio/app.js` y [2,2] sin id en el legado. Cerré la creadora y abrí A y B actuales. Al fallar la primera lectura compartida en A se confirman dos respuestas. Ante tres `removeItem(borrador)` fallidos con el legado quedan inicialmente diario, borrador y época 1. Tras Entregar en B y recargar, con y sin id, solo hay una renovación y cero calificaciones. Dos lecturas fallidas con id cancelan y conservan el borrador. |
| [6 · Cancelación](F:/Proyectos/ProyectoServidor/aprender-v2/scripts/comprobar-ola2-regresiones.mjs:5139) | Primera elección privada a cuota agotada. Conservar el llenado o liberar y fallar el primer `setItem(repaso.descartadas)` deja Diferida y permite continuar [2] tras dos recargas, **4/4**. Cancelar voluntariamente el diálogo también conserva la respuesta. |
| [7 · Época y traslado](F:/Proyectos/ProyectoServidor/aprender-v2/scripts/comprobar-ola2-regresiones.mjs:5193) | Tras crear la privada, liberar, hacer [2,2] en B, recargar B y reiniciar, los dos primeros `getItem(repaso.epoca)` fallidos al recargar A no permiten calificar la elección antigua, ni con `0\|0` ni con `epoca:null` simulada. Pulsar Entregar y aceptar los blancos deja actividad cero y época 1. Con época nula sin reinicio, fallar la escritura de `sesion.sinverificar` conserva la activa. Fallar la lectura de comprobación conserva ambas. La siguiente carga deja la apartada sin ofrecerla. Con privada vigente y tres errores se aplaza y se recupera al recargar. Con dos errores se puede entregar una vez. |

## Revisión transversal

La cobertura histórica procede de los guiones del candidato. Las reproducciones de §1–9, los controles de V16, el cotejo de perfiles en las descargas, SQL, miniaturas y las comprobaciones de ficheros se hicieron también por separado. Los recuentos por versión corresponden a líneas de comprobación de la puerta, no a escenarios independientes.

| Antecedente | Cobertura confirmada y límite observado |
|---|---|
| [V5](REVISION-ASTRA-OLA2-V5.md) | Cierre en inmediata e interactiva, seguridad, agotamiento, historial lleno, Rutas con huecos y fallo de lectura de emergencia. En §6 se leen bien las claves, pero la entrega está a medias. |
| [V6](REVISION-ASTRA-OLA2-V6.md) · 66 | Entrega compartida en ambos órdenes y simultánea, restauración previa y confirmación de modo. Véase §8 para el cambio durante el diálogo. |
| [V7](REVISION-ASTRA-OLA2-V7.md) · 13 | Separación del historial de proyectos T34, navegación sin edición, revisión de respuestas y descarte. |
| [V8](REVISION-ASTRA-OLA2-V8.md) · 23 | T34 atrasado, migración, vistas en blanco, elección visible e identidad de examen posterior. |
| [V9](REVISION-ASTRA-OLA2-V9.md) · 18 | Envíos solapados, migración entre perfiles, primera elección, cambios remotos y colas distintas. |
| [V10](REVISION-ASTRA-OLA2-V10.md) · 21 | Revalidación al entregar, reserva alternativa, rechazo y reintento de T34. |
| [V11](REVISION-ASTRA-OLA2-V11.md) · 15 | Lección y descarte durante el diálogo de entrega, reinicios, lectura de registro migrado y operaciones sin reserva. |
| [V12](REVISION-ASTRA-OLA2-V12.md) · 18 | Cuota parcial, descartes simultáneos, primeras lecturas, reserva caducada y entrega sin id. |
| [V13](REVISION-ASTRA-OLA2-V13.md) · 9 | Segunda lectura SRS en Repaso con cuatro aciertos, un fallo, cuatro repeticiones e intervalo 13. Época al montar y T34 durante la espera. El lector de Lección es distinto (§3). |
| [V14](REVISION-ASTRA-OLA2-V14.md) · 50 | Historial, identidad heredada, entrega congelada, vigencia de la vista, descartes, T34 y primera copia privada. |
| [V15](REVISION-ASTRA-OLA2-V15.md) · 54 | Prueba del intento, reinicio, copia anterior, modo, época única, T34 con ambas reservas y copia privada. |
| [V16](REVISION-ASTRA-OLA2-V16.md) · 48 | Pasan los siete grupos añadidos. Los puntos de fallo que faltan y los controles favorables se detallan arriba. |

- **B1.** Pasan los intercambios ordinarios Lección → Repaso, las respuestas en dos pestañas y la seguridad por id. Las pérdidas de historial, actividad y elecciones y la presentación de una entrega descartada impiden cerrar la integridad de Repaso.
- **B2 y B3.** Pasan el aislamiento Ana/Pepe, la confirmación de destino, las formas y fechas inválidas, la reversión de 200 fichas bajo cuota, los seis fallos de lectura de emergencia y el Plan con 0,5, 1 y 1,5 horas. En pruebas propias cambié `aprender.perfil` a Pepe desde otra vista y añadí su preferencia. Tanto la descarga ordinaria de seis claves como la de emergencia de tres conservaron el perfil fijado, invitado o Ana, y sus cadenas exactas, sin Pepe, diarios ni T34. B2 se mantiene. B3 queda abierto por §6.
- **B4, B6 y B7.** Pasan SQL → Varianza → SQL, error tardío y CSV lento. Python permite cerrar y reabrir, devuelve el foco, gestiona la excepción síncrona de Worker y termina trabajadores al salir. Pasan el foco de Importar y del veredicto, la paginación y los estados. Avanzado suma 199 al incluir expertos. §5 señala el problema de reintento del nuevo aviso.
- **B5 y [D-055](F:/Proyectos/data-school/DECISIONES.md:138).** Contrasté la [ficha](F:/Proyectos/ProyectoServidor/aprender-v2/contenido/f03/sql-select-y-filtros.md:100) y el [ejercicio](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/v2/vistas/leccion.js:483). Ejecuté los cinco editores dos veces en la misma página, **10/10** en `listo`. Antes y después, `SELECT id, cliente, importe, fecha, ciudad FROM pedidos WHERE ciudad IS NULL ORDER BY fecha, id` dio Correcto con Luis, fecha 2024-01-06, ids 2 y 5, importes 80 y 45,25 y ciudad nula. [Las negativas](F:/Proyectos/ProyectoServidor/aprender-v2/scripts/comprobar-ola2-regresiones.mjs:1379) rechazan `= NULL`, desempate invertido, columna omitida, cero filas, importe no numérico y fecha con sufijo.
- **[Rutas](F:/Proyectos/ProyectoServidor/aprender-v2/scripts/comprobar-rutas.mjs:224).** Con huecos se marcan SQL en el tronco y Calidad de datos en Analista. Los primeros pendientes son Cómo estudiar y SQL subconsultas y CTE. El desmarcado intermedio coincide con el botón y la fila destacada. Se cubren dos perfiles simultáneos y móvil.
- **Miniaturas.** Forcé la decodificación en las seis páginas del catálogo y los 63 detalles. Coinciden URL y ancho natural en **63/63** pares, 50 recursos distintos y un mínimo de 683 px. P54, P58, P62 y P73 miden respectivamente 1029, 741, 914 y 1077 px.
- **Contenido.** Las 467 fichas de F00–F12 coinciden por ruta y bytes. El [manifiesto](F:/Proyectos/ProyectoServidor/aprender-v2/.verificacion/manifiesto.json) contiene 981 ficheros distintos para 465 conceptos. Existen los scripts de ambos árboles y las 981 salidas documentales. Al comparar por líneas solo varían dos tildes en un [comentario SQL](F:/Proyectos/ProyectoServidor/aprender-v2/.verificacion/sql-select-y-filtros--03.sql:16). Sin evidencia ejecutada quedan `fuentes-y-canales` y `rutas-de-aprendizaje`. El validador cuenta 13 fases, 37 fichas en F11, 817 pares competencia-ficha, 1239 preguntas y 1499 bloques. Los **63 ZIP** compilados pasan la lectura y verificación CRC de todas las entradas.

## Puertas y procedencia de la compilación

Ejecuté las 17 puertas en serie sobre una extracción temporal de `git archive 0529612` fuera de ambos repositorios, con las dependencias instaladas enlazadas desde el directorio padre temporal. Node 24.19.0, Python 3.12.10, Playwright 1.64.1 y Chromium 160.0.8195.19. Una primera extracción con `tar` de Windows alteró nombres acentuados y falló la compilación. Descarté esa ejecución completa. Volví a extraer el archivo con `tarfile` y UTF-8 y cotejé los 5258 ficheros **antes** de lanzar la serie válida. Los resultados siguientes corresponden solo a esa serie. **17/17 con código de salida 0**.

| Comando | Resultado |
|---|---|
| `npm run build` | 369 figuras, 23 conjuntos, inventario offline resellado |
| `node generar.mjs --validar` | 467/467, contenido válido |
| `python -I F:/Proyectos/data-school/tools/cifras.py .` | 467/465 en ambos árboles y 63 ZIP |
| `npm test` | Sesión, API aislada 142/142 y 9 recursos HTTP |
| `npm run test:ola2-regresiones` | 545/545 |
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

El diff `6df3e8e..0529612` modifica cuatro ficheros, 942 inserciones y 79 eliminaciones. Revisé los cambios de aplicación, Lección, Progreso y regresiones. Tanto `git diff --check 6df3e8e..0529612` como `git diff --check` salieron con 0. De los 5258 ficheros de la extracción, 5253 coinciden exactamente con sus blobs y los otros cinco son scripts PowerShell que coinciden al normalizar los CRLF de [la regla de extracción](F:/Proyectos/ProyectoServidor/aprender-v2/.gitattributes:11).

| Fichero | Blob Git | Orígenes cotejados |
|---|---|---|
| [Aplicación](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js) | `903de72d50f5d7155adc18b5789ec41d65aad24f` | Git, árbol local, extracción, compilación, publicación y [Pages](https://davidperezvelasco.github.io/data-school-site/assets/app.js) |
| [Lección](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/v2/vistas/leccion.js) | `79aa52dc4159ac7220171c399590a64b0f57b6b1` | Los mismos seis orígenes, incluido [Pages](https://davidperezvelasco.github.io/data-school-site/v2/vistas/leccion.js) |
| [Progreso](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/v2/vistas/progreso.js) | `85ffe6941bcde961f38511cec6a526d63b417c84` | Los mismos seis orígenes, incluido [Pages](https://davidperezvelasco.github.io/data-school-site/v2/vistas/progreso.js) |
| [Regresiones](F:/Proyectos/ProyectoServidor/aprender-v2/scripts/comprobar-ola2-regresiones.mjs) | `ec93fb225835d7545417f4dc66c2e07907c37d92` | Git, árbol local y extracción ejecutada |
| [Paquete cargado por el índice](F:/Proyectos/ProyectoServidor/aprender-v2/web/index.html:152) | `b6e28ef9a4fd9143b6148a0b06cf5fbcba6a0190` | Compilación, publicación y [Pages](https://davidperezvelasco.github.io/data-school-site/assets/paquete.js). Contiene exactamente una vez los bytes de la aplicación |

## Publicación comprobada en lectura

La punta remota de `main` coincidía con [data-school-site@20d74c0](https://github.com/davidperezvelasco/data-school-site/commit/20d74c0cf42d9a77519af8730de25a189a2751b3). Consulté `build`, `deploy` y `report-build-status`, los tres en `success` para ese SHA. Obtuve HTTP 200 y el blob publicado en **7/7** descargas de Pages, los cuatro JavaScript de la tabla, [índice](https://davidperezvelasco.github.io/data-school-site/index.html), [inventario](https://davidperezvelasco.github.io/data-school-site/datos/offline.js) y [service worker](https://davidperezvelasco.github.io/data-school-site/arbol-servicio.js).

Los **583/583** ficheros locales de `web/` coinciden con el árbol publicado, que añade `.gitattributes`, `.nojekyll` y `README.md`. La compilación limpia coincide en **577/583**. Las hojas de Lección, Progreso, Rutas y Temario coinciden al normalizar finales de línea. Cambian también el inventario y el service worker. Verifiqué los 473 SHA-256 de cada árbol. Solo difieren las cuatro entradas CSS y la versión, `aeaf77fb2552e0cd49ed` en la extracción y `1fd5855b67202358cd4c` en la publicación. La publicación corresponde al candidato con esa salvedad de reproducibilidad.

## Avisos no bloqueantes y decisión

- Cuando ya hay efectos, el diálogo del cambio de modo sigue anunciando que se descartarán respuestas que se van a calificar. Conviene explicar que se completará la entrega.
- La compilación advierte de datos pendientes del titular. El control de miniaturas comprueba carga y correspondencia técnica, sin evaluar la adecuación temática.
- Alcance independiente limitado a Chromium. No probé otros motores, lectores de pantalla, la carga completa de Pyodide desde CDN ni la reejecución de los 981 scripts. La comprobación remota completa se hizo contra el árbol publicado, con siete descargas directas de Pages.

**Decisión final · NO-GO.** Priorizar los escritores que recortan historial o incrementan actividad fuera de la entrega diferida, las lecturas destructivas en Lección y el cierre que admite una edición irrecuperable. Completar las pruebas de escritura y reintento, rescate, estado descartado, confirmación y marca privada. Incorporar las variantes de §1–9 en ambos perfiles, verificar los datos tras recargar y repetir las 17 puertas sobre el siguiente candidato.
