# Data School · Verificación independiente de Astra · Ola 2 · V28

**23 de diciembre de 2026 · NO-GO en `000da51`**

**No cerrar la Ola 2 todavía.** Pasan las 17 puertas y el uso normal sale limpio: 50 sesiones al azar con tres pestañas, 1700 acciones y ninguna anomalía. Quedan tres bloqueantes, y todos necesitan que el navegador se cierre justo en medio de un guardado:

1. **Importación cortada a medias.** Si otra pestaña ya abierta hace algo después, queda para siempre una mezcla del estado anterior y el importado, y se puede exportar. En V27, abrir una ficha o marcar «Dominado» no causaba daño: en eso es una regresión.
2. **Respuestas cortadas en V20, V21 o V22.** Siguen impidiendo exportar e importar, y no encontré salida desde la interfaz. Al día siguiente, Repaso dice «Bien» en esa pregunta y no guarda nada.
3. **Entrega diferida desde una pestaña abierta antes de una devolución.** Se ve guardada, pero su actividad desaparece al recargar.

**Hay una corrección probada.** Añade 19 líneas a `app.js` y solo la apliqué en una copia temporal. Resuelve los tres casos y otro nuevo en Lección, y mantiene las 17 puertas. Está en [la última sección](#corrección-probada-en-una-copia-temporal).

| Seguimiento de [V27](REVISION-ASTRA-OLA2-V27.md) | Resultado | Decisión |
|---|---|---|
| §1 · Entregas tras una devolución | Abriendo Repaso después, se conservan en 16/16. Con la pestaña ya abierta en Diferida, se pierden en 8/8. | **P1 abierto** |
| §1 · Unidad de más | No aparece con tercera pestaña (8/8) ni con lecturas fallidas (12/12). | Cerrado |
| §2 y §3 · Siguiente, vistas y rescate | 16/16 y 8/8. | Cerrados con Web Locks |
| §4 · Pendientes sin declarar | Los de V20 a V28 dejan exportar e importar en 32/32. | Cerrado |
| §5 · Diario de importación | Ya no borra trabajo posterior. Deja mezclas permanentes en 60 de 96 cortes. | **P0 abierto · regresión parcial** |
| §5 · Respuestas cortadas en V20 | Bloquean las copias en 16/16, contando también V21 y V22. | **P0 abierto** |
| Nuevo · Respuesta cortada en Lección | Bloquea las copias hasta repetir esa pregunta. Ocurre desde V20. | **P1** |

Mantengo los niveles de V27 para poder comparar, salvo §1. Baja a P1 porque ya solo afecta a una pestaña abierta de antes y las respuestas se conservan. Todos estos casos son muy poco probables en la práctica.

## Alcance y método

Leí el [diff completo](https://github.com/davidperezvelasco/muestra/compare/87d89ff...000da51) entre `87d89ff8a29117a8d53aaac2922b03b69381463d` y `000da519baa49eb356c7145e48e74570dae2802e`, HEAD de `v2/ola-1`. Cambian [app.js](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js) y [progreso.js](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/v2/vistas/progreso.js), +70 y −7, sin cambios de pruebas. `git diff --check` limpio. Contrasté los informes V5–V27 y las [correcciones declaradas](OLA-2-ASTRA-CORRECCIONES.md) en `main@28db8342cf82665198dee6920fe75e43b5ea226b`.

El build, las puertas y las sondas corrieron en una extracción temporal de `git archive`, con 5258 ficheros iguales al árbol de Git. Usé Node 24.19.0, Python 3.12.10, Playwright 1.64.1 y Chromium 160.0.8195.19. Registré 1823 ejecuciones de sonda: 908 sobre el producto y versiones anteriores, y 915 sobre la corrección. No modifiqué ningún repositorio, salvo para añadir este informe.

- **Cuatro cruces.** Inmediata e Interactiva, como invitado y como Ana. SQL visto y 8 de actividad ese día. En `sql-select-y-filtros`, la opción 2 acierta las preguntas #0 y #1.
- **Pestañas.** A, B y D son de Repaso y C es de Progreso, todas del mismo perfil.
- **Corte.** El navegador se cierra justo después de una escritura concreta. Lo simulo guardando `localStorage` en ese punto y reponiéndolo tras cerrar la pestaña.
- **Devolución.** La aplicación da por no hecha una respuesta cortada y resta su unidad de actividad.
- **Resultado final.** Lo mido tras recargar dos veces, exportar, importar y recargar otras dos.
- **Versiones anteriores.** Uso los paquetes publicados en [data-school-site](https://github.com/davidperezvelasco/data-school-site), servidos desde el mismo origen que V28.

## 1 · P1 · Diferida ya abierta antes de una devolución

**Corregido.** V27 perdía la entrega entera. Ahora se conserva si Repaso se abre después de la devolución.

| Después de la devolución | V27 | V28 |
|---|---|---|
| Una respuesta diferida, recargando antes | 9 | **10** en 4/4 |
| La misma, sin recargar | 9 | **10** en 4/4 |
| Examen diferido de cinco preguntas | 9 | **14** en 4/4 |
| Una respuesta inmediata y un examen de cuatro | 10 | **14** en 4/4 |
| Tercera pestaña que acierta #0 y #1 | 12 | **11** en 8/8 |
| Dos o cuatro lecturas de operaciones fallidas al recuperar | 11 | **10** en 8/8 |
| Una sola lectura fallida | 10 | **10** en 4/4 |

La columna de V27 procede de su informe. Repetí como control la primera fila, la tercera pestaña y las dos lecturas fallidas, con igual resultado.

**Lo que falta.**

1. Abrir C y B. En A, cambiar a Diferida, elegir 2 en #0 y entregar. Cortar antes de escribir `dias`.
2. En B, acertar #0 y cortar tras la primera escritura de `estudio.operaciones`.
3. Abrir D, que ya arranca en Diferida, y elegir 2 en #1 sin entregar.
4. Exportar en C. La devolución deja 9.
5. Entregar en D. Se ven 10 y dos aciertos. Al recargar C quedan **9 y dos aciertos en 4/4**.

Con cinco respuestas en D se ven 14 y también quedan **9 en 4/4**. Las respuestas y sus tarjetas se conservan: solo se pierde la actividad. V27 falla igual.

**Causa.** [La devolución](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:3626) activa `__forzarDias`, que impone el valor guardado aunque sea menor. Solo lo retira [la siguiente sincronización](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:3680), y entregar en Diferida no la ejecuta.

**Dos cortes en cualquier punto.** Combiné las 18 escrituras de A con siete puntos de B. Quedan bien 124 de 126. En las otras dos falta una unidad: 9 con dos aciertos y 10 con tres. Ocurre si A se corta justo al anotar que `dias` está hecho, porque [esa anotación](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:3501) se da por buena aunque B haya reservado después. En las 14 combinaciones de ese tramo V27 fallaba en tres, así que mejora. Descartar el examen o cambiar de modo tras la recuperación no altera nada, 36/36.

## 2 y 3 · Siguiente, vistas vivas y rescate · Cerrados con Web Locks

- **Siguiente.** Con las lecturas 1–4 de `intentos` fallidas no hay excepción, aparece el aviso y quedan las tres opciones. Al terminar, 10 y dos aciertos en 4/4.
- **Vista viva sin alta.** A conserva su identificador y se restauran 11 en 12/12: enseguida, con el reloj adelantado 61 s y tras 11,2 s reales.
- **Rescate.** Pulsando 2 o 1 se restauran 11, siempre con la opción 2 acreditada, en 8/8.

La corrección de §4 toca la comprobación de vistas, pero solo para los pendientes sin `ts`. Siguen los límites descritos en V27.

## 4 · Pendientes sin declarar · Cerrado

Elegir 2 con seguridad activada en una versión anterior, cerrar sin declarar y abrir Progreso con V28. Exporta al primer intento y restaura 8, sin respuestas.

| Versión que dejó el pendiente | V28 |
|---|---|
| V20, V23, V24 y V25 | 16/16. V27 las bloqueaba. |
| V21 (dos publicaciones), V22 y V26 | 8/8 |
| V27 y V28 | 8/8. En una repetición, el cerrojo de la pestaña recién cerrada tardó más de 5 s en soltarse. |

**Coste.** Si la pestaña antigua sigue abierta, V28 retira su elección. Al declarar, V23–V26 dicen «No se ha podido guardar. Inténtalo de nuevo.» y no guardan. V20 guarda tarjeta y actividad, pero no el intento. V27 lo guarda todo. Es un caso por versión, y solo conviven si una pestaña elude el service worker.

## 5 · P0 · Una importación cortada deja mezclas permanentes

**Corregido.** Si falla la retirada del diario tras importar bien, lo estudiado después se conserva en 12/12: con página nueva, en la misma página y con Repaso ya abierto. Si falla también la importación, queda completo el estado anterior en 4/4. V27 lo perdía. Exportar tras un corte completa antes la importación, si nadie ha hecho nada después.

**Lo que falla.** Partir de 10 con dos respuestas y dos tarjetas. Importar una copia de 8 sin respuestas y cortar. Otra pestaña, abierta antes, hace una sola cosa. Después se abre Progreso. Cada fracción cuenta las ocho escrituras en que puede caer el corte.

| Acción en la otra pestaña | V27 | V28 |
|---|---|---|
| Responder una pregunta | 0/8, pierde esa respuesta | **3/8** |
| Abrir una ficha | 8/8 | **3/8** |
| Marcar «Dominado» | 8/8 | **3/8** |
| Exportar | 8/8, pero en tres cortes la copia sale mezclada | 8/8, sin copias mezcladas |
| Cambiar el tema o importar | 8/8 | 8/8 |

V28 repite 3/8 en las tres acciones y en los cuatro cruces: 60 mezclas en 96 cortes. V27 lo medí en invitado/Inmediata. Las mezclas que deja abrir una ficha son dos:

- **10 de actividad y dos respuestas, sin tarjetas**, si se corta tras borrar las tarjetas o el último tema.
- **10 de actividad, sin respuestas ni tarjetas**, si se corta tras borrar los intentos o escribir progreso o preferencias.

**Causa.** Al ver un cambio posterior, V28 [descarta el diario](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:16729), y con él lo que permitía terminar la importación. No avisa. La única salida es volver a importar el archivo, si se conserva.

**Sin segunda pestaña.** Si la recuperación falla una vez al arrancar y se abre una ficha, quedan 10 sin respuestas ni tarjetas en 4/4. V27 acababa en 8, completo, en 4/4. Si se exporta desde Progreso, V28 lo resuelve en 4/4.

**Duración del riesgo.** Los pasos intermedios duran 0,2 ms en un perfil pequeño y entre 16 y 22 ms en uno con las 1239 preguntas respondidas.

### P0 · Respuestas cortadas en V20, V21 y V22

En una de esas versiones, acertar #0 y cortar tras guardar la tarjeta o `dias`. Abrir Progreso con V28.

- **Copias bloqueadas.** Ni exporta ni importa en **16/16**: V20, las dos publicaciones de V21 y V22. Acertar #1 no lo libera. Tampoco responder #0 en Lección, entregar en Diferida, cambiar de modo o esperar dos días, otros 16/16.
- **Repaso deja de guardar esa pregunta.** Al día siguiente vence. Al responderla dice «Bien» y «vuelve en 2026-12-23 días», pero no guarda intento, tarjeta ni actividad en **10/10**. En Lección sí se guarda.
- **V23 se recupera**, 9 y un acierto en 4/4.

[La recuperación](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:3731) exige una marca que esas versiones no escribían. Resolverlo en V20 era condición de cierre de V27 y las correcciones declaradas no lo mencionan. V21 y V22 no se habían comprobado. Las tres estuvieron publicadas el 22 de diciembre entre las 13:04 y las 17:49.

## Lección · P1 · Una respuesta cortada bloquea las copias

Responder en Lección y cortar tras guardar el intento o la tarjeta. Exportar e importar quedan bloqueados.

- **No lo resuelve** recargar, volver a la lección, abrir otra ni esperar un día (12/12), ni responder en Repaso (4/4).
- **Solo se libera** repitiendo esa misma pregunta en su lección, 6/6. El mensaje envía a Repaso, que no sirve.
- **No es una regresión.** Ocurre en las seis versiones que probé entre V20 y V27, 12/12. En V18 no.

[La comprobación](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:478) cuenta los `pendiente-leccion`, pero ninguna recuperación los resuelve.

## Contraste con V5–V27 y B1–B7

- **V5–V18.** 439 regresiones con prefijos V6–V18, dentro de las 649.
- **V19–V27.** Un solo corte tras cada escritura de una respuesta directa se recupera en 90/90, con y sin seguridad, como invitado y como Ana. En Diferida, 71/72: en el caso restante la copia espera, por diseño, a terminar en Repaso, y al abrirlo se completa.
- **B1 y B3 a B7.** Cubiertos por las regresiones y el uso al azar. No repetí sus sondas una a una.
- **B2.** Con Progreso abierto como Ana y el perfil cambiado a Pepe en otra pestaña, la copia lleva solo las claves de Ana y Pepe queda intacto en 8/8. Incluye diarios de importación pendientes en uno u otro perfil, o en ambos.
- **[D-055](F:/Proyectos/data-school/DECISIONES.md:138).** 10/10 en cada perfil. Acepta la respuesta correcta y rechaza `= NULL`, desempate inverso, columna omitida, tabla completa, importe como texto o alterado y fecha desplazada. Informa del error de sintaxis y de la fecha imposible. Los cinco editores llegan a `listo` en 20/20.
- **Rutas.** Con las 14 fichas del tronco vistas, desmarcar NumPy deja 13 y lo propone como siguiente.
- **Miniaturas.** 63 por perfil, 50 recursos y mínimo de 683 px. P54, P58, P62 y P73 miden 1029, 741, 914 y 1077 px.
- **Contenido 467/465.** 467 fichas con las mismas rutas y bytes. Sin evidencia ejecutada, `fuentes-y-canales` y `rutas-de-aprendizaje`. Los 63 ZIP están íntegros. No repetí los 981 scripts porque el diff no toca contenido.

## Publicación

El árbol de [data-school-site@9dbcab3](https://github.com/davidperezvelasco/data-school-site/tree/9dbcab3bb2a1ec75fca26b115d6fb377cc2ccb45) coincide con la salida local del producto en 583/583 archivos. El repositorio añade `.gitattributes`, `.nojekyll` y `README.md`. En [GitHub Pages](https://davidperezvelasco.github.io/data-school-site/) comparé ocho ficheros, entre ellos la portada, la aplicación, el paquete, Lección, Progreso, el inventario y el service worker. Todos coinciden por hash con el commit. Los cuatro scripts de interfaz tienen blobs `0a72a33`, `ee8c698`, `9302bea` y `d7d4fba`.

Mi compilación coincide en 577/583. Cuatro CSS difieren solo en saltos de línea y arrastran el inventario y el service worker. Verifiqué las 474 entradas de cada inventario, versiones `1337d8164b6456f31ada` en publicación y `313a0f0e36c9bde3aa87` en la extracción.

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

**Las puertas no cubren estos bloqueantes.** Es la quinta corrección seguida sin pruebas nuevas: el guion de regresiones no cambia desde `1890041`, la corrección de V22.

## Avisos no bloqueantes y límites

- **Tamaño de la copia, regresión sin ningún fallo.** Un perfil con cuatro o cinco intentos en cada una de las 1239 preguntas ya no puede reimportar su propia copia. V26 y V27 podían. Avisa y conserva el estado anterior. Con tres intentos o menos funciona. El diario ocupa el doble porque guarda también el estado previo. Bastaría con una huella de cada clave, aunque no lo he probado.
- **Recuperación duplicada.** Está en `app.js` y en [progreso.js](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/v2/vistas/progreso.js:155), con diferencias que vi al leer el código. Solo la primera comprueba el perfil. Solo la segunda borra las operaciones cuando no llegó a cambiar nada. Un diario de V27, que no lleva `previos`, puede completarse en una y descartarse en la otra.
- **Textos y errores.** Falta una tilde en [«importacion pendiente»](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/v2/vistas/progreso.js:196). [La retirada del diario](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/v2/vistas/progreso.js:438) sigue ignorando el error, aunque ya no pierde trabajo.
- **Siguen de V27.** Las funciones originales de `Storage` guardadas al cargar, los cerrojos sin perfil, el bloqueo sin Web Locks o con el reloj atrasado, el texto «vuelve en 2026-12-23 días», el archivo con `claves: {}`, `idProtegido` sin usar, `slice(-0)`, el crecimiento de operaciones y los datos del titular pendientes. Ese código no cambia y no repetí sus pruebas.
- **Errores míos, corregidos y repetidos.** Tres avisos falsos de la prueba al azar, una medida de tamaño mal preparada y un registro de `test:ola1` que sobrescribí al lanzarlo dos veces.
- **Sin cubrir.** Firefox, WebKit, lectores de pantalla y la descarga completa de Pyodide. Los barridos de dos cortes son solo de invitado/Inmediata. Todos los perfiles son sintéticos.

## Corrección probada en una copia temporal

| Cambio | Resuelve | Comprobado con la corrección completa |
|---|---|---|
| Terminar una importación pendiente antes de atender la siguiente acción | §5 | 96/96 en los cuatro cruces, antes 36/96. Fallos de recuperación y retirada, 28/28 |
| Dar por completado un pendiente antiguo que ya tiene tarjeta | V20–V22 | Copias en 16/16. Al día siguiente se guarda en 16/16. V23 sigue bien, 4/4 |
| Retirar `__forzarDias` al escribir `dias` | §1 | 24/24, con la pestaña abierta antes o después |
| No dar `dias` por hecho si una reserva subió el objetivo | Dos cortes | 126/126, antes 124/126 |
| Resolver `pendiente-leccion` al arrancar y al exportar | Lección | 16/16, y un solo corte se recupera en 9/9, antes 3/9 |

Pasan las 17 puertas, con las 649 regresiones repartidas en seis procesos. El uso al azar añade ocho sesiones y 272 acciones sin anomalías.

```diff
@@ app.js:3501
-      if (pruebaDiasDiario) {
+      if (pruebaDiasDiario && actualHoy >= objetivoEfectivo) {
@@ app.js:3639, en la devolución
       dias = diasMap;
+      { const f = { ...nuevoOps.__forzarDias }; delete f[fecha]; const o2 = { ...nuevoOps }; if (Object.keys(f).length) o2.__forzarDias = f; else delete o2.__forzarDias; escribirMapaEstudioControlado(CLAVE_OPERACIONES, o2); }
@@ app.js:3731
-      if (!opsMapa["c:" + id]) return false;
+      if (!opsMapa["c:" + id]) {
+        if (it.ts) return false;
+        const lecL = leerMapaEstudioSeguro(CLAVES.dias); if (!lecL.ok) return false;
+        const fL = it.diasFecha || it.fecha || hoyISO(), conBase = it.diasBase !== undefined && it.diasBase !== null && Number.isFinite(Number(it.diasBase));
+        if (!conBase || (Number(diasConOperaciones(lecL.mapa, opsMapa)[fL]) || 0) > Number(it.diasBase)) return true;
+      }
@@ app.js:3760, en resolverEstudioPendiente
         const card = srsMap[clave];
+        if (it.estado === "pendiente-leccion") {
+          if (card && card.ultimoIntentoLeccion === it.id) lista[i] = { ...it, estado: null }; else { lista.splice(i, 1); i--; }
+          modificada = true; cambio = true;
+          continue;
+        }
@@ app.js:16746, en iniciar
-    try { recuperarImportacionPendiente(); } catch { /* se reintentará al recargar */ }
+    const claveDiario = claveDe("aprender.v1.importacion");
+    let diarioPendiente = !recuperarImportacionPendiente();
+    const completarDiario = () => { if (diarioPendiente && recuperarImportacionPendiente()) diarioPendiente = false; };
+    completarDiario();
+    window.addEventListener("storage", (ev) => { if (ev.key === claveDiario || ev.key === null) diarioPendiente = true; });
+    for (const tipo of ["click", "keydown", "input", "change", "popstate", "hashchange"]) window.addEventListener(tipo, completarDiario, true);
```

**Lo que hay que saber antes de aplicarla.**

- Una respuesta de V20 cortada tras la tarjeta queda con una unidad de actividad menos, porque V20 no guardaba la base.
- Una respuesta de Lección cortada antes de guardar la tarjeta se retira, como si no se hubiera contestado.
- El diario solo se consulta tras el aviso de otra pestaña. Una variante que lo leía en cada clic rompía dos bloques de B3.
- No arregla el límite de tamaño ni la recuperación duplicada de `progreso.js`.

**Regresiones que faltan.**

1. Cortar la importación en cada escritura y actuar en otra pestaña.
2. Un pendiente de V20–V22 con tarjeta y sin marca: exportar, y responderlo al día siguiente.
3. Entregar desde una Diferida abierta antes de la devolución.
4. Cortar A al anotar `dias` y B tras reservar.
5. Cortar Lección tras el intento y tras la tarjeta, y exportar.

**Decisión final · NO-GO.** De las cuatro condiciones de cierre de V27, tres se cumplen en parte y la de V20 no se cumple. Para cerrar, aplicar esta corrección u otra equivalente, añadir las cinco regresiones y repetir las 17 puertas.

Propongo además fijar ya el criterio de cierre, porque cada ronda encuentra combinaciones más raras: ninguna anomalía en uso normal, y que un solo corte nunca pierda, mezcle ni bloquee datos. Los casos que exigen dos fallos pasarían a aviso. Con ese criterio, de esta ronda bloquearían la importación, V20–V22 y Lección. El caso de Diferida sería un aviso.
