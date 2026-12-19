# Data School · Verificación independiente de Astra · Ola 2 · V16

**19 de diciembre de 2026 · NO-GO para cerrar la Ola 2 en `6df3e8e`.** Las **17 puertas** y las **497 regresiones** pasan. Quedan **siete bloqueantes, tres P0 y cuatro P1**, agrupados por operación. En invitado y Ana se puede perder un intento reciente, contar la mitad de la actividad o calificar un examen descartado. También se puede bloquear la importación sin inyectar ningún fallo, solo con cuota real. Siguen abiertos B1 y la coordinación de B3 con Repaso.

Revisé el candidato `6df3e8e463583d788e2e5efa98c53bd688920791` de `v2/ola-1` frente a `2efffe2`, [V15](REVISION-ASTRA-OLA2-V15.md) y las [correcciones declaradas](OLA-2-ASTRA-CORRECCIONES.md) en documentación `main@00767af`. Las líneas de producto corresponden al candidato. La numeración de hallazgos es propia de V16.

| Frente de V15 | Qué se ha corregido | Qué impide cerrar |
|---|---|---|
| 1 · Prueba de expulsión | El bit sobrevive a los márgenes 600 y 5, al fallo de la prueba externa y a las lecturas fallidas de esta. | Entre guardar el intento y acreditar el bit aún se puede perder la única prueba (§1). |
| 2 · Reinicio y modo con efectos | Un reinicio normal da dos entregas, cuatro unidades y dos aciertos por tarjeta. El cambio de modo resuelve el pendiente. | Si falla la lectura del registro en B, se reinicia sin resolver y se pierden dos unidades (§2). |
| 3 · Copia durante la entrega | La copia anterior al corte se restaura íntegra y se bloquea la importación si falta espacio para resolver. | Un pendiente sin efectos sobrevive al descarte (§3). Exportar durante el corte produce una copia con media calificación (§4). |
| 4 · Cambio de modo | Se confirma el legado y se cancela con aviso ante cuota o diario insuficientes con borrador compartido. | Una lectura fallida omite la confirmación. Hay doble renovación en el legado y pérdida de la única copia privada al cancelar por error (§5–6). |
| 5 · Época | En las tres combinaciones solicitadas solo avanza el contador principal, A sigue vigente y B queda bloqueada. | Cerrado el caso de las lecturas cuarta y quinta. El doble avance de §5 tiene otro origen. |
| 6 · T34 | La versión original y el borrador posterior sobreviven a la lectura fallida y al desmontaje con ambas reservas. | Sin bloqueo observado. |
| 7 · Copia privada | Una lectura fallida conserva la copia vigente. Se guarda la época comprobada y, con lectura fiable, se aparta la copia sin época. | Dos lecturas fallidas permiten calificar la copia anterior al descarte. También falla la conservación si no se puede escribir la copia aparte (§7). |

## Entorno y reproducción común

Ejecuté sondas propias con Playwright en Chromium sobre la compilación limpia por HTTP en `127.0.0.1`, con el service worker bloqueado y Web Locks salvo donde se indica. Cada variante parte de un contexto nuevo. A, B y las lecciones comparten origen y perfil. En invitado falta `aprender.perfil`. En Ana vale `ana`. Las claves abreviadas llevan `aprender.v1.` delante y, para Ana, `.ana` al final. T34 usa claves globales. Muestro seis caracteres del id del examen o de la lección. Comparé los ids completos al verificar el historial.

- **Repaso.** Guardar `progreso = {"sql-select-y-filtros":{"visto":true}}` y `pref = {"repasoDia":20,"objetivoDia":20,"modoRespuesta":"diferida"}`. Abrir `#/repaso`. Para [2,2], pulsar la opción 2, Siguiente pregunta y opción 2. Verificar las dos elecciones en `borrador`. #0 y #1 designan las dos preguntas de SQL. La copia privada está en `sessionStorage`, clave `sesion`. Las demás claves de Repaso están en `localStorage`.
- **Cuota real.** Buscar por bisección entre 0 y 6 000 000 el máximo M admitido por `localStorage.setItem("aux.relleno","x".repeat(n))`. Dejar M − N para el margen N. Recalcular M en cada llenado. Para cortar, pulsar Entregar con ese margen, esperar el fallo, retirar solo el relleno y verificar el estado antes de seguir. Las cifras varían según el navegador y las vistas abiertas.
- **Cortes observados.** En `repaso.entregas` queda un registro pendiente para [2,2]. Con margen 400, `a="00000"` y ningún efecto. Con 600, `10000`, un intento de #0 sin tarjeta ni diario. Con 900, `11000`, intento y tarjeta de #0 y diario. En los tres faltan #1 y actividad. Los pares de bits corresponden a intento y tarjeta de cada pregunta. El último bit corresponde a la actividad.
- **Fallos puntuales.** En la pestaña indicada sustituir el método de `Storage.prototype` por una función que cuente solo la clave completa y lance una excepción antes de delegar en los ordinales indicados, desde 1. El resto llama al método nativo con su receptor original. Instalar antes de la acción o mediante script de inicio antes de recargar. Evitar lecturas de diagnóstico hasta que la aplicación consuma los ordinales. Las variantes de cuota pura usan los métodos nativos.

## 1 · P0 · Un intento ya escrito puede quedar sin prueba antes de la expulsión

1. Crear [2,2] en A. Abrir cinco pestañas en `#/c/sql-select-y-filtros` y esperar los cuestionarios. Desde Entregar hacer fallar solo el **tercer** `getItem(intentos)` de A. Cortar con margen **600** y liberar. Verificar un intento de examen en #0 y `a="00000"`, sin tarjeta ni diario.
2. En las cuatro primeras lecciones pulsar la primera opción de #0, una por una. Dejar margen **5** antes del quinto clic, pulsar la misma opción en la quinta y liberar. Verificar cinco ids de Lección, cinco fallos y ausencia de `repaso.intentos.aplicados`.
3. Recargar A dos veces. Sigue pendiente. Pulsar Entregar y recargar dos veces más. Se confirma 2/2 con actividad 2, pero se reinserta el examen en #0 y desaparece el primero de los cinco intentos posteriores.

| Perfil | Antes del reintento | Después |
|---|---|---|
| Invitado | b87416, 250704, 09cc2f, a7c5a0, c590b8 | 250704, 09cc2f, a7c5a0, c590b8, examen 8badee |
| Ana | 49045e, 66c133, fcf091, 25e17c, b4206f | 66c133, fcf091, 25e17c, b4206f, examen 81bfe0 |

**6/6 pérdidas en tres variantes.** Sustituir la excepción anterior por el fallo del segundo `setItem(repaso.entregas)` produce el mismo resultado. Los exámenes 39f3ba y e84568 desplazan ec6582 y 7a2fda. También reproduje la instantánea tomada justo después de la escritura nativa del intento, sin relleno, cerrando A y manteniendo las cinco lecciones abiertas. Tras sus respuestas abrí otra vista de Repaso. Los exámenes a3432b y da1215 se reinsertaron. Es una reproducción del estado intermedio, sin matar Chromium.

La [verificación genérica](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:227) reintenta, pero la [lectura adicional](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:2938) puede salir antes de [anotar la prueba](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:2946). Si falla [persistir el bit](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:2904) tampoco cabe el diario. [Lección recorta primero](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/v2/vistas/leccion.js:202) y [escribe después la prueba externa](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/v2/vistas/leccion.js:212). Antes de expulsar el último testigo de un pendiente, asegurar otra prueba duradera o aplazar la mutación con aviso. Un bit anticipado tampoco debe dar por aplicado un intento que nunca llegó a escribirse.

## 2 · P0 · Al fallar la lectura del registro, el reinicio pierde actividad

1. Preparar [2,2] en A y abrir B en Repaso con Empezar de cero visible. Cortar A con margen **900**, liberar y mantenerla abierta. En B fallar solo el primer `getItem(repaso.entregas)` desde Empezar de cero.
2. Pulsar Empezar de cero en B. La época pasa a 1 y desaparece el borrador, pero A sigue pendiente con `11000`. En B responder [2,2] y entregar. Recargar A dos veces.
3. Quedan **dos registros completos de 2/2, cuatro intentos y dos aciertos por tarjeta, pero actividad 2 en vez de 4**. Ids A/B en invitado e90499 / d8c969 y en Ana f863cb / 75675e. Con margen **600** se repite con a14fee / 115951 y 72a6f1 / bae817. **4/4**. En estas variantes se conserva el recuento SRS.

[La consulta del pendiente](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:2865) devuelve el mismo valor si falla la lectura que si falta el registro. [El reinicio](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:8931) toma la vía de retirada. Al recuperar A, [el máximo de la actividad](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:2999) absorbe las dos respuestas de B. Bajo la reserva, distinguir lectura fallida, ausencia confirmada y entrega comprometida. Reintentar o bloquear sin retirar el borrador si falta esa comprobación.

## 3 · P0 · El pendiente sin efectos sobrevive al descarte y puede calificarse después

1. Abrir Progreso en una tercera vista y exportar la copia de dos claves antes del corte. Crear [2,2] en A y abrir B en Repaso. Cortar con margen **400** y liberar. Comprobar `00000`, sin intentos, tarjetas ni actividad.
2. Pulsar Empezar de cero en B. Se retira el borrador y avanza la época. Confirmar en Progreso la importación de la descarga. Se rechaza y pide terminar la entrega o recargar. Recargar A dos veces y reintentar. No existe examen que continuar y sigue bloqueada la importación, ids 6830bf y 6cec26. Repetir cambiando a Inmediata y aceptando el descarte en B da lo mismo, ids 0ecc0c y 2a916a. **4/4 con cuota real y sin excepciones**.
3. En otra ejecución, tras el reinicio completar un examen nuevo y recargar dos veces. Tampoco desbloquea la copia. Siguen pendientes 923e5d y 78550f junto a las completas d50b20 y 8a46a5.
4. **Calificación sin volver a entregar.** Repetir el paso 1 y reiniciar en B. Al recargar A fallar solo el primer `getItem(repaso.efectos)`. Recargar de nuevo sin fallos. El examen descartado aparece completo con dos intentos, dos tarjetas y actividad 2, ids 7b17e7 y 71d5fb. Si se falla en su lugar la primera lectura de `repaso.intentos.aplicados`, también se califican 3e289f y cb67e2. **4/4**.

[La limpieza](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:3075) retira efectos y deja el registro. [El arranque](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:3052) omite un pendiente sin efectos, mientras [la importación](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:3069) bloquea cualquier pendiente. Una [lectura incierta](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:2832) cuenta como efecto positivo y desencadena la aplicación si la siguiente lectura funciona. Al descartar, cerrar de forma verificable el registro sin efectos. Ante incertidumbre, aplazar tanto el descarte como la calificación. Como control, conservando el borrador, reintentar Entregar en A sí desbloquea la copia en ambos perfiles.

## 4 · P1 · Progreso exporta como válida una entrega a medias

1. Abrir B en `#/progreso` antes de que A entregue [2,2]. Cortar A con margen **600** y liberar. Sin recargar, pulsar **Exportar mis datos** en B ahora, durante el pendiente. Seleccionar ese mismo fichero en Importar y confirmar.
2. Progreso anuncia tres claves restauradas. Tras dos recargas de A, el registro está completo con dos aciertos pero solo hay un intento de #0, sin tarjetas ni actividad. Ids dab86b y 547f54. No queda borrador ni pendiente que permita completar #1.
3. Con margen **900** o fallo del segundo `setItem(intentos)`, se restauran cuatro claves. Está además la tarjeta de #0. Siguen faltando #1 y la actividad. Ids 9cff7a / b79871 y 6de2a1 / 95059a.

**6/6 restauraciones reproducen fielmente una captura incompleta.** Comparé las seis claves, incluidas las ausentes, contra la descarga auténtica tras dos recargas. El fichero ya contiene el primer intento del id que figura como completo. Esto distingue el caso de la restauración intencional de una copia previa, que excluye todo el examen. No hubo alteración posterior de los bytes importados ni se exportaron diarios.

[Exportar](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/v2/vistas/progreso.js:155) lee las claves de estudio directamente. [Importar completa primero la entrega](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/v2/vistas/progreso.js:333) y [sustituye esos datos por la captura parcial](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/v2/vistas/progreso.js:344). Resolver antes de la exportación ordinaria o aplazarla con aviso. Mantener el formato de seis claves, la compatibilidad con perfiles parciales legítimos y la posibilidad de rescate cuando no se pueda guardar.

## 5 · P1 · Una lectura fallida al cambiar de modo omite la confirmación

**Preparación del legado.** En la creadora sustituí solo la respuesta a `assets/paquete.js` por la [publicación d4b50af](https://github.com/davidperezvelasco/data-school-site/commit/d4b50afb460fb46030e79e8bec4849500d42d565). Comprobé la petición, el blob `284634b713397e4bada844260155aab252cecf35` y una aparición exacta de la aplicación de `2d2931a`. Crear [2,2] sin id, cerrar la creadora y abrir A y B con el candidato.

1. En A fallar solo el primer `getItem(borrador)` desde el clic en Inmediata. **No aparece diálogo**. Se guarda Inmediata, queda [2,2] sin id y la época sigue a cero.
2. Pulsar Entregar en B. Tras dos recargas constan 2/2, dos intentos, dos tarjetas y actividad 2 en ambos perfiles, ids 21edd1 y e86aea. Repetí abriendo A y B antes de cerrar la creadora, con el mismo resultado, ee9bd6 y 4f821f.
3. Con el paquete actual, crear [2,2] en una tercera vista, abrir A y B nuevas y cerrar la creadora. Provocar la misma lectura fallida en A sin copia privada. También se omite la confirmación. Al entregar en B desaparece el borrador sin calificación, ids 30acaa y 3b7b8f. Si la propia A conserva copia privada, sí se pide confirmación.

[La lectura simplificada](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:2632) convierte el error en ausencia. [El selector](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:14953) puede saltarse el diálogo y [marcar solo el id visible](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:15025). Comprobar la lectura antes de decidir si hay respuestas que descartar. Si permanece incierta, conservarlas y cancelar con aviso.

**Otra variante del legado.** Con el borrador sin id, dejar leer y confirmar, pero fallar los tres primeros `removeItem(borrador)` de A desde el cambio a Inmediata. Antes de tocar B quedan diario, borrador y época 1. Pulsar Entregar en B. B no califica, pero la época queda en **2** tras dos recargas, en ambos perfiles. Con id permanece en 1. [El rechazo por época](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:8597) vuelve a limpiar con la identidad local de B. [El borrador anónimo coincide](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:3311) y [el diario se busca por id](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:3325). Reconciliar el descarte ya iniciado antes de volver a renovar.

## 6 · P1 · Un cambio de modo cancelado por error borra la única elección privada

1. En A, antes de elegir nada, llenar hasta M. Elegir 2. Verificar que falta `borrador` y que `sesion` contiene [2], `sinCompartir:true` y época `0|0`.
2. Sin liberar, pulsar Inmediata y aceptar la confirmación de una respuesta. Aparece «No se ha podido descartar la sesión de forma segura. No se ha cambiado el modo». Sigue Diferida, pero desaparece `sesion`. Liberar y recargar. No se puede continuar, no hay marca de descarte, entrega ni intento. Ids 2ab406 y 605d96.
3. Repetir liberando antes de cambiar de modo y fallando solo el primer `setItem(repaso.descartadas)`. Tras dos recargas también se han perdido 3316c1 y 8e2bc7. **4/4 pérdidas**. Si se cancela el diálogo de confirmación, fb84ef y d871d1 siguen disponibles al recargar.

[La rama sin copia compartida](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:14983) calcula `marcaOk` y retira la copia antes de devolver el resultado. [El aviso de cancelación](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:15033) llega después. Conservar la copia si no se ha podido confirmar el descarte.

## 7 · P1 · Dos lecturas fallidas permiten calificar una elección privada obsoleta

1. Crear la copia privada del §6, liberar y dejar A abierta. En B crear [2,2], recargar y pulsar Empezar de cero. Verificar época `1|0` sin borrador.
2. En la primera recarga de A fallar solo los dos primeros `getItem(repaso.epoca)`. Las lecturas siguientes funcionan. Se ofrece continuar [2] con época privada `0|0` y principal 1.
3. Pulsar Entregar y aceptar el blanco. Recargar dos veces con métodos nativos. **2/2** califican la elección anterior al reinicio, ids c0eb11 y 418341. Quedan un intento, una tarjeta, actividad 1 y época 2. Repetí con el campo privado `epoca:null` para representar una copia antigua sin verificar. También se califican 3e4e13 y f34361, aunque acaben apartadas.

[La lectura incierta](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:3245) añade `epocaDesconocida`. [El montaje](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:8308) obtiene la época nueva y [la entrega](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:8584) la compara con la de la vista. Falta contrastarla con la época **de la copia** antes de usar sus respuestas. Mantener la copia sin ofrecerla hasta verificar su generación.

**Conservación al apartar.** Con `epoca:null`, sin reinicio en B y con lectura normal, fallar solo el primer `sessionStorage.setItem(sesion.sinverificar)` al recargar A. En ambos perfiles desaparecen tanto la activa como la apartada. [Se retira el original aun si falla la escritura de destino](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:3252). Verificar el traslado antes de borrar.

## Controles de los siete bloqueantes de V15

Las comprobaciones de este apartado son adicionales a las [54 regresiones nuevas](F:/Proyectos/ProyectoServidor/aprender-v2/scripts/comprobar-ola2-regresiones.mjs:4055). En las variantes que requieren un formato antiguo indico expresamente si usé el paquete anterior o modifiqué el campo de época.

| Caso | Resultado independiente en invitado y Ana |
|---|---|
| [1 · Historial](F:/Proyectos/ProyectoServidor/aprender-v2/scripts/comprobar-ola2-regresiones.mjs:4055) | **8/8** conservan los cinco ids y su orden con margen 600 y quinta lección a margen 5, fallo de la primera escritura de la prueba externa, o fallo de su primera o segunda lectura al arrancar. Con cuota pura M fue 5 219 912 / 5 219 946 y antes del quinto clic 5 218 422 / 5 218 444. El bit queda en 1, #0 suma un acierto y cinco fallos, #1 un acierto y actividad total 2. |
| [2 · Reinicio y modo](F:/Proyectos/ProyectoServidor/aprender-v2/scripts/comprobar-ola2-regresiones.mjs:4160) | Márgenes 900 y 600 y segunda escritura de intentos fallida. **6/6** reinicios con otro [2,2] dan dos completas, cuatro intentos, dos aciertos por tarjeta y actividad 4. **6/6** cambios a Inmediata resuelven una vez, con actividad 2. |
| [3 · Importación](F:/Proyectos/ProyectoServidor/aprender-v2/scripts/comprobar-ola2-regresiones.mjs:4254) | Descarga real anterior al corte con progreso y preferencias. Tras margen 900 o segunda escritura de intentos fallida, **4/4** restauran ambas cadenas exactas y mantienen ausentes las otras cuatro claves después de dos recargas, sin borrador ni pendiente. Con cuota aún llena se bloquea la importación en ambos perfiles. |
| [4 · Modo](F:/Proyectos/ProyectoServidor/aprender-v2/scripts/comprobar-ola2-regresiones.mjs:4316) | Con margen 35, tanto con id como sin él, o si falla la primera escritura del diario con id, se confirma, se avisa del fallo y se mantiene Diferida. B puede entregar una vez porque el cambio se canceló. Con espacio, aceptar el legado impide la calificación en B y cancelar conserva [2,2]. Con id y retirada fallida el diario protege el descarte. |
| [5 · Época](F:/Proyectos/ProyectoServidor/aprender-v2/scripts/comprobar-ola2-regresiones.mjs:4404) | **6/6** con fallo en la cuarta, quinta o cuarta y quinta lecturas desde Empezar de cero. En los tres casos elegí 1 en la propia A tras el reinicio y pulsé Entregar en B. Tras dos recargas hay id nuevo, elección 1, época principal 1, alternativa ausente y cero calificaciones. |
| [6 · T34](F:/Proyectos/ProyectoServidor/aprender-v2/scripts/comprobar-ola2-regresiones.mjs:4483) | **4/4** con `navigator.locks.request("aprender.v1.t34", …)` retenida o sin Web Locks y `bloqueo.t34` ajeno durante 2400 ms. Enviar `analisis.md` con `original`, esperar unos 700 ms, guardar `nuevo.md` con `nuevo texto sin enviar` e ir a Temario. Al desaparecer el formulario, fallar la primera lectura de `entrega-borrador` y liberar o dejar vencer. Solo se versiona `original`. El borrador conserva los bytes y el sello, y ambos campos nuevos sobreviven a la recarga. |
| [7 · Privada](F:/Proyectos/ProyectoServidor/aprender-v2/scripts/comprobar-ola2-regresiones.mjs:4541) | Con cuota agotada y primera elección, fallar la primera lectura de época al recargar conserva [2] y permite entregarla una vez. Al apuntar al segundo acceso desde el clic ya solo se observa una lectura al guardar y se conserva la época verificada. Tras reiniciar en B la copia antigua no califica. Con época nula simulada y lectura normal se aparta sin reabrir. |

## Revisión transversal

Los controles históricos proceden de las puertas del candidato. Las reproducciones propias de §1–7, SQL, miniaturas, exportación de emergencia y comprobaciones de ficheros se realizaron aparte.

| Antecedente | Cobertura confirmada y límites |
|---|---|
| [V5](REVISION-ASTRA-OLA2-V5.md) | Cierre en inmediata e interactiva, seguridad, cinco intentos y agotamiento. Rutas y fallo de lectura de la copia de emergencia. La pérdida de §1 ocurre en recuperación diferida. |
| [V6](REVISION-ASTRA-OLA2-V6.md) | Entrega única compartida en ambos órdenes y simultánea. Copia anterior y confirmación de modo con lectura fiable. |
| [V7](REVISION-ASTRA-OLA2-V7.md) | Separación de T34, navegación sin edición, primera elección y borradores vacíos. |
| [V8](REVISION-ASTRA-OLA2-V8.md) | T34 atrasado, migración, pestañas en blanco y protección de un examen posterior. |
| [V9](REVISION-ASTRA-OLA2-V9.md) | Envíos solapados, migración cruzada, fusión de respuestas, revisión remota y colas distintas. |
| [V10](REVISION-ASTRA-OLA2-V10.md) | Revalidación durante el aviso, reserva alternativa, rechazo y reintento de T34. |
| [V11](REVISION-ASTRA-OLA2-V11.md) | Lección o descarte durante el diálogo, dos reinicios, fallo de registro migrado y operaciones sin reserva. |
| [V12](REVISION-ASTRA-OLA2-V12.md) | Cuota parcial, descartes simultáneos, primeras lecturas, reserva caducada y entrega sin id. |
| [V13](REVISION-ASTRA-OLA2-V13.md) | Segunda lectura SRS con cuatro aciertos, un fallo, cuatro repeticiones e intervalo 13. Época al montar y T34 durante la espera. [La fecha esperada ya se calcula](F:/Proyectos/ProyectoServidor/aprender-v2/scripts/comprobar-ola2-regresiones.mjs:3386). |
| [V14](REVISION-ASTRA-OLA2-V14.md) | 50 comprobaciones de historial, identidad, congelación, vista en blanco, descartes, T34 y primera copia privada. |
| [V15](REVISION-ASTRA-OLA2-V15.md) | 54 comprobaciones adicionales en verde. El caso del registro con todos los bits a cero exige distinguir ausencia de efectos, efecto aún sin acreditar y error de lectura. |

- **B1.** Pasan Lección → Repaso, escrituras ordinarias en dos pestañas y seguridad por id. Los fallos de conservación, actividad y descarte permanecen abiertos.
- **B2 y B3.** Pasan aislamiento Ana/Pepe, destino y confirmación, tipos y fechas inválidos, reversión bajo cuota con 200 fichas, seis fallos de lectura de emergencia y Plan de 0,5, 1 y 1,5 horas. En una sonda independiente tras el corte de 900 cambié el perfil global a Pepe desde otra vista. La descarga de emergencia de A conservó exactamente progreso, SRS, preferencias e intentos de invitado o de Ana, sin diarios, T34 ni datos de Pepe. La coherencia de las capturas parciales se trata en §4.
- **B4, B6 y B7.** Pasan navegación SQL → Varianza → SQL, error tardío y CSV lento. Python permite cerrar y reabrir, recupera el foco, controla la excepción síncrona de Worker y termina trabajadores al salir. Pasan foco de Importar, veredicto del cuestionario, paginación y estados. Avanzado suma 199 al incluir expertos.
- **B5 y [D-055](F:/Proyectos/data-school/DECISIONES.md:138).** Contrasté [la ficha](F:/Proyectos/ProyectoServidor/aprender-v2/contenido/f03/sql-select-y-filtros.md:100) y [el ejercicio](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/v2/vistas/leccion.js:443). Ejecuté dos veces los cinco editores en la misma página, **10/10** en estado `listo`. Antes y después, `SELECT id, cliente, importe, fecha, ciudad FROM pedidos WHERE ciudad IS NULL ORDER BY fecha, id` dio Correcto con Luis, fecha 2024-01-06, ids 2 y 5, importes 80 y 45,25 y ciudad nula. La puerta rechaza `= NULL`, orden inverso, columna omitida, cero filas, importe no numérico y fecha con sufijo.
- **[Rutas](F:/Proyectos/ProyectoServidor/aprender-v2/scripts/comprobar-rutas.mjs:224).** Con huecos se marcan SQL en el tronco y Calidad de datos en Analista. Siguen Cómo estudiar y SQL subconsultas y CTE. El desmarcado intermedio coincide con el botón y la fila destacada. Se cubren dos perfiles simultáneos y móvil.
- **Miniaturas.** Forcé la decodificación de las imágenes de las seis páginas y de los 63 detalles. Coinciden URL y ancho natural en **63/63** pares, 50 recursos distintos y un mínimo de 683 px. P54, P58, P62 y P73 miden respectivamente 1029, 741, 914 y 1077 px.
- **Contenido.** Las 467 fichas de F00–F12 coinciden por ruta y bytes. El [manifiesto](F:/Proyectos/ProyectoServidor/aprender-v2/.verificacion/manifiesto.json) contiene 981 ficheros distintos para 465 conceptos. Existen los scripts en ambos árboles y sus 981 salidas documentales. Al comparar por líneas solo cambian dos tildes en un [comentario SQL](F:/Proyectos/ProyectoServidor/aprender-v2/.verificacion/sql-select-y-filtros--03.sql:16). Sin evidencia ejecutada quedan `fuentes-y-canales` y `rutas-de-aprendizaje`. El validador cuenta 13 fases, 37 fichas en F11, 817 pares competencia-ficha, 1239 preguntas y 1499 bloques. Los **63 ZIP** compilados pasan la lectura y verificación CRC de todas las entradas.

## Puertas y procedencia de la compilación

Ejecuté las puertas en serie sobre una extracción temporal de `git archive 6df3e8e` fuera de ambos repositorios, con las dependencias instaladas enlazadas desde el directorio padre temporal. Node 24.19.0, Python 3.12.10, Playwright 1.64.1 y Chromium 160.0.8195.19. Las pruebas generaron sus artefactos en la extracción temporal. **17/17 con código de salida 0**.

| Comando | Resultado |
|---|---|
| `npm run build` | 369 figuras, 23 conjuntos, inventario offline resellado |
| `node generar.mjs --validar` | 467/467, contenido válido |
| `python -I F:/Proyectos/data-school/tools/cifras.py .` | 467/465 en ambos árboles y 63 ZIP |
| `npm test` | Sesión, API aislada 142/142 y 9 recursos HTTP |
| `npm run test:ola2-regresiones` | 497/497 |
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

El diff `2efffe2..6df3e8e` afecta a tres ficheros, 867 inserciones y 92 eliminaciones. Revisé la aplicación, la coordinación en Progreso y las regresiones. Tanto `git diff --check 2efffe2..6df3e8e` como `git diff --check` salieron con 0. De los 5258 ficheros del archivo Git, 5253 coinciden exactamente con sus blobs y los otros cinco son scripts PowerShell que coinciden al normalizar los CRLF de [la regla de extracción](F:/Proyectos/ProyectoServidor/aprender-v2/.gitattributes:11).

| Fichero | Blob Git | Comparación |
|---|---|---|
| [Aplicación](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js) | `39064260dabe2e0edfdf39893157a140756fdefa` | Git, árbol local, extracción, compilación, publicación y [Pages](https://davidperezvelasco.github.io/data-school-site/assets/app.js) |
| [Progreso](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/v2/vistas/progreso.js) | `63d3b5a71fa38440996941b46a636461e81fc556` | Los mismos seis orígenes, incluido [Pages](https://davidperezvelasco.github.io/data-school-site/v2/vistas/progreso.js) |
| [Lección](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/v2/vistas/leccion.js) | `72f7125b69d0a7fee083d71356109cbdea657080` | Los mismos seis orígenes, incluido [Pages](https://davidperezvelasco.github.io/data-school-site/v2/vistas/leccion.js) |
| [Regresiones](F:/Proyectos/ProyectoServidor/aprender-v2/scripts/comprobar-ola2-regresiones.mjs) | `e23de1dc290074ad762dd06085caaae89ae0ba6b` | Git, árbol local y extracción ejecutada |
| [Paquete cargado por el índice](F:/Proyectos/ProyectoServidor/aprender-v2/web/index.html:152) | `7e7ec31615946cd720df22ff6ab0ee38dcf8f16e` | Compilación, publicación y [Pages](https://davidperezvelasco.github.io/data-school-site/assets/paquete.js). Contiene exactamente una vez los bytes de la aplicación |

## Publicación comprobada en lectura

La punta remota de `main` coincidía con [data-school-site@090cb26](https://github.com/davidperezvelasco/data-school-site/commit/090cb26c3d6afbbcd1113962de9c22a912d7c750). Consulté los resultados de `build`, `deploy` y `report-build-status`, los tres en `success` para ese SHA. Obtuve HTTP 200 y el blob publicado en **7/7** descargas de Pages, los cuatro JavaScript de la tabla, [índice](https://davidperezvelasco.github.io/data-school-site/index.html), [inventario](https://davidperezvelasco.github.io/data-school-site/datos/offline.js) y [service worker](https://davidperezvelasco.github.io/data-school-site/arbol-servicio.js).

Los **583/583** ficheros locales de `web/` coinciden con el árbol publicado, que añade `.gitattributes`, `.nojekyll` y `README.md`. El build limpio coincide en **577/583**. Las hojas de Lección, Progreso, Rutas y Temario coinciden al normalizar finales de línea. Cambian también el inventario y el service worker. Verifiqué los 473 SHA-256 de cada árbol. Solo difieren las cuatro entradas CSS y la versión, `e3eedda93fc194d78837` en la extracción y `d9884935903ea3dfedd2` en la publicación. La publicación corresponde al candidato con esa salvedad de reproducibilidad.

## Avisos no bloqueantes y decisión

- Cuando ya hay efectos, el diálogo del cambio de modo sigue anunciando que se descartarán respuestas que en realidad se van a calificar. Conviene explicar que la entrega se completará.
- La compilación avisa de datos pendientes del titular. La comprobación de miniaturas acredita carga y correspondencia técnica entre vistas. Queda fuera el juicio editorial de adecuación temática.
- El alcance independiente se limita a Chromium. No probé otros motores, lectores de pantalla, la carga completa de Pyodide desde CDN ni la reejecución de los 981 scripts. La comparación completa del sitio se hizo contra el árbol publicado, con siete descargas directas de Pages.

**Decisión final · NO-GO.** Priorizar la protección del último intento, la lectura fiable del registro al reiniciar y el cierre de pendientes descartados. Cubrir también la captura de copias durante entregas parciales, la identidad del borrador al cambiar de modo y la conservación y vigencia de la copia privada. Incorporar las variantes de §1–7 en ambos perfiles, verificar los datos tras recargar y repetir las 17 puertas sobre el siguiente candidato.
