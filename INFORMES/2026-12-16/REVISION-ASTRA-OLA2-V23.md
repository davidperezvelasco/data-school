# Data School · Verificación independiente de Astra · Ola 2 · V23

**22 de diciembre de 2026 · NO-GO en `1890041`**

Hay **cuatro bloqueantes P0 y uno P1** en B1 y B3. Se puede restaurar una copia con actividad de más o de menos, perder una respuesta de una vista abierta o puntuar dos veces una respuesta rescatada. El cierre y la navegación funcionan en el orden exacto de [V22](REVISION-ASTRA-OLA2-V22.md). Si la última pestaña pendiente se cierra después de terminar en la otra, el perfil puede quedarse sin exportación ni importación.

| V22 | Qué se corrigió | Qué sigue bloqueando |
|---|---|---|
| §1 · P0 | El examen de dos preguntas se recupera con 11 en ambos órdenes, también desde V18. | La reserva previa a la tarjeta sobrevive al descarte del intento. Se restauran 11 en vez de 10. |
| §2 · P0 | La ventana clonada ordinaria conserva el intento. Cuatro lecturas fallidas frenan Siguiente. | Lección o un fallo de lectura del registro de vistas pueden expulsar el intento vivo. Siguiente lo da por válido. |
| §3 · P0 | El rescate simple conserva los totales y el caso de seguridad de V22 deja de duplicar. | Una respuesta intercalada tras rescatar o una lectura fallida de operaciones vuelven a duplicar el acierto. El resumen simple también falla. |
| §4 · P1 | Cerrar antes de terminar en otra pestaña y salir y volver en la misma funcionan. | Si la vista abandona Repaso y otra termina, la limpieza puede no volver a ejecutarse. |
| §5 · P0 | Se respeta la fecha en los cortes tras tarjeta y día. V20 ambiguo bloquea la copia. | La marca de actividad se escribe antes del contador. Un corte intermedio permite restaurar 8 en vez de 9. |

## Alcance y método

Revisé el [diff completo](https://github.com/davidperezvelasco/muestra/compare/f126c26...1890041) desde `f126c26bf0c80a6961457a1fc78069c2eb5566ed` hasta `1890041230b4b6211fe069326134a2067ffb7192`, HEAD de `v2/ola-1` y de su referencia local de origen. Cambian [app.js](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js) (+126, −54) y [las regresiones](F:/Proyectos/ProyectoServidor/aprender-v2/scripts/comprobar-ola2-regresiones.mjs:309) (+5, −5). `git diff --check` limpio. Contrasté los informes V5–V22 y las [correcciones declaradas](OLA-2-ASTRA-CORRECCIONES.md) en `main@d3899a22400b56e2627a85a0106d458f561fdbd2`.

Compilé un ZIP de `git archive` en un directorio temporal con las dependencias instaladas, Node 24.19.0 y Python 3.12.10. De sus 5258 ficheros, 5253 coinciden con los blobs de Git y los cinco PowerShell restantes coinciden al normalizar CRLF. Las pruebas que generan artefactos se ejecutaron fuera de los repositorios.

Reutilicé los guiones auxiliares de V22, añadí cortes en el nuevo registro y varié el orden de las acciones. Playwright con Chromium 160.0.8195.19, servidor local, contexto nuevo por caso y service worker bloqueado salvo en las puertas que lo prueban. Los cuatro cruces son Inmediata e Interactiva en invitado y Ana. Para Ana, `aprender.perfil=ana` y sufijo `.ana` en las claves `aprender.v1.*`. En ambos perfiles, SQL marcado visto, `repasoDia=objetivoDia=20`. Las preguntas #0 y #1 de `sql-select-y-filtros` se aciertan con la opción 2. A y B son vistas de Repaso del mismo perfil, C es Progreso abierto antes del corte.

Un corte reproduce las cadenas exactas de localStorage en la frontera indicada, cerrando al autor y reponiendo la captura en otra vista. Es una simulación lógica de interrupción. Los fallos de lectura y escritura lanzan excepciones por método, clave y ordinal dentro de la acción. La cuota se llena de verdad por bisección. Para la migración se sustituye solo el paquete de la vista antigua por el de [V18](https://github.com/davidperezvelasco/data-school-site/tree/c33660e) o [V20](https://github.com/davidperezvelasco/data-school-site/tree/f0a7000). El cambio de día adelanta 24 h el reloj de la vista indicada. «Restaurada» significa dos recargas de C, exportación desde Progreso, importación confirmada y dos nuevas recargas.

## 1 · P0 · El objetivo reservado se consolida aunque el intento se retire

**Control favorable.** Partiendo de 8, A entrega [2,2] en Diferida. Se corta tras su día, B responde #0 y se corta después de `srs`. Al exportar en C, fallar las dos primeras lecturas de `intentos` fuerza la recuperación de la entrega antes de completar el intento. Con y sin el fallo, en el candidato y en V18, quedan tres ids, tres aciertos y 11. También pasa al cortar antes del día de A o tras el día de B en el candidato. Los seis recorridos en los cuatro cruces restauran 11 en 24/24. El [cambio de cálculo](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:3379) evita el 12 de V22.

**Reproducción pendiente de V22.** A entrega solo #0 en Diferida y se corta justo antes de escribir `dias`. B, abierta previamente, responde #0. Se captura el estado justo después de la escritura indicada al responder en B. Se recupera en C. Si falta la tarjeta de B, se resuelve la única pregunta restante (#1) en Repaso antes de restaurar.

| Última escritura de B | Resultado restaurado desde base 8 |
|---|---|
| `intentos` | 10 con dos aciertos, 4/4 |
| `repaso.entregas` | **11 con dos aciertos y dos ids**, 4/4 |
| `srs` | 10 con dos aciertos de #0, 4/4 |
| `srs` o `dias` y recuperación inversa | 10 con dos aciertos de #0, 8/8 |

La [reserva](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:643) sube el objetivo a 10. Se [persiste antes de las operaciones y la tarjeta](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:10034). C llega a 10 con solo el acierto de A y bloquea la primera copia. Al responder #1 se [retira el intento incompleto](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:3511) y se permite copiar el 11. Falta vincular la reserva a un efecto comprobable o deshacerla al retirar el intento.

## 2 · P0 · Un id ausente aún se considera una respuesta programada

Con seguridad activada, abrir B desde A con `window.open(location.href, "_blank")`. Elegir en A y dejar pendiente, resolver las dos en B y después declarar y terminar en A. El caso ordinario con sessionStorage clonado y el de dos pestañas independientes restauran cuatro ids, cuatro aciertos y actividad 4 en 8/8. Al omitir la seguridad haciendo fallar las lecturas 1–4 de `intentos`, se muestra el error en la pregunta 1 y se bloquean las copias en 4/4. En seis vistas abiertas antes de contestar, A elige, las otras cinco eligen y declaran y A declara y termina. Se conservan cinco entradas de #0, seis aciertos acumulados en esa tarjeta y actividad 7 contando #1 en 4/4.

**Pérdida sin fallos de almacenamiento.** A elige #0 y deja pendiente la seguridad. Abrir cinco veces la Lección SQL en vistas nuevas, acertar #0 en cada una y cerrar cada vista. La [escritura de Lección](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/v2/vistas/leccion.js:325) conserva las cinco últimas entradas sin proteger la de A. Declarar en A falla, pero Siguiente permite terminar con «2 de 2 respondidas · 2 correctas». La copia conserva solo los cinco aciertos de Lección en #0 y uno en #1. De base 8 se pasa a 9, falta el incremento de Repaso de #0.

**Registro de vistas.** En el recorrido clonado, comprobar que A figura en `vistas` justo antes de pulsar el último Siguiente en B. Hacer fallar solo la primera lectura de esa clave en ese clic. [El lector](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:140) devuelve un mapa vacío y [la limpieza](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:3584) borra el pendiente de A. Ambas sesiones muestran 2/2. Se restauran tres ids, tres aciertos y 11 desde 8 en 4/4. [Siguiente](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:10266) aún marca como programada la respuesta si pudo leer el mapa pero ya no encuentra el id. Debe exigir prueba positiva antes de avanzar.

**Ventana nueva, sin inyección de fallos.** Invertir los papeles. La ventana recién abierta elige y deja pendiente #0. La original resuelve ambas preguntas antes del primer segundo de la nueva, usando clics DOM consecutivos. La ventana nueva intenta declarar y termina. Se pierde su primer id en 4/4, por ejemplo `065995` en invitado. Ambas muestran 2/2 y vuelve a restaurarse 11 en vez de 12. Comprobé que en los cuatro casos el id de vista figuraba en el intento y faltaba en `vistas`. El [registro inicial](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:166) se llama antes de inicializar [CLAVE_VISTAS](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:196). La excepción se absorbe y la primera alta válida depende del temporizador. La caducidad de 30 s tampoco acredita por sí sola el cierre de una pestaña suspendida.

**Reintento tras las cuatro lecturas fallidas.** En Inmediata se habilitan tres opciones. Volver a elegir 2, declarar «poco» y terminar #1 muestra **«2 de 2 respondidas · 3 correctas»** en ambos perfiles. La copia contiene dos ids, dos aciertos y total 10 desde 8. En Interactiva quedan cero botones habilitados en la pregunta, sin declaración ni Siguiente. Se puede recuperar recargando y resolviendo las dos de nuevo. El primer guion agotó la espera de la opción en ambos perfiles. Repetí registrando explícitamente los controles antes de recargar.

## 3 · P0 · El rescate reconoce solo el último intento de la tarjeta al reintentar

Partir de 8, sin tarjetas ni historial. En A fallar el primer `setItem(dias)` y el primer `removeItem(srs)` al acertar #0. La reversión se interrumpe. Quedan la tarjeta, el id y la marca de reconciliación.

1. **Rescate simple.** Descargar en A o exportar en C antes de reintentar. Elegir otra vez 2 y terminar #1. La copia restaurada ya tiene dos ids, dos aciertos y total 10, pero muestra **una correcta de dos** en los ocho casos. [La rama que reconoce la tarjeta](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:9960) omite el incremento de `aciertosSesion` y la actualización de reintentos que sí ejecuta la [rama anterior](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:9950).
2. **Intercalar B después del rescate de C.** B ya estaba abierta. Acertar también #0 en B antes del reintento de A. Terminar #1 solo en A. La copia restaurada da **12 en vez de 11** en 4/4. Hay tres ids y tres aciertos en #0 y uno en #1. En invitado, por ejemplo, A creó `edf317`, B creó `7528e6` y A volvió a crear `abc569`. [Se guarda el id de A al fallar](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:10042), pero se comprueba únicamente contra `ultimoIntento`, que ya es el de B.
3. **Seguridad entre pestañas.** Elegir 2 en A y B. Provocar el doble fallo al declarar «poco» en A. Declarar «mucho» en B, repetir «poco» en A y terminar #1 en A. Sin otro fallo, el control de V22 conserva las dos declaraciones y cuenta tres aciertos en 4/4. Si fallan las lecturas 1 y 2 de `estudio.operaciones` al declarar en B, [se sustituye el registro por un mapa vacío](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:9179). La copia conserva los ids `df3879` y `2c1e4b` con sus declaraciones en #0, pero **tres aciertos para esos dos ids**. Con #1 hay cuatro aciertos y actividad 11 desde 8. Reproducido en 4/4.

La tarjeta huérfana de V20 sigue corregida. Con base 0 y el doble fallo en V20, cerrar A y responder en B con el candidato permite restaurar un intento, un acierto y actividad 1 sin marca en 4/4. También pasan volver a declarar, omitir y repetir después de que se rechace un rescate incompleto en el candidato. Ante una lectura incierta del registro se debe conservar el original y reintentar sin efectos. El id rescatado debe reconocerse aunque haya cambiado la última tarjeta.

## 4 · P1 · Las copias dependen de qué pestaña termina primero

Descargar una copia inicial en C. Con seguridad activada, A elige #0 sin declarar. En cada caso se comprueban exportación e importación desde C después de dos recargas.

| Continuación | Resultado en los cuatro cruces |
|---|---|
| Recargar A dos veces sin completar | Sigue pendiente. Ambas operaciones bloqueadas. |
| Tras recargar, terminar en el mismo modo, entregar en Diferida o resolver #0 en Lección y #1 en Repaso | Se desbloquean las copias en las tres variantes. |
| Cerrar A y después resolver ambas preguntas en B | Dos ids completos, dos aciertos, actividad 2 y copias disponibles. |
| Ir a Progreso, volver a Repaso en A sin recargar y terminar | Dos ids completos, dos aciertos, actividad 2 y copias disponibles. |
| Resolver ambas en B mientras A está en Repaso y **después** cerrar A | Tres ids, dos aciertos, una respuesta pendiente. Ambas operaciones bloqueadas. |
| Ir de A a Progreso, terminar en B y después cerrar A | Mismo bloqueo, también si se intenta exportar mientras A sigue en Progreso. |

En las dos últimas variantes esperé al alta de A, cerré A después del resumen de B y adelanté el reloj de C 61 s antes de recargar. De base 8 se llega a 10, pero quedan bloqueadas ambas operaciones en 8/8. [Salir del documento](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:154) solo retira la vista. Se limpian pendientes [al terminar una sesión](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:9268) o [al entregar](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:9615). [Preparar la copia](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:3595) no reevalúa el abandono. La limpieza debe poder ejecutarse también después del último cierre, sin confundir una lectura fallida o una vista viva con una salida.

## 5 · P0 · La prueba de actividad se adelanta a la escritura del día

**Cortes ordinarios y concurrencia.** Con base 8 el día 22, acertar #0 y cortar tras `srs` o tras `dias` permite recuperar el 23 con 9 el día 22 y sin entrada el 23 en 8/8. En la secuencia de V22, B declara «poco» en #0 y deja #1 elegida. A declara «mucho» en #0 y se corta tras `srs`. B declara en #1 antes de recuperar A. El resultado es 11, también con recuperación previa de A o corte tras su día. Si B declara el 23 quedan 10 el día 22 y 1 el 23. Pasan las 16 restauraciones.

**Interrumpir después de guardar `a:<id>` y antes de escribir `dias`.** Sin entrega diferida ni otra operación, capturar el segundo `setItem(estudio.operaciones)` al acertar #0, o al declarar tras elegir. En ambos casos ya hay una tarjeta y las marcas `c:<id>` y `a:<id>`, pero el contador sigue en 8. También se llega a ese estado cortando primero tras `srs` y después en la primera escritura de operaciones durante el rescate desde C.

| Punto de interrupción | Ejemplo | Resultado tras recuperar y restaurar |
|---|---|---|
| [Respuesta directa](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:10037) | `a91549` | 8 con un acierto, 4/4 |
| [Declaración](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:9235) | `d0faa8` | 8 con un acierto, 4/4 |
| [Rescate](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:3479) | `fd9107` | 8 con un acierto, 4/4 |

El resultado esperado es 9 el día 22. En las dos primeras variantes se recupera al día siguiente. En la tercera la primera reapertura ya limpia el pendiente el mismo día y se vuelve a comprobar la copia el 23. [La reconciliación](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:3472) acepta la marca sin verificar el efecto. [La reversión](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:315) se ejecuta ante un error devuelto, pero no puede actuar si el proceso se interrumpe entre claves. Hace falta que el contador y la prueba de aplicación se confirmen juntos o que la recuperación distinga de forma inequívoca una intención de un efecto ya aplicado.

**Migración V20.** Al faltar las nuevas marcas, el candidato conserva el pendiente y bloquea la exportación en 16/16, con 8 si se cortó tras la tarjeta o 9 si se cortó tras el día, tanto el 22 como el 23. Se evita la duplicación y el cambio de fecha de V22. La ambigüedad persiste. Resolver la única pregunta disponible (#1) deja ambos mapas de tarjetas con un acierto por pregunta, pero siguen bloqueadas exportación e importación en 8/8. Conviene ofrecer una resolución explícita para estos perfiles. El aviso de terminar o recargar no resuelve este estado.

## Revisión transversal

| Historial | Comprobaciones |
|---|---|
| V5–V6 | Cierre, agotamiento, huecos, rescate, entrega diferida concurrente, cambio de modo y restauración. |
| V7–V10 | Ediciones y migración de T34, elección simultánea, adopción, revisión visible, navegación, perfiles y alternativa sin Web Locks. |
| V11–V14 | Diálogos, reinicios, reserva caducada, lecturas fallidas, época, entregas heredadas sin id, recorte y primera copia privada. |
| V15–V18 | Prueba del intento y los efectos, diario, actividad intercalada, reversión, restauración, títulos, colas y recuperación privada. |
| V19–V22 | Sondas adicionales de B1 y B3. Repetí V20 §5 con margen 400, reinicio a 1 o cambio a Inmediata a 2, lecturas 3 y 4 y segunda escritura del registro fallidas. En 4/4 se reabre [2,2] y se entrega el mismo id con actividad 2. |

- **B1 y B3.** Pasan los recorridos ordinarios Lección ↔ Repaso, la validación de copias y la reversión de la importación. En el caso de §1 con una pregunta medí un crecimiento hasta la escritura del día de 577 caracteres en invitado y 581 en Ana. Con un carácter menos se revierte B y A se recupera con 9. Con el margen medido o uno más quedan dos intentos y 10 en los cuatro cruces. En V18 con base 0 y dos preguntas, antes o después del día, dos respuestas adicionales en B dejan cuatro aciertos y actividad 4 en 8/8. Si se rechaza la escritura de coordinación quedan solo los dos efectos de A.
- **B2.** Con el selector global cambiado a Pepe en otra pestaña, la copia ordinaria y el rescate con margen 600 conservan las cinco claves presentes del perfil inicial. Tras importar siguen las dos tarjetas y la actividad 2, Pepe y su preferencia 37 intactos en 4/4. Pasan las preferencias del Plan de 0,5, 1 y 1,5 horas.
- **B4, B6 y B7.** Pasan SQL → Varianza → SQL, éxito y error tardíos, CSV lento, excepción síncrona de Worker, cierre, reapertura y desmontaje de Python, foco en importación, veredicto y paginación. Avanzado coincide con 199 conceptos incluidos los expertos.
- **B5 y [D-055](F:/Proyectos/data-school/DECISIONES.md:138).** Coinciden la [ficha](F:/Proyectos/ProyectoServidor/aprender-v2/contenido/f03/sql-select-y-filtros.md:100), el [script](F:/Proyectos/ProyectoServidor/aprender-v2/.verificacion/sql-select-y-filtros--03.sql) y el [ejercicio](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/v2/vistas/leccion.js:585). Ejecuté dos veces cada uno de los cinco editores en ambos perfiles, 20/20 en `listo`. Antes y después, `SELECT id, cliente, importe, fecha, ciudad FROM pedidos WHERE ciudad IS NULL ORDER BY fecha, id` devuelve Correcto con Luis, fecha 2024-01-06, ids 2 y 5, importes 80 y 45,25 y ciudad nula. Se rechazan `= NULL`, el desempate inverso, la columna omitida, cero filas y los valores inválidos de importe y fecha.
- **[Rutas](F:/Proyectos/ProyectoServidor/aprender-v2/scripts/comprobar-rutas.mjs:224).** Con huecos se cuentan SQL en el tronco y Calidad de datos en Analista. Los primeros pendientes son Cómo estudiar y SQL subconsultas y CTE. El desmarcado intermedio enlaza el hueco correcto. Pasan las dos pestañas y el recorrido móvil.
- **Miniaturas.** Forcé la decodificación en seis páginas y 63 detalles por perfil. URL y ancho coinciden en los 126 pares. Hay 50 recursos, mínimo 683 px. P54, P58, P62 y P73 miden respectivamente 1029, 741, 914 y 1077 px.
- **Contenido.** 467/467 fichas de F00–F12 con las mismas rutas y bytes. El [manifiesto](F:/Proyectos/ProyectoServidor/aprender-v2/.verificacion/manifiesto.json) contiene 981 scripts distintos para 465 conceptos con sus 981 salidas documentales. En la comparación de scripts observé diferencias de terminación y dos tildes en un comentario de SQL. Sin evidencia ejecutada quedan `fuentes-y-canales` y `rutas-de-aprendizaje`. El validador cuenta 13 fases, 37 fichas en F11, 817 pares competencia-ficha, 1239 preguntas y 1499 bloques. Los 63 ZIP pasan CRC.

## Publicación comprobada en lectura

El árbol de [data-school-site@f3c6fe5](https://github.com/davidperezvelasco/data-school-site/commit/f3c6fe502a4ba47fcd7fed26440dbe3d417b38b0) coincide en los 583 blobs del directorio generado del producto, más tres ficheros propios de publicación. Obtuve HTTP 200 y blob correcto en 7/7 descargas del [sitio](https://davidperezvelasco.github.io/data-school-site/) para índice, aplicación, paquete, Lección, Progreso, inventario y service worker. Se sirven la aplicación `5afdf27`, el paquete `843cf75` y Lección `86e12e1`.

La compilación del ZIP coincide en 577/583. Las hojas CSS de Lección, Progreso, Rutas y Temario coinciden al normalizar los saltos de línea. Cambian también el inventario y el service worker. Verifiqué tamaños y SHA-256 de las 473 entradas de cada inventario, versiones `cd7de118e64b1831e30a` en la extracción y `3e0181f484a14acacb00` en publicación. El paquete contiene una vez los bytes de la aplicación en ambas compilaciones.

## Puertas ejecutadas · 16/17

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
| `npm run test:offline` | **Falla tres veces** al comparar localStorage, a 320, 1440 y 1440 px |
| `npm run test:tipografia` | 69/69 |
| `npm run test:usabilidad` | 131/131 |
| `npm run test:interfaz` | 21/21 |
| `npm run test:estados` | 38/38 |
| `node scripts/comprobar-portada.mjs` | 48/48 |
| `node scripts/comprobar-rutas.mjs` | 131/131 |
| `node scripts/comprobar-proyectos.mjs` | 87/87 |

**Diagnóstico offline.** [La comparación](F:/Proyectos/ProyectoServidor/aprender-v2/scripts/probar-offline.mjs:204) incluye cada clave ajena a los paquetes. En una copia auxiliar de la prueba con espera de 1,1 s a 320 px solo cambió `aprender.v1.vistas`. En otra sin espera adicional registré el mismo cambio a 320 px, de `1797958854624` a `1797958855624`, y ninguna diferencia a 1440 px. La variante que excluyó solo esa clave pasó 100/100. El temporizador de cada vista actualiza esa marca cada segundo. No observé pérdida de datos de estudio al eliminar material. La puerta oficial sigue roja y debe distinguir los datos personales del registro temporal.

## Avisos no bloqueantes y límites

- La [prueba modificada de historial](F:/Proyectos/ProyectoServidor/aprender-v2/scripts/comprobar-ola2-regresiones.mjs:339) ahora exige seis entradas mientras hay pendientes. Después de cerrar y recargar solo comprueba que permanece el id de A. Conviene verificar también los ids que deben sobrevivir, la actividad restaurada y el límite final. En [el recorte](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:357), `slice(-0)` conserva todo el resto si ya hay cinco fijos. Lección y Diferida aún usan recortes distintos.
- El mapa de operaciones acumula dos entradas por respuesta programada sin una política visible de retirada. Conviene medir el crecimiento y mantener la prueba necesaria para recuperar intentos. El [guion de copia privada](F:/Proyectos/ProyectoServidor/aprender-v2/scripts/comprobar-ola2-regresiones.mjs:6313) aún espera cualquier opción visible tras Siguiente. La prueba pasó en los dos perfiles. El build mantiene el aviso de datos del titular pendientes.
- La matriz adicional comprende 354 recorridos completos seleccionados, 286 de los guiones anteriores y 68 específicos de V23, sin excepciones de página en esos recorridos. Excluí las repeticiones de preparación, incluida una espera de descarga tras terminar una sesión V20 y dos esperas de una opción deshabilitada en Interactiva. Repetí registrando la disponibilidad de los controles y comprobando las copias desde Progreso. Los resultados incluyen fallos funcionales reproducidos. No repetí manualmente cada variante histórica.
- Chromium con perfiles sintéticos. No probé otros motores, lectores de pantalla ni la descarga completa de Pyodide desde CDN. Verifiqué la correspondencia técnica de las miniaturas, sin valoración temática. Revisé el inventario de evidencias sin volver a ejecutar los 981 scripts.

**Decisión final · NO-GO.** Para cerrar, repetir los cinco apartados con restauración real de las copias. Cada respuesta debe conservar su identidad y producir exactamente una tarjeta actualizada y un incremento en la fecha correcta. La pantalla debe coincidir con los efectos persistidos, incluso tras rescatar o reintentar. Debe poder recuperarse la copia tras el último cierre sin eliminar intentos vivos. Incorporar estas fronteras a las regresiones y recuperar una puerta offline estable.
