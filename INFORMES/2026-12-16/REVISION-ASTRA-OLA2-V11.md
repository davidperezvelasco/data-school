# Data School · Verificación independiente de Astra · Ola 2 · V11

**18 de diciembre de 2026 · NO-GO para cerrar la Ola 2 en `1c102ca`.** Las 351 regresiones oficiales pasan. En seis de seis ensayos, aceptar una entrega de Repaso borró el intento y la tarjeta que otra pestaña acababa de guardar en Lección. Se reproduce en invitado y Ana, con Web Locks, espacio disponible y sin inyectar errores. Este fallo basta para mantener abierto B1.

| Frente de [V10](REVISION-ASTRA-OLA2-V10.md) | Veredicto en V11 |
|---|---|
| 1 · Entrega verificada | Pasan los clics simultáneos, la navegación y la edición de Repaso durante la confirmación. **Bloquea** la pérdida de lo guardado desde Lección. Se puede calificar un examen descartado durante el diálogo. |
| 2 · Generación | Pasa el reinicio simple en ambos órdenes. **Bloquea** una vista reiniciada que se adelanta a un segundo reinicio. Falta validar la época al entregar. |
| 3 · T34 recuperable | **Cerrado** para nombre inválido, lectura, escritura y cuota real. Los campos se conservan y el reintento añade una sola versión. |
| 4 · Migración | Pasan la protección inicial y el reintento de T34. **Bloquea** una lectura fallida al registrar una entrega de Repaso que sobrescribe el destino ya migrado. |
| 5 · Sin Web Locks | Pasan los solapamientos breves. **Bloquea en ese entorno** la ejecución sin reserva tras 20 segundos o un error de almacenamiento. |

## 1 · P0 · Aceptar la entrega borra un intento y una tarjeta de otra pestaña

**Preparación común.** Dos páginas A y B del mismo origen en un contexto limpio de Chromium, sin service worker. Antes de cargar, dejar ausente `aprender.perfil` para invitado o fijarlo a `ana`. Añadir respectivamente el sufijo vacío o `.ana` a las claves de estudio. Establecer `aprender.v1.progreso` a `{"sql-select-y-filtros":{"visto":true}}` y `aprender.v1.pref` a `{"repasoDia":20,"objetivoDia":20,"modoRespuesta":"diferida"}`. Las dos respuestas correctas de SQL son 2. Cada ensayo empieza de nuevo.

1. Abrir `#/repaso` en A y elegir 2 en la primera pregunta. Abrir `#/c/varianza-y-desviacion` en B.
2. En A pulsar «Entregar el examen» y dejar abierto «Queda 1 pregunta sin responder».
3. En B pulsar la primera opción de la primera pregunta de la lección. Comprobar que tanto `aprender.v1.intentos` como `aprender.v1.srs` contienen `varianza-y-desviacion#0`. Esperar 400 ms.
4. Aceptar en A, esperar el resumen y recargar B. **En ambos mapas solo queda `sql-select-y-filtros#0`.** Se pierde la respuesta de otra ficha que ya había quedado registrada.

| Compilación y momento de la respuesta en B | Invitado | Ana | Estado final después de recargar |
|---|---|---|---|
| `1c102ca`, durante el diálogo | 3/3 pérdidas | 3/3 pérdidas | Solo SQL en intentos y tarjetas |
| `d4aaf43`, idéntico ensayo | 3/3 pérdidas parciales | 3/3 pérdidas parciales | Ambos intentos, solo tarjeta SQL |
| `1c102ca`, antes de abrir el diálogo | Pasa | Pasa | Ambos intentos y ambas tarjetas |
| `1c102ca`, durante el diálogo y cancelar en A | Pasa | Pasa | Varianza intacta y examen pendiente |

La pérdida de la tarjeta ya existía en la base. La pérdida del intento es una regresión. En dos ensayos adicionales recargué B **antes** de aceptar en A, comprobé que Varianza seguía en los dos mapas y volví a perder ambos registros tras aceptar. Las entregas terminaban en `906aee` y `8a6a4c`.

**Evidencia de la causa.** [La entrega](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:7850) mantiene el bloqueo de Repaso durante los [diálogos síncronos](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:7905). [Lección](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/v2/vistas/leccion.js:182) escribe fuera de ese bloqueo. En una repetición instrumentada por perfil registré las llamadas nativas sin alterar sus resultados. Al aceptar, las lecturas de [intentos](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:3108) y [tarjetas](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:3444) en A todavía devolvieron mapas sin claves. Las siguientes escrituras sustituyeron ambos mapas por los de SQL. La [regresión B1](F:/Proyectos/ProyectoServidor/aprender-v2/scripts/comprobar-ola2-regresiones.mjs:106) prueba un guardado anterior al clic.

**Variante con descarte.** Dejar el mismo aviso abierto en A y pulsar «Empezar de cero» en B sobre el examen pendiente. En B desaparece el borrador y la época pasa a 1. `navigator.locks.query()` sigue mostrando el bloqueo de entrega de A, sin solicitudes pendientes. Al aceptar en A se califica el id descartado (`0e7ab9` o `a95f98`), con un intento, actividad 1 y un acierto. [Descartar](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:8056) no participa en el bloqueo. B todavía puede iniciar otro examen.

**Criterio de cierre.** Tras cada confirmación, permitir que la página reciba los cambios pendientes y volver a validar la identidad, época, cola y elecciones bajo exclusión antes de escribir. Coordinar también el descarte y las escrituras de estudio que comparten los mapas. Probar aceptación y cancelación con B en Lección y con B descartando. Ningún descarte completado debe producir intentos posteriores de la sesión retirada.

## 2 · P1 · Dos reinicios dejan vigente la vista anterior

1. En A elegir 2, recargar y pulsar «Empezar de cero». Queda época 1 sin borrador común. Dejar A en blanco.
2. Abrir B, elegir 2, recargar y pulsar «Empezar de cero». Queda época 2, de nuevo sin borrador.
3. Elegir 1 en A y después 2 en B. A crea la revisión 1. B muestra «Examen ya entregado» y rechaza el 2. Al recargar B ofrece continuar con 1. Elegir 2 en la segunda y entregar deja **un acierto** en invitado (`6276ee`) y Ana (`9dc86d`).

Otra variante consiste en que ambas páginas ofrezcan reiniciar el mismo examen. B lo descarta primero. A usa el botón antiguo y puede adelantarse a B. Si B ya ha guardado su primera elección, el borrador queda protegido. También comprobé que una vista originalmente en blanco, anterior al descarte, permite pulsar Entregar y aceptar los dos pendientes. Muestra «Examen entregado» con 0/2 sin registrar intentos ni actividad.

**Causa.** [La condición de época](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:7729) exige que falten tanto el id como el borrador. [Reiniciar](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:8059) crea un id privado y adopta la época actual incluso cuando [la limpieza](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:2786) no retiró nada. [Entregar](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:7860) comprueba identidad y huella, sin comparar época. La [prueba nueva](F:/Proyectos/ProyectoServidor/aprender-v2/scripts/comprobar-ola2-regresiones.mjs:2483) solo reinicia B.

**Criterio de cierre.** Comprobar la generación también con id privado y al entregar. Renovarla únicamente para quien retiró la sesión vigente. Ensayar un segundo reinicio y dos botones antiguos, en ambos órdenes, verificando el valor tras recargar y la ausencia de entregas obsoletas.

## 3 · P1 · Una lectura fallida al entregar sustituye el registro ya migrado

[La migración](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:2600) distingue ausencia, éxito y error, conserva las entradas del destino y relee la unión. [El arranque](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:9358) y [T34](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:10606) protegen el origen global cuando no se ha podido confirmar. Se pierde esa garantía en el siguiente consumidor.

**Reproducción con una única excepción inyectada y espacio libre.**

1. Usar la preparación SQL anterior con `aprender.v2.esquema = {"version":2}`. En `aprender.v1.entregas` del perfil guardar `{"legado":{"total":2,"aciertos":1,"respondidas":2,"momento":1}}`. En `aprender.v1.repaso.entregas` del mismo perfil guardar `nueva` con los mismos valores y momento 2.
2. Abrir Repaso, elegir 2 en las dos preguntas y verificar que el destino contiene `legado` y `nueva`. Justo antes de pulsar Entregar instalar esta sonda en la página, con el sufijo correspondiente.

```js
const sufijo = localStorage.getItem("aprender.perfil") === "ana" ? ".ana" : ""
const destino = "aprender.v1.repaso.entregas" + sufijo
const lectura = Storage.prototype.getItem
let n = 0
Storage.prototype.getItem = function (k) {
  if (k === destino && ++n === (sufijo ? 4 : 6)) throw Error("una lectura")
  return lectura.call(this, k)
}
```

3. Entregar y recargar para recuperar el lector nativo. Hay 2/2 y solo quedan `legado` y el id nuevo (`438505` en invitado, `436699` en Ana). **Desaparece `nueva` en ambos perfiles.** Sin origen antiguo, fallar únicamente la segunda lectura también borra `nueva`. Con lectura persistentemente fallida desde el arranque, ambos mapas siguen intactos hasta que se entrega en Repaso y vuelve a perderse esa entrada.

[Leer entregas](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:2640) ignora los estados de migración y puede devolver el legado o un objeto vacío cuando no logra leer el destino. [Registrar](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:2670) usa esa respuesta incompleta para reemplazar el mapa. [La entrega](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:7941) ya ha anotado los intentos y no comprueba el resultado del registro. La pérdida demostrada afecta al registro de entregas. Es distinta de la pérdida de intentos y tarjetas del apartado 1.

**Criterio de cierre.** Propagar el estado de error hasta la entrega. Impedir que una lectura incompleta autorice una escritura y conservar el borrador para reintentar sin duplicar intentos. Cubrir la última lectura, la verificación y el fallo al guardar el registro, con y sin legado.

## 4 · P0 condicionado al entorno · La reserva permite continuar sin exclusión

Serví la compilación local con `http://ds10.test:<puerto>`, resolviendo ese nombre a 127.0.0.1 solo en Chromium. Comprobé `isSecureContext === false` y `typeof navigator.locks === "undefined"`. No atribuyo este entorno a la publicación HTTPS.

**Sin inyectar errores ni alterar el reloj.** En A elegir 2 en la primera pregunta. En B continuar el mismo examen y avanzar a la segunda sin elegir. Abrir en A la confirmación de una pendiente y dejarla abierta. En B elegir 2 y esperar. El guardado se completó a los 20.051 ms en invitado y 20.084 ms en Ana. B todavía veía la reserva de A y tras recargar recuperó las dos respuestas. Aceptar entonces el aviso en A y recargar B. Queda una sola respuesta calificada, solo un intento de SQL #0 y ningún borrador. **Se perdió la segunda elección guardada** en `888cga` y `acb2d7`. En otra serie con dos entregas, ambas pestañas mostraron éxito para el mismo id. El estado observado en A tenía actividad 1, por lo que no cuento dos intentos.

**Con error inyectado únicamente en la reserva.** Hacer que `Storage.prototype.setItem` lance `QuotaExceededError` solo para claves que empiezan por `aprender.v1.bloqueo.`, delegando todas las demás escrituras en el método original. Alinear los clics en ambas páginas como en [V10](REVISION-ASTRA-OLA2-V10.md). No equivale a agotar toda la cuota real.

- **T34, 6/6 pérdidas**. Tras `primera`, enviar `A1` y `B1` a la vez. Ambas rutas terminan en `#/proyecto/entregado`. Tras recargar solo quedaron las versiones 1 y 2 con `primera` y `B1`. Tres repeticiones por perfil.
- **Primeras elecciones, 6/6 pérdidas**. Dos vistas nuevas, B avanza a la segunda, ambas eligen 2 a la vez. Los ids privados difieren y el borrador común solo contiene una de las preguntas. Tres repeticiones por perfil.
- **Control favorable**. Sin excepción y con solapamiento breve, en HTTP se conservan las tres versiones y las dos primeras elecciones con un id por perfil. Con Web Locks pasaron además 12/12 pares de primeras elecciones, seis por perfil.

[La reserva](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:2681) caduca en 30 segundos, pero [a los 20 segundos o ante una excepción](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:2704) ejecuta la operación sin haberla obtenido. También prosigue si falla la lectura de comprobación. Afecta a [Repaso](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:2734) y [T34](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:10753).

**Criterio de cierre.** Ante fallo, espera agotada o pérdida de titularidad, impedir la confirmación insegura, explicar el problema y conservar el trabajo para reintentar. Repetir ambas series y un diálogo superior a la caducidad de la reserva.

## Controles favorables de V10 y contraste con V5–V9

- **Entrega y edición.** Retuve `aprender.v1.entrega` del perfil, encolé Entregar en A y opción 1 en B sobre la segunda respuesta revisada como 2 y liberé con dos solicitudes pendientes. Pasa en ambos perfiles, incluso tras recargar, con [2,2], dos aciertos, actividad 2 y un intento por pregunta. Seis pares adicionales de clics alineados también calificaron 2. Si B ya guardó 1 y A pulsa Anterior, Entregar avisa y muestra la pregunta cambiada. Cancelar conserva el examen sin corregir. En la variante directa, volver a entregar da un acierto. Cuando B edita durante el aviso se mantiene la versión confirmada por A, tanto en el aviso de cambio como en el de pendientes.
- **Generación.** En el reinicio simple, A en blanco no se adelanta a B ni altera su borrador si B responde primero. Tras una entrega real de B, A queda bloqueada al primer clic y tras recargar persiste un único id con actividad 2. La sonda de V10 esperaba «Siguiente» y agotó la espera porque el botón desaparece. Verifiqué el resultado usando el estado de sesión y el almacenamiento. En otra prueba, el descarte atrasado de A dejó intactos el borrador ya creado por B y la época 1. B entregó 2/2 en ambos perfiles.
- **[T34](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:10715).** En los dos perfiles, `analisis` sin extensión conserva nombre y texto sin crear historial. Con una versión previa repetí cuatro rechazos por perfil, nombre, excepción de lectura, excepción de escritura y cuota real con 200 caracteres libres. En los ocho casos se conservaron ambos campos y el historial previo exacto. Tras corregir solo el nombre o recuperar el almacenamiento y reenviar, la recarga muestra únicamente las versiones 1 y 2 con sus textos íntegros. También se conserva el tercer texto escrito a mano tras dos entregas. La recuperación de campos rechazados es en memoria.
- **Migración.** Generé los dos mapas con la aplicación de V7 en un contexto separado. Pasan invitado primero y Ana primero con y sin marcador de esquema. Repetí los cuatro cruces con 50 entradas antiguas por perfil, una adicional en cada destino y solo 480 caracteres libres. T34 rechazó el envío sin cambiar ninguna de las cuatro claves y mantuvo el texto. Tras liberar espacio, reenviar y abrir ambos perfiles, comprobé una versión de proyecto y las dos uniones exactas de 51 entradas. La primera lectura fallida del destino al arrancar tampoco eliminó la entrada nueva en los casos de V10.

| Antecedente | Comprobación en el candidato |
|---|---|
| [V5](REVISION-ASTRA-OLA2-V5.md) | Se conservan los cinco ids recientes en las dos variantes y terminar no duplica intentos. Interactiva permite salir al agotar o acertar tras fallo. Pasan las seis lecturas fallidas de emergencia, el reintento íntegro y Rutas con huecos. |
| [V6](REVISION-ASTRA-OLA2-V6.md) | Con Web Locks pasan ambos órdenes y la entrega simultánea del mismo id, la restauración de una copia previa y cancelar o aceptar el cambio de modo. El descarte durante el diálogo sigue abierto. |
| [V7](REVISION-ASTRA-OLA2-V7.md) | T34 y Repaso usan claves separadas. Se retira el borrador vacío, la primera elección sobrevive a recargar y navegar conserva la edición remota. |
| [V8](REVISION-ASTRA-OLA2-V8.md) | Pasan T34 sucesivo atrasado, primeras elecciones compatibles, última edición explícita y protección de un examen nuevo ya guardado. Tras 51 descartes por perfil, hay 50 marcas, la inicial ha salido y A recarga limpia y editable. |
| [V9](REVISION-ASTRA-OLA2-V9.md) | Pasan entregas simultáneas de T34 con Web Locks, migración ordinaria cruzada, fusión de primeras elecciones, aviso directo y protección de la cola de cinco frente a la de dos. Los límites de estas garantías se detallan arriba. |

## B1–B7, Rutas y contenido

| Área | Resultado |
|---|---|
| B1 · Persistencia | **Abierta.** Pasan la transición ordinaria Lección → Repaso, la seguridad declarada por id y los controles anteriores. La confirmación con escrituras de otra vista pierde datos. |
| B2 · Perfil | Inicio, Proyectos, Lección y Progreso respetan el perfil de carga mientras otra pestaña cambia a Pepe. T34 sigue usando un historial global. |
| B3 · Copias | Descargué en invitado y Ana después del cambio de la otra pestaña a Pepe. Exactamente seis valores idénticos al almacenamiento del perfil, `progreso`, `srs`, `pref`, `dias`, `ultimo` e `intentos`. Pasan validación, reversión, cuota real con 200 fichas y Plan de 0,5, 1 y 1,5 horas. Quedan fuera T34 y el registro de entregas. |
| B4 · Navegación | SQL → Varianza → SQL, error tardío y CSV lento respetan la vista actual. |
| B5 · SQL | Pasa D-055 y el motor real rechaza las variantes inválidas. |
| B6 · Python | Cerrar devuelve el foco y reabrir permite ejecutar. Se recupera de la excepción síncrona de Worker y al salir termina los trabajadores. |
| B7 · Teclado y estados | Pasan foco en importación, veredicto y paginación, estados y contraste. Avanzado anuncia 199 con expertos. |

**Rutas.** En el [caso con huecos](F:/Proyectos/ProyectoServidor/aprender-v2/scripts/comprobar-rutas.mjs:207) solo SQL figura hecho en el tronco (1/14) y solo Calidad de datos en Analista (1/6). Los primeros pendientes son `como-estudiar` y `sql-subconsultas-y-cte`. El botón coincide con la fila destacada. Pasan desmarcado intermedio, perfiles, recarga y móvil.

**D-055.** Concuerdan [la decisión](F:/Proyectos/data-school/DECISIONES.md:138), [la ficha](F:/Proyectos/ProyectoServidor/aprender-v2/contenido/f03/sql-select-y-filtros.md:100) y [el comprobador](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/v2/vistas/leccion.js:425). Ejecuté dos veces cada uno de los cinco editores en la misma ficha, diez resultados «listo». Antes y después, `WHERE ciudad IS NULL ORDER BY fecha, id` devolvió «Correcto», Luis, fecha 2024-01-06, ciudad nula, ids 2 y 5 e importes 80 y 45,25. Se rechazó convertir el importe a texto. La batería rechazó también `= NULL`, orden inverso, columna omitida, cero filas, importe no numérico y fecha con sufijo.

**467/465.** Idénticas las rutas relativas y los bytes de las 467 fichas. El [manifiesto](F:/Proyectos/ProyectoServidor/aprender-v2/.verificacion/manifiesto.json) contiene 981 ficheros distintos de 465 conceptos. Existen los 981 scripts en ambos árboles y las 981 salidas en el archivo documental. Al ignorar terminadores de línea, solo difiere un comentario de `sql-select-y-filtros--03.sql` por dos tildes. Quedan sin evidencia ejecutada `fuentes-y-canales` y `rutas-de-aprendizaje`. El validador cuenta 13 fases, 37 fichas en F11, 817 pares competencia-ficha, 1.239 preguntas y 1.499 bloques.

**Miniaturas.** Forcé la decodificación en las seis páginas del catálogo y en los 63 detalles. Coinciden URL y ancho natural en 63/63 pares. Hay 50 recursos distintos, mínimo 683 px. P54, P58, P62 y P73 dieron 1.029, 741, 914 y 1.077 px, respectivamente.

## Puertas y alcance

Las 17 puertas terminaron con código 0 en la extracción válida. El fallo intermitente de API de V10 no reapareció.

| Comando | Resultado |
|---|---|
| `npm run build` | 369 figuras, 23 conjuntos, inventario offline resellado |
| `node generar.mjs --validar` | 467/467 |
| `python -I F:/Proyectos/data-school/tools/cifras.py .` | 467/465 en ambos árboles y 63 ZIP |
| `npm test` | Sesión, API aislada 142/142 y 9 recursos HTTP |
| `npm run test:ola2-regresiones` | 351/351, 21 más que V10 |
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

**Base y método.** Producto `v2/ola-1` en `1c102ca438dcf3310d0d6e7ab52c916b23391216`, padre `d4aaf431106ac75de532091b3b1d58d26ffc4b96`. Documentación `main` en `b6f05a8a33413c1a8a946982f35c1bc5f2f850c6`. Contrasté [las correcciones declaradas](OLA-2-ASTRA-CORRECCIONES.md) con los informes previos y el diff de dos archivos, 632 inserciones y 67 eliminaciones. Pasan `git diff --check d4aaf43..1c102ca` y `git diff --check` en producto. Node 24.19.0, Playwright 1.64.1, Chromium 160.0.8195.19 y Python 3.12.10. Descarté una primera extracción de tar por nombres con tildes dañados. Reextraje el archivo de Git con Python y ejecuté las puertas en esa copia temporal. Verifiqué que cada paquete de la comparación contiene su propio `sitio/app.js` y que el de la base coincide con Git.

**Límites.** El despliegue comunicado es `data-school-site@3a5c667`. Verifiqué el producto local. Quedan fuera el sitio público, otros motores, lectores de pantalla, la carga completa de Pyodide desde CDN y la reejecución de los 981 scripts de contenido. Las inyecciones de errores y el uso de la versión antigua para fabricar datos se limitaron a pruebas independientes. Producto limpio, sin cambios de código, commit, push ni despliegue.

## Avisos no bloqueantes y recomendación

- Si B cambia las dos respuestas de 2 a 1, A recibe un aviso de dos cambios y puede aceptar el conjunto. [Solo se enfoca la primera diferencia](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:7898). En ambos perfiles la aceptación global calificó [1,1]. Conviene mostrar un resumen de todas las diferencias antes de pedir conformidad.
- Una elección simultánea puede dejar el contador de una pestaña atrasado. Un fallo de cuota al guardar una edición local puede atribuirse a «otra pestaña». «Examen ya entregado» también aparece ante un descarte o una cola incompatible.
- La compilación avisa de datos del titular pendientes. P58 y P62 conservan imágenes de relación temática indirecta. La decodificación solo demuestra disponibilidad y correspondencia técnica.

**Hasta corregirlo**, evitar estudiar el mismo perfil en dos pestañas mientras una entrega está pendiente y conservar el texto de proyecto fuera del formulario. Para emitir GO, repetir los cuatro apartados bloqueantes en invitado y Ana, comprobar el estado tras recargar y mantener las 17 puertas en verde.
