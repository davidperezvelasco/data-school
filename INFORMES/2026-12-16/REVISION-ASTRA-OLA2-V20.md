# Data School · Verificación independiente de Astra · Ola 2 · V20

**22 de diciembre de 2026 · NO-GO para cerrar la Ola 2 en `0848730`.** **16/17 puertas superadas.** Regresiones se detuvo dos veces tras 633 comprobaciones. Tres bloqueantes P0 y dos P1 en B1 y B3. El más grave se reproduce con cuota real en Lección. Una respuesta que no cabe destruye el historial anterior del perfil y la aplicación rechaza la copia válida que permitiría recuperarlo.

Revisé el diff de `c434200dde4e119c96ab0f5d83574740a791e68a` a `0848730a23d3d16fdd3eeff2e259684d2ce7efa5` en `v2/ola-1` y contrasté el producto con [V19](REVISION-ASTRA-OLA2-V19.md), los informes V5–V18 y las [correcciones declaradas](OLA-2-ASTRA-CORRECCIONES.md) en `main@5e7b7f2fa494b934b0f19bc196c395ae9502e14a`. Solo cambian [app.js](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js) y [leccion.js](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/v2/vistas/leccion.js), con 299 líneas añadidas y 77 eliminadas. `git diff --check` limpio. No se han añadido regresiones para V19.

| Frente de V19 | Comprobación en invitado y Ana | Decisión V20 |
|---|---|---|
| §1 · Actividad | Con un incremento ajeno y espacio se llega a 3. La migración sencilla de V18 conserva 2 o 11. Con cuota ajustada se pierde un incremento y con dos respuestas ajenas sobre V18 se pierden dos. | P0 abierto |
| §2 · Seguridad declarada | Se frena el avance al fallar la tarjeta. El rescate y la copia ordinaria aún admiten una operación sin actividad. Recargar antes de programar deja un intento que bloquea ambas operaciones de Progreso. | P0 abierto |
| §3 · Reconciliación | El corte tras el intento se recupera. Si solo sobrevive la tarjeta, el reintento la contabiliza de nuevo y la marca persiste. | P1 abierto |
| §4 · Lección | El cambio de opción conserva el veredicto correcto. La reversión con historial previo ahora escribe datos inválidos. | P0 nuevo en esta ruta |
| §5 · Descarte | Fallan las dos lecturas de reapertura y se conservan las elecciones después de dos recargas en cada vista. | Corregido |
| §6 · Avance tras reintento | Tras un guardado correcto, Siguiente sigue en la primera pregunta. Interactiva queda sin acciones. | P1 nuevo |

## Método y datos de reproducción

Ejecuté las puertas y sondas en una extracción temporal. Usé Node 24.19.0, Python 3.12.10, Playwright 1.64.1 y Chromium 160.0.8195.19 por HTTP local, un contexto limpio por escenario y el service worker bloqueado en las sondas. La puerta offline usa su propio entorno. Reutilicé los recorridos de V19 y añadí cortes, controles y comprobaciones de restauración. Todas las parejas de ids abreviados siguen el orden invitado / Ana.

- Usar las claves `aprender.v1.` seguidas del nombre indicado, con sufijo `.ana` y `aprender.perfil=ana` para Ana. En invitado se omiten ambos. Datos iniciales en `localStorage` con `progreso={"sql-select-y-filtros":{"visto":true}}` y `pref={"repasoDia":20,"objetivoDia":20,"modoRespuesta":"diferida"}`. Cambiar el modo o añadir `seguridadDeclarada:true` cuando se indica. En los casos con actividad previa, `dias` contiene solo la fecha local de hoy y ese total.
- En `#/repaso`, [2,2] significa elegir 2 en las dos preguntas de SQL, #0 y #1. [2] deja #1 en blanco. Para dos modos, abrir B y elegir Inmediata o Interactiva antes de abrir A y elegir Diferida. C es otra pestaña del mismo origen en `#/progreso`. Comprobar intentos por id, aciertos y fallos de cada tarjeta, suma de `dias`, estado del registro, marcas y controles visibles. Las copias se comprueban mediante descarga e importación con confirmación cuando está disponible.
- El margen N deja N caracteres libres tras medir por bisección el máximo M de `localStorage.setItem("aux.relleno","x".repeat(M))` y escribir M − N. Liberar significa retirar solo el relleno. Las excepciones indicadas se inyectan antes del método nativo de `Storage.prototype`, por clave y ordinal desde 1, y se comprueba que saltan. Una instantánea conserva todas las cadenas en el punto indicado, cierra la vista escritora y repone esos bytes. Representa una interrupción entre escrituras. No ensaya la durabilidad del navegador frente a un corte eléctrico.

## 1 · P0 · La actividad ajena todavía se puede absorber

**Controles favorables.** Repetí los márgenes 1425, 1450 y 1500 y el fallo del primer `setItem(dias)` en A. El punto de corte según el margen cambia con el tamaño del registro. Tras responder una vez en B y recuperar, los ocho casos terminan en 3. Con instantáneas inmediatamente antes y después de escribir el día y una respuesta en B, los dos modos y perfiles terminan en 3. Sin B se conserva 2. Con dos respuestas ajenas y espacio, V19 y V20 terminan en 4 a ambos lados de la escritura.

**V20 con cuota real en B.** Partir de 8. En A entregar [2], aceptar el aviso de la pregunta en blanco y tomar la instantánea justo antes de escribir `dias`. Quedan `v=2`, `a="111"`, `diasBase=8`, `diasObjetivo=9` y actividad 8. Reponerla y elegir 2 en #0 desde B, ya abierta. No se inyectan fallos en B.

| Margen de B | Estado tras B | Tras abrir Progreso y recargar dos veces |
|---|---|---|
| 262 | B acierta. Dos intentos, dos aciertos, actividad 9 y objetivo 9. | Entrega completa, **9 en vez de 10**, 4/4. Inmediata `6a43bb` / `5a9507`, Interactiva `37c584` / `6d4626`. |
| 263 | Mismos efectos, objetivo 10. | Entrega completa con 10, 4/4. |

Calibré el margen con otra vista en el mismo modo y repuse la instantánea antes del ensayo. La escritura hasta el día crece 262 caracteres. Pasar de 9 a 10 en el objetivo requiere uno más. [La transacción](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:292) ignora el resultado de [actualizar el registro](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:558). [La recuperación](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:3286) acepta el total de B como prueba de A. También se reproduce desde cero al fallar solo el primer `setItem(repaso.entregas)` de B tras el corte de A con [2]. Queda 1 de 2 (`f16a88` / `414263`).

**Actualización desde V18.** Serví en A el paquete de [V18](https://github.com/davidperezvelasco/data-school-site/tree/c33660e) o [V19](https://github.com/davidperezvelasco/data-school-site/tree/0923487) y usé V20 en la recuperación. El caso original de V18 con el segundo `getItem(dias)` fallido tras escribir el día conserva 2. La instantánea tras escribir también mantiene 2 desde cero y 11 desde 9.

Con B ya abierta en Inmediata de V20, cortar V18 **antes** de escribir el día para [2,2]. Quedan `11110`, base 0 y actividad 0. Responder 2 en ambas preguntas de B con espacio. Al abrir V20 en C y recargar dos veces aparecen cuatro intentos y cuatro aciertos, pero **actividad 2** (`86854a` / `a9c305`). Si se corta después de escribir el día, se obtiene 4. [La rama heredada](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:3314) infiere que A ya escribió porque el contador ha alcanzado base más tamaño. B sola puede alcanzar ese umbral.

**Criterio de cierre.** Coordinar cada escritor con la entrega pendiente antes de confirmar el día, conservar prueba por operación y verificar ambos lados de la escritura, incluidos el salto de dígito y los formatos heredados. Un contador global por sí solo no identifica al autor del incremento.

## 2 · P0 · Una tarjeta basta para autorizar una copia incompleta

**Qué mejora.** Con seguridad declarada, fallar la tarjeta ya no produce la excepción al leer `dias` de un resultado nulo. Con un intento aislado, el rescate indica `entregaPendiente:true`, su importación se rechaza y Progreso bloquea la exportación. Con espacio, la declaración normal y la primera lectura fallida del historial seguida de reintento dejan el valor de seguridad, dos tarjetas y actividad 2 al terminar.

**Copia ordinaria.** En Inmediata o Interactiva abrir C y responder 2 en #0. Tomar la instantánea tras el primer `setItem(srs)`, antes de escribir `dias`. Con seguridad activada, pulsar la primera declaración para alcanzar ese punto. Cerrar la escritora, reponer la instantánea desde C y exportar. Quedan un intento pendiente y una tarjeta con el mismo id, sin actividad. La exportación quita la marca, genera cuatro claves y permite importarlas. Tras dos recargas continúa un acierto con actividad **0**. Se reproduce en 8/8 con y sin declaración. El control tras guardar el día conserva actividad 1.

**Rescate.** Activar seguridad, elegir 2 y fallar el primer `setItem(dias)` y el primer `removeItem(srs)` al declarar. Ambas excepciones saltan. Antes de descargar hay una tarjeta, un intento `pendiente-repaso`, actividad 0 y `estudio.reconciliar`. Descargar desde el aviso borra ambas marcas. El JSON contiene progreso, preferencias, historial y tarjeta, con `entregaPendiente:false`. C lo importa como cuatro claves válidas y la actividad sigue en 0 tras dos recargas. **4/4** en Inmediata (`14d9d2` / `75ddaa`) e Interactiva (`1361b1` / `61fc77`).

[La programación](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:9000) escribe intentos, tarjeta y día por separado. [La reconciliación](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:3372) solo consulta intentos y tarjeta. Cuando coincide `ultimoIntento`, da por acreditado también el día. Tanto [el rescate](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:352) como [Progreso](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:3436) ejecutan esa limpieza antes de comprobar si queda trabajo pendiente.

**Bloqueo sin inyecciones ni cuota.** Con seguridad activada, descargar primero una copia válida en C. Elegir 2 en #0 y recargar antes de declarar o avanzar. Responder 2 en ambas preguntas y terminar. Aparece el resumen 2/2 con dos tarjetas y actividad 2, pero hay tres ids. El primero sigue en `pendiente-repaso`. Tras dos recargas de C se deniegan exportación e importación de la copia anterior. **4/4**, ids iniciales `327fad` / `73ebd6` y `b4228b` / `fd3e4f`. La nueva tarjeta acredita el segundo id. El primero ya no tiene una acción asociada en pantalla. Con margen 50 después de elegir, tanto al declarar y avanzar como al omitir y avanzar, el rescate parcial se rechaza, pero tras recargar y terminar persiste el bloqueo en 8/8. A 260 antes de elegir se reproduce en invitado. En Ana ya no cabe el primer intento, se revierte sin efectos y el rescate legítimo de dos claves queda disponible.

**Criterio de cierre.** Mantener por id el estado recuperable de la elección, seguridad, tarjeta y actividad hasta comprobar los efectos. Recuperar la elección al volver o revertir la operación inconclusa de manera verificable. Probar importación y exportación con una copia anterior válida y con los dos cortes de la programación.

## 3 · P1 · Si solo sobrevive la tarjeta, el reintento duplica el acierto y las copias siguen bloqueadas

Con seguridad desactivada, el corte original de V19 después de escribir solo el intento ya se recupera. A margen 260 con fallo de `removeItem(intentos)`, o con espacio y fallos de `setItem(srs)` y `removeItem(intentos)`, el rescate parcial se marca como incompleto. El primer reintento guarda un solo intento, un acierto y actividad 1. En la variante con marca se puede recargar, terminar la pregunta restante, exportar e importar la copia anterior de dos claves. También probé la instantánea tras escribir solo el historial. El problema de avance en la misma vista se detalla en §6.

1. Abrir C y Repaso en un perfil sin historial. Al elegir 2 en #0, fallar el primer `setItem(dias)` y el primer `removeItem(srs)`. Dejar que se retire el intento normalmente.
2. Quedan cero intentos, una tarjeta con un acierto, actividad 0 y la marca de reconciliación. El rescate sí se identifica como incompleto. La exportación ordinaria se deniega.
3. Volver a pulsar 2. **Un intento y actividad 1, pero dos aciertos en la tarjeta**. La marca persiste. Tras dos recargas de Repaso y Progreso, exportar sigue bloqueado. Se reproduce en ambos modos y perfiles.

[La reversión](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:275) solo deja tipo y momento. [El reconciliador](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:3381) recorre el historial, del que ya desapareció el intento. Solo retira la marca cuando cambió una lista y no quedan pendientes. [La elección](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:9705) continúa aun cuando no se ha resuelto la discrepancia.

**Criterio de cierre.** Poder reconocer y reparar la tarjeta huérfana antes de volver a puntuar. Comprobar que los reintentos dejan un único efecto de cada tipo y que las copias se habilitan también cuando la reversión retiró el historial.

## 4 · P0 · Lección corrige el cambio de opción y corrompe el historial previo al revertir

**Cambio de opción.** Con historial vacío, elegir 1 en #0 y luego 2 tras el fallo deja ambas elecciones en orden, un fallo y un acierto, con «Respuesta correcta». Comprobé margen 320 más fallo de retirada del intento, fallo de tarjeta y retirada, e instantánea tras el primer intento. La secuencia inversa muestra el fallo correcto. Repetir la misma opción pendiente reconcilia una sola vez. Fallar la segunda escritura del historial ya permite limpiar en el reintento interno. Fallar la segunda y la tercera mantiene la copia bloqueada tras recargar hasta volver a responder la pregunta. Con una opción distinta se limpia, se registra el nuevo veredicto y la copia vuelve a funcionar.

**Regresión con datos previos, cuota real y métodos nativos.**

1. En `#/c/sql-select-y-filtros` elegir 2 en #0. Confirmar el acierto y descargar una copia válida en C. Dejar margen **300** en Lección. El máximo medido fue 5 241 987 / 5 242 017.
2. Elegir 2 en #1. La interfaz avisa de que no pudo guardar el intento completo. Liberar y comprobar las cadenas directamente. La tarjeta anterior sigue, pero **todo el mapa** `intentos` se ha sustituido por la cadena literal `[object Object]`.
3. Recargar dos veces. Persiste la cadena inválida. C rechaza exportar y también importar la copia válida anterior al fallo. El mensaje remite a una entrega pendiente de Repaso. El fallo ocurrió en Lección. En ambos perfiles repetí el mismo ensayo cargando el paquete y la vista de Lección de V19. Allí los dos mapas originales se conservan byte a byte. En V20 se pierde el historial.
4. Sin relleno, fallar solo el primer `setItem(srs)` de #1 da el mismo resultado. Si se permite la escritura y fallan las lecturas segunda y tercera de `srs` desde el clic, **ambos mapas**, `srs` e `intentos`, quedan como `[object Object]`. Ambas lecturas fallaron en cada perfil.

[La lectura](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/v2/vistas/leccion.js:142) devuelve la cadena en `raw` y el objeto analizado en `valor`. [La nueva reversión](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/v2/vistas/leccion.js:330) entrega `valor` a [una función que escribe directamente en Storage](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/v2/vistas/leccion.js:168). Solo [tras reconciliar otro pendiente](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/v2/vistas/leccion.js:265) se reasigna `valor` a una cadena. Con almacén vacío, retirar la clave nula oculta la regresión.

**Criterio de cierre prioritario.** Conservar y restaurar la cadena exacta de cada mapa antes y después de reconciliar. Verificarla tras revertir con datos existentes en otras preguntas. Probar también cómo recuperar una copia válida en un perfil que ya tenga la cadena dañada.

## 5 · Corregido · Descarte fallido y reapertura

Con [2,2] cortar A a 400, sin efectos y con `00000`. En B dejar margen 1 al reiniciar o 2 al cambiar a Inmediata. Fallar las lecturas tercera y cuarta de `repaso.entregas` desde la acción. Saltaron ambas en las cuatro combinaciones. Tras liberar y recargar B dos veces y A dos veces se conservan Diferida, el registro pendiente, el mismo id, [2,2], Continuar y actividad 0. También pasan los cuatro controles con solo la tercera lectura fallida.

Además hice fallar el segundo `setItem(repaso.entregas)`, que intenta restituir el respaldo. Antes de recargar queda `descartada`. [El montaje](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:8683) reabre la entrega y permite continuar. En 4/4 se entrega el mismo examen con 2/2, dos intentos, dos tarjetas y actividad 2. Ids de cambio de modo `c2d599` / `a98466` y reinicio `a12da9` / `b0567c`. Revisé por separado [reinicio](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:9551) y [cambio de modo](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:15827).

## 6 · P1 · Siguiente conserva el error después de guardar bien

Sin seguridad declarada, dejar margen 260 antes de responder 2 en #0. La operación se revierte sin efectos. Liberar y volver a elegir 2. Hay juicio, un intento, un acierto y actividad 1. Pulsar Siguiente sigue mostrando **Pregunta 1 de 2** y el aviso anterior en los dos perfiles y modos, sin inyecciones. En Inmediata vuelven a habilitarse las tres opciones y otro clic añade otro acierto a #0. En Interactiva no queda ningún botón habilitado en la zona de Repaso. Recargar permite contestar #1 en una sesión nueva de una pregunta. También ocurre tras la reversión fallida original con marca de §3 y al declarar seguridad, fallar la primera escritura de tarjeta, volver a declarar con éxito y pulsar Siguiente.

[El fallo](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:9750) asigna `errorBloqueoRepaso`. [Guardar](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:8851) vuelve de inmediato en estos modos, antes de limpiar el error. [Siguiente](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:9964) comprueba el error antiguo y repinta sin incrementar el índice. **Para cerrar**, comprobar que el éxito libera el avance y permite completar el 2/2 original sin recargar ni repetir #0.

## Revisión transversal

Las sondas independientes registraron 314 ejecuciones, 157 por perfil, sin excepciones de página. En 13 de ellas los guiones anteriores o de exploración esperaron en vano una descarga o un botón al cambiar el comportamiento con cuota. Las repetí comprobando explícitamente los controles disponibles y el estado de Progreso. Ninguna espera agotada cuenta por sí sola como prueba de pérdida de datos. Las cantidades V6–V18 son comprobaciones del guion del candidato. Las reproducciones descritas arriba y las pruebas adicionales de esta sección se ejecutaron aparte. Contrasté los hallazgos de cada informe con las rutas actuales y sus regresiones. No repetí manualmente cada permutación histórica.

| Antecedentes | Cobertura comprobada |
|---|---|
| [V5](REVISION-ASTRA-OLA2-V5.md) y [V6](REVISION-ASTRA-OLA2-V6.md) · 66 con prefijo V6 | Cierre, agotamiento, huecos, lectura de rescate, entregas en ambos órdenes y simultáneas, copia antigua y confirmación de modo. §6 afecta a la salida tras un error. |
| [V7](REVISION-ASTRA-OLA2-V7.md) · 13 y [V8](REVISION-ASTRA-OLA2-V8.md) · 23 | T34, migración, examen en blanco, elección mostrada, descarte e identidad posterior. |
| [V9](REVISION-ASTRA-OLA2-V9.md) · 18 y [V10](REVISION-ASTRA-OLA2-V10.md) · 21 | Envíos solapados, migración por perfil, adopción, colas, navegación y alternativa sin Web Locks. |
| [V11](REVISION-ASTRA-OLA2-V11.md) · 15 y [V12](REVISION-ASTRA-OLA2-V12.md) · 18 | Diálogos, reinicios, lecturas del registro, entregas parciales, cuota, descartes concurrentes y reserva caducada. |
| [V13](REVISION-ASTRA-OLA2-V13.md) · 9 y [V14](REVISION-ASTRA-OLA2-V14.md) · 50 | Lectura SRS, época, diario, recorte, sesión sin id, congelación, desmontaje de T34 y copia privada inicial. |
| [V15](REVISION-ASTRA-OLA2-V15.md) · 54 y [V16](REVISION-ASTRA-OLA2-V16.md) · 48 | Pruebas de efectos, reinicios, copias durante una entrega, época única, edición y traslado privado. |
| [V17](REVISION-ASTRA-OLA2-V17.md) · 48 y [V18](REVISION-ASTRA-OLA2-V18.md) · 56 | Historial recortado, lecturas, actividad, reversión, diario, copias, cambios de modo, títulos y cola. Persisten los límites de §§1–4 y 6. |

**Controles adicionales de V18.** Las lecturas fallidas de intentos, tarjetas y días en B conservan los ids de A. La lectura extra del reconciliador absorbe parte de las excepciones sobre intentos y tarjetas. A 190, 260 y 400 sin seguridad y con reversión normal se puede restaurar una copia de dos claves. Los cortes de A a 600 y 900 con base 9, respuesta de B y fallo efectivo de la primera lectura o escritura del registro **en A al reintentar**, terminan en 12 en 8/8. En B sí se ejecuta la lectura del registro, pero el interceptor de escritura no salta en esos cortes tempranos. Los antiguos márgenes de B de 353/357 y 197 o uno más ya no admiten la respuesta. Aparece error sin añadirla y se termina en 11, coherente con solo dos respuestas confirmadas. El caso nuevo de §1 sí guarda la respuesta de B. Pasan también los controles de diario, copia privada más completa, preferencia sin espacio, títulos de la vista antigua y continuidad de la cola sin modificar el contenido.

- **B1.** Funcionan el intercambio ordinario Lección ↔ Repaso, el límite de cinco intentos y la declaración normal por id. Abierto por §§1–4 y 6.
- **B2 y B3.** Cambié el selector global a Pepe desde otra vista y fijé su `repasoDia` en 37. Con invitado o Ana fijados, la copia ordinaria y el rescate tras corte a 600 reproducen exactamente las cinco cadenas del perfil inicial. En 4/4 se restauran dos tarjetas y actividad 2 sin cambiar el selector ni la preferencia de Pepe. Se comprueban además rechazo de versiones, tipos y claves ajenas, lecturas fallidas, reversión de 200 fichas bajo cuota y Plan con 0,5, 1 y 1,5 horas. B2 se mantiene. B3 sigue abierto por §§2–4.
- **B4, B6 y B7.** Revisé navegación SQL → Varianza → SQL, respuestas tardías de SQL y CSV, excepción síncrona de Worker, cierre, reapertura y desmontaje de Python, foco de importación y veredicto, paginación y Avanzado con 199 conceptos incluidos los expertos.
- **B5 y [D-055](F:/Proyectos/data-school/DECISIONES.md:138).** Coinciden [ficha](F:/Proyectos/ProyectoServidor/aprender-v2/contenido/f03/sql-select-y-filtros.md:100), [script](F:/Proyectos/ProyectoServidor/aprender-v2/.verificacion/sql-select-y-filtros--03.sql) y ejercicio. Ejecuté dos veces los cinco editores en la misma página por perfil, 20/20 en `listo`. Antes y después, `SELECT id, cliente, importe, fecha, ciudad FROM pedidos WHERE ciudad IS NULL ORDER BY fecha, id` dio Correcto con Luis, fecha 2024-01-06, ids 2 y 5, importes 80 y 45,25 y ciudad nula. Las negativas rechazan `= NULL`, orden inverso del empate, columna omitida, cero filas, importe no numérico y sufijo en la fecha.
- **[Rutas](F:/Proyectos/ProyectoServidor/aprender-v2/scripts/comprobar-rutas.mjs:224).** Con huecos solo se cuentan SQL en el tronco y Calidad de datos en Analista. Los primeros pendientes son Cómo estudiar y SQL subconsultas y CTE. Al desmarcar NumPy coinciden fila y botón. La puerta incluye perfiles simultáneos y móvil.
- **Miniaturas.** Forcé la decodificación de seis páginas y 63 detalles en cada perfil. En ambos coinciden 63/63 pares de URL y ancho, con 50 recursos y mínimo de 683 px. P54, P58, P62 y P73 miden respectivamente 1029, 741, 914 y 1077 px.
- **Contenido.** 467/467 fichas de F00–F12 con las mismas rutas y bytes en archivo y producto. El [manifiesto](F:/Proyectos/ProyectoServidor/aprender-v2/.verificacion/manifiesto.json) contiene 981 scripts distintos para 465 conceptos. Existen los scripts en ambos árboles y las 981 salidas documentales. Al comparar líneas solo observé dos tildes en un comentario de SQL, además de diferencias de terminación de archivo. Sin evidencia ejecutada quedan `fuentes-y-canales` y `rutas-de-aprendizaje`. El validador cuenta 13 fases, 37 fichas en F11, 817 pares competencia-ficha, 1239 preguntas y 1499 bloques. Los 63 ZIP pasan CRC.

## Procedencia y publicación en lectura

La primera extracción con tar de Windows alteró nombres con tilde y se descartó completa. Repetí desde `git archive 0848730` con extracción UTF-8 y verificación de los blobs antes de compilar. Coinciden 5253 archivos directamente y cinco scripts PowerShell tras normalizar CRLF. Las dependencias se resolvieron desde el directorio temporal padre. Los resultados siguientes corresponden exclusivamente a la extracción verificada.

El árbol de [data-school-site@f0a7000](https://github.com/davidperezvelasco/data-school-site/commit/f0a70001a8a50b93cb92629f96332b29988faf32) coincide en 583/583 con `web/` del producto, más tres archivos de publicación. Obtuve HTTP 200 y el blob correcto en 7/7 descargas del [sitio](https://davidperezvelasco.github.io/data-school-site/), incluidos índice, aplicación, paquete, Lección, Progreso, inventario y service worker. El paquete servido es `cfe1006a29c948484477805cce2a0a107c56b730`, la aplicación `b026e5d7116a7725f3f2fc44e75315080715da77` y Lección `1425c23f5aa77a56ae3001db27d20dc0fdc63efb`.

La compilación limpia coincide en 577/583. Las cuatro hojas CSS de Lección, Progreso, Rutas y Temario coinciden al normalizar los finales de línea. Cambian también el inventario y el service worker. Verifiqué tamaños y SHA-256 de las 473 entradas de cada inventario, versiones `e2e194b2902f277ffe74` en la extracción y `55ad78d1815e0556c5d5` en publicación. El paquete contiene una vez los bytes de la aplicación en ambas compilaciones.

## Las 17 puertas

| Comando | Resultado |
|---|---|
| `npm run build` | 369 figuras, 23 conjuntos, inventario resellado |
| `node generar.mjs --validar` | 467/467, contenido válido |
| `python -I F:/Proyectos/data-school/tools/cifras.py .` | 467/465 en ambos árboles y 63 ZIP |
| `npm test` | Sesión, API aislada 142/142 y 9 recursos HTTP |
| `npm run test:ola2-regresiones` | Código 1 en dos ejecuciones, 633 comprobaciones superadas en cada una. Las 16 restantes pasan por separado. |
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

### Puerta pendiente · Sincronización de la prueba de copia privada

Las dos ejecuciones completas de regresiones salieron con código 1 tras las mismas 633 comprobaciones. [La espera de cinco segundos](F:/Proyectos/ProyectoServidor/aprender-v2/scripts/comprobar-ola2-regresiones.mjs:6322) agotó el plazo. Ejecuté por separado las 16 comprobaciones restantes con sus aserciones originales y pasaron todas. El guion espera una opción visible después de Siguiente, condición que ya cumple la pregunta anterior. En una prueba de diagnóstico, al retener 350 ms el Web Lock del perfil, las dos escrituras interceptadas aún correspondían a #0 y la copia privada contenía una respuesta. Esperando a que apareciera Anterior antes de instalar el interceptor, ambos perfiles guardaron dos respuestas con el mismo retraso. Es una causa reproducible del síntoma. No dispongo de las trazas internas de las dos ejecuciones completas. Esta puerta sigue roja y requiere un pase completo. No sumo un sexto defecto funcional por el tiempo de espera.

## Avisos no bloqueantes y alcance

- La descarga de rescate borra el aviso incluso cuando el archivo indica que está incompleto. Conviene explicar su limitación antes de que la persona dependa de él.
- El build avisa de datos del titular pendientes. Persisten las diferencias de finales de línea descritas arriba. Las miniaturas se comprobaron por carga y correspondencia técnica, sin valoración temática.
- Alcance de las sondas limitado a Chromium y datos sintéticos. No probé otros motores, lectores de pantalla, la carga completa de Pyodide desde CDN ni la equivalencia semántica de preguntas con claves reutilizadas entre revisiones. Verifiqué el inventario de evidencias sin volver a ejecutar los 981 scripts.

**Decisión final · NO-GO.** Priorizar la reversión de Lección con historial existente y la recuperación de perfiles dañados. Después, exigir prueba de actividad por operación en Repaso antes de confirmar o exportar, resolver los residuos de reversión y verificar el avance real tras reintentos. Incorporar estos recorridos en los dos perfiles, incluido el estado tras recargar e importar.
