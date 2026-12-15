// Medicion y prueba de la maqueta 05-progreso (revisada: demo separada del perfil,
// repaso espaciado por fecha, radios nativos, boton real de importar). Uso: node medir-y-probar.cjs
const fs = require("fs");
const path = require("path");
const { chromium } = require("F:/Proyectos/ProyectoServidor/aprender/node_modules/playwright");

const BASE = "F:/Proyectos/data-school/INFORMES/2026-12-14/MAQUETAS";
const HTML = "file:///" + BASE + "/05-progreso.html";
const CAPTURAS = path.join(BASE, "capturas");
const HERR = path.join(BASE, "herramientas", "05-progreso");
const SALIDA = path.join(HERR, "resultados.json");
fs.mkdirSync(CAPTURAS, { recursive: true });
fs.mkdirSync(HERR, { recursive: true });

const HOY = new Date("2026-12-15T00:00:00").getTime();
const DIA = 86400000;

const fallos = [];
function comprobar(nombre, condicion, detalle) {
  console.log((condicion ? "OK   " : "FALLO") + " " + nombre + (detalle ? " | " + detalle : ""));
  if (!condicion) fallos.push(nombre + " | " + detalle);
}

function luminancia(rgb) {
  const c = rgb.map(v => {
    v = v / 255;
    return v <= 0.03928 ? v / 12.92 : Math.pow((v + 0.055) / 1.055, 2.4);
  });
  return 0.2126 * c[0] + 0.7152 * c[1] + 0.0722 * c[2];
}
function parseRgb(texto) {
  const m = String(texto).match(/rgba?\(([^)]+)\)/);
  if (!m) return null;
  return m[1].split(",").map(s => parseFloat(s));
}
function contraste(a, b) {
  const la = luminancia(a), lb = luminancia(b);
  const claro = Math.max(la, lb), oscuro = Math.min(la, lb);
  return (claro + 0.05) / (oscuro + 0.05);
}

async function medirPagina(page, etiqueta) {
  return page.evaluate((et) => {
    const raiz = document.documentElement;
    const cabecera = document.querySelector(".cabecera");
    const cabRect = cabecera.getBoundingClientRect();
    const enlacesNav = [...document.querySelectorAll(".nav-principal a")];
    const monoEnNav = enlacesNav.some(a => /mono|consolas|courier/i.test(getComputedStyle(a).fontFamily));
    const cuerpo = document.body.innerText;
    const cadenasPunto = (cuerpo.match(/\u00B7[^\n]{0,40}\u00B7/g) || []).length;
    const dioses = (cuerpo.match(/\u00A7/g) || []).length;
    const objetivos = [];
    document.querySelectorAll("button, .boton, .nav-principal a, .barra-movil a, summary, select, input[type='date'], .opcion-repaso").forEach(el => {
      const r = el.getBoundingClientRect();
      if (r.width === 0 || r.height === 0) return;
      const estilo = getComputedStyle(el);
      if (estilo.display === "none" || estilo.visibility === "hidden") return;
      objetivos.push({ texto: (el.innerText || el.getAttribute("aria-label") || el.tagName).trim().slice(0, 30), ancho: Math.round(r.width), alto: Math.round(r.height) });
    });
    const pequenos = objetivos.filter(o => o.ancho < 44 || o.alto < 44);
    let blancosFijos = 0;
    if (raiz.getAttribute("data-tema") === "oscuro") {
      document.querySelectorAll("body *").forEach(el => {
        const bg = getComputedStyle(el).backgroundColor;
        if (bg === "rgb(255, 255, 255)") blancosFijos++;
      });
    }
    return {
      etiqueta: et,
      desbordamiento: raiz.scrollWidth - window.innerWidth,
      altoCabecera: Math.round(cabRect.height),
      lineasCabecera: cabRect.height <= 64 ? 1 : 2,
      monoEnNav,
      nEnlacesNav: enlacesNav.length,
      senales: dioses,
      cadenasConDosPuntos: cadenasPunto,
      barras: document.querySelectorAll('[role="progressbar"]').length,
      textosBarra: [...document.querySelectorAll(".avance-cuenta")].map(e => e.textContent.trim()),
      radiosNativos: document.querySelectorAll('input[type="radio"]').length,
      leyenda: !!document.querySelector(".opciones-repaso legend"),
      objetivosPequenos: pequenos,
      nObjetivos: objetivos.length,
      blancosFijos,
      h1: document.querySelectorAll("h1").length
    };
  }, etiqueta);
}

async function medirContrastes(page) {
  return page.evaluate(() => {
    function rgbDe(texto) {
      const m = String(texto).match(/rgba?\(([^)]+)\)/);
      if (!m) return null;
      return m[1].split(",").map(s => parseFloat(s));
    }
    function fondoEfectivo(el) {
      let nodo = el;
      while (nodo && nodo !== document.documentElement) {
        const bg = rgbDe(getComputedStyle(nodo).backgroundColor);
        if (bg && (bg[3] === undefined || bg[3] > 0)) return bg;
        nodo = nodo.parentElement;
      }
      return rgbDe(getComputedStyle(document.body).backgroundColor);
    }
    const selectores = ["h1", ".lede", ".nota", ".nav-principal a", ".marca", ".boton", ".boton-primario", ".avance-cuenta", ".avance-ayuda", ".pie", ".opcion-repaso", "summary", ".campo-revision span", ".campo-revision select", ".opciones-repaso legend"];
    const salida = [];
    for (const sel of selectores) {
      const el = document.querySelector(sel);
      if (!el) continue;
      const fg = rgbDe(getComputedStyle(el).color);
      const bg = fondoEfectivo(el);
      if (!fg || !bg) continue;
      const lum = c => {
        const x = c.map(v => { v = v / 255; return v <= 0.03928 ? v / 12.92 : Math.pow((v + 0.055) / 1.055, 2.4); });
        return 0.2126 * x[0] + 0.7152 * x[1] + 0.0722 * x[2];
      };
      const l1 = lum(fg), l2 = lum(bg);
      const ratio = (Math.max(l1, l2) + 0.05) / (Math.min(l1, l2) + 0.05);
      salida.push({ selector: sel, ratio: Math.round(ratio * 100) / 100 });
    }
    return salida;
  });
}

async function nuevaPagina(browser, ancho, alto, verDemo) {
  const contexto = await browser.newContext({ viewport: { width: ancho, height: alto } });
  const page = await contexto.newPage();
  page.on("pageerror", e => console.log("ERROR DE PAGINA:", e.message));
  await page.goto(HTML);
  await page.evaluate(() => { localStorage.clear(); });
  await page.reload();
  await page.waitForSelector("#ver-como");
  if (verDemo) {
    await page.selectOption("#ver-como", "demo");
    await page.waitForSelector("#lista-avance li");
  }
  return { contexto, page };
}

async function fijarFecha(page, iso) {
  await page.evaluate((v) => {
    const el = document.querySelector("#dia-simulado");
    el.value = v;
    el.dispatchEvent(new Event("change", { bubbles: true }));
  }, iso);
}
async function elegirOpcion(page, idx) {
  await page.evaluate((i) => {
    document.querySelectorAll('input[name="respuesta-repaso"]')[i].click();
  }, idx);
}

// ── Fixtures ──────────────────────────────────────────────────────────────
function troncoIds() {
  return ["como-estudiar","entorno-python","tipos-y-estructuras-python","ficheros-y-encoding","numpy-fundamentos","pandas-fundamentos","notacion-matematica","probabilidad-axiomas","medidas-de-centralidad","medidas-de-dispersion","sql-select-y-filtros","sql-joins","sql-agregaciones-y-group-by","train-val-test"];
}
function fixtureProgreso() {
  const ids = troncoIds().slice(0, 13).concat(["sql-subconsultas-y-cte","calidad-de-datos","sql-modelado-y-normalizacion","probabilidad-condicional","covarianza-y-correlacion","regresion-lineal"]);
  const dominados = ["como-estudiar","notacion-matematica","medidas-de-centralidad","sql-select-y-filtros","probabilidad-condicional"];
  const prog = {};
  ids.forEach((id, i) => { prog[id] = { visto: true, dominado: dominados.indexOf(id) >= 0, ts: 1765000000000 + i * 86400000 }; });
  return prog;
}
function fixturePerfil() {
  return {
    aplicacion: "data-school", version: 1,
    progreso: fixtureProgreso(),
    repaso: {
      "medidas-de-centralidad": { racha: 2, venc: HOY - DIA, aciertos: 2, fallos: 0 },
      "sql-select-y-filtros": { racha: 1, venc: HOY - DIA, aciertos: 1, fallos: 0 },
      "probabilidad-axiomas": { racha: 0, venc: HOY + 3 * DIA, aciertos: 0, fallos: 1 }
    },
    actividad: { etiquetas: ["Semana 1","Semana 2","Semana 3","Semana 4","Semana 5","Semana 6","Semana 7","Semana 8"], valores: [1,2,2,3,2,4,3,2] }
  };
}
function escribirFixture() {
  const ruta = path.join(HERR, "perfil-prueba.json");
  fs.writeFileSync(ruta, JSON.stringify(fixturePerfil(), null, 2), "utf8");
  fs.writeFileSync(path.join(HERR, "perfil-alternativo.json"), JSON.stringify({ aplicacion: "data-school", version: 1, progreso: { "como-estudiar": { visto: true, dominado: false, ts: 1 }, "entorno-python": { visto: true, dominado: false, ts: 2 } }, repaso: {}, actividad: fixturePerfil().actividad }, null, 2), "utf8");
  fs.writeFileSync(path.join(HERR, "perfil-repaso-1.json"), JSON.stringify({ aplicacion: "data-school", version: 1, progreso: fixtureProgreso(), repaso: { "medidas-de-centralidad": { racha: 2, venc: HOY - DIA, aciertos: 2, fallos: 0 }, "sql-select-y-filtros": { racha: 1, venc: HOY + 30 * DIA, aciertos: 1, fallos: 0 }, "probabilidad-axiomas": { racha: 0, venc: HOY + 30 * DIA, aciertos: 0, fallos: 0 } }, actividad: fixturePerfil().actividad }, null, 2), "utf8");
  fs.writeFileSync(path.join(HERR, "malo-json.json"), "{ esto no es json de progreso", "utf8");
  fs.writeFileSync(path.join(HERR, "vacio.json"), "{}", "utf8");
  fs.writeFileSync(path.join(HERR, "visto-string.json"), JSON.stringify({ aplicacion: "data-school", version: 1, progreso: { "como-estudiar": { visto: "sí" } } }), "utf8");
  return ruta;
}

// ── 1. Estado vacio y demo ────────────────────────────────────────────────
async function pruebaVacioYDemo(browser) {
  const { contexto, page } = await nuevaPagina(browser, 1280, 900, false);
  const pasos = [];
  const paso = (n, ok, d) => { pasos.push({ n, ok: !!ok, d: d || "" }); comprobar(n, ok, d); };
  const vacioVisible = await page.isVisible("#bloque-vacio");
  const contenidoOculto = await page.evaluate(() => document.querySelector("#bloque-contenido").hidden);
  const vistaInicial = await page.inputValue("#ver-como");
  paso("Abrir sin clave muestra el estado vacio, no la demo", vacioVisible && contenidoOculto && vistaInicial === "propio", "vacio=" + vacioVisible + " vista=" + vistaInicial);

  // La demo no se guarda: al recargar sin tocar nada sigue vacio
  await page.reload();
  await page.waitForSelector("#ver-como");
  const vacioTrasRecargar = await page.isVisible("#bloque-vacio");
  paso("Recargar sin clave no reactiva la demo", vacioTrasRecargar, "vacio=" + vacioTrasRecargar);

  await page.selectOption("#ver-como", "demo");
  await page.waitForSelector("#lista-avance li");
  const cuentas = await page.$$eval(".avance-cuenta", els => els.map(e => e.textContent.trim()));
  paso("Demo: barras con NN de MM conceptos", cuentas.join(" | ") === "13 de 14 conceptos | 2 de 6 conceptos | 2 de 9 conceptos | 3 de 10 conceptos | 0 de 8 conceptos", cuentas.join(" | "));
  const badgeVisible = await page.evaluate(() => { const el = document.querySelector(".etiqueta-ejemplo"); return el && getComputedStyle(el).display !== "none"; });
  paso("Demo: marca «Datos de ejemplo» junto al avance", badgeVisible, "visible=" + badgeVisible);
  const revisionVisible = await page.isVisible("#boton-exportar-revision");
  paso("Demo: boton de copia de revision visible", revisionVisible, "visible=" + revisionVisible);
  await contexto.close();
  return pasos;
}

// ── 2. Exportar, borrar, importar ─────────────────────────────────────────
async function pruebaCiclo(browser) {
  const rutaFixture = escribirFixture();
  const { contexto, page } = await nuevaPagina(browser, 1280, 900, false);
  const pasos = [];
  const paso = (n, ok, d) => { pasos.push({ n, ok: !!ok, d: d || "" }); comprobar(n, ok, d); };

  // Importar fixture valido con confirmacion
  await page.setInputFiles("#fichero-importar", rutaFixture);
  await page.waitForSelector("#zona-confirmar-importar:not([hidden])");
  const resumen = await page.textContent("#resumen-importar");
  paso("Importar muestra resumen y pide confirmacion", /19 conceptos vistos/.test(resumen || "") && /3 preguntas de repaso/.test(resumen || ""), (resumen || "").replace(/\s+/g, " ").slice(0, 80));
  await page.click("#boton-confirmar-importar");
  await page.waitForSelector("text=Progreso importado: 19 conceptos");
  const cuentasImp = await page.$$eval(".avance-cuenta", els => els.map(e => e.textContent.trim()));
  paso("Importar restaura 19 conceptos", cuentasImp[0] === "13 de 14 conceptos", cuentasImp.join(" | "));

  // Exportar de verdad
  const descargaP = page.waitForEvent("download");
  await page.click("#boton-exportar");
  const descarga = await descargaP;
  const rutaExport = path.join(HERR, "exportado-prueba.json");
  await descarga.saveAs(rutaExport);
  const copia = JSON.parse(fs.readFileSync(rutaExport, "utf8"));
  paso("Exportar descarga JSON valido con 19 conceptos", copia.aplicacion === "data-school" && copia.version === 1 && Object.keys(copia.progreso).length === 19 && copia.demo !== true, "n=" + Object.keys(copia.progreso).length);

  // Borrar en dos pasos
  await page.click("#boton-borrar");
  await page.waitForSelector("#zona-confirmar-borrado:not([hidden])");
  await page.click("#boton-confirmar-borrado");
  await page.waitForSelector("#bloque-vacio:not([hidden])");
  const claveTrasBorrar = await page.evaluate(() => localStorage.getItem("ds05.estado.v1"));
  paso("Tras borrar vuelve el estado vacio y no queda clave", claveTrasBorrar === null, "clave=" + claveTrasBorrar);

  // Recargar y comprobar que NO vuelve la demo
  await page.reload();
  await page.waitForSelector("#ver-como");
  const vacioTrasBorrarRecarga = await page.isVisible("#bloque-vacio");
  paso("Borrar y recargar NO reactiva la demo", vacioTrasBorrarRecarga, "vacio=" + vacioTrasBorrarRecarga);

  // Reimportar el exportado y restaurar
  await page.setInputFiles("#fichero-importar", rutaExport);
  await page.waitForSelector("#zona-confirmar-importar:not([hidden])");
  await page.click("#boton-confirmar-importar");
  await page.waitForSelector("text=Progreso importado: 19 conceptos");
  const repaso = await page.evaluate(() => JSON.parse(localStorage.getItem("ds05.estado.v1")).repaso);
  paso("El repaso importado conserva racha y fecha de vencimiento", repaso["medidas-de-centralidad"].racha === 2 && repaso["medidas-de-centralidad"].venc === HOY - DIA && repaso["probabilidad-axiomas"].fallos === 1, JSON.stringify(repaso));
  await contexto.close();
  return pasos;
}

// ── 3. Repaso espaciado con fechas, radios nativos, Al dia ────────────────
async function pruebaRepaso(browser) {
  const { contexto, page } = await nuevaPagina(browser, 1280, 900, false);
  const pasos = [];
  const paso = (n, ok, d) => { pasos.push({ n, ok: !!ok, d: d || "" }); comprobar(n, ok, d); };

  async function importar(f) {
    await page.setInputFiles("#fichero-importar", f);
    await page.waitForSelector("#zona-confirmar-importar:not([hidden])");
    await page.click("#boton-confirmar-importar");
    await page.waitForSelector("text=Progreso importado: 19 conceptos");
  }

  await fijarFecha(page, "2026-12-15");

  // ── A: cola con solo las vencidas + radios nativos + foco + fin ──
  await importar(path.join(HERR, "perfil-prueba.json"));
  const leyenda = await page.evaluate(() => !!document.querySelector(".opciones-repaso legend"));
  const nRadios = await page.evaluate(() => document.querySelectorAll('input[type="radio"]').length);
  const progreso = await page.textContent("#repaso-progreso");
  paso("Repaso usa fieldset con leyenda y radios nativos", leyenda && nRadios === 3, "leyenda=" + leyenda + " radios=" + nRadios + " | " + progreso.trim());
  paso("Cola con solo las vencidas (2 de 3)", /Pregunta 1 de 2 hoy/.test(progreso || ""), progreso.trim());

  await elegirOpcion(page, 1);
  await page.click("text=Comprobar respuesta");
  await page.waitForSelector("text=volverá en 7 días");
  paso("Q1 acierta: racha 2 a 3 y vence en 7 dias", true, "");
  await page.click("text=Siguiente pregunta");
  await page.waitForSelector("#pregunta-actual");
  const focoEnPregunta = await page.evaluate(() => document.activeElement.id === "pregunta-actual");
  paso("El foco va a la pregunta nueva", focoEnPregunta, "foco=" + (await page.evaluate(() => document.activeElement.id || document.activeElement.tagName)));

  await elegirOpcion(page, 1);
  await page.click("text=Comprobar respuesta");
  await page.waitForSelector("text=volverá en 3 días");
  await page.click("text=Siguiente pregunta");
  await page.waitForSelector("text=Has terminado el repaso de hoy");
  paso("Sesion termina y anuncia el final", true, "");

  // ── B: fallo reinserta al final ──
  await importar(path.join(HERR, "perfil-prueba.json"));
  await elegirOpcion(page, 0);
  await page.click("text=Comprobar respuesta");
  await page.waitForSelector("text=reaparecerá al final de la sesión");
  paso("Q1 falla y vuelve a la cola de hoy", true, "");
  await page.click("text=Siguiente pregunta");
  await page.waitForSelector("#pregunta-actual");
  const titulo2 = await page.textContent("#pregunta-actual");
  await elegirOpcion(page, 1);
  await page.click("text=Comprobar respuesta");
  await page.click("text=Siguiente pregunta");
  await page.waitForSelector("#pregunta-actual");
  const titulo3 = await page.textContent("#pregunta-actual");
  paso("La pregunta fallada reaparece al final de la sesion", /SQL/i.test(titulo2 || "") && /centralidad/i.test(titulo3 || ""), "q2=" + titulo2 + " q3=" + titulo3);

  // ── C: fecha simulada -> vuelve el dia debido ──
  await importar(path.join(HERR, "perfil-repaso-1.json"));
  const p0 = await page.textContent("#repaso-progreso");
  paso("Con una sola vencida la cola muestra 1 de 1", /Pregunta 1 de 1 hoy/.test(p0 || ""), p0.trim());
  await elegirOpcion(page, 1);
  await page.click("text=Comprobar respuesta");
  await page.waitForSelector("text=volverá en 7 días");
  await fijarFecha(page, "2026-12-21"); // HOY + 6: aun no vence
  const alDia = await page.textContent("#repaso-progreso");
  paso("El dia +6 (antes de vencer) muestra «Al día»", /Al día/.test(alDia || ""), alDia.trim());
  await fijarFecha(page, "2026-12-22"); // HOY + 7: vence
  const vuelve = await page.textContent("#repaso-progreso");
  paso("El dia +7 la pregunta vencida vuelve (1 de 1)", /Pregunta 1 de 1 hoy/.test(vuelve || ""), vuelve.trim());
  await contexto.close();
  return pasos;
}

// ── 4. Importar invalido y almacenamiento bloqueado ───────────────────────
async function pruebaInvalido(browser) {
  const { contexto, page } = await nuevaPagina(browser, 1280, 900, false);
  const pasos = [];
  const paso = (n, ok, d) => { pasos.push({ n, ok: !!ok, d: d || "" }); comprobar(n, ok, d); };
  const cuentaInicial = () => page.$$eval(".avance-cuenta", els => els.map(e => e.textContent.trim())[0] || "");

  async function probarMalo(fichero, nombre) {
    await page.setInputFiles("#fichero-importar", fichero);
    await page.waitForSelector("#mensaje-error:not([hidden])");
    const texto = await page.textContent("#mensaje-error");
    const vacioSigue = await page.isVisible("#bloque-vacio");
    paso(nombre + " se rechaza y no toca el perfil", /no se puede importar|no es una copia/.test(texto || "") && vacioSigue, (texto || "").slice(0, 80));
  }

  await probarMalo(path.join(HERR, "vacio.json"), "Copia vacia {}");
  await probarMalo(path.join(HERR, "visto-string.json"), "Registro visto:'sí' (tipo invalido)");
  await probarMalo(path.join(HERR, "malo-json.json"), "JSON roto");

  // Cancelar la confirmacion no altera el perfil
  await page.setInputFiles("#fichero-importar", path.join(HERR, "perfil-prueba.json"));
  await page.waitForSelector("#zona-confirmar-importar:not([hidden])");
  await page.click("#boton-cancelar-importar");
  const vacioTrasCancel = await page.isVisible("#bloque-vacio");
  const claveTrasCancel = await page.evaluate(() => localStorage.getItem("ds05.estado.v1"));
  paso("Cancelar la importacion no altera el perfil", vacioTrasCancel && claveTrasCancel === null, "clave=" + claveTrasCancel);

  // Almacenamiento bloqueado: importar valido pero no puede guardar
  await page.setInputFiles("#fichero-importar", path.join(HERR, "perfil-prueba.json"));
  await page.waitForSelector("#zona-confirmar-importar:not([hidden])");
  await page.evaluate(() => { Storage.prototype.setItem = function () { throw new Error("blocked"); }; });
  await page.click("#boton-confirmar-importar");
  await page.waitForSelector("#mensaje-error:not([hidden])");
  const textoBlock = await page.textContent("#mensaje-error");
  const vacioTrasBlock = await page.isVisible("#bloque-vacio");
  paso("Almacenamiento bloqueado conserva el estado anterior", /bloqueado/.test(textoBlock || "") && vacioTrasBlock, (textoBlock || "").slice(0, 80));
  await contexto.close();
  return pasos;
}

// ── 5. Copia de revision y foco/tab ───────────────────────────────────────
async function pruebaRevisionYFoco(browser) {
  const { contexto, page } = await nuevaPagina(browser, 1280, 900, false);
  const pasos = [];
  const paso = (n, ok, d) => { pasos.push({ n, ok: !!ok, d: d || "" }); comprobar(n, ok, d); };

  // Copia de revision: en demo
  await page.selectOption("#ver-como", "demo");
  await page.waitForSelector("#lista-avance li");
  const descargaP = page.waitForEvent("download");
  await page.click("#boton-exportar-revision");
  const descarga = await descargaP;
  const rutaRev = path.join(HERR, "revision-demo.json");
  await descarga.saveAs(rutaRev);
  const rev = JSON.parse(fs.readFileSync(rutaRev, "utf8"));
  paso("Copia de revision lleva marca demo:true y 19 conceptos", rev.demo === true && Object.keys(rev.progreso).length === 19, "demo=" + rev.demo);

  // Importarla en una vista propio (vacio) la abre solo como demo, sin guardar
  await page.selectOption("#ver-como", "propio");
  await page.waitForSelector("#bloque-vacio:not([hidden])");
  await page.setInputFiles("#fichero-importar", rutaRev);
  await page.waitForSelector("text=Copia de revisión abierta como datos de ejemplo");
  const esDemo = await page.evaluate(() => document.querySelector("#contenedor-principal").classList.contains("es-ejemplo"));
  const clave = await page.evaluate(() => localStorage.getItem("ds05.estado.v1"));
  paso("La copia de revision se abre solo como demo y no se guarda en el perfil", esDemo && clave === null, "esDemo=" + esDemo + " clave=" + clave);

  // Tab recorre Exportar, Importar, Borrar
  await page.selectOption("#ver-como", "propio");
  await page.waitForSelector("#bloque-vacio:not([hidden])");
  await page.focus("#boton-exportar");
  const t0 = await page.evaluate(() => document.activeElement && document.activeElement.id);
  await page.keyboard.press("Tab");
  const t1 = await page.evaluate(() => document.activeElement && document.activeElement.id);
  await page.keyboard.press("Tab");
  const t2 = await page.evaluate(() => document.activeElement && document.activeElement.id);
  paso("Tab recorre Exportar, Importar y Borrar en orden", t0 === "boton-exportar" && t1 === "boton-importar" && t2 === "boton-borrar", t0 + " -> " + t1 + " -> " + t2);

  // Cancelar borrado devuelve el foco al boton de origen
  await page.click("#boton-borrar");
  await page.waitForSelector("#zona-confirmar-borrado:not([hidden])");
  await page.click("#boton-cancelar-borrado");
  const focoCancel = await page.evaluate(() => document.activeElement && document.activeElement.id);
  paso("Al cancelar el borrado el foco vuelve a Borrar", focoCancel === "boton-borrar", "foco=" + focoCancel);
  await contexto.close();
  return pasos;
}

// ── Foco y barras ─────────────────────────────────────────────────────────
async function focoYFrailties(browser) {
  const { contexto, page } = await nuevaPagina(browser, 1280, 900, true);
  const resultados = {};
  resultados.contornoMain = await page.evaluate(async () => {
    const main = document.querySelector("#principal");
    main.focus();
    const estilo = getComputedStyle(main);
    return { outlineWidth: estilo.outlineWidth, outlineStyle: estilo.outlineStyle };
  });
  resultados.anilloFoco = await page.evaluate(() => {
    const b = document.querySelector("#boton-exportar");
    b.focus();
    return getComputedStyle(b).boxShadow;
  });
  const barras = await page.$$eval('[role="progressbar"]', els => els.map(e => ({ min: e.getAttribute("aria-valuemin"), max: e.getAttribute("aria-valuemax"), now: e.getAttribute("aria-valuenow"), texto: e.getAttribute("aria-valuetext") })));
  resultados.barras = barras;
  comprobar("Main sin contorno al recibir foco", resultados.contornoMain.outlineStyle === "none" || resultados.contornoMain.outlineWidth === "0px", JSON.stringify(resultados.contornoMain));
  comprobar("Anillo de foco visible en controles", resultados.anilloFoco && resultados.anilloFoco !== "none", resultados.anilloFoco);
  comprobar("5 barras progressbar accesibles", barras.length === 5 && barras.every(b => b.min === "0" && b.texto && /de \d+ conceptos/.test(b.texto)), JSON.stringify(barras));
  await contexto.close();
  return resultados;
}

// ── Capturas y mediciones ─────────────────────────────────────────────────
async function capturas(browser) {
  const combos = [
    { ancho: 1280, alto: 900, tema: "claro", nombre: "05-progreso-1280-claro.png" },
    { ancho: 1280, alto: 900, tema: "oscuro", nombre: "05-progreso-1280-oscuro.png" },
    { ancho: 390, alto: 844, tema: "claro", nombre: "05-progreso-390-claro.png" },
    { ancho: 390, alto: 844, tema: "oscuro", nombre: "05-progreso-390-oscuro.png" }
  ];
  const medidas = [];
  for (const combo of combos) {
    const contexto = await browser.newContext({ viewport: { width: combo.ancho, height: combo.alto } });
    const page = await contexto.newPage();
    page.on("pageerror", e => console.log("ERROR DE PAGINA:", e.message));
    await page.goto(HTML);
    await page.evaluate((tema) => {
      localStorage.clear();
      document.documentElement.setAttribute("data-tema", tema);
    }, combo.tema);
    await page.reload();
    await page.evaluate((tema) => document.documentElement.setAttribute("data-tema", tema), combo.tema);
    await page.waitForSelector("#ver-como");
    await page.selectOption("#ver-como", "demo");
    await page.waitForSelector("#lista-avance li");
    const medicion = await medirPagina(page, combo.nombre);
    const contrastes = await medirContrastes(page);
    medicion.contrastes = contrastes;
    medicion.contrasteMinimo = Math.min(...contrastes.map(c => c.ratio));
    medidas.push(medicion);
    comprobar("Desbordamiento 0 en " + combo.nombre, medicion.desbordamiento <= 0, "scrollWidth-innerWidth=" + medicion.desbordamiento);
    comprobar("Cabecera 1 linea en " + combo.nombre, medicion.altoCabecera <= 64, "alto=" + medicion.altoCabecera);
    comprobar("Contraste texto en " + combo.nombre, medicion.contrasteMinimo >= 4.5, "minimo=" + medicion.contrasteMinimo + ":1");
    comprobar("Radios nativos con leyenda en " + combo.nombre, medicion.radiosNativos === 3 && medicion.leyenda, "radios=" + medicion.radiosNativos + " leyenda=" + medicion.leyenda);
    const altoTotal = await page.evaluate(() => document.documentElement.scrollHeight);
    const altoCaptura = Math.min(altoTotal, 2000);
    await page.setViewportSize({ width: combo.ancho, height: altoCaptura });
    await page.evaluate((tema) => {
      document.documentElement.setAttribute("data-tema", tema);
      document.documentElement.style.scrollBehavior = "auto";
      window.scrollTo(0, 0);
    }, combo.tema);
    await page.waitForTimeout(150);
    await page.screenshot({ path: path.join(CAPTURAS, combo.nombre) });
    console.log("Captura guardada:", combo.nombre, "alto=" + altoCaptura);
    await contexto.close();
  }
  return medidas;
}

(async () => {
  const browser = await chromium.launch();
  const interactiva = {};
  interactiva.vacioYDemo = await pruebaVacioYDemo(browser);
  interactiva.ciclo = await pruebaCiclo(browser);
  interactiva.repaso = await pruebaRepaso(browser);
  interactiva.invalido = await pruebaInvalido(browser);
  interactiva.revisionYFoco = await pruebaRevisionYFoco(browser);
  const foco = await focoYFrailties(browser);
  const medidas = await capturas(browser);
  await browser.close();
  const tamHtml = fs.statSync(path.join(BASE, "05-progreso.html")).size;
  const salida = { interactiva, foco, medidas, tamHtmlBytes: tamHtml, fallos };
  fs.writeFileSync(SALIDA, JSON.stringify(salida, null, 2), "utf8");
  console.log("\nTamano HTML:", tamHtml, "bytes");
  console.log("Resultados en", SALIDA);
  if (fallos.length) { console.log("FALLOS: " + fallos.length); fallos.forEach(f => console.log(" -", f)); process.exitCode = 1; }
  else console.log("Todo correcto.");
})().catch(e => { console.error(e); process.exit(1); });
