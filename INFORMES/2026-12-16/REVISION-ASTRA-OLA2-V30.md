# Data School · Verificación independiente de Astra · Ola 2 · V30

**24 de diciembre de 2026 · GO en `be7ed5f`**

**La Ola 2 se puede cerrar.** El fallo que bloqueaba [V29](REVISION-ASTRA-OLA2-V29.md) está corregido, lo arreglado tras V28 sigue funcionando, pasan las 17 puertas y la web publicada coincide con el código.

**Una condición de V29 solo se ha cumplido en parte.** V29 pedía añadir seis regresiones: las cinco que V28 ya exigía para cerrar y una nueva. Solo se ha añadido la nueva. El encargo de esta ronda no menciona las otras cinco, y las [correcciones declaradas](OLA-2-ASTRA-CORRECCIONES.md) anotan que faltaban sin decir que siguen faltando.

Esa condición la puse yo, y la retiro como requisito para cerrar. He comprobado las cinco situaciones en este commit y todas salen bien, y añadir las pruebas no cambia lo publicado. El riesgo es futuro: si un cambio vuelve a romper esas correcciones, ninguna puerta avisará. Ya ocurrió en V28, que tenía las 17 puertas en verde y los fallos dentro.

Las cinco están [escritas y probadas al final](#las-cinco-regresiones-listas-para-pegar). Añadirlas consiste en pegar un bloque. Si David prefiere mantener la condición, basta con pegarlo y repetir la suite, sin otra ronda.

| Condición de V29 para cerrar | Resultado |
|---|---|
| Corregir la pestaña abierta que borraba lo guardado en otra | Cumplida. Perdía datos en 14/14 y ahora en 0/14 |
| Añadir la regresión nueva | Cumplida, en los dos perfiles |
| Añadir las cinco regresiones de V28 | **Sin hacer, por segunda ronda** |
| Repetir las 17 puertas | Cumplida. 17/17, con 653 regresiones |
| Publicar | Cumplida. Los 584 ficheros de la web son iguales a los del commit |

## Alcance y método

Leí el [diff completo](https://github.com/davidperezvelasco/muestra/compare/7d0329b...be7ed5f) entre `7d0329b` y `be7ed5f`, HEAD de `v2/ola-1` en local y en origin. Cambian [app.js](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:16768), +17 y −2, y el guion de regresiones, +40. Es la corrección que V29 dejó probada; solo varían un comentario y una tilde. Releí V29 entero y consulté en V28 los puntos que había que volver a comprobar.

El build, las puertas y las sondas corrieron en una extracción temporal de Git, con sus 5258 ficheros iguales al árbol. Usé Node 24.19.0, Python 3.12.10, Playwright 1.64.1 y Chromium 160.0.8195.19. No modifiqué ningún repositorio, salvo para añadir este informe.

- **Control.** La misma prueba sobre un commit anterior, para confirmar que detecta el fallo.
- **Corte.** El navegador se cierra justo después de una escritura concreta.
- **Mezcla.** Parte de los datos de estudio son de la copia importada y parte son los anteriores.
- **Devolución.** La aplicación da por no hecha una respuesta cortada y resta su unidad de actividad.
- **Cuatro cruces.** Inmediata e Interactiva, como invitado y como Ana.

## 1 · Una pestaña abierta de antes ya no borra lo guardado en otra

La pestaña B ya estaba abierta cuando se guarda algo en A. Cada fracción cuenta las veces que se pierde.

| En la pestaña A | Después, en la B | Qué se perdía | `7d0329b` | `be7ed5f` |
|---|---|---|---|---|
| Marcar una ficha como «Visto» | Posponer otra ficha | La marca | 2/2 | **0/2** |
| Importar una copia | Posponer una ficha | El progreso importado | 2/2 | **0/2** |
| Importar una copia | Cambiar el modo de respuesta | Las preferencias importadas | 4/4 | **0/4** |
| Cambiar las horas del Plan | Cambiar el modo de respuesta | Las horas | 4/4 | **0/4** |
| Cambiar las horas del Plan | Cambiar el máximo de la lista | Las horas | 2/2 | **0/2** |

Busqué además situaciones que la corrección pudiera dejar fuera:

| Prueba | `7d0329b` | `be7ed5f` |
|---|---|---|
| Regresión nueva de la suite | Falla 4/4 | Pasa 4/4 |
| Importación cortada en cada una de sus ocho escrituras. En otra pestaña se cambia el modo, se pospone o se cambian las horas | 2/8 sin mezcla, medido solo con el modo | 96/96 sin mezcla, en los cuatro cruces |
| La misma importación con otras siete acciones | Sin repetir | 56/56 sin mezcla |
| Uso al azar con seis pestañas abiertas | 43 anomalías en 111 acciones | 0 en 433 acciones |
| Los 265 controles de 50 pantallas, con y sin corte | 15 sobrescribían, según V29 | 0 |
| Posponer entre 0 y 250 ms después de que escriba la otra pestaña | Sin medir | 48/48 sin pérdida |
| Pestaña congelada por el navegador, que se reactiva y actúa | Pierde 2/2 | 0/2 |

La corrección protege el progreso y las preferencias, que es lo que pedía V29. Fuera de eso quedan [dos avisos nuevos](#nuevos) y el de las dudas, que ya estaba en V29. Ninguno lo introduce este commit.

## 2 · Lo corregido tras V28 sigue bien

| Punto | Resultado en `be7ed5f` |
|---|---|
| Diferida ya abierta antes de una devolución | Conserva la actividad del día: 10 unidades en 4/4 y, con cinco respuestas, 14 en 4/4 |
| Respuestas cortadas en V20, V21 y V22 | 32/32 exportan al primer clic y completan el ciclo. Al día siguiente, 16/16 guardan la respuesta |
| Lección cortada | 16/16 exportan |
| Dos cortes en cualquier punto, invitado e Inmediata | 126/126 |
| Un corte en cada escritura de una respuesta | Inmediata 12/12, con seguridad declarada 12/12, Lección 3/3 y Diferida 47/48. La restante espera por diseño a abrir Repaso |
| Fallos al recuperar o retirar una importación | 24/24 |
| Copia de Ana con datos de otro perfil presentes | 8/8 exportan solo lo suyo y dejan intacto el otro |
| Estudio al azar | 300 acciones, 0 anomalías |

Una respuesta de V20 cortada tras la tarjeta deja el día en 8 unidades en lugar de 9. Es el coste que V28 ya anunciaba.

## 3 · Las cinco regresiones que faltan

La suite pasa de 649 a 653 comprobaciones. Las cuatro nuevas son la regresión de V29 y no hay ninguna de V28.

Escribí las cinco con el mismo arnés. Son 20 comprobaciones, diez por perfil, y tardan alrededor de un minuto. Fallan en las versiones que tenían el fallo y pasan en la actual:

| Regresión de V28 | Comprobaciones | `000da51` | `7d0329b` | `be7ed5f` |
|---|---|---|---|---|
| Importación cortada en cada escritura, con modo, horas o posponer en otra pestaña | 6 | Fallan | Fallan | Pasan |
| Pendiente heredado de V20–V22: exportar, y responder al día siguiente | 4 | Fallan | Pasan | Pasan |
| Entregar una Diferida abierta antes de la devolución | 2 | Fallan | Pasan | Pasan |
| Dos cortes: A al anotar `dias`, y B tras reservar o tras guardar la tarjeta | 4 | Fallan | Pasan | Pasan |
| Lección cortada tras el intento o tras la tarjeta, y exportar | 4 | Fallan | Pasan | Pasan |
| **Total que pasa** | **20** | **0/20** | **14/20** | **20/20** |

## 4 · Publicación y contenido

- **Repositorio de la web.** [data-school-site@2aa3fc4](https://github.com/davidperezvelasco/data-school-site/tree/2aa3fc42d65023aabb7bff5427a5b5aeaa016773) coincide con la salida local del producto en 583/583 ficheros.
- **En vivo.** Descargué de [GitHub Pages](https://davidperezvelasco.github.io/data-school-site/) los 584 ficheros, contando el README. Todos son iguales a los del commit, y el paquete que ejecuta la página lleva la corrección.
- **Mi compilación.** Coincide en 577/583. Cuatro CSS difieren solo en saltos de línea y arrastran el inventario y el service worker.
- **Sin conexión.** Las 473 entradas de cada inventario son correctas.
- **Contenido.** Las 467 fichas tienen los mismos bytes en ambos repositorios y los 63 ZIP están íntegros. Sin evidencia ejecutada, solo `fuentes-y-canales` y `rutas-de-aprendizaje`.

**Este GO no cubre el texto de los tres conceptos nuevos:** `redes-privadas-y-vpn`, `exponer-un-homelab` y `dorking-y-exposicion-de-ficheros`. La [primera ronda](REVISION-ASTRA-OLA2.md) los dejó fuera, y las siguientes, como esta, solo comprueban que se publican tal cual y pasan la validación. El BACKLOG deja a David su visto bueno «tras la auditoría de Astra», así que conviene que lo dé sabiendo que esta auditoría no los ha leído.

## 5 · Puertas ejecutadas · 17/17

| Puerta | Comando | Resultado |
|---|---|---|
| build | `npm run build` | 369 figuras, 23 conjuntos, inventario resellado |
| validar | `node generar.mjs --validar` | 467/467, contenido válido |
| cifras | `python -I F:/Proyectos/data-school/tools/cifras.py .` | 467/465 en ambos árboles y 63 ZIP |
| test | `npm test` | Sesión 17/17, regresión 21/21, API aislada 142/142 y 9 recursos HTTP |
| ola2-regresiones | `npm run test:ola2-regresiones` | 653/653, repartidas en seis procesos |
| ola2 | `npm run test:ola2` | 40/40 |
| v2 | `npm run test:v2` | 34/34 |
| ola1 | `npm run test:ola1` | 23/23 |
| sql | `npm run test:sql` | 24/24 |
| offline | `npm run test:offline` | 100/100 |
| tipografia | `npm run test:tipografia` | 69/69 |
| usabilidad | `npm run test:usabilidad` | 131/131 |
| interfaz | `npm run test:interfaz` | 21/21 |
| estados | `npm run test:estados` | 38/38 |
| portada | `node scripts/comprobar-portada.mjs` | 48/48 |
| rutas | `node scripts/comprobar-rutas.mjs` | 131/131 |
| proyectos | `node scripts/comprobar-proyectos.mjs` | 87/87 |

## 6 · Avisos no bloqueantes

**Conviene pasarlos al [BACKLOG](F:/Proyectos/data-school/BACKLOG.md) al cerrar.** De los de V29, ahí y en [DECISIONES](F:/Proyectos/data-school/DECISIONES.md) solo constan los datos del titular. Con la ola cerrada, el resto quedaría solo en estos informes.

### Nuevos

**Cambiar de modo mientras otra ventana guarda.** Con respuestas de Diferida sin entregar, cambiar de modo [pide confirmación](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:16360). Si con ese aviso abierto se guarda una preferencia en otra ventana, al aceptar se pierde, en 2/2. Ya pasaba en `7d0329b` y no afecta a respuestas ni a progreso. No medí si el navegador cierra el aviso al cambiar de pestaña, lo que lo limitaría a dos ventanas.

Releer al aceptar no basta. Con el aviso abierto, la pestaña no recibe lo que escribe la otra, y al cerrarlo todavía lee el valor antiguo durante menos de un milisegundo. Hay que esperar y después releer, como ya hace la [entrega de Diferida](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:9912). Con este cambio la preferencia se conserva en 2/2 y la suite completa pasa 653/653. Lo probé en una copia temporal:

```diff
@@ app.js:16361, al cambiar de modo
+      if (nuevo !== modoActual && aMedias > 0) await new Promise((resolve) => setTimeout(resolve, 60));
       let rawPrefPrevio = null;
@@ app.js:16365, en persistirModo
-        const nuevoPref = { ...pref, modoRespuesta: modoNuevo };
+        let base = null;
+        try { base = JSON.parse(raw); } catch { /* ilegible: se parte de la memoria */ }
+        const nuevoPref = { ...(base || pref), modoRespuesta: modoNuevo };
```

**El mismo proyecto en dos pestañas.** Marcar un bloque como hecho en una borra el marcado en la otra, en 2/2. Con proyectos distintos no ocurre. La ficha [guarda los ocho estados](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/v2/vistas/proyecto-detalle.js:136) que tenía en memoria, y ese fichero no cambia desde `41e1cfc`.

### Siguen de V29

No repetí sus pruebas. El código implicado no ha cambiado.

- **[La ficha nueva perdió funciones](REVISION-ASTRA-OLA2-V29.md#decisión-pendiente-la-ficha-nueva-perdió-funciones).** Notas, favoritos, resultado de la práctica, posponer y registro de lectura. Falta que David decida si es intencionado. Si lo es, se anota en DECISIONES; si no, hay que recuperarlas.
- **[Anteriores a la Ola 2](REVISION-ASTRA-OLA2-V29.md#anteriores-a-la-ola-2).** «Estudiar preguntas» pierde respuestas sin entregar, Transferencia usa los datos del invitado aunque el perfil sea otro, y dos pestañas que añaden dudas pierden la primera.
- **[Los de V28](REVISION-ASTRA-OLA2-V29.md#siguen-de-v28).** Una copia muy grande no se puede reimportar en el perfil que la creó, más la lista de puntos menores.

### Límites

- **Sin cubrir.** Firefox, WebKit, lectores de pantalla, la descarga completa de Pyodide y los 981 scripts. El barrido de dos cortes es solo de invitado e Inmediata. Todos los perfiles son sintéticos.
- **Falsas alarmas.** El barrido de controles dejó tres marcas en `be7ed5f` y ninguna es una pérdida. Dos son de «posponer», porque la ficha pospuesta era la misma que la sonda usaba como testigo. V29 tuvo esa marca y la contó como 0 sin explicarlo. La tercera es «Cambiar de cuenta (borra este equipo)», que borra a propósito.
- **Errores míos.** Varias sondas y la primera prueba del cambio de modo estaban mal montadas. Las cifras son de después de corregirlas y repetirlas.

## Las cinco regresiones, listas para pegar

Van en `scripts/comprobar-ola2-regresiones.mjs`, justo antes del `console.log` final. Las ejecuté con la cabecera y las funciones de ese guion, y el guion completo con el bloque dentro pasa `node --check`. Subirían la suite de 653 a 673 comprobaciones.

<details>
<summary>Ver el código</summary>

```js
  // V28: cinco situaciones con el navegador cerrado a mitad de un guardado. Un corte guarda el almacen justo en
  // una escritura concreta y lo repone despues de cerrar la pestana.
  await Promise.all(["", "ana"].map(async (perfil) => {
    const suf = perfil ? "." + perfil : "", quien = perfil || "invitado", K = (b) => "aprender.v1." + b + suf;
    const Q = "sql-select-y-filtros", dia = (n) => new Date(Date.now() + n * 864e5).toLocaleDateString("sv-SE"), hoy = dia(0);
    const pantallas = { repaso: ["#/repaso", "#zona-repaso .opcion"], progreso: ["#/progreso", "#progreso-exportar"], leccion: ["#/c/" + Q, "#principal .quiz .opcion"], lista: ["#/pendientes", "[data-aplazo-fila]"], plan: ["#/plan", "#horas-dia"] };
    const contexto = await navegador.newContext({ viewport: { width: 1280, height: 900 }, acceptDownloads: true });
    try {
      const quieta = await contexto.newPage(); // mismo origen y sin aplicacion: lee y repone el almacen
      await quieta.goto(`${base}/assets/config.js`);
      const reponer = (s) => quieta.evaluate((s) => { localStorage.clear(); for (const k in s) localStorage.setItem(k, s[k]); }, s);
      const todo = () => quieta.evaluate(() => ({ ...localStorage }));
      const mapa = async (b) => JSON.parse((await todo())[K(b)] || "{}");
      const cuenta = async () => ({ dias: (await mapa("dias"))[hoy] || 0, respuestas: Object.values(await mapa("srs")).reduce((a, t) => a + t.aciertos + t.fallos, 0) });
      const sembrar = (claves = {}) => reponer({ "aprender.v2.esquema": '{"version":2}', ...(perfil ? { "aprender.perfil": perfil } : {}), ...Object.fromEntries(Object.entries({ progreso: { [Q]: { visto: true, ts: 1 } }, pref: { repasoDia: 20, objetivoDia: 20, modoRespuesta: "inmediata" }, dias: { [hoy]: 8 }, ...claves }).map(([b, x]) => [K(b), JSON.stringify(x)])) });
      const abrir = async (pantalla, dias = 0) => {
        const p = await contexto.newPage(), [hash, listo] = pantallas[pantalla];
        p.on("dialog", (d) => d.accept());
        if (dias) await p.addInitScript((ms) => { const D = Date; window.Date = class extends D { constructor(...a) { if (a.length) super(...a); else super(D.now() + ms); } static now() { return D.now() + ms; } }; }, dias * 864e5);
        await p.goto(`${base}/index.html${hash}`, { waitUntil: "domcontentloaded" });
        await p.locator(listo).first().waitFor({ state: "attached" });
        await delay(80);
        return p;
      };
      const elegir = async (p) => { await p.locator('#zona-repaso .opcion[data-opcion="2"]').click(); await delay(120); };
      const armar = (p, clave, { tras = null, antes = false } = {}) => p.evaluate(([clave, tras, antes]) => {
        const guardar = Storage.prototype.setItem; let visto = !tras; window.__corte = null;
        Storage.prototype.setItem = function (k, x) {
          const toca = visto && k === clave && !window.__corte && this.getItem(k) !== x;
          if (toca && antes) window.__corte = { ...localStorage };
          guardar.call(this, k, x);
          if (toca && !antes) window.__corte = { ...localStorage };
          if (k === tras) visto = true;
        };
      }, [K(clave), tras && K(tras), antes]);
      const cortar = async (p) => { await delay(250); const s = await p.evaluate(() => window.__corte); await p.close(); assert.ok(s, "V28: el corte no se ha alcanzado"); await reponer(s); };
      // El cerrojo de una pestana recien cerrada tarda en soltarse: se reintenta como haria una persona.
      const exportar = async (p) => { for (let n = 0; n < 12; n++) { const bajada = p.waitForEvent("download", { timeout: 700 }).catch(() => null); await p.locator("#progreso-exportar").click(); const d = await bajada; if (d) return d.path(); } return null; };
      // A entrega #0 en Diferida y se corta; B, abierta antes, acierta #0 y se corta despues.
      const dosCortes = async (corteA, corteB) => {
        await sembrar();
        const B = await abrir("repaso"), A = await abrir("repaso");
        await A.locator('[data-modo-respuesta="diferida"]').click();
        await A.locator("#repaso-entregar").waitFor({ state: "attached" });
        await elegir(A); await armar(A, ...corteA); await A.locator("#repaso-entregar").click(); await cortar(A);
        await armar(B, ...corteB); await elegir(B); await cortar(B);
      };

      // 1. Importacion cortada en cada escritura; otra pestana, abierta de antes, hace una sola cosa.
      const V = "sql-ventanas", J = "sql-joins";
      const lado = (id, dias, objetivo) => ({ progreso: { [Q]: { visto: true, ts: 1 }, [id]: { visto: true, dominado: true, ts: 1 } }, pref: { repasoDia: 20, objetivoDia: objetivo, modoRespuesta: "inmediata" }, dias: { [hoy]: dias }, ultimo: id,
        srs: { [id + "#0"]: { ef: 2.5, iv: 9, reps: 1, aciertos: 1, fallos: 0, venc: dia(9), ultimo: hoy, dias: [hoy] } }, intentos: { [id + "#0"]: [{ id, fecha: hoy, elegida: 2, correcta: true, seguro: null, segundos: 1, revision: "", ayuda: 0, confianza: null, justificacion: "", estado: null }] } });
      await sembrar(lado(J, 8, 33));
      let C = await abrir("progreso");
      const copia = await exportar(C);
      await C.close(); await sembrar(lado(V, 10, 20));
      const previo = await todo();
      C = await abrir("progreso");
      await C.evaluate((diario) => { window.__fotos = []; for (const m of ["setItem", "removeItem"]) { const o = Storage.prototype[m]; Storage.prototype[m] = function (...a) { o.apply(this, a); if (this === localStorage && localStorage.getItem(diario) !== null) window.__fotos.push({ ...localStorage }); }; } }, K("importacion"));
      const selector = C.waitForEvent("filechooser");
      await C.locator("#progreso-importar").click(); await (await selector).setFiles(copia);
      await C.locator("#progreso-confirmar-si").click(); await delay(200);
      const fotos = await C.evaluate(() => window.__fotos);
      await C.close();
      const acciones = {
        modo: ["repaso", (p) => p.locator('[data-modo-respuesta="interactiva"]').click()],
        horas: ["plan", (p) => p.locator("#horas-dia").selectOption({ index: 0 })],
        posponer: ["lista", (p) => p.evaluate((hasta) => { const f = document.querySelector("[data-aplazo-fila]"); f.querySelector('[name="hasta"]').value = hasta; f.querySelector('[name="motivo"]').value = "viaje"; f.querySelector("button").click(); }, dia(6))],
      };
      for (const [nombre, [pantalla, hacer]] of Object.entries(acciones)) {
        const mezclas = [];
        for (const [n, foto] of fotos.entries()) {
          await reponer(previo);
          const B = await abrir(pantalla);
          await reponer(foto); await delay(80); await hacer(B); await delay(150); await B.close();
          await (await abrir("progreso")).close();
          const s = await todo(), m = (b) => JSON.parse(s[K(b)] || "{}"), de = (o, f) => (f(o, V) ? "P" : "") + (f(o, J) ? "I" : "");
          const lados = [de(m("progreso"), (o, id) => o[id]?.dominado), de(m("srs"), (o, id) => o[id + "#0"]), de(m("intentos"), (o, id) => o[id + "#0"]), de(m("ultimo"), (o, id) => o === id), { 10: "P", 8: "I" }[m("dias")[hoy]], { 20: "P", 33: "I" }[m("pref").objetivoDia]];
          if (new Set(lados).size !== 1 || !/^[PI]$/.test(lados[0]) || s[K("importacion")]) mezclas.push([n, lados.join("/")]);
        }
        check(fotos.length >= 8 && !mezclas.length, `V28 importacion cortada y ${nombre} en otra pestana (${quien}): sin mezcla en ${fotos.length} cortes`, mezclas);
      }

      // 2. Respuesta que V20-V22 dejaron a medias con la tarjeta ya guardada.
      const heredada = { srs: { [Q + "#0"]: { ef: 2.5, iv: 1, reps: 1, aciertos: 1, fallos: 0, venc: dia(1), ultimo: hoy, dias: [hoy], ultimoIntento: "v20" } }, intentos: { [Q + "#0"]: [{ id: "v20", fecha: hoy, elegida: 2, correcta: true, seguro: null, segundos: 0, revision: "", ayuda: 0, confianza: null, justificacion: "", estado: "pendiente-rep" }] } };
      await sembrar(heredada); C = await abrir("progreso");
      check(await exportar(C), `V28 pendiente heredado (${quien}): exporta`);
      await C.close(); await sembrar(heredada);
      const manana = await abrir("repaso", 1);
      await elegir(manana); await delay(150); await manana.close();
      const guardados = (await mapa("intentos"))[Q + "#0"], tarjeta = (await mapa("srs"))[Q + "#0"];
      check(guardados.length === 2 && !guardados.some((x) => x.estado) && tarjeta.aciertos === 2, `V28 pendiente heredado (${quien}): al dia siguiente se guarda la respuesta`, { guardados, tarjeta });

      // 3. Diferida ya abierta cuando se devuelve una respuesta cortada.
      await dosCortes(["dias", { antes: true }], ["estudio.operaciones"]);
      const D = await abrir("repaso"); await elegir(D);
      C = await abrir("progreso"); await exportar(C);
      await D.locator("#repaso-entregar").click(); await D.locator("#repaso-entregado").waitFor(); await delay(150); await D.close();
      await C.reload({ waitUntil: "domcontentloaded" }); await C.locator("#progreso-exportar").waitFor(); await delay(200); await C.close();
      let e = await cuenta();
      check(e.dias === 10 && e.respuestas === 2, `V28 Diferida abierta antes de la devolucion (${quien}): conserva la actividad`, e);

      // 4. A se corta al anotar que dias esta hecho y B despues de reservar o de guardar la tarjeta.
      for (const clave of ["estudio.operaciones", "srs"]) {
        await dosCortes(["repaso.efectos", { tras: "dias" }], [clave]);
        C = await abrir("progreso"); await exportar(C);
        const P = await abrir("repaso"); // sigue en Diferida: contesta lo que quede y entrega
        await elegir(P);
        if (await P.locator("#repaso-siguiente").count()) { await P.locator("#repaso-siguiente").click(); await delay(120); await elegir(P); }
        await P.locator("#repaso-entregar").click(); await P.locator("#repaso-entregado").waitFor(); await delay(150);
        await P.close(); await C.reload({ waitUntil: "domcontentloaded" }); await C.locator("#progreso-exportar").waitFor(); await delay(200); await C.close();
        e = await cuenta();
        check(e.respuestas >= 2 && e.dias - 8 === e.respuestas, `V28 dos cortes, B tras ${clave} (${quien}): actividad y tarjetas cuadran`, e);
      }

      // 5. Respuesta cortada en la leccion.
      for (const clave of ["intentos", "srs"]) {
        await sembrar();
        const L = await abrir("leccion"); await armar(L, clave); await L.locator("#principal .quiz .opcion").nth(1).click(); await cortar(L);
        C = await abrir("progreso");
        const sale = await exportar(C), lista = (await mapa("intentos"))[Q + "#0"] || [];
        check(sale && !lista.some((x) => x.estado), `V28 leccion cortada tras ${clave} (${quien}): exporta y no queda pendiente`, lista);
        await C.close();
      }
    } finally { await contexto.close(); }
  }));
```

</details>

**Decisión final · GO.** El único fallo de producto que bloqueaba el cierre está corregido, comprobado y publicado. Quedan tres tareas que no lo impiden: pegar las cinco regresiones, pasar los avisos al BACKLOG y que David decida sobre las funciones que perdió la ficha nueva y sobre los tres conceptos nuevos.
