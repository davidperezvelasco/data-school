# Data School · Verificación independiente de Astra · Ola 2 · V29

**24 de diciembre de 2026 · NO-GO en `7d0329b`**

**No cerrar la Ola 2 todavía, aunque falta poco.** Casi todo lo que bloqueaba V28 está corregido, pasan las 17 puertas y la web publicada coincide con el código. Quedan dos cosas:

1. **Una pestaña que ya estaba abierta puede borrar lo guardado en otra.** Ejemplo: con «Lo que me falta hoy» abierta, marcas una ficha como «Visto» en otra pestaña, vuelves a la lista y pospones una ficha distinta. La marca desaparece. No hace falta ningún fallo ni corte. Si en la otra pestaña habías importado una copia, se pierde todo el progreso importado. Es también lo que queda abierto de §5 de V28.
2. **Faltan las regresiones.** V28 pedía cinco para cerrar y no se ha añadido ninguna.

El primer fallo no lo introduce esta corrección. Ya estaba en la Ola 1, donde afectaba a más acciones. V28 no lo detectó, y el parche que propuso, que es el aplicado, no lo cubre.

**Para cerrar:**

1. Aplicar la [corrección probada](#corrección-probada-en-una-copia-temporal), +18 y −2 líneas en `app.js`, u otra equivalente.
2. Añadir las cinco regresiones de V28 y la nueva, que está escrita y probada al final de este informe.
3. Repetir las 17 puertas y publicar.

Además hay [una decisión de producto pendiente](#decisión-pendiente-la-ficha-nueva-perdió-funciones): la ficha nueva perdió varias funciones al empezar la Ola 2 y ningún informe lo recoge.

| Seguimiento de [V28](REVISION-ASTRA-OLA2-V28.md) | Resultado en V29 | Decisión |
|---|---|---|
| §1 · Diferida abierta antes de una devolución | La actividad se conserva en 16/16 | Cerrado |
| §1 · Reserva que subió el objetivo | 126/126 combinaciones de dos cortes, antes 124 | Cerrado |
| §4 y §5 · Respuestas cortadas en V20, V21 y V22 | Exportan al primer clic en 32/32. Al día siguiente, la respuesta se guarda en 16/16 | Cerrado |
| Lección · Respuesta cortada | Exporta en 16/16 | Cerrado |
| §5 · Importación cortada y otra pestaña | Bien en siete de las diez situaciones probadas. Cambiar el modo, posponer o cambiar las horas del Plan dejan mezcla en seis de los ocho cortes | **P0 abierto** |
| §5 · Lo mismo, sin ningún corte | Quince acciones sobrescriben lo guardado en otra pestaña | **P0 · anterior a la Ola 2** |
| Cinco regresiones pedidas | Ninguna añadida | **Pendiente** |
| 17 puertas | 17/17, con 649 regresiones | Cerrado |

Mantengo el nivel P0 de V28. Ahora afecta a menos acciones, pero ocurre en uso normal y se pierden datos.

## Alcance y método

Leí el [diff completo](https://github.com/davidperezvelasco/muestra/compare/000da51...7d0329b) entre `000da519baa49eb356c7145e48e74570dae2802e` y `7d0329b213e3668dcca76cdc2b3d4f4587b290d5`, HEAD de `v2/ola-1` en local y en origin. Cambian [app.js](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js) y [progreso.js](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/v2/vistas/progreso.js), +30 y −4, sin cambios de pruebas. Es el parche que proponía V28 más una tilde. `git diff --check` limpio.

Leí enteros V27, V28 y las [correcciones declaradas](OLA-2-ASTRA-CORRECCIONES.md) en `main@2b1f96e`. En los informes anteriores busqué los puntos concretos, sin releerlos completos.

El build, las puertas y las sondas corrieron en una extracción temporal de Git, con sus 5258 ficheros iguales al árbol. Usé Node 24.19.0, Python 3.12.10, Playwright 1.64.1 y Chromium 160.0.8195.19. No modifiqué ningún repositorio, salvo para añadir este informe.

- **Cuatro cruces.** Inmediata e Interactiva, como invitado y como Ana.
- **Corte.** El navegador se cierra justo después de una escritura concreta. Lo simulo guardando `localStorage` en ese punto y reponiéndolo tras cerrar la pestaña.
- **Devolución.** La aplicación da por no hecha una respuesta cortada y resta su unidad de actividad.
- **Mezcla.** Parte de las seis claves de estudio son de la copia importada y parte son las anteriores.

## 1 · P0 · Una pestaña abierta de antes borra lo guardado en otra

**Sin ningún fallo.** La pestaña B ya estaba abierta cuando se guarda algo en A. Cada fracción cuenta las veces que se pierde.

| En la pestaña A | Después, en la B | Qué se pierde | V29 | Con la corrección |
|---|---|---|---|---|
| Marcar una ficha como «Visto» | Posponer otra ficha | La marca | **2/2** | 0/2 |
| Importar una copia | Posponer una ficha | Todos los «Visto» y «Dominado» importados | **2/2** | 0/2 |
| Importar una copia | Cambiar el modo de respuesta | Las preferencias importadas | **4/4** | 0/4 |
| Cambiar las horas del Plan | Cambiar el modo de respuesta | Las horas | **4/4** | 0/4 |
| Cambiar las horas del Plan | Cambiar el máximo de la lista | Las horas | **2/2** | 0/2 |

V28 da lo mismo en las cinco filas. La Ola 1 también, en las tres que se pueden medir en ella.

**Con la importación cortada.** Otra pestaña, abierta antes, hace una sola cosa. Las copias difieren en las seis claves. Cada fracción cuenta los cortes, de los ocho posibles, que acaban sin mezcla.

| Acción en la otra pestaña | V28 | V29 | Con la corrección |
|---|---|---|---|
| Responder, abrir una ficha o marcar «Dominado» | 3/8, según su informe | 8/8 | 8/8 |
| Ninguna, pulsar Intro, volver atrás o usar dos pestañas | sin medir | 8/8 | 8/8 |
| Cambiar el modo de respuesta | 2/8 | **2/8** | 8/8 |
| Posponer una ficha | 2/8 | **2/8** | 8/8 |
| Cambiar las horas del Plan | sin medir | **2/8** | 8/8 |

Modo y posponer dan 2/8 en cada uno de los cuatro cruces. Las horas, en los dos que medí. En V28 medí solo invitado e Inmediata. La mezcla es permanente y se puede exportar.

**Causa.** [Posponer](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:4838) reescribe entero el mapa de progreso con lo que la pestaña tenía en memoria. [Cambiar el modo](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:16362) hace lo mismo con las preferencias. Esa memoria solo se actualiza [al dibujar una pantalla](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:11723), no cuando otra pestaña escribe. Al terminar una importación pendiente, la recuperación [solo refresca la actividad](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:16760). En cambio, [marcar](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:896) «Visto» o «Dominado» relee antes de escribir, y por eso no falla.

**Alcance.** Usé los 265 controles de 50 pantallas, con y sin corte. Son siempre las mismas quince acciones:

- **Borra progreso, una:** posponer.
- **Borran preferencias, catorce:**
  - En Plan, las horas, el tiempo y la ruta.
  - En Repaso, la seguridad declarada y los modos Diferida e Interactiva.
  - En Sesión, los minutos, los minutos propios y el modo.
  - En «Lo que me falta hoy», el filtro y el máximo.
  - En Orientación, la ruta, la experiencia y el objetivo diario.

Ninguna toca respuestas, tarjetas ni actividad. En la Ola 1 eran 36 de 288, entre ellas responder y marcar «Visto».

**Por qué no se vio antes.** V28 importaba copias que solo diferían en respuestas, tarjetas y actividad. Las regresiones tampoco cubren este caso.

**Hasta corregirlo.** Recargar la pestaña, o cambiar de pantalla y volver, evita la pérdida en 4/4.

**Por qué bloquea.** Incumple las dos partes del criterio que propuso V28: ninguna anomalía en uso normal, y que un solo corte nunca pierda, mezcle ni bloquee datos.

## 2 · Las regresiones siguen pendientes

El guion de regresiones no cambia desde `1890041`, la corrección de V22. Es la sexta corrección seguida sin pruebas nuevas, y por eso las 17 puertas pasan con el fallo anterior dentro. Las [correcciones declaradas](OLA-2-ASTRA-CORRECCIONES.md) no mencionan que falten.

1. Cortar la importación en cada escritura y actuar en otra pestaña. Usar copias distintas en las seis claves e incluir modo, posponer y horas del Plan.
2. Un pendiente de V20–V22 con tarjeta y sin marca: exportar, y responderlo al día siguiente.
3. Entregar desde una Diferida abierta antes de la devolución.
4. Cortar A al anotar `dias` y B tras reservar.
5. Cortar Lección tras el intento y tras la tarjeta, y exportar.
6. **Nueva.** Guardar en una pestaña y actuar en otra ya abierta, sin cortes. [Está escrita](#regresión-nueva-lista-para-pegar).

## 3 · Lo que bloqueaba V28 y queda cerrado

| Punto | Comprobado en V29 |
|---|---|
| Diferida ya abierta antes de la devolución | 10 en 4/4. Con cinco respuestas, 14 en 4/4. V28 dejaba 9 |
| Diferida abierta después, con o sin recarga | 10 en 8/8. `__forzarDias` se retira siempre |
| Dos cortes en cualquier punto, invitado e Inmediata | 126/126 |
| V20, las dos publicaciones de V21 y V22, cortadas tras la tarjeta o `dias` | 32/32 exportan y completan el ciclo |
| Las mismas al día siguiente | 16/16 guardan dos intentos y dos aciertos, y dicen «vuelve en 2 días» |
| Lección cortada | 16/16 exportan. Tras el intento, se retira y se puede responder de nuevo. Tras la tarjeta, se completa |
| Un corte en cada escritura de una respuesta | Inmediata 12/12, con seguridad declarada 12/12, Lección 6/6 y Diferida 47/48. La restante espera por diseño a abrir Repaso |
| Fallos al recuperar o retirar el diario | 24/24 |

Una respuesta de V20 cortada tras la tarjeta queda en 8 en lugar de 9. Es el coste que V28 ya anunciaba.

**Lo que V28 daba por cerrado sigue cerrado.** «Siguiente» con lecturas fallidas, 4/4. Vista viva sin alta, 12/12. Rescate, 8/8. Tercera pestaña, 8/8. Lecturas de operaciones fallidas, 12/12. Descartar o cambiar de modo tras recuperar, 36/36. Pendientes sin declarar de V20 a V28, 40/40.

## Contraste con V5–V28 y B1–B7

- **V5–V18.** 439 regresiones con prefijos V6–V18, dentro de las 649.
- **B1 y B3 a B7.** Cubiertos por las regresiones y por 13 sesiones al azar con 404 acciones, sin anomalías. Esas sesiones no posponen fichas ni comparan preferencias, así que no ven el punto 1.
- **B2.** La copia de Ana lleva solo sus claves y Pepe queda intacto en 8/8, también con importaciones pendientes.
- **[D-055](F:/Proyectos/data-school/DECISIONES.md:138).** 10/10 en cada perfil. Los cinco editores llegan a `listo` en 20/20.
- **Rutas.** 14 de 14 fichas del tronco. Sin NumPy, 13 de 14, y lo propone como siguiente.
- **Miniaturas.** 63 por perfil, 50 recursos y mínimo de 683 px. P54, P58, P62 y P73 miden 1029, 741, 914 y 1077 px.
- **Contenido 467/465.** Las 467 fichas tienen los mismos bytes en ambos repositorios y los 63 ZIP están íntegros. Sin evidencia ejecutada, `fuentes-y-canales` y `rutas-de-aprendizaje`.

## Publicación

- **Árbol.** [data-school-site@d774dcc](https://github.com/davidperezvelasco/data-school-site/tree/d774dcca6c70f169b6e76d3b00d03d7d1bc8320a) coincide con la salida local del producto en 583/583 archivos.
- **En vivo.** Descargué de [GitHub Pages](https://davidperezvelasco.github.io/data-school-site/) los 584 ficheros, contando el README. Todos coinciden con el commit.
- **Mi compilación.** Coincide en 577/583. Cuatro CSS difieren solo en saltos de línea y arrastran el inventario y el service worker.
- **Sin conexión.** Las 473 entradas de cada inventario son correctas.

## Puertas ejecutadas · 17/17

| Comando | Resultado |
|---|---|
| `npm run build` | 369 figuras, 23 conjuntos, inventario resellado |
| `node generar.mjs --validar` | 467/467, contenido válido |
| `python -I F:/Proyectos/data-school/tools/cifras.py .` | 467/465 en ambos árboles y 63 ZIP |
| `npm test` | Sesión 17/17, regresión 21/21, API aislada 142/142 y 9 recursos HTTP |
| `npm run test:ola2-regresiones` | 649/649, repartidas en seis procesos |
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

## Avisos no bloqueantes

### Decisión pendiente: la ficha nueva perdió funciones

La ficha de la Ola 1 permitía escribir notas, marcar favoritos, declarar cómo salió la práctica y posponer. También registraba la lectura. La [nueva](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/v2/vistas/leccion.js) no hace nada de eso desde la primera entrega de la Ola 2.

- **Lectura.** La Ola 1 la registraba a los 21 s y V29 no lo ha hecho a los 43 s. Por eso «Lo que me falta hoy» dice «Falta: leída» en fichas dominadas, y «Estudiar preguntas» sigue pidiendo leerlas.
- **Posponer.** Solo se puede desde «Lo que me falta hoy». Ninguna de las diez pantallas que revisé ofrece quitar el aplazo antes de la fecha.
- **Notas y favoritos.** Los ya guardados se ven en `#/notas` y `#/favoritos`. Ninguno de los 265 controles probados permite crear otros.

La [especificación](F:/Proyectos/data-school/ESPECIFICACION-v2.md:51) no los pide para esta pantalla. Si es intencionado, conviene anotarlo en DECISIONES. Si no lo es, habría que recuperarlos.

### Anteriores a la Ola 2

- **«Estudiar preguntas» pierde respuestas sin entregar.** En modo diferido dice [«Salir (se guarda)»](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:11932), pero abrir Repaso las borra en 6/6. Un corte entre sus escrituras hace que se repita la pregunta y se cuente dos veces, en 3 de 5 puntos en Inmediata y 9 de 11 en Diferida. La Ola 1 hace lo mismo.
- **Transferencia ignora el perfil.** En `#/transferencia`, Ana descarga los datos del invitado, incluidas sus notas. Importar o «Cambiar de cuenta» ahí modifica o borra los del invitado. [El almacén](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:15372) usa las claves sin perfil.
- **Dudas en dos pestañas.** Si se añade una en cada pestaña, se pierde la primera. La corrección propuesta no lo cubre.

### Siguen de V28

- **Tamaño de la copia.** Con cuatro intentos en cada una de las 1239 preguntas, el perfil no puede reimportar su propia copia y conserva el estado anterior. Con tres funciona. V26 podía con cuatro.
- **Sin cambios de código.** La [recuperación duplicada](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/v2/vistas/progreso.js:155), el [error ignorado al retirar el diario](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/v2/vistas/progreso.js:438), las funciones de `Storage` guardadas al cargar, los cerrojos sin perfil, el bloqueo sin Web Locks o con el reloj atrasado, el texto «vuelve en 2026-12-23 días», el archivo con `claves: {}`, `idProtegido` sin usar, `slice(-0)`, el crecimiento de operaciones y los datos del titular. No repetí sus pruebas.

### Límites

- **Sin cubrir.** Firefox, WebKit, lectores de pantalla, la descarga completa de Pyodide y los 981 scripts. Los barridos de dos cortes son solo de invitado e Inmediata. Todos los perfiles son sintéticos.
- **Cerrojos con carga.** En un caso, la exportación seguía bloqueada a los 9 s porque el navegador aún no había soltado los de las pestañas cerradas. El resultado final fue correcto.
- **Errores míos, corregidos y repetidos.** Un primer barrido con un corte imposible, y una primera versión de la corrección que rompía dos bloques de regresiones.

## Corrección probada en una copia temporal

Cuando otra pestaña avisa de un cambio, o al completar una importación pendiente, se releen progreso y preferencias antes de atender la siguiente acción.

| Comprobación | V29 | Con la corrección |
|---|---|---|
| Uso normal en dos pestañas, las cinco filas del punto 1 | Pierde datos en 14/14 | 0/14 |
| Importación cortada con modo, posponer u horas | 20/80 sin mezcla | 96/96 |
| Importación cortada con las otras siete acciones | 80/80 | 56/56 |
| Controles que sobrescriben, de 265, con y sin corte | 15 | 0 |
| Diferida ya abierta | 4/4 | 4/4 |
| Fallos del diario | 24/24 | 24/24 |
| Uso al azar | 404 acciones, 0 anomalías | 280 acciones, 0 anomalías |
| Regresión nueva | Falla 4/4 | Pasa 4/4 |
| Puertas | 17/17 | 17/17, con una salvedad |

**Salvedad.** En la pasada completa, dos de los seis bloques de regresiones se cortaron por tiempo de espera con la CPU al 100 %. Repetidos sin otra carga pasan enteros, 113/113 y 76/76.

```diff
@@ app.js:16767, en iniciar
     let diarioPendiente = false;
+    // Si otra pestaña cambia estos dos mapas, hay que releerlos antes de actuar: las acciones los reescriben enteros.
+    let mapasViejos = false;
+    const releerMapas = () => {
+      try {
+        const [pro, pre] = [CLAVES.progreso, CLAVES.pref].map((k) => JSON.parse(localStorage.getItem(k) || "null"));
+        progreso = pro || {};
+        pref = pre || { tema: "auto", repasoDia: 20, objetivoDia: 20 };
+        mapasViejos = false;
+      } catch { /* ilegible: se sigue con la memoria y se reintenta en la siguiente acción */ }
+    };
     try { diarioPendiente = !recuperarImportacionPendiente(); } catch { diarioPendiente = true; }
-    const completarDiario = () => { if (diarioPendiente && (() => { try { return recuperarImportacionPendiente(); } catch { return false; } })()) diarioPendiente = false; };
+    const completarDiario = () => {
+      if (diarioPendiente && (() => { try { return recuperarImportacionPendiente(); } catch { return false; } })()) { diarioPendiente = false; mapasViejos = true; }
+      if (mapasViejos) releerMapas();
+    };
     completarDiario();
-    window.addEventListener("storage", (ev) => { if (ev.key === claveDiario || ev.key === null) diarioPendiente = true; });
+    window.addEventListener("storage", (ev) => {
+      if (ev.key === claveDiario || ev.key === null) diarioPendiente = true;
+      if ([CLAVES.progreso, CLAVES.pref, null].includes(ev.key)) mapasViejos = true;
+    });
```

**Lo que hay que saber antes de aplicarla.**

- **No releer en cada clic.** Mi primera versión lo hacía y rompía dos bloques de B3, porque desplazaba el fallo de lectura que provocan. V28 ya avisaba de esa trampa.
- **Depende del aviso del navegador.** Suele llegar enseguida. Actuando 40 ms después del corte, en 5 de 265 controles aún no había llegado. La importación seguía pendiente y no se mezcló nada.
- **Solo cubre progreso y preferencias.** Las dudas tienen el mismo defecto. Notas y favoritos no los medí.

### Regresión nueva, lista para pegar

Usa el arnés de `scripts/comprobar-ola2-regresiones.mjs`. Falla 4/4 en `7d0329b` y pasa 4/4 con la corrección.

<details>
<summary>Ver el código</summary>

```js
  // V29 · Una pestaña abierta de antes no deshace lo guardado en otra. Sin cortes ni fallos.
  for (const perfil of ["", "ana"]) {
    const suf = perfil ? "." + perfil : "", quien = perfil || "invitado";
    const contexto = await navegador.newContext({ viewport: { width: 1280, height: 900 } });
    await contexto.addInitScript(({ perfil, suf }) => {
      if (localStorage.getItem("__v29")) return;
      localStorage.setItem("__v29", "1");
      if (perfil) localStorage.setItem("aprender.perfil", perfil);
      localStorage.setItem("aprender.v1.progreso" + suf, JSON.stringify({ "sql-select-y-filtros": { visto: true, ts: 1 }, "varianza-y-desviacion": { visto: true, ts: 1 } }));
      localStorage.setItem("aprender.v1.pref" + suf, JSON.stringify({ repasoDia: 20, objetivoDia: 20 }));
    }, { perfil, suf });
    const lista = await contexto.newPage(), otra = await contexto.newPage();
    const mapa = (b) => otra.evaluate((k) => JSON.parse(localStorage.getItem(k) || "{}"), "aprender.v1." + b + suf);
    try {
      await lista.goto(`${base}/index.html#/pendientes`, { waitUntil: "domcontentloaded" });
      await lista.locator("[data-aplazo-fila]").first().waitFor({ state: "attached" });
      await otra.goto(`${base}/index.html#/c/sql-subconsultas-y-cte`, { waitUntil: "domcontentloaded" });
      await otra.locator('#principal [data-marcar="visto"]').first().click();
      await delay(200);
      const id = await lista.evaluate(() => {
        const f = document.querySelector("[data-aplazo-fila]"), d = new Date(Date.now() + 7 * 864e5);
        f.querySelector('[name="hasta"]').value = d.toLocaleDateString("sv-SE");
        f.querySelector('[name="motivo"]').value = "viaje";
        f.querySelector('button[type="submit"], button').click();
        return f.dataset.aplazoFila;
      });
      await delay(200);
      const pro = await mapa("progreso");
      check(!!pro[id]?.aplazado && pro["sql-subconsultas-y-cte"]?.visto === true, "V29 posponer (" + quien + ") conserva el «Visto» de otra pestaña", pro);
      await otra.goto(`${base}/index.html#/plan`, { waitUntil: "domcontentloaded" });
      await otra.locator("#horas-dia").selectOption({ index: 0 });
      await delay(200);
      const horas = (await mapa("pref")).horasDia;
      await lista.locator("#max-pendientes").selectOption({ index: 1 });
      await delay(200);
      check(horas > 0 && (await mapa("pref")).horasDia === horas, "V29 filtros (" + quien + ") conservan las horas del Plan de otra pestaña", await mapa("pref"));
    } finally { await contexto.close(); }
  }
```

</details>

**Decisión final · NO-GO.** El cierre está cerca: queda un solo fallo de producto, con corrección probada, y las regresiones que V28 puso como condición. Tras aplicarlas bastaría una comprobación corta de esos dos puntos y las 17 puertas, sin otra ronda completa.
