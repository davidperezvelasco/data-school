# Data School · Revisión independiente de Astra · Ola 2 · V8

## Veredicto · NO-GO

**17 de diciembre de 2026 · NO-GO para cerrar la Ola 2 en `0ad988a`.** Las 289 regresiones y todas las puertas de V7 pasan. Las pruebas adicionales reproducen pérdida de respuestas, una discrepancia entre la opción marcada y la calificada y el descarte de una sesión posterior. La migración del registro de exámenes de invitado depende del orden de uso. Además, dos pestañas del Espacio de proyecto pueden perder una versión entregada. Este último fallo ya existía en la base.

| Bloqueante de [V7](REVISION-ASTRA-OLA2-V7.md) | Resultado en V8 |
|---|---|
| 1 · Claves y versiones T34 | **Parcial.** Resuelta la colisión directa. Con un solo editor de proyecto se conservan los textos, las versiones 1/2/3 y el examen en ambos órdenes. Quedan la migración en invitado y la escritura atrasada de T34. |
| 2 · Borrador vacío | **Cerrado.** No se crea al avanzar en blanco. Se retiran también los vacíos generados por V7. La primera elección sobrevive a recargar en invitado y Ana. |
| 3 · Revisión y calificación | **Parcial.** Pasa el recorrido original con borrador compartido al abrir B. Fallan dos pestañas abiertas antes de elegir y una nueva pulsación en la misma pregunta. |
| 4 · Descarte entre pestañas | **Parcial.** Pasa la recarga inmediata de A tras ambos descartes. Una acción tardía aún puede sobrescribir o borrar el examen nuevo de B. El descarte deja de invalidar la copia privada al salir de la lista de 50. |

**Prioridad de uso.** Hasta corregirlo, conviene mantener una sola pestaña de edición por proyecto o examen y conservar los textos de proyecto fuera del portal. Las seis claves de estudio no incluyen el historial T34.

## Bloqueantes reproducidos

Salvo donde se indica, cada caso parte de un contexto nuevo de Chromium con SQL SELECT y filtros como única ficha vista, modo diferido y dos preguntas en `#/repaso`. A y B comparten origen y perfil. Las respuestas correctas son 2 y 2. Los identificadores abreviados son los seis caracteres finales. Comparé el contenido de los almacenes con las selecciones, avisos y resúmenes visibles.

### P0 · Una segunda pestaña de T34 sustituye una versión ya entregada

1. En `#/proyecto` entregar el primer texto de `analisis.md`. Abrir otra pestaña de proyecto con esa versión y dejarla abierta.
2. Entregar el segundo texto desde la primera. Completar y entregar el examen en otra pestaña. Verificar los dos textos y el registro 2/2.
3. En el formulario que quedó abierto con una versión, entregar un tercer texto. Recargar el historial.

**Resultado en ambos perfiles.** Quedan las versiones 1 y 2 con el primer y el tercer texto. Desaparece el segundo y nunca se crea la versión 3. El registro del examen queda intacto (`f5290c` en invitado y `facf97` en Ana). Repetí el caso sin abrir Repaso, tanto con `557d433` como con `0ad988a`. Los cuatro controles perdieron el segundo texto. Es un defecto previo de T34 independiente de la separación de claves.

[El historial se carga al arrancar](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:10370). [El formulario](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:10457) entrega esa lista en memoria a [versionar](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/entregas.js:79), que usa su longitud y devuelve la lista completa. **Cierre** — Releer y actualizar la lista de forma serializada, o detener la entrega y avisar del conflicto. Exigir tres textos distintos y versiones 1/2/3 tras recargar, con y sin examen intercalado.

### P1 · El primer guardado de proyecto puede impedir la migración de V7

Generé un examen SQL 2/2 con el código de V7, cerré esa pestaña y abrí el candidato en el mismo contexto. Probé guardar una versión de proyecto antes o después de entregar otro examen de Varianza. El mapa antiguo era auténtico y el esquema ya estaba actualizado.

| Perfil y primera operación en V8 | Registro antiguo | Registros finales en la clave nueva |
|---|---|---|
| Invitado · entregar proyecto | `f988cf` | Solo el nuevo `f965e1` |
| Invitado · entregar examen | `c3bc3a` | Antiguo y nuevo `38f339` |
| Ana · entregar proyecto | `3aeae8` | Antiguo y nuevo `350d01` |
| Ana · entregar examen | `efab1f` | Antiguo y nuevo `0465a8` |

La [clave nueva](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:149) es `aprender.v1.repaso.entregas` con sufijo del perfil. [leerEntregas](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:2593) copia el mapa antiguo cuando se consulta y excluye las listas. En invitado, antes de esa consulta, [el guardado T34](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:10460) sustituye el mapa global por una lista. En ese instante la clave nueva seguía ausente. Se pierde el registro interno que identifica la entrega previa. No observé borrado de intentos ni de SRS por esta operación.

**Cierre** — Preservar y verificar el mapa antes de cualquier escritura que pueda sustituirlo. Mantener intactas las listas T34. Cubrir también la [normalización inicial de listas](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/migracion.js:75) si aún falta migrar el esquema. La migración no puede reconstruir textos que V7 ya sobrescribió.

### P1 · Dos pestañas abiertas en blanco pierden la primera elección

Abrir A y B antes de responder. Avanzar B a la segunda pregunta sin elegir. Marcar 2 en A y después 2 en B. Repetir invirtiendo el orden de los clics. La revisión sube de 1 a 2 con el mismo id, pero desaparece la primera elección. Al confirmar la entrega parcial solo queda un intento y actividad 1.

| Perfil | Orden de elección | Id | Única pregunta registrada |
|---|---|---|---|
| Invitado | A → B | `f87382` | Segunda |
| Invitado | B → A | `291de5` | Primera |
| Ana | A → B | `cf0702` | Segunda |
| Ana | B → A | `2b76af` | Primera |

**Variante sin aviso.** Con B esperando en la segunda, completar las dos en A y comprobar `[2,2]`. Pulsar 2 en B. A aún dice «Todo respondido». Entregar en A. No hay diálogo y se lee «1 de 2 respondidas · 1 correcta». Actividad 1 en ambos perfiles (`d78771` y `8214d7`).

[guardar](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:7600) adopta el id ajeno y asigna su revisión a `revBase` antes de compararla. La [condición de fusión](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:7603) queda falsa y se guarda únicamente la copia local. [La entrega](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:7728) lee el mapa ya incompleto. El [aviso de pendientes](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:7998) usa la instantánea local. También observé el caso inverso en ambos perfiles, un aviso de una pendiente con las dos respuestas guardadas y un resumen final 2/2.

**Cierre** — Al descubrir un borrador, incorporar su contenido y comprobar su identidad y cola antes de aplicar la elección, o exigir revisión del conflicto. Calcular pendientes sobre la misma revisión que se va a entregar. Verificar dos aciertos, un intento e intervalo de un día por tarjeta y actividad 2 en ambos órdenes.

### P1 · En la misma pregunta se puede mostrar 2 y calificar 1

En A marcar 2 en la primera, abrir B y continuar. Avanzar ambas a la segunda. En una pestaña pulsar 2, en la otra 1 y en la primera volver a pulsar 2 dentro del mismo segundo redondeado. Entregar desde la que muestra 2.

**Cuatro reproducciones** con clics DOM consecutivos, intercambiando A y B en invitado (`3280eb`, `73ecd4`) y Ana (`53278a`, `745eac`). Las revisiones 4, 5 y 6 guardaron respectivamente `[2,2]`, `[2,1]` y `[2,1]`. La opción visible era 2, el intento de la segunda fue 1 y el resumen dio una correcta. También ocurrió con clics ordinarios de Playwright en invitado. En una ejecución de Ana que cruzó el segundo se conservó el 2.

[La fusión compara el JSON con la base](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:7612). Si coinciden opción y [segundos redondeados](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:7933), ignora la pulsación explícita. El botón queda marcado según el clic. **Cierre** — Registrar qué pregunta se acaba de editar, distinguirlo de navegar y reflejar el resultado guardado o avisar del conflicto antes de calificar. Probar dentro y fuera del mismo segundo.

### P1 · Una acción atrasada puede eliminar el examen posterior

1. B elige 1, recarga y A abre el mismo examen. Dejar en A la oferta de continuar.
2. En B usar «Empezar de cero» o pasar a interactiva, aceptar y volver a diferida. Completar un nuevo examen con `[2,2]`.
3. En A pulsar el antiguo «Empezar de cero». El borrador nuevo sigue intacto en ese instante. Pulsar 2 en la primera de A y entregar desde B.

**4/4 fallos.** Con ambos mecanismos en invitado (`ed9553`, `9af12a`) y Ana (`31fa68`, `3f7629`), el nuevo id conserva solo la primera respuesta. B entrega sin aviso de pendientes y queda actividad 1. [El reinicio local](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:7866) deja la vista sin id y la siguiente elección vuelve a adoptar el ajeno como en el caso anterior.

**Otra vía.** Con una sola respuesta en cada examen, A muestra 1 del antiguo y B ha guardado 2 en el nuevo. Cambiar a interactiva desde A y aceptar el aviso genérico de una respuesta. [El manejador](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:13666) toma el id devuelto por `leerSesion()` y descarta el examen nuevo de B (`656b93` y `fd1ebe`). Sí hubo confirmación, pero la vista mostraba otro examen.

**Límite de invalidación.** Dejar A con copia privada, descartar en B y hacer 50 descartes más mediante el selector de modo. [La lista](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:2577) expulsa el primer id. Al recargar A vuelve «Continuar» con 2 marcada, sin borrador común. Al intentar elegir 1 quedan cero opciones y aparece el aviso de entrega previa. Reproducido en ambos perfiles.

**Cierre** — Vincular el descarte al examen visible, comprobar que sigue vigente y evitar que una vista reiniciada escriba sobre otro examen. Una copia privada descartada debe seguir inválida aunque roten las últimas 50 marcas. Exigir que sobrevivan id, respuestas y calificación 2/2 del examen nuevo.

## Controles favorables y regresiones anteriores

- **T34 y examen.** Con un editor de proyecto, guardé dos versiones reales, entregué el examen, guardé la tercera y repetí el envío desde una pestaña atrasada. Comparé las listas completas y el registro del examen tras recargar. Pasan invitado y Ana. También pasan si primero se entrega el examen y después se crean las tres versiones.
- **Vacíos.** [Avanzar sin elegir](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:7593) dejó ambos almacenes sin borrador. Abrí una pestaña nueva, elegí y recargué. También generé vacíos auténticos con V7 (`d121ea` y `a1bdab`). [V8 los retiró](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:7517), ofreció tres opciones y conservó la elección con id nuevo. Pasó además un vacío sin revisión en los dos almacenes.
- **V7 y V6 con id compartido desde el inicio.** Tras la primera elección de A, B continúa. A marca 1 en la segunda, B avanza sin editar y conserva ambas, luego sustituye 1 por 2. Entregué A → B, B → A y simultáneamente en cada perfil. En 6/6 hubo un resumen, un aviso de entrega previa, dos intentos correctos con ids estables, dos tarjetas con un acierto e intervalo 1 y actividad 2 tras recargar. También se fusionaron ediciones en preguntas distintas con id conocido.
- **Descarte ordinario y restauración.** En ambos perfiles y por ambos mecanismos, recargar A retiró su copia privada y mostró dos preguntas editables. Un envío tardío con id antiguo respetó el examen posterior. Probé los dos cambios de modo con una y dos elecciones, cancelé, recargué, continué y acepté en las ocho combinaciones. Los 16 diálogos dieron el recuento correcto. Importar una descarga previa real tras entregar dejó dos pendientes sin resumen fantasma. Tras otra entrega quedaron dos registros internos y solo dos intentos de estudio nuevos.
- **V5.** Pasan las cinco variantes de finalización, las dos de historial lleno con cinco ids intactos, el agotamiento y el acierto tras fallo en interactiva, los huecos de Rutas y los seis fallos de lectura de la copia de emergencia. En estos últimos se canceló la descarga parcial y el reintento conservó todas las cadenas de Ana.

| Área | Evidencia del candidato |
|---|---|
| B1 · Persistencia | Abierta por los casos anteriores. Pasan Lección → Repaso, seguridad por id, preguntas iguales y distintas en el historial, próxima tarjeta elegible y Visto/Dominado. |
| B2 · Perfil de página | [Perfil fijado al cargar](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:127). Con B en Pepe, A mantiene Ana en Inicio, bloque de P20, Lección, Rutas, Progreso y descarga. T34 utiliza una lista global distinta de los bloques de P20. |
| B3 · Copias | Descargas completas reales con exactamente `progreso`, `srs`, `pref`, `dias`, `ultimo` e `intentos`, con sufijo solo en Ana. Sin sesión, borrador, entregas ni descartes. [Validación y reversión](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/v2/vistas/progreso.js:302) pasan claves ausentes y ajenas, tipos, rangos, fechas, segunda escritura fallida, cuota real con 200 fichas y Plan de 0,5/1/1,5 horas. |
| B4 · Navegación | Pasan SQL → Varianza → SQL, error tardío y CSV lento sin sustituir el contenido actual. |
| B5 · SQL | Pasan motor, ejecución repetida y comprobador D-055. |
| B6 · Python | Cerrar mientras ejecuta devuelve el foco. Reabrir permite ejecutar. Se recupera de la excepción síncrona de Worker y termina el trabajador al salir. |
| B7 · Teclado y estados | Pasan foco de importación y cancelación, veredicto del quiz, paginación, estados y contraste. Avanzado anuncia 199 con los 40 expertos. |

## Rutas, D-055, contenido y miniaturas

**Rutas.** [La vista](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/v2/vistas/rutas.js:185) usa Visto o Dominado por id del perfil. En [el control con huecos](F:/Proyectos/ProyectoServidor/aprender-v2/scripts/comprobar-rutas.mjs:207) solo SQL estaba hecho en el tronco (1/14) y solo Calidad de datos en Analista (1/6). Primeros pendientes `como-estudiar` y `sql-subconsultas-y-cte`. El botón coincide con la fila destacada. Pasan desmarcado intermedio, dos perfiles, recarga, salidas y móvil.

**D-055.** [Decisión](F:/Proyectos/data-school/DECISIONES.md:138), [ficha](F:/Proyectos/ProyectoServidor/aprender-v2/contenido/f03/sql-select-y-filtros.md:98) y [ejercicio](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/v2/vistas/leccion.js:421) comparten el empate. Ejecuté los cinco editores dos veces por editor en la misma página. Las diez ejecuciones llegaron a listo. Antes y después, `ciudad IS NULL ORDER BY fecha, id` produjo «Correcto» con `[2, Luis, 80, 2024-01-06, NULL]` y `[5, Luis, 45.25, 2024-01-06, NULL]`. Se rechazó el importe convertido a texto. La batería rechazó también `= NULL`, orden inverso, columna omitida, cero filas, importe «error» y fecha con sufijo. Los cinco scripts del archivo y producto coinciden por líneas salvo dos tildes en un comentario del tercero.

**467/465.** Rutas relativas y bytes idénticos en las 467 fichas Markdown. El [manifiesto](F:/Proyectos/ProyectoServidor/aprender-v2/.verificacion/manifiesto.json) contiene 981 entradas para 465 conceptos. Existen los 981 scripts en ambos árboles y sus 981 salidas en el archivo. Solo quedan fuera `fuentes-y-canales` y `rutas-de-aprendizaje`. El validador cuenta 13 fases, 37 fichas en F11, 817 pares competencia-ficha, 1.239 preguntas y 1.499 bloques.

**Miniaturas.** [Catálogo](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/v2/vistas/proyectos.js:26) y [detalle](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/v2/vistas/proyecto-detalle.js:28) coinciden en 63 asignaciones y 50 SVG distintos. Decodifiqué las 63 imágenes de las seis páginas con 63 enlaces únicos y ancho mínimo de 683 px. En los cuatro detalles comprobados coincidieron ruta y ancho natural con el catálogo.

| Proyecto | SVG | Ancho |
|---|---|---|
| P54 | `discretas-binomial-pn-limite-y-cola.svg` | 1.029 px |
| P58 | `integrales-suma-de-riemann.svg` | 741 px |
| P62 | `dispersion-misma-media-dos-equipos.svg` | 914 px |
| P73 | `confusion-matriz-y-prevalencia.svg` | 1.077 px |

## Puertas ejecutadas

| Comando | Resultado |
|---|---|
| `npm run build` | 369 figuras, 23 conjuntos e inventario offline resellado |
| `node generar.mjs --validar` | 467/467 válidos |
| `python -I tools/cifras.py <extracción>` | 467/465 en ambos árboles y 63 ZIP |
| `npm test` | Sesión, API aislada con 142 comprobaciones y 0 fallos, 9 recursos HTTP |
| `npm run test:ola2-regresiones` | 289/289 |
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
| `git diff --check 557d433..0ad988a` y `git diff --check` | Salida 0 |

## Avisos no bloqueantes y alcance

- **Aviso de cambio de cola corregido.** Tras contestar SQL y marcar Varianza, aparecieron cinco pendientes y el aviso de descarte en ambos perfiles. Conviene precisar que las elecciones sin entregar no pasan al historial.
- **Cobertura.** Las [13 comprobaciones añadidas](F:/Proyectos/ProyectoServidor/aprender-v2/scripts/comprobar-ola2-regresiones.mjs:1505) parten de una lista T34 preparada o de un borrador que B ya conoce en el caso de revisión. Añadir los recorridos anteriores con formularios reales y ambos órdenes. Quedan sin certificar la ausencia de Web Locks y el fallo de escritura del registro interno. La compilación sigue avisando de campos del titular pendientes. P58 y P62 conservan figuras de relación indirecta.
- **Revisión local.** Producto `v2/ola-1` en `0ad988a9812621e7c5af0be53b56357e91fdac9c`, base `557d433be1cd1ebe3ffb5a65b332cec8e6155cab`. Documentación `main` en `61fc1802c745f1955ac96479e5de1aa53b2a7e95`. Revisé el diff completo, 321 inserciones y 15 eliminaciones en dos archivos, frente a [V5](REVISION-ASTRA-OLA2-V5.md), [V6](REVISION-ASTRA-OLA2-V6.md), V7 y las [correcciones declaradas](OLA-2-ASTRA-CORRECCIONES.md).
- **Método.** Extracción temporal de Git, dependencias locales, Node 24.19.0, Playwright 1.64.1, Chromium 160.0.8195.19 y Python 3.12.10. Para los controles de V7 serví en memoria el paquete con el bloque de la aplicación de la base (blob `35c22b54cd6f992ac3f8e09b0c88644ddf56e2f1`) y desactivé el service worker en esos contextos. La primera sonda apuntaba al recurso individual que no carga la página. Los resultados de migración proceden de la repetición que verificó la carga de `assets/paquete.js` y la presencia del mapa antiguo. Las puertas usaron el candidato sin sustituciones.
- **Límites.** La referencia comunicada es `data-school-site@ce25d25`. No validé el despliegue público, otros motores, lectores de pantalla, la carga completa de Pyodide desde CDN ni el lote de proyectos guardados. La paridad de contenido no implica reejecutar los 981 scripts. El producto quedó limpio y el JSON de estados conservó el blob de HEAD `0379c87590071bfc740563cc374385ee81d7d1d0`. Sin cambios de código, commit, push ni despliegue.

**Criterio para GO.** Conservar los tres textos T34 y el mapa previo en cualquier orden, proteger las elecciones desde la primera escritura compartida, hacer coincidir selección, aviso y calificación, e impedir que una vista obsoleta altere un examen posterior o recupere uno descartado. Repetir estos casos en ambos perfiles junto con las puertas de la tabla.
