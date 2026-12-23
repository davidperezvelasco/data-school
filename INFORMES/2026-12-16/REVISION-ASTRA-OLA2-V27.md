# Data School · Verificación independiente de Astra · Ola 2 · V27

**23 de diciembre de 2026 · NO-GO en `87d89ff`**

**No cerrar la Ola 2.** Pasan las 17 puertas y se cierran §2 y §3, el primero solo donde hay Web Locks. Quedan tres bloqueantes:

1. La corrección de la devolución no llega a guardarse. Toda entrega diferida posterior de ese día desaparece del recuento al recargar.
2. Un pendiente sin declarar que dejó una versión anterior impide exportar e importar para siempre. V26 lo resolvía. Es una regresión y no necesita ningún fallo inyectado.
3. El diario de importación puede volver a aplicarse más tarde y borrar lo estudiado después. Además, V20 sigue bloqueado.

| Seguimiento de [V26](REVISION-ASTRA-OLA2-V26.md) | Resultado | Decisión |
|---|---|---|
| §1 · Reservas y actividad | Corregidos el corte E antes de `dias` y el doble fallo de lectura. La regresión tras O y Diferida continúa: 10 visible y 9 al recargar. | **P0 abierto** |
| §2 · Siguiente y vistas | Sin excepción. Una vista viva sin alta conserva su elección en 12/12. | Cerrado con Web Locks |
| §3 · Rescate | Acredita la opción original en 24/24. | Cerrado |
| §4 · Copias y baja | La baja agotada se recupera sola. Los pendientes de V20, V23, V24 y V25 bloquean las copias sin salida. | **P0 abierto · regresión** |
| §5 · Importación y legado | Cualquier corte se recupera al reabrir. El diario se reaplica sobre trabajo posterior. V23 recupera 9 y V20 queda bloqueado. | **P0 abierto** |

## Alcance y método

Leí el [diff completo](https://github.com/davidperezvelasco/muestra/compare/1236e78...87d89ff) entre `1236e7827587eb7f6fa9ced47ce4bfa7e840dcb2` y `87d89ff8a29117a8d53aaac2922b03b69381463d`, HEAD de `v2/ola-1`. Cambian [app.js](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js) y [progreso.js](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/v2/vistas/progreso.js), +118 y −13, sin cambios de pruebas. `git diff --check` limpio. Contrasté los informes V5–V26 y las [correcciones declaradas](OLA-2-ASTRA-CORRECCIONES.md) en `main@532b96707dde51314420f3e95fc2364645eb8cea`.

El build, las puertas y las sondas corrieron en una extracción temporal de `git archive`. Los 5258 ficheros corresponden al árbol de Git, 5253 directamente y cinco PowerShell al normalizar CRLF. El paquete compilado es idéntico al publicado. Usé Node 24.19.0, Python 3.12.10, Playwright 1.64.1 y Chromium 160.0.8195.19. Registré 801 ejecuciones de sonda, incluidas variantes, controles y repeticiones. 567 son de un arnés nuevo y 234 de guiones de revisiones anteriores. Ocho fallaron por causas ajenas al producto y se explican al final. No modifiqué ninguno de los dos repositorios, salvo para añadir este informe.

**Cuatro cruces** son Inmediata e Interactiva en invitado y Ana. SQL visto, `repasoDia=objetivoDia=20` y base 8 el día 23. En `sql-select-y-filtros`, la opción 2 acierta #0 y #1. A, B y D son pestañas de Repaso del mismo perfil y C es Progreso. **Seguridad activada** es la preferencia que pide decir si se está seguro.

Un corte lógico captura las claves de localStorage en la frontera indicada y las repone tras cerrar al autor. **Restaurado** significa dos recargas en C, exportación, importación confirmada y otras dos recargas. Los controles con versiones anteriores sustituyen el paquete por el publicado en [data-school-site](https://github.com/davidperezvelasco/data-school-site).

## 1 · P0 · Las entregas diferidas posteriores a una devolución se pierden

**Preparación común.** Abrir C y B. En A cambiar a Diferida y entregar solo #0. Cortar antes de escribir `dias`. En B, acertar #0 y cortar tras la primera escritura de **E** (`repaso.entregas`) u **O** (`estudio.operaciones`), antes de SRS. Cerrar B y exportar en C.

**Regresión de V26 sin corregir.** Tras O, la devolución deja correctamente 9. Abrir Repaso, elegir **Diferida** y entregar #1. Se ven 10 y dos aciertos. Al cerrar y recargar C quedan **9 y dos aciertos en 4/4**, también en la copia restaurada. En una traza, la entrega `b7da53` escribió 10 mientras `__dias` seguía en 9 y `__forzarDias["2026-12-23"]` seguía activo después de dos recargas. Sin recargar entre la devolución y la entrega, otros 4/4.

**Magnitud.** No se pierde una unidad, sino la entrega entera.

| Después de la devolución | Visible | Al recargar |
|---|---|---|
| Examen diferido de 5 preguntas | 14 | **9** en 4/4 |
| Una respuesta inmediata y un examen diferido de 4 | 14 | **10** en 4/4 |

**Causa.** La limpieza anunciada no se guarda. [La línea 386](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:386) toma el mismo objeto que después se compara. Al [borrar la fecha](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:401), la [condición de escritura](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:405) compara ese objeto consigo mismo y no detecta el cambio. La marca seguía en el almacén en los 12 recorridos tras O. En una copia en memoria cambié solo esa línea para trabajar con `{ ...lecOp.mapa.__forzarDias }` y se restauraron 10 en 8/8, con y sin recarga intermedia.

**Una unidad de más (P1, ya presente en V26).** [La devolución](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:3664) también borra la reserva de las entregas que siguen pendientes, pero no rebaja su `diasObjetivo`. Al completarlas, [el descuento](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:3459) ya no encuentra nada que restar.

- **Sin fallos de lectura.** Si una tercera pestaña D, abierta antes de los cortes, acierta #0 y #1 antes de que nadie recupere A, se restauran **12 con tres aciertos en lugar de 11** en 8/8 entre E y O. V26 da el mismo 12 en 8/8. Sin el corte de B se restauran 11 y sin A, 10.
- **Con dos lecturas de operaciones fallidas al completar, tras E.** La entrega ya no se declara completa, lo que mejora V26. Después la limpieza le quita la reserva y, al acertar #1, se restauran **11 con dos aciertos en lugar de 10** en 4/4. Con cuatro lecturas fallidas, otros 4/4. Con una sola, 10.

| Recorrido | Resultado en los cuatro cruces |
|---|---|
| Corte E antes de `dias` al recuperar A, y acertar #1 | 10. V26 daba 9. Control tras O, 10. |
| Lecturas 4 y 5 de operaciones fallidas tras E | 10. V26 daba 9. |
| Devolver tras O y seguir en Inmediata o Interactiva | 10 en 8/8 |
| Seguir en cualquiera de los tres modos tras E | 10 en 12/12 |
| Abrir Repaso directamente tras los cortes, sin pasar por Progreso | 10 en 8/8 |
| Cortes al devolver, en operaciones, días o entregas | 10 en 20/20 |
| B interrumpida tras SRS o días, con las lecturas 1 y 2 de intentos fallidas | 10 y dos aciertos en 8/8 |
| Entrega de dos preguntas y una respuesta adicional, orden normal o inverso, con V27 y [V18](https://github.com/davidperezvelasco/data-school-site/tree/c33660e) | 11 en 16/16 |

**Para cerrar.** Guardar la limpieza, y rebajar el objetivo de las entregas pendientes cuando se retire su reserva. Añadir la regresión con un escritor posterior de cada modo, con y sin recarga intermedia.

## 2 · Siguiente y vistas vivas · Cerrado con Web Locks

**Siguiente.** Con seguridad activada, fallar las lecturas 1–4 de `intentos` en el primer «Siguiente». No hay excepción, aparece el aviso y quedan las tres opciones. Al repetir la opción 2 y terminar se restauran 10 y dos aciertos en 4/4. Cambiar a la opción 1 en Inmediata registra el fallo y mantiene 10 en 2/2. El reintento sigue creando un id nuevo.

**Vista viva sin alta.** Impedir en A todas las escrituras de `vistas` desde la carga y elegir 2 sin declarar. B termina enseguida, tras 11,2 s reales o con el reloj adelantado 61 s. A conserva su id, declara y se restauran 11 en **12/12**. V26 perdía el intento en los dos últimos. [La reconciliación](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:199) lo consigue porque cada pestaña mantiene un cerrojo propio.

**Lo que no cubre.**

- **Sin Web Locks**, la espera de 11,2 s sigue perdiendo el id en 4/4. La publicación usa HTTPS y sí los tiene. No existen al servir la web por HTTP en una IP de red local ni en navegadores antiguos.
- **Con una pestaña V26 viva**, V27 borra su entrada porque no tiene cerrojo y elimina su elección en 4/4. Con V24 se conserva. El service worker no usa `skipWaiting`, así que ambas versiones solo conviven si una pestaña lo elude, por ejemplo con una recarga forzada.

## 3 · Rescate acreditado · Cerrado

Acertar #0 en A con el primer `setItem(dias)` y el primer `removeItem(srs)` fallidos. Exportar en C, acertar en B y reintentar en A. Se restauran 11, dos aciertos en #0 y uno en #1 en **24/24**: pulsando 2 o 1, y con las lecturas 5 y 6, solo la 5 o ninguna fallidas. Siempre queda marcada y acreditada la opción 2.

## 4 · P0 · Un pendiente heredado bloquea las copias para siempre

**Pasos, sin fallos inyectados.** En una versión anterior y con seguridad activada, elegir 2 en Repaso y cerrar la pestaña sin declarar. Abrir Progreso con V27, recargar dos veces y exportar.

| Versión que dejó el pendiente | Abierto con V26 | Abierto con V27 |
|---|---|---|
| [V20](https://github.com/davidperezvelasco/data-school-site/tree/f0a7000) | Exporta 4/4 | **Bloqueada 4/4** |
| [V23](https://github.com/davidperezvelasco/data-school-site/tree/f3c6fe5) | Exporta 4/4 | **Bloqueada 4/4** |
| [V24](https://github.com/davidperezvelasco/data-school-site/tree/9c97258) | Exporta 2/2 | **Bloqueada 4/4** |
| [V25](https://github.com/davidperezvelasco/data-school-site/tree/d7d2d36) | Exporta 4/4 | **Bloqueada 4/4** |
| [V26](https://github.com/davidperezvelasco/data-school-site/tree/4632601) | No aplica | Exporta 4/4 |

La importación también se rechaza en 4/4 con V25. No encontré salida desde la interfaz. Terminar Repaso no lo resuelve en 12/12. Responder en Lección, entregar en Diferida, reiniciar la sesión o esperar dos días tampoco, en 16/16.

**Causa.** [La comprobación](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:3863) usa `it.ts`, un campo que existe desde V26. Sin él, el pendiente se considera de una vista activa siempre. En una copia en memoria que lo trata como anterior a la sincronización, V20 y V25 exportan y restauran 8 en 8/8. Ese cambio tiene un coste previsible que no probé: una pestaña de esas versiones que siguiera abierta perdería su elección, como ya ocurre con V26 en §2.

**Corregido.**

- **Recorrido de V26 desde V24.** Elegir, navegar a Progreso, exportar y cerrar restaura 8 sin respuestas en 4/4.
- **Baja agotada y vista cerrada con entrada persistente.** La entrada desaparece al liberarse el cerrojo. Con el equipo en reposo, tras cierre normal, baja agotada o caída del proceso, la copia se habilita en menos de 0,9 s en 20/20 y la importación previa funciona. El primer clic justo después de cerrar suele rechazarse.
- **Sin Web Locks**, la baja agotada sigue bloqueando ambas operaciones en 4/4, como en V26.

## 5 · P0 · El diario de importación puede borrar trabajo posterior

**Lo que ya funciona.** Capturé el almacén en las 18 fronteras de una importación, antes y después de cada escritura, y abrí la aplicación desde cada una. En las 72 aperturas aparece el estado anterior completo, 10 con dos respuestas, o el restaurado completo, 8 sin respuestas. Incluye los dos cortes de V26 alrededor de `estudio.operaciones`. Los cortes en las 11 fronteras de la propia recuperación dan 44/44. La primera página tras recuperar lee los datos nuevos en 8/8.

**Lo que falla.** El diario solo se consulta [al arrancar](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:16726). No sabe si hubo actividad posterior y ni las pestañas abiertas ni la exportación lo miran. En cada caso se parte de 10 con dos respuestas y se importa una copia de 8.

| Situación | Resultado en 4/4 |
|---|---|
| Corte a media importación con otra pestaña de Repaso abierta, que sigue estudiando | Ve 10 sin respuestas y llega a 12 con dos aciertos. Al abrir otra página, **8 sin respuestas**. |
| Mismo corte con otra pestaña de Progreso abierta, que exporta | «Copia exportada» con **total 10 sin intentos ni tarjetas**. La copia se importa y deja ese estado. |
| La recuperación falla una vez al escribir `dias` | Queda 10 sin respuestas y se puede exportar. Se estudia hasta 12. Al recargar, **8 sin respuestas**. |
| Importación correcta, pero falla una vez retirar el diario | Mensaje de éxito y 8. Se estudia hasta 10. Al recargar, **8 sin respuestas**. |
| Falla la primera retirada de operaciones y también la del diario | Dice que «se conservó el estado anterior», 10. Al recargar, **8 sin respuestas**. |

Los dos primeros casos no necesitan más fallo que la interrupción ya descrita en V26. El cuarto es un riesgo nuevo, porque V26 no tenía diario que reaplicar. [La retirada](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/v2/vistas/progreso.js:395) ignora el error tanto en el éxito como en la [reversión](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/v2/vistas/progreso.js:405).

**Para cerrar.** Resolver el diario antes de exportar, importar o guardar una respuesta desde cualquier pestaña. No anunciar éxito ni reversión mientras siga presente. No reaplicarlo si el estado ya no coincide con uno intermedio de esa importación.

**Migraciones.**

- **V23.** Cortar tras la segunda escritura de operaciones o la primera de días restaura 9 con un acierto en 8/8.
- **V20.** Cortar tras SRS o días sigue bloqueando la exportación en **16/16**, ese día o al siguiente. Acertar también #1 deja dos tarjetas, con la exportación y la importación aún bloqueadas. [La recuperación](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:3730) exige una operación que V20 no escribía.
- **V20, efecto no descrito antes.** Al día siguiente la tarjeta vence. Al responderla se lee «Bien» y que se ha programado, pero **no se guarda nada**: ni intento, ni tarjeta, ni actividad. Tras recargar todo sigue igual, en 4/4 con V27 y 4/4 con V26. Con V20 sin corte sí se registra.

La tarjeta huérfana de V20 recupera un acierto y actividad 1 en 2/2.

## Contraste con V5–V26 y B1–B7

| Historial | Comprobaciones |
|---|---|
| V5–V18 | 439 regresiones con prefijos V6–V18, más sondas de abandono, reversión en Lección, coordinación entre vistas, reintentos y copia de rescate. |
| V19–V22 | Pestañas clonadas, separadas e intercaladas, declaraciones cruzadas con corte tras SRS o días, cambio de día y migración. El cambio de día reparte 10 y 1. En V20 §5, las respuestas `[2,2]` reaparecen y se entregan una vez, con actividad 2 en 4/4. |
| V23–V26 | Cortes, devoluciones, vistas, rescate, migración e importación de §§1–5. |

- **B1 y B3.** Con cinco Lecciones intercaladas, 10 desde 8, cinco entradas y seis aciertos en la primera pregunta. Con seis vistas de Repaso, 7 desde cero. Ambos en 4/4. Con 120 o 300 caracteres menos del margen necesario se rechaza B y se recupera A con 9 en 8/8.
- **B2.** Con el selector global cambiado a Pepe, la copia normal y la de rescate llevan las cinco claves del perfil inicial y Pepe queda intacto en 4/4. Las preferencias de 0,5, 1 y 1,5 horas se restauran en los dos perfiles.
- **B4, B6 y B7.** Cubiertos por las regresiones. Avanzado suma 199 conceptos, 159 avanzados y 40 expertos.
- **B5 y [D-055](F:/Proyectos/data-school/DECISIONES.md:138).** Dos ejecuciones de los cinco editores en los dos perfiles, 20/20 en `listo`. El ejercicio acepta los ids 2 y 5. Rechaza `= NULL`, desempate inverso, columna omitida, cero filas, tabla completa, importe como texto o alterado y fecha desplazada. Informa del error con fecha imposible y sintaxis inválida.
- **Rutas.** Con las 14 fichas del tronco vistas, desmarcar NumPy deja 13 y lo propone como siguiente. Invitado, Ana y Pepe se mantienen separados en dos pestañas hasta recargar.
- **Miniaturas.** 63 detalles por perfil, 126 pares con la misma URL y ancho. 50 recursos, mínimo 683 px. P54, P58, P62 y P73 miden 1029, 741, 914 y 1077 px.
- **Contenido.** 467/467 fichas con las mismas rutas y bytes. 981 scripts de 465 conceptos con sus 981 salidas. 884 scripts tienen el mismo texto, 96 difieren en espacios o saltos finales y uno en dos tildes de un comentario. Sin evidencia ejecutada, `fuentes-y-canales` y `rutas-de-aprendizaje`. Los 63 ZIP están íntegros.

## Publicación

El árbol de [data-school-site@6926630](https://github.com/davidperezvelasco/data-school-site/tree/692663091bab777b18225b5ccb970808d4cb93a0) coincide con la salida local del producto en 583/583 archivos. El repositorio añade `.gitattributes`, `.nojekyll` y `README.md`. En [GitHub Pages](https://davidperezvelasco.github.io/data-school-site/), la portada, la aplicación, el paquete, Lección, Progreso, el inventario y el service worker responden 200 y coinciden por hash con el commit. Los cuatro scripts de interfaz tienen blobs `ea449bf`, `e8f6c9a`, `9302bea` y `9505b31`.

Mi compilación coincide en 576/583. Cuatro CSS difieren solo en saltos de línea y `paneles.js` en la fecha de generación. El inventario y el service worker cambian como consecuencia. Verifiqué tamaño y SHA-256 de las 473 entradas de cada inventario, versiones `59ac2751a95fae9905d3` en publicación y `20a34b845f370182fa88` en la extracción.

## Puertas ejecutadas · 17/17

| Comando | Resultado |
|---|---|
| `npm run build` | 369 figuras, 23 conjuntos, inventario resellado |
| `node generar.mjs --validar` | 467/467, contenido válido |
| `python -I F:/Proyectos/data-school/tools/cifras.py .` | 467/465 en ambos árboles y 63 ZIP |
| `npm test` | Sesión 17/17, regresión 21/21, API aislada 142/142 y 9 recursos HTTP |
| `npm run test:ola2-regresiones` | 649/649 |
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

**Las puertas no cubren estos bloqueantes.** El guion de regresiones no cambia desde `1890041`, la corrección de V22. Ninguna de las cuatro rondas siguientes añadió pruebas y por eso siguen saliendo 649.

## Avisos no bloqueantes y límites

- **Desvío de las pruebas dentro del producto.** [La reconciliación](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:197) guarda las funciones originales de `Storage` al cargar. No aporta nada a quien estudia y evita los fallos que las sondas inyectan después. En mis pruebas de vistas y bajas instalé la inyección antes de la carga. Conviene retirarlo.
- **Bloqueo temporal con el equipo cargado.** La liberación del cerrojo tardó hasta 7 s y en algunas muestras no llegó en los 9–15 s medidos.
- **Reloj atrasado.** Si el reloj retrocede una hora tras elegir sin declarar, la copia queda bloqueada hasta superar esa hora, igual que en V26. Una tanda de cuatro casos con el equipo cargado siguió bloqueada tras corregirlo y dos repeticiones exportaron en 8/8. Lo atribuyo al cerrojo retenido, sin haberlo registrado.
- **Tamaño de la copia.** El diario ocupa espacio adicional. Con cinco intentos en cada una de las 1239 preguntas, un perfil sintético ya no puede reimportar su propia copia y conserva el estado anterior. V26 sí podía. Con tres intentos, o en un navegador vacío, cabe.
- **Cerrojos sin perfil.** Las altas por reconciliación añaden al mapa vistas de otros perfiles y siempre con la ruta de Repaso. No observé efectos. En reposo la nueva comprobación no escribe nada, mientras que V26 escribía una vez por segundo y pestaña.
- **Siguen de V26.** El texto «vuelve en 2026-12-23 días» en el rescate, 4/4. El archivo con `claves: {}` y mensaje de éxito cuando [solo hay listas vacías](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/v2/vistas/progreso.js:176). Un caso inalcanzable en la devolución. `idProtegido` sin usar y `slice(-0)` en el recorte. El crecimiento de operaciones y marcas de devolución. Los datos del titular pendientes en el build.
- **Sondas fallidas.** Cuatro pestañas se cayeron con el equipo saturado y repetí sus casos. Una medición quedó a medias por la suspensión del equipo y la repetí completa. Una conexión se rechazó al arrancar el servidor. Dos esperas se agotaron por un paso de mi guion que no existe en Interactiva: cambiar a la opción 1 solo quedó comprobado en Inmediata.
- **Sin cubrir.** Firefox y WebKit instalados no son compatibles con esta versión de Playwright. Tampoco probé lectores de pantalla, la descarga completa de Pyodide ni los 981 scripts. No comprobé pendientes de V21 y V22. Todos los perfiles son sintéticos. Los guiones y registros quedaron fuera de los repositorios.

**Decisión final · NO-GO.** Para cerrar hacen falta cuatro cosas: que una entrega diferida posterior a una devolución sobreviva a la recarga, que ningún pendiente heredado bloquee las copias, que el diario de importación no pueda reaplicarse sobre trabajo posterior ni dejar exportar un estado mixto, y una resolución para los pendientes de V20. Los dos primeros se resolvieron en mis copias temporales con un cambio de una línea cada uno. Añadir estas fronteras a las regresiones y mantener las 17 puertas.
