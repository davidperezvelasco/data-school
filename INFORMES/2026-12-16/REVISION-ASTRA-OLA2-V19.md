# Data School · Verificación independiente de Astra · Ola 2 · V19

**22 de diciembre de 2026 · NO-GO para cerrar la Ola 2 en `c434200`.** Las 17 puertas pasan, incluidas 649 comprobaciones de regresión. Quedan **cinco bloqueantes agrupados por operación, dos P0 y tres P1**, en B1 y B3. Los tres ensayos pendientes del intento anterior descubren fallos en ambos perfiles. Con cuota real y métodos nativos, una entrega pierde actividad y una copia de emergencia puede restaurar una respuesta a medias.

| Prioridad | Operación | Resultado que impide cerrar |
|---|---|---|
| P0 · §1 | Actividad de Repaso | Se contabilizan 2 de 3 respuestas. Al actualizar desde V18 pueden contarse 4 de 2. |
| P0 · §2 | Seguridad declarada | El resumen da 2/2 con una sola tarjeta. Tanto el rescate parcial como la copia ordinaria incompleta se admiten al importar. |
| P1 · §3 | Reversión de Repaso | El reintento duplica el historial. Si cabe la marca de reconciliación, las copias ordinarias siguen bloqueadas tras terminar y recargar. |
| P1 · §4 | Reintento de Lección | La interfaz anuncia un acierto y el historial registra un fallo, o viceversa. |
| P1 · §5 | Reapertura tras descarte fallido | Tras agotar ambas lecturas se comunica el fallo, pero al recargar desaparecen las elecciones. |

Revisé el diff de `1f92d23dfb03ac2f43e5dcc8eb24fcb6bb1bf79e` a `c434200dde4e119c96ab0f5d83574740a791e68a` en `v2/ola-1` y el candidato completo frente a [V18](REVISION-ASTRA-OLA2-V18.md) y las [correcciones declaradas](OLA-2-ASTRA-CORRECCIONES.md) en `main@4668918a65e081c7865c4a3858574be1aabf6b0d`. Cambian [Repaso y persistencia](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js), [Lección](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/v2/vistas/leccion.js) y [las regresiones](F:/Proyectos/ProyectoServidor/aprender-v2/scripts/comprobar-ola2-regresiones.mjs:5938). `git diff --check` limpio. Los apartados numerados de aquí en adelante corresponden a V19.

## Comprobación de los nueve bloqueantes de V18

| V18 | Reproducción independiente en invitado y Ana | Estado |
|---|---|---|
| §1 · Lecturas | Con el examen completo, falló la primera lectura de `intentos`, `srs` o `dias` en B. En ambos modos, 12/12 conservan los ids anteriores y llegan a tres respuestas. Al fallar las dos lecturas, 12/12 conservan el examen original y actividad 2. | Corregido en la elección ordinaria. La declaración posterior usa otra ruta (§2). |
| §2 · Actividad | Corte a 600 con segundo margen 353/357 o un carácter más, y a 900 con 197/197 o uno más. En 8/8 se pasa de 9 a 10 y termina en 12. La instantánea después de guardar el día de B termina en 3 en 4/4. | Pasan los cortes originales. Sigue abierto en el último bit y en la actualización (§1). |
| §3 · Diario | A 400 falló la primera verificación del diario, tercera lectura al reiniciar o cuarta al cambiar de modo. En 4/4 quedó `descartada`, época 1, sin borrador ni diario y con importación válida. Si fallan la escritura del diario y la primera reapertura, 4/4 conservan [2,2] y Continuar. | Corregido el pendiente huérfano original. El fallo sostenido de reapertura sigue abierto (§5). |
| §4 · Repaso y rescate | Márgenes 190, 260 y 400, en los dos modos. En 12/12 no queda ningún efecto ni juicio, siguen habilitadas las tres opciones, el rescate de dos claves se restaura y el reintento previo a la restauración guarda una respuesta. | Funciona cuando se puede revertir y la programación es inmediata. Abierto en §§2–3. |
| §5 · Lección | Con la misma opción se reconcilia una sola vez. Se verificaron la instantánea, la reversión fallida y la interrupción de la limpieza. | Ya no duplica el id. Con otra opción el veredicto difiere del historial (§4). |
| §6 · Copia privada más completa | Compartida [2] y privada [2,2] al agotar espacio solo en #1. El diálogo cuenta dos tanto directamente como tras recargar. Aceptar retira ambas copias. Cancelar conserva las dos elecciones tras dos recargas. | Corregido en 6/6. |
| §7 · Preferencia | Elección privada a margen cero. A 70/74 o fallando el primer `setItem(pref)` se mantiene Diferida, sin marca y con Continuar. A 76 se completa el cambio. | Corregido en 6/6. |
| §8 · Títulos | Reinicio o cambio de modo ordinarios y Entregar en la vista anterior muestran «Sesión no vigente». A 400, tras ambas acciones, Anterior muestra «Examen descartado». Sin resumen ni actividad. | Corregido en 8/8. |
| §9 · Cola | Tras [2,2], fallo en Lección y recarga, apertura de una tercera vista o acierto desde Inmediata. Se conserva el id y las dos elecciones. Al entregar se añade un 2/2 y persiste el intento ajeno. | Corregido en 6/6 con contenido vigente. |

**Control de inyecciones de §2 de V18.** En B se armaron el primer `getItem` o `setItem` de `repaso.entregas` a 600 y 900, pero ninguno de los ocho interceptores saltó. El nuevo escritor ya no toca la base en ese recorrido. Los ocho terminaron en 3. La [regresión incorporada](F:/Proyectos/ProyectoServidor/aprender-v2/scripts/comprobar-ola2-regresiones.mjs:5987) tampoco exige que salte el interceptor. Para probar fallos efectivos, repetí ambos cortes con base 9, respondí en B y fallé la primera lectura o escritura del registro **en A al reintentar Entregar**. Los ocho interceptores saltaron y las ocho recuperaciones acabaron en 12 tras dos recargas.

## Método de reproducción

Trabajé en una extracción temporal. Usé Playwright 1.64.1 y Chromium 160.0.8195.19 por HTTP local, un contexto nuevo por prueba, con el service worker bloqueado en las sondas propias. Las pruebas offline del producto se ejecutan por separado. Usé datos sintéticos en dos perfiles, invitado y Ana. Las parejas de identificadores siguen ese orden y se abrevian a seis caracteres.

- Invitado sin `aprender.perfil` y Ana con `aprender.perfil=ana`. Abrevio las claves omitiendo `aprender.v1.` y el sufijo `.ana` de Ana. `sesion` pertenece a `sessionStorage`. El resto, a `localStorage`.
- Partir de `progreso={"sql-select-y-filtros":{"visto":true}}` y `pref={"repasoDia":20,"objetivoDia":20,"modoRespuesta":"diferida"}`. En `#/repaso`, [2,2] significa elegir la opción 2 de #0, pasar a #1 y elegir 2. Ambas son correctas. Comprobar el borrador antes de entregar. Las preguntas son `sql-select-y-filtros#0` y `sql-select-y-filtros#1`. La actividad es la suma de `dias`. Para empezar con 9, guardar 9 con la fecha local de hoy como única clave del mapa.
- A, B y C comparten origen. Para que B mantenga Inmediata o Interactiva, abrirla y seleccionar el modo antes de abrir A. En A volver a Diferida y responder [2,2]. Para probar copias, abrir C en `#/progreso` antes del fallo. En las pruebas de un único modo se puede inicializar directamente la preferencia correspondiente.
- Margen N significa buscar por bisección entre 0 y 6 000 000 el máximo M que acepta `localStorage.setItem("aux.relleno","x".repeat(n))` y dejar M − N. Medir M de nuevo cada vez. Al liberar solo se retira el relleno. Cortar A a N significa entregar con ese margen, esperar al fallo y liberar antes de otra acción.
- Las excepciones indicadas se lanzan antes de la llamada nativa de `Storage.prototype` en la vista indicada, contando desde 1 solo el método y la clave completa. Registré qué inyecciones se ejecutaron. Una instantánea conserva todas las cadenas de `localStorage` en el punto indicado, cierra la vista escritora y restituye esos bytes antes de abrir la aplicación. Simula una interrupción entre escrituras. No simula la durabilidad del navegador frente a un corte eléctrico.

## 1 · P0 · La recuperación puede perder una respuesta nueva o sumar dos veces las antiguas

### Interrupción antes de guardar la actividad · prueba adicional 1

1. B en Inmediata, A con [2,2], actividad inicial cero. Con métodos nativos, cortar A a **1 425**. M fue 5 219 952 / 5 219 990. Queda una entrega `pendiente`, `a="11111"`, `diasBase=2`, dos intentos correctos y dos tarjetas. La actividad sigue en **0**.
2. Tras liberar, elegir 2 en #0 desde B. Muestra «Bien», aparecen el tercer intento y el tercer acierto y la actividad pasa a **1**. El objetivo sigue en 2.
3. Recargar A dos veces. El registro queda `completa`, hay dos aciertos en #0 y uno en #1, pero la actividad es **2 en vez de 3**. Se reproduce a 1 425 (`bb75b7` / `3ebd4d`), a 1 450 (`8dfe98` / `0c20c4`) y en invitado a 1 400 (`878f22`). A 1 400 Ana aún está en `11100`. A 1 500 ambos completan sin corte.

Al fallar solo el primer `setItem(dias)` de A obtuve el mismo resultado (`c0c078` / `78b905`). Repetí con instantánea tras escribir `11111` y antes de escribir `dias`, cerrando A y recuperando después de responder en B. Se pierde un incremento en Inmediata (`b04c70` / `54634a`) y en Interactiva (`c53f2f` / `4457b3`). Los controles sin respuesta ajena dan 2. Tomando la instantánea después de guardar `dias` y respondiendo en B dan 3.

[El registro del objetivo](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:3219) pone el último bit a 1 antes de escribir el día. [La recuperación](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:3237) eleva el contador hasta ese objetivo si está por debajo. [La respuesta de B](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:9552) incrementa el día sin resolver el objetivo pendiente. El contador 1 de B se absorbe en el 2 reservado por A.

### Actualización desde V18

También probé una entrega iniciada con el [paquete publicado de V18](https://github.com/davidperezvelasco/data-school-site/tree/c33660e) y recuperada con V19 en el mismo origen. Serví el blob `33d934ae1775184699e7d17d8fac76c3dd375b8a` en la primera carga de `assets/paquete.js`. La aplicación de ese despliegue coincide con `1f92d23`. Retiré la sustitución antes de cargar V19.

- En V18, entregar [2,2] y fallar solo el **segundo** `getItem(dias)` posterior al primer `setItem(dias)`. El primer lector verifica la escritura y el segundo falla antes de acreditar el efecto. Quedan `11110`, base 0 y actividad 2. Cerrar la vista y abrir Repaso con V19 sin tocar el almacén. Tras dos recargas hay dos intentos, dos aciertos y **actividad 4** (`16e5a8` / `b34ad5`).
- La instantánea justo después de la escritura nativa del día en V18 también da 4 (`13d0c4` / `0fcbb9`). Partiendo de 9, el 11 guardado pasa a **13**. Recuperar el corte equivalente con el paquete antiguo mantiene 2. V19 también mantiene el total correcto si el corte antiguo ocurre antes de escribir el día o después de acreditar su efecto.

V18 usaba `diasBase` como base y escribía el día antes del bit. V19 [suma el detalle al total actual](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:3252) si aún falta el bit y el diario no acredita el día. **Para cerrar**, distinguir los registros heredados, conservar una prueba por operación y coordinar los demás escritores con la entrega pendiente. Repetir ambos lados del corte, con y sin actividad ajena y con ambas versiones.

## 2 · P0 · La seguridad declarada permite terminar y restaurar una respuesta a medias

1. Activar `seguridadDeclarada:true` en Inmediata o Interactiva. Abrir C en Progreso. En Repaso dejar margen **260** antes de elegir 2 en #0. Pulsar Siguiente sin declarar la seguridad y liberar. No se inyecta ninguna excepción.
2. El intento ya existe. Faltan la tarjeta y la actividad. Desde el aviso descargar la copia. Tiene `rescate:true`, `entregaPendiente:false` y solo progreso, preferencias e intentos. Contestar 2 en #1 y terminar. Muestra «2 de 2 respondidas · 2 correctas» con una sola tarjeta y actividad 1.
3. Importar el rescate en C y confirmar. Restaura tres claves y vuelve a dejar solo el intento de #0 sin tarjeta ni actividad. **4/4** en Inmediata (`8fbada` / `1d2836`) e Interactiva (`9db384` / `680afd`).

En otros **8/8** casos dejé margen 50 después de elegir 2 en #0, declaré la primera seguridad o la omití y avancé antes de liberar. Al terminar y exportar la copia ordinaria, las cinco claves se restauran con dos intentos correctos, solo la tarjeta #1 y actividad 1. Al declarar se produce además `Cannot read properties of null (reading 'dias')` en los cuatro casos. Con espacio y un único fallo de `setItem(srs)` al declarar o avanzar se reproduce el mismo defecto. Si falla solo la lectura del historial al declarar, se programa pero falta el valor de seguridad en el intento.

[La elección](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:9514) aplaza la programación. [Declarar](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:9726) marca la respuesta como programada antes de llamar a `programar` y usa `res.dias` aunque devuelva `null`. [Siguiente](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:9754) y [el cierre](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:8872) también ignoran el fallo. **Para cerrar**, conservar el id pendiente, comprobar la escritura de la seguridad y la programación antes de avanzar o cerrar y proteger tanto el rescate como la copia ordinaria mientras falte un efecto.

## 3 · P1 · Repaso duplica el intento si falla la reversión y la marca no permite recuperarlo

**Prueba adicional 2.** Sin seguridad declarada, en cada modo abrir C en Progreso, dejar margen 260 y fallar solo el primer `removeItem(intentos)` al elegir 2 en #0. Cabe el intento, falla la tarjeta por cuota y salta la excepción al revertir. La interfaz avisa del fallo y deja las tres opciones habilitadas. No cabe la marca `estudio.reconciliar`.

- Liberar y descargar el rescate. Indica `entregaPendiente:false` y contiene el intento aislado. Reintentar la misma elección y recargar dos veces deja dos ids, un acierto y actividad 1. Importar el rescate devuelve un intento sin tarjeta ni actividad. **4/4** en Inmediata (`6876a5` / `decf6d`) e Interactiva (`1a9518` / `dbb9db`).
- Con espacio, la instantánea tras el primer `setItem(intentos)` deja el mismo estado sin marca. La exportación ordinaria de tres claves también se admite al importar, **4/4**.
- Con espacio y fallo del primer `setItem(srs)` y del primer `removeItem(intentos)`, sí cabe la marca. Se rechaza el rescate incompleto, pero el reintento vuelve a duplicar el intento. En Inmediata terminé las dos preguntas y recargué Repaso y Progreso dos veces. Quedaron tres intentos, dos tarjetas y actividad 2 (`01533a` / `9d855c`). La marca sigue bloqueando tanto la exportación como la importación de una copia válida anterior al fallo.

[La transacción](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:275) intenta escribir la marca después de fallar la reversión. Solo contiene tipo y momento. [El detector](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:294) la consulta para [el rescate](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:362) y [las copias ordinarias](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:3312). No encontré una ruta que complete o revierta esa operación y retire la marca. **Para cerrar**, dejar una prueba recuperable antes de la primera escritura parcial, reconciliar por id antes del reintento y habilitar de nuevo las copias tras comprobar el resultado. Una copia legítima de pocas claves debe seguir siendo válida.

## 4 · P1 · Lección anuncia el resultado de una opción y registra la anterior

**Prueba adicional 3.** Abrir `#/c/sql-select-y-filtros` con historial vacío. En #0 pulsar 1 (incorrecta), provocar uno de los cortes indicados, recuperar espacio o reabrir y pulsar **2** (correcta). Verificar el mensaje, la opción persistida y los contadores de la tarjeta antes y después de dos recargas.

| Corte | Id invitado / Ana | Resultado al elegir 2 |
|---|---|---|
| Margen 320 y fallo del primer `removeItem(intentos)` | `6586c6` / `98edf0` | «Respuesta correcta». Queda 1, un fallo y cero aciertos. |
| Sin relleno, fallo del primer `setItem(srs)` y del primer `removeItem(intentos)` | `bdd103` / `a76fcd` | Mismo resultado. |
| Instantánea tras la primera escritura de intentos y reapertura | `f02861` / `6d1a75` | Mismo resultado. |
| Fallo solo en el segundo `setItem(intentos)`, al limpiar la marca, y recarga | `78cb8b` / `d968ed` | El fallo ya tenía tarjeta. La segunda respuesta se anuncia como correcta y desaparece. |

En la última variante Progreso bloquea la exportación y remite a Repaso aunque la marca sea de Lección. Con las dos excepciones y el orden inverso, **2 → 1**, anuncia «Respuesta incorrecta» y guarda un acierto (`3eae0d` / `74cd61`). Repetir 1 → 1 sí deja un único fallo. Con el antiguo margen 260 no cabe el primer intento marcado, de modo que la excepción de borrado **no llega a saltar**. A 320 sí se ejecuta en ambos perfiles. Antes del reintento la vista dice que la pregunta no se dio por respondida.

[La reconciliación](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/v2/vistas/leccion.js:238) recupera el id y la corrección antiguos y devuelve éxito sin procesar la elección nueva. [El veredicto](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/v2/vistas/leccion.js:393) usa el último clic. [La limpieza final](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/v2/vistas/leccion.js:334) ignora el resultado de escritura. **Para cerrar**, hacer que historial, tarjeta y veredicto identifiquen la misma respuesta. Distinguir una limpieza pendiente de una pregunta sin responder y evitar que el siguiente clic se consuma en esa limpieza.

## 5 · P1 · Fallar ambas lecturas de reapertura deja el descarte definitivo tras comunicar un error

1. A con [2,2] y B con Empezar de cero visible. Cortar A a 400. Confirmar `pendiente`, `00000` y ningún efecto.
2. En B dejar margen **1** para reiniciar o **2** para cambiar a Inmediata. La preferencia consume un carácter en el segundo caso. Cabe el cambio a `descartada` y falla el diario por cuota. Fallar las lecturas **tercera y cuarta** de `repaso.entregas` desde la acción. Ambas excepciones saltaron.
3. En cambio de modo aparece «No se ha podido descartar la sesión de forma segura. No se ha cambiado el modo». Sigue Diferida. En ambas acciones quedan [2,2] y el registro terminal `descartada`. Liberar y recargar dos veces B y luego A. La época pasa a 1 y desaparecen las elecciones sin calificación. Se reproduce al cambiar de modo (`91d6c8` / `cf2e79`) y al reiniciar (`8f245f` / `3c8402`).

Con fallo solo de la tercera lectura se reabre y se conserva [2,2] en las cuatro combinaciones. A margen 1 al cambiar de modo, el nuevo orden ya impide cerrar el registro y la tercera lectura no se ejecuta. [La reapertura](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:3035) devuelve falso al agotar dos intentos. Tanto [reiniciar](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:9368) como [cambiar de modo](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:15619) ignoran ese resultado. [El montaje posterior](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:8556) retira el borrador. **Para cerrar**, conservar evidencia recuperable de la decisión hasta que el registro, el diario, el modo y la época sean coherentes. Si el descarte se consumó, la vista debe reflejarlo. Si se cancela, las elecciones deben seguir disponibles tras recargar.

## Revisión transversal

Las sondas propias completaron **208 casos, 104 por perfil**, incluidos controles. Las ocho excepciones de página capturadas corresponden a declarar seguridad con fallo de programación (§2). Las cifras por versión que siguen son aserciones del guion del candidato, independientes de las sondas propias. Revisé los hallazgos históricos y ejecuté la cobertura incorporada. No repetí manualmente todas las variantes de cada informe.

| Antecedentes | Cobertura y resultado |
|---|---|
| [V5](REVISION-ASTRA-OLA2-V5.md) y [V6](REVISION-ASTRA-OLA2-V6.md) · 66 con prefijo V6 | Cierre sin duplicación, agotamiento, huecos en Rutas, lectura de rescate, pestañas en ambos órdenes y simultáneas, copia anterior y confirmación de modo. |
| [V7](REVISION-ASTRA-OLA2-V7.md) · 13 y [V8](REVISION-ASTRA-OLA2-V8.md) · 23 | T34 separado, migración, sesiones en blanco, elección mostrada, descarte e identidad de la sesión posterior. |
| [V9](REVISION-ASTRA-OLA2-V9.md) · 18 y [V10](REVISION-ASTRA-OLA2-V10.md) · 21 | Envíos solapados, migración entre perfiles, adopción, colas incompatibles, revalidación y alternativa sin Web Locks. |
| [V11](REVISION-ASTRA-OLA2-V11.md) · 15 y [V12](REVISION-ASTRA-OLA2-V12.md) · 18 | Diálogos, reinicios, lectura del registro, cuota, entrega heredada, descartes concurrentes y reserva caducada. |
| [V13](REVISION-ASTRA-OLA2-V13.md) · 9 y [V14](REVISION-ASTRA-OLA2-V14.md) · 50 | Lectura SRS, época, diario, recorte, sesión sin id, congelación, desmontaje de T34 y primera copia privada. |
| [V15](REVISION-ASTRA-OLA2-V15.md) · 54 y [V16](REVISION-ASTRA-OLA2-V16.md) · 48 | Pruebas de efectos, reinicio, copias durante una entrega, época única, edición y traslado privado. |
| [V17](REVISION-ASTRA-OLA2-V17.md) · 48 y [V18](REVISION-ASTRA-OLA2-V18.md) · 56 | Pasan los recorridos incorporados para ambos perfiles. Los límites de esas comprobaciones y los cortes adicionales se documentan arriba. |

- **B1.** Pasan el intercambio ordinario entre Lección y Repaso, el historial de cinco, la seguridad por id sin fallos, el cierre y los reintentos de Interactiva. Sigue abierto por §§1–5.
- **B2 y B3.** En otra vista cambié `aprender.perfil` a Pepe y fijé su `repasoDia` en 37. Con invitado o Ana ya fijados, la copia ordinaria y la de emergencia resuelta tras el corte a 600 contienen las cinco cadenas exactas del perfil original. Restaurarlas deja el examen completo, dos tarjetas y actividad 2. El selector global y la preferencia de Pepe se mantienen, 4/4. Pasan también la exclusión de claves ajenas, las lecturas fallidas de emergencia, la validación de copias, la reversión de 200 fichas bajo cuota y el Plan con 0,5, 1 y 1,5 horas. B2 se mantiene. B3 sigue abierto por §§2–4.
- **B4, B6 y B7.** Pasan SQL → Varianza → SQL, respuestas tardías de SQL y CSV, cierre y reapertura de Python, excepción de Worker, limpieza al desmontar, foco de importación y veredicto, paginación y Avanzado con 199 conceptos incluidos los expertos.
- **B5 y [D-055](F:/Proyectos/data-school/DECISIONES.md:138).** Contrasté la [ficha](F:/Proyectos/ProyectoServidor/aprender-v2/contenido/f03/sql-select-y-filtros.md:100), el [script](F:/Proyectos/ProyectoServidor/aprender-v2/.verificacion/sql-select-y-filtros--03.sql) y el [ejercicio](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/v2/vistas/leccion.js:577). En cada perfil ejecuté dos veces cada uno de los cinco editores en la misma página. Los 20 acabaron en `listo`. Antes y después, `SELECT id, cliente, importe, fecha, ciudad FROM pedidos WHERE ciudad IS NULL ORDER BY fecha, id` dio Correcto con Luis, fecha 2024-01-06, ids 2 y 5, importes 80 y 45,25 y ciudad nula. Las [negativas](F:/Proyectos/ProyectoServidor/aprender-v2/scripts/comprobar-ola2-regresiones.mjs:1379) rechazan `= NULL`, desempate invertido, columna omitida, cero filas, importe no numérico y fecha con sufijo.
- **[Rutas](F:/Proyectos/ProyectoServidor/aprender-v2/scripts/comprobar-rutas.mjs:224).** Con huecos, solo constan SQL en el tronco y Calidad de datos en Analista. Los primeros pendientes son Cómo estudiar y SQL subconsultas y CTE. Al desmarcar NumPy coinciden botón y fila. La puerta incluye perfiles simultáneos y móvil.
- **Miniaturas.** Forcé la decodificación de las seis páginas y los 63 detalles en cada perfil. Coinciden URL y ancho en 63/63 pares por perfil, 50 recursos, mínimo 683 px. P54, P58, P62 y P73 miden 1029, 741, 914 y 1077 px.
- **Contenido.** Mismas rutas y bytes en 467/467 fichas de F00–F12 entre archivo y producto. El [manifiesto](F:/Proyectos/ProyectoServidor/aprender-v2/.verificacion/manifiesto.json) enumera 981 scripts distintos para 465 conceptos. Existen los scripts en ambos árboles y las 981 salidas documentales. Solo encontré dos tildes distintas en un comentario de SQL al comparar las líneas de código. Sin evidencia ejecutada quedan `fuentes-y-canales` y `rutas-de-aprendizaje`. El validador cuenta 13 fases, 37 fichas en F11, 817 pares competencia-ficha, 1239 preguntas y 1499 bloques. Los 63 ZIP pasan CRC.

## Procedencia y publicación en lectura

La extracción de `git archive c434200` ya estaba completa al retomar la revisión. El proceso interrumpido había terminado antes de crear `web/`. Verifiqué los 5258 archivos contra los blobs del commit. Coinciden 5253 directamente y cinco scripts PowerShell tras normalizar CRLF. Reanudé desde la compilación, con las dependencias enlazadas en el directorio temporal padre. Node 24.19.0 y Python 3.12.10.

El árbol publicado [data-school-site@0923487](https://github.com/davidperezvelasco/data-school-site/commit/09234876b950a0746169c8a3e8fc8211aa6a5dac) coincide en **583/583** con `web/` del producto, más tres archivos propios del repositorio de publicación. La [ejecución de Pages](https://github.com/davidperezvelasco/data-school-site/actions/runs/50502408042) terminó en `success` para ese SHA. Obtuve HTTP 200 y el blob correspondiente en **7/7** descargas del sitio.

| Archivo servido | Blob Git |
|---|---|
| [Índice](https://davidperezvelasco.github.io/data-school-site/index.html) | `8e7ff9232511e88ec02a91019f11e907fb307eda` |
| [Aplicación](https://davidperezvelasco.github.io/data-school-site/assets/app.js) | `b522b66d97604576a70e3f87ae13ae85d8fa486c` |
| [Paquete cargado por el índice](https://davidperezvelasco.github.io/data-school-site/assets/paquete.js) | `821ea857708b6def9e7ed42420c0bba28d545cb7` |
| [Lección](https://davidperezvelasco.github.io/data-school-site/v2/vistas/leccion.js) | `d5963405066571cee6a3c6b0f1ee4e98667989ed` |
| [Progreso](https://davidperezvelasco.github.io/data-school-site/v2/vistas/progreso.js) | `b8a72ed943ffe740a81f56d7c759a6355515acab` |
| [Inventario](https://davidperezvelasco.github.io/data-school-site/datos/offline.js) | `ef3a97cbe39522b9549729acc836ec6f3131034c` |
| [Service worker](https://davidperezvelasco.github.io/data-school-site/arbol-servicio.js) | `c4586005700d3cd862df6c0b128de9706048800c` |

La compilación limpia coincide en **576/583**. Las cuatro hojas CSS de Lección, Progreso, Rutas y Temario coinciden al normalizar los finales de línea. En `datos/paneles.js` solo cambian las fechas `generado` y `consultado`, del 19 al 22 de diciembre. Cambian también el inventario y el service worker. Verifiqué tamaños y SHA-256 de las 473 entradas de cada inventario, versiones `b78f99c52b1d5e8f98a0` en la extracción y `f15a23668f9cab5b0567` en la publicación. Solo difieren las cinco entradas descritas. El paquete contiene exactamente una vez los bytes de la aplicación en ambas compilaciones.

## Las 17 puertas

Ejecución en serie en la extracción temporal. **17/17 con código de salida 0**.

| Comando | Resultado |
|---|---|
| `npm run build` | 369 figuras, 23 conjuntos, inventario resellado |
| `node generar.mjs --validar` | 467/467, contenido válido |
| `python -I F:/Proyectos/data-school/tools/cifras.py .` | 467/465 en ambos árboles y 63 ZIP |
| `npm test` | Sesión, API aislada 142/142 y 9 recursos HTTP |
| `npm run test:ola2-regresiones` | 649/649, incluidas 56 de V18 |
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

## Avisos no bloqueantes y alcance

- [La descarga de emergencia](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:365) vacía el estado del aviso aunque el JSON esté marcado como incompleto. Conviene explicar la limitación antes de que la persona dependa de ese archivo. El mensaje de reversión fallida también muestra un punto duplicado.
- [La huella de cola](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:3920) usa claves y orden. [La conservación de la cola](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:8564) comprueba existencia, índices y opciones si el contenido ya está cargado. No demuestra equivalencia semántica entre revisiones que reutilicen las mismas claves. El resultado favorable de §9 de V18 se limita a contenido sin cambios.
- La compilación advierte de campos del titular pendientes. Persisten las diferencias reproducibles de fechas y finales de línea descritas arriba. La revisión de miniaturas comprueba carga y correspondencia técnica, sin valoración temática.
- Alcance independiente limitado a Chromium. No probé otros motores, lectores de pantalla, la carga completa de Pyodide desde CDN ni volví a ejecutar los 981 scripts. Los fallos de lectura y reversión se inyectaron donde se indica. Las pruebas de cuota real sin inyecciones se identifican por separado.

**Decisión final · NO-GO.** Para cerrar, comprobar primero la actividad entre versiones y la programación con seguridad declarada. Deben pasar también la recuperación de Repaso sin duplicación ni bloqueo permanente de copias, la coherencia de Lección al cambiar de opción y la reapertura tras fallo sostenido. Incorporar estos recorridos en ambos perfiles, verificando el estado después de recargar, reintentar e importar.
