# Data School · Verificación independiente de Astra · Ola 2 · V26

**22 de diciembre de 2026 · NO-GO en `1236e78`**

**No cerrar la Ola 2.** Pasan las 17 puertas. La actividad todavía pierde unidades después de una devolución, la importación interrumpida conserva el total anterior sin los intentos ni las tarjetas que lo justificaban y una pestaña cerrada puede impedir tanto la exportación como la restauración. Se ha corregido la excepción de «Siguiente». El avance con una vista sin alta sigue dependiendo del tiempo transcurrido.

| Seguimiento de [V25](REVISION-ASTRA-OLA2-V25.md) | Resultado | Decisión |
|---|---|---|
| §1 · Reservas y actividad | Mejoran los cortes originales. Tras devolver y hacer otra entrega diferida, el total cae de 10 a 9 al recargar. | **P0 abierto** |
| §2 · Siguiente y vistas | Se muestran el aviso y las opciones. Una vista viva sin registro pierde el id a los 11 segundos. | **P1 abierto** |
| §3 · Rescate | Se acredita la elección original una vez, incluso si se pulsa otra opción. | Cerrado en la matriz |
| §4 · Copias y baja | La actualización desde V24 funciona. Agotar las bajas aún bloquea las dos operaciones. | **P0 abierto** |
| §5 · Importación y legado | Ambos cortes restauran 10 sin respuestas. V23 recupera 9. V20 queda pendiente. | **P0 abierto** |

## Alcance y método

Leí el [diff completo](https://github.com/davidperezvelasco/muestra/compare/b349339...1236e78) desde `b349339ed9523ae493ceac24d086d7088b9e3c7f` hasta `1236e7827587eb7f6fa9ced47ce4bfa7e840dcb2`, HEAD de `v2/ola-1`. Cambian [app.js](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js) y [progreso.js](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/v2/vistas/progreso.js), +91 y −25, sin cambios de pruebas. `git diff --check` limpio. Contrasté los informes V5–V25 y las [correcciones declaradas](OLA-2-ASTRA-CORRECCIONES.md) en `main@52ec71b8ae7b560ebcd28727bcc5efd110b795b3`.

Ejecuté el build, las puertas y las sondas en una extracción temporal de `git archive`. Los 5258 ficheros corresponden al árbol de Git, 5253 directamente y cinco PowerShell al normalizar CRLF. Usé las dependencias instaladas, Node 24.19.0, Python 3.12.10 y Playwright con Chromium 160.0.8195.19. Reutilicé sondas de V25 y añadí cortes, fallos y continuaciones. Registré 458 ejecuciones adicionales, incluidas variantes y repeticiones. Cuatro esperas agotadas se explican al final. Cada caso usa un contexto aislado y servidor local. Las sondas bloquean el service worker. La puerta offline sí instala el trabajador y corta el servidor.

**Cuatro cruces** son Inmediata e Interactiva en invitado y Ana. Para Ana se usa `aprender.perfil=ana` y sufijo `.ana`. SQL visto, `repasoDia=objetivoDia=20`. En `sql-select-y-filtros`, la opción 2 acierta #0 y #1. A y B son pestañas de Repaso del mismo perfil y C es Progreso. Base 8 el día 22 salvo indicación.

Un corte lógico captura las cadenas de localStorage en la frontera indicada y las repone tras cerrar al autor. Conserva su última marca de vista. Con baja, primero restauro la instantánea en el autor y luego lo cierro. Los fallos lanzan excepciones por método, clave y ordinal dentro de la acción. En migraciones sustituyo el paquete de la pestaña antigua. «Restaurado» en las sondas de corte requiere dos recargas en C, descarga, importación confirmada y otras dos recargas. Distingo ese resultado del contador visible o de una descarga bloqueada.

## 1 · P0 · La corrección de un día revierte actividad posterior

**Preparación común.** Abrir C y B. En A cambiar a Diferida y entregar solo #0. Cortar antes de escribir `dias`. En B, abierta antes del cambio de modo, acertar #0 y cortar tras la primera escritura de **E** (`repaso.entregas`) u **O** (`estudio.operaciones`), antes de SRS. Recuperar A en C. Si se indica #1, reabrir Repaso, elegir el modo del cruce y acertarla, salvo indicación expresa de Diferida.

**Regresión confirmada tras O.** Con baja de B, adelantar C 61 s, recargar y exportar. La recuperación de A lleva el contador a 10, la devolución lo deja correctamente en 9. Abrir Repaso, elegir **Diferida** y entregar #1. Hay dos entregas completas, dos aciertos y 10 actividades. Tras cerrar, recargar C y repetir el ciclo de copia quedan **9 y dos aciertos en 4/4**. En la traza `a5bead40`, la segunda entrega `5c0b5a4c` escribió 10 mientras `__dias` seguía en 9 y `__forzarDias["2026-12-22"]` seguía activo.

[La devolución](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:3557) fuerza la fecha sin caducidad. [La entrega](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:3423) actualiza el mapa público. Tanto [la sincronización](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:341) como [la fusión](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:358) vuelven a imponer el valor anterior aunque haya un incremento legítimo. Limitar la corrección a la escritura pendiente de ese id y darla por terminada una vez verificada. Probar siempre un escritor posterior de cada modo.

**Dos pérdidas tras E.** La reserva sin marca vuelve a restarse en los cuatro cruces de cada una de estas dos pruebas.

1. En C pulsar Exportar y cortar justo antes de escribir `dias` durante la recuperación de A. La entrega `87529af9` tenía `diasObjetivo=10`, base 8 y la reserva `afab53da` sin operación. [El cálculo](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:3394) descuenta una unidad. [El guardado](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:3415) sustituye 10 por 9 y conserva la misma reserva. Al reabrir, el cálculo vuelve a descontarla, la entrega se da por completa con 8 y acertar #1 solo lleva el total a **9 en lugar de 10**. El control equivalente tras O conserva 10 en 4/4.
2. En la primera exportación de C tras E, fallar las lecturas 4 y 5 de `estudio.operaciones`. Se escribe correctamente 9, pero [el cierre](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:3483) vuelve a copiar las reservas sin filtrar cuando agota las dos lecturas. La entrega `dd610837` queda completa con la reserva `230e76f1`. Al responder #1, [la devolución](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:3552) deduce una unidad de más y se restauran **9 con dos aciertos**. Con una sola lectura fallida se restauran 10.

Conviene persistir juntos el objetivo y las reservas que lo componen. Si no se puede comprobar la inclusión de una reserva, reintentar sin declarar completa la entrega. La marca de devolución no evita repetir un ajuste que se hizo antes de crearla.

| Recorrido de V25 | Resultado tras recuperar en los cuatro cruces |
|---|---|
| Con baja, solo #0, exportar enseguida | Bloqueo temporal. E muestra 9 y O muestra 10. |
| Con baja, solo #0, reloj de C +61 s | 9 restaurado con un acierto en 8/8 entre E y O. |
| Sin baja, solo #0, reloj de C +61 s | Exportación bloqueada en 8/8. E muestra 9 y O muestra 10. Véase §4. |
| E u O y responder #1 | 10 restaurado con dos aciertos en 8/8. |
| O y cortar tras la primera escritura de operaciones, días o entregas al devolver, reintentar #1 | 10 restaurado en 12/12. |
| E y cortar en la primera escritura de operaciones o días al responder #1 | 10 restaurado. En E ya no se escribe una devolución normal. El corte en operaciones precede a la tarjeta de #1 y se reintenta. Al cortar en días ya está acreditada. |
| E y fallar la primera lectura de entregas al responder #1 | 10 restaurado. Agotar las tres lecturas deja 10 con un pendiente adicional y la exportación bloqueada mientras sobrevive la marca de B. |
| B interrumpida tras SRS o días, fallar lecturas 1 y 2 de intentos en C al exportar | 10 restaurado y dos aciertos. |
| Entrega de dos preguntas y una respuesta adicional, orden normal o inverso, incluso iniciando con [V18](https://github.com/davidperezvelasco/data-school-site/tree/c33660e) | 11 restaurado, dos aciertos en #0 y uno en #1 en los 24 recorridos. |

## 2 · P1 · Siguiente se recupera, pero una vista viva puede perder su intento

**Siguiente.** Con seguridad activada, elegir 2 en #0 y fallar las lecturas 1–4 de `intentos` desde el primer «Siguiente». En 4/4, [el manejador](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:10485) usa `modo`, muestra el aviso de guardado y habilita las tres opciones sin lanzar `ReferenceError`. El primer clic consume 1 y 2. Al repetir la respuesta y declarar, quedan de momento dos ids en #0, uno pendiente y el nuevo acreditado. Si se intenta exportar sin terminar #1, la vista viva bloquea la copia. Al terminar #1 se restauran 10 y dos aciertos en 4/4. **Cambia el id original** incluso cuando se vuelve a pulsar 2. En un caso pasa de `dfe8cb` a `8fd5a9`. El manejador elimina la referencia de `respuestas` al fallar, la nueva elección crea otro intento y el cierre retira el anterior. No observé doble puntuación en esta recuperación.

**Vista sin registro.** Abrir C y B. Impedir en A las escrituras de `vistas` desde la carga. Elegir 2 en A sin declarar. Si B termina enseguida y A declara y avanza, se restauran 11 y tres ids en 4/4. También se consigue al fallar solo las tres primeras escrituras. Repetir con A abierta y esperar **11 s reales** antes de que B responda. En 4/4 B elimina el id de A al terminar. A muestra «No se ha podido guardar» al declarar y vuelve a las opciones al pulsar «Siguiente». Tras restaurar solo hay 10 y los dos ids de B. El mismo resultado se reproduce en 4/4 sin esperar, adelantando 61 s el reloj con Playwright desde B tras la elección de A. Por ejemplo, el id `eab83` ya no está en la lista después de la espera real.

[La limpieza](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:3789) presupone que una vista ausente del mapa está viva durante diez segundos desde la elección. Al superar ese umbral la elimina incluso si sigue abierta. Si existe la entrada, en cambio, basta con la ruta de Repaso para protegerla indefinidamente. El alta puede agotar sus [tres intentos](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:149) sin informar de ello. Para cerrar, comprobar la propiedad del pendiente antes de retirarlo y permitir que el autor recupere su elección si el alta no pudo confirmarse. Un plazo por sí solo no distingue ambos casos.

**Controles.** Con registro y un adelanto de 61 s después de elegir en A, terminar B conserva el intento de A. También funciona el reintento tras fallar solo la primera escritura del alta en 4/4. Tras un alta correcta e inhibiendo renovaciones durante 31,5 s reales en invitado Inmediata se restauran 11, tres ids y sus aciertos. Con ventana clonada y las dos sesiones terminadas se restauran 12 y cuatro ids.

## 3 · Rescate acreditado · Cerrado en los casos probados

Sin tarjetas ni intentos previos, acertar #0 en A y fallar el primer `setItem(dias)` y el primer `removeItem(srs)`. Exportar en C para recuperar y acertar en B. Al reintentar en A, fallar las lecturas 5 y 6 de `estudio.operaciones`. Se consumen ambos fallos y se puede volver a elegir. Al pulsar 2 o cambiar a 1 y terminar #1 se restauran **11, dos aciertos en #0 y uno en #1 en 8/8**. Los tres intentos acreditan la opción 2. Sin el doble fallo, cambiar a 1 deja marcado 2 con `aria-pressed=true` en los cuatro cruces. También pasan la quinta lectura fallida sola y el reintento de declaración con B intercalada. Se mantiene el aviso de interfaz descrito al final.

## 4 · P0 · Las copias heredadas mejoran, pero una baja agotada sigue bloqueando el perfil

**Actualización real desde [V24](https://github.com/davidperezvelasco/data-school-site/tree/9c97258).** En la versión anterior elegir 2 con seguridad activada, navegar a Progreso, exportar y cerrar. En el candidato, recargar, exportar e importar. En 4/4 se restaura 8 sin respuestas. [La exportación](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/v2/vistas/progreso.js:167) elimina las listas vacías del JSON que se descarga.

**Baja.** Descargar en C una copia de base 8. Abrir A y B. A elige #0 sin declarar. Fallar las dos escrituras siguientes de `vistas` y cerrar A inmediatamente. Con el reloj adelantado un día y dos recargas ya se permite la descarga en 4/4. Tras terminar B también se admite restaurar la copia previa. Repetir inhibiendo las seis primeras escrituras desde la elección para cubrir los tres reintentos de baja incluso si coincide una renovación. En 4/4 sobrevive la entrada de A con `#/repaso`. Se bloquean la primera exportación, la importación tras terminar y cerrar B y la nueva exportación tras recargar. Quedan la elección de A y los dos aciertos de B. El bloqueo también aparece sin ejecutar la baja en los cortes E/O del §1 y al cortar tras operaciones antes de SRS sin entrega diferida, incluso adelantando 61 s en los cuatro cruces.

[La baja](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:161) reintenta tres veces. Si no se ejecuta o agota los intentos, la última ruta guardada sigue dando por presente a su propietario. No hay un modo fiable de resolverlo desde Progreso. Añadir una vía de reconciliación para la vista perdida que preserve las vistas vivas del §2.

**Efecto temporal sin fallos inyectados.** Cerrar la vista con seguridad sin declarar y exportar enseguida desde C tras dos recargas mantiene el pendiente. También se bloquea la importación inmediata. El margen de diez segundos para vistas sin alta se aplica a una baja correcta. Navegar a Progreso en la misma vista sí permite la copia. Hay que distinguir la demora de diez segundos de la marca persistente con baja fallida.

## 5 · P0 · La importación sigue admitiendo estados mixtos

Descargar una copia de base 8 sin tarjetas ni intentos. Acertar ambas preguntas sin seguridad, cerrar y restaurar el archivo de 8. Capturar todas las claves justo antes o después del `removeItem` de `estudio.operaciones`. En los cortes, reiniciar desde esa instantánea y volver a exportar, importar y recargar.

| Frontera | Resultado por cruce |
|---|---|
| Importación ordinaria | 8 sin respuestas ni tarjetas. Correcto. |
| Excepción en la primera retirada interna | Error informado y reversión a 10 con dos respuestas en 4/4. |
| Corte antes de retirar operaciones | **10 sin intentos ni tarjetas** en 4/4. La instantánea conserva `__dias=10`. |
| Corte después de retirar operaciones | **10 sin intentos ni tarjetas** en 4/4. La instantánea ya no tiene operaciones. |

[El primer bucle](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/v2/vistas/progreso.js:371) elimina las claves ausentes de la copia, entre ellas intentos y tarjetas. Retirar el registro interno antes de escribir las claves presentes deja el día anterior en 10 en ambos cortes. V25 pasaba el corte posterior. Una excepción permite ejecutar la reversión en memoria. Tras una interrupción esa memoria desaparece. Se necesita una importación recuperable en el arranque, con el perfil y las claves internas y públicas coordinados. Aceptar únicamente el estado completo anterior o el completo restaurado en cada frontera.

**Cortes actuales.** En respuesta directa, declaración y rescate tras tarjeta, los tres cortes en la escritura de operaciones conservan 9 el día 22 en 12/12. Recuperar el día 23 tras escribir SRS o días mantiene 9 el día 22 en 8/8. Con B intercalada, B declara en #0 y elige #1, A declara en #0 y se corta tras SRS o días. Quedan 11 tanto al completar B primero como al recuperar A primero. Si B declara el 23, quedan 10 el día 22 y 1 el 23. Se restauran los totales esperados en 16/16.

**Migraciones.** Con [V23](https://github.com/davidperezvelasco/data-school-site/tree/f3c6fe5), cortar tras la segunda escritura de operaciones antes del día o tras la primera de días. [La comprobación de la base](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:3641) permite pasar de 8 a 9 o conservar 9 con un acierto en 8/8. Con [V20](https://github.com/davidperezvelasco/data-school-site/tree/f0a7000), cortar tras SRS o días y recuperar ese día o al siguiente. En **16/16** se conservan 8 o 9 respectivamente, con tarjeta y pendiente, y se bloquea la exportación. El intento antiguo no tiene `diasBase` y [la recuperación](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:3661) no puede acreditar su operación. Contestar también #1 en el candidato deja dos tarjetas y el total en 9 o 10 según el corte. Se siguen bloqueando la exportación y la importación de la copia previa en 8/8. La tarjeta huérfana de V20 tras doble fallo, cierre y nueva respuesta en B sí recupera un acierto y actividad 1 desde cero en 4/4. Ante datos ambiguos hace falta ofrecer una resolución explícita y conservar el estado hasta entonces.

## Contraste con V5–V25 y B1–B7

| Historial | Comprobaciones |
|---|---|
| V5–V6 | Cierre y salida de Interactiva, huecos, rescate, entrega diferida concurrente, cambio de modo y restauración. |
| V7–V10 | Edición y migración de T34, dos vistas en blanco, elección simultánea, adopción, revisión visible y alternativa sin Web Locks. |
| V11–V14 | Diálogos, reinicios, reserva caducada, lecturas fallidas, época, entregas sin identificador, recorte y primera copia privada. |
| V15–V18 | Pruebas de intento y efectos, diario de descarte, actividad intercalada, reversión, restauración, títulos, colas, recuperación privada y migración de §1. |
| V19–V25 | Sondas de cortes, perfiles, vistas, migración, rescate e importación de §§1–5. En V20 §5, con margen 400, reinicio a 1 o cambio a Inmediata a 2, lecturas 3 y 4 y segunda escritura del registro fallidas, reaparece `[2,2]`. Se entrega el mismo id con actividad 2 en 4/4. |

- **B1 y B3.** Pasan los recorridos ordinarios Lección ↔ Repaso, la validación de entradas y la reversión por excepción y cuota. Tras cinco Lecciones intercaladas, la primera pregunta conserva cinco entradas y seis aciertos acumulados, la segunda uno y la actividad es 10 desde 8. Con seis vistas de Repaso y base cero se restauran 7 y los mismos acumulados en 4/4. Con reserva, la holgura medida hasta escribir el día fue 670 caracteres en invitado y 674 en Ana. Con uno menos se recupera A con 9. Con el margen medido y uno más quedan dos intentos y 10. Permanecen abiertos los fallos de integridad anteriores.
- **B2.** Con el selector global cambiado a Pepe desde otra pestaña, la copia normal y la de rescate con margen 600 contienen las cinco claves presentes del perfil inicial. Tras importar quedan dos tarjetas y actividad 2. Pepe y su preferencia 37 siguen intactos en 4/4. También se recuperan las preferencias del Plan de 0,5, 1 y 1,5 horas.
- **B4, B6 y B7.** Pasan SQL → Varianza → SQL, éxito y error tardíos, CSV lento, excepción síncrona de Worker, cierre, reapertura y desmontaje de Python, foco en importación, veredicto y paginación. Avanzado coincide con 199 conceptos incluidos los expertos.
- **B5 y [D-055](F:/Proyectos/data-school/DECISIONES.md:138).** Coinciden la [ficha](F:/Proyectos/ProyectoServidor/aprender-v2/contenido/f03/sql-select-y-filtros.md:100), el [script](F:/Proyectos/ProyectoServidor/aprender-v2/.verificacion/sql-select-y-filtros--03.sql) y el [ejercicio](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/v2/vistas/leccion.js:595). Dos ejecuciones de los cinco editores en los dos perfiles, 20/20 en `listo`. Antes y después, `WHERE ciudad IS NULL ORDER BY fecha, id` devuelve Luis, fecha 2024-01-06, ids 2 y 5, importes 80 y 45,25 y ciudad nula. Se rechazan `= NULL`, desempate inverso, columna omitida, cero filas y valores inválidos de importe y fecha.
- **Rutas.** Pasa la selección del primer hueco real, el desmarcado intermedio con 13 hechos y la separación de Ana y Pepe en dos pestañas hasta recargar.
- **Miniaturas.** Forcé la decodificación en seis páginas y 63 detalles por perfil. URL y ancho coinciden en los 126 pares. Hay 50 recursos, mínimo 683 px. P54, P58, P62 y P73 miden respectivamente 1029, 741, 914 y 1077 px.
- **Contenido.** 467/467 fichas de F00–F12 con las mismas rutas y bytes. El [manifiesto](F:/Proyectos/ProyectoServidor/aprender-v2/.verificacion/manifiesto.json) contiene 981 scripts distintos para 465 conceptos con sus 981 salidas documentales. En la comparación de scripts aparecen diferencias de terminación y dos tildes en un comentario de SQL. Sin evidencia ejecutada quedan `fuentes-y-canales` y `rutas-de-aprendizaje`. Los 63 ZIP superan la prueba de integridad.

## Publicación

Comparé el árbol de [data-school-site@4632601](https://github.com/davidperezvelasco/data-school-site/tree/46326016a4e5c59877a750d3e3afd2da1c35a80c) con la salida local del producto. Coinciden 583/583 archivos generados. El repositorio de publicación añade `.gitattributes`, `.nojekyll` y `README.md`. En [GitHub Pages](https://davidperezvelasco.github.io/data-school-site/) comprobé por HTTP la portada, [aplicación](https://davidperezvelasco.github.io/data-school-site/assets/app.js), [paquete](https://davidperezvelasco.github.io/data-school-site/assets/paquete.js), [Lección](https://davidperezvelasco.github.io/data-school-site/v2/vistas/leccion.js), [Progreso](https://davidperezvelasco.github.io/data-school-site/v2/vistas/progreso.js), inventario y service worker. Los siete responden 200 y coinciden por hash con el commit. Los cuatro scripts de interfaz tienen blobs `af0ffb5`, `44e09b6`, `9302bea` y `95a4161` respectivamente.

La compilación del ZIP coincide en 577/583. Las hojas CSS de Lección, Progreso, Rutas y Temario coinciden al normalizar los saltos de línea. Cambian también el inventario y el service worker. Verifiqué tamaños y SHA-256 de las 473 entradas de cada inventario, versiones `b7df8fb06f8f76cee62b` en la extracción y `10eb877cf0ff236c8ed0` en publicación. El paquete contiene una vez los bytes de la aplicación en ambas compilaciones.

## Puertas ejecutadas · 17/17

| Comando | Resultado |
|---|---|
| `npm run build` | 369 figuras, 23 conjuntos, inventario resellado |
| `node generar.mjs --validar` | 467/467, contenido válido |
| `python -I F:/Proyectos/data-school/tools/cifras.py .` | 467/465 en ambos árboles y 63 ZIP |
| `npm test` | Sesión 17/17, API aislada 142/142 y 9 recursos HTTP |
| `npm run test:ola2-regresiones` | 649/649, 439 con prefijos V6–V18 |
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

## Avisos no bloqueantes y límites

- En §3 aparecen juntos el aviso de guardado fallido, «Bien» y «vuelve en 2026-12-22 días» en los cuatro cruces. [La recuperación](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:10202) entrega la tarjeta al [formateador](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:10439) que espera un intervalo.
- En una prueba sintética de invitado, dejar como única clave exportable `intentos` con una lista vacía genera un archivo con `claves: {}` y mensaje de éxito. Importarlo da «La copia está vacía». [El contador](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/v2/vistas/progreso.js:177) aumenta aunque se omita la clave. Comprobar el archivo final con el mismo validador antes de anunciar éxito. En la actualización real de §4 hay otras claves válidas.
- [El último caso de devolución](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:3579) es inalcanzable porque su condición ya entra en el primer bloque. [El recorte](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:403) mantiene `idProtegido` sin usar y `slice(-0)` conserva el resto con cinco fijos. Vigilar el crecimiento de operaciones, marcas de devolución y vistas sin baja.
- El build avisa de datos pendientes del titular. Verifiqué correspondencia técnica de imágenes, sin evaluación temática. No repetí todos los casos manuales históricos ni ejecuté los 981 scripts. Usé perfiles sintéticos en Chromium, sin pruebas de otros motores, lectores de pantalla o descarga completa de Pyodide desde CDN.
- En cuatro sondas heredadas, tras el corte E y la primera escritura de días al responder #1, se agotó la espera de una nueva opción. La tarjeta de #1 ya estaba escrita. Repetí desde la instantánea sin exigir que reapareciera esa pregunta y verifiqué la copia y el total. Los guiones y registros quedaron fuera de los repositorios.

**Decisión final · NO-GO.** Para cerrar, exigir que la devolución respete tanto la reanudación del objetivo como la siguiente entrega, que las vistas vivas conserven sus elecciones y las cerradas dejen recuperar las copias, y que cualquier corte de importación produzca un único estado coherente. Añadir estas fronteras y la recuperación del legado a las regresiones, manteniendo las 17 puertas.
