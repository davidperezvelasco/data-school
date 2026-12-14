// Medicion y prueba de la maqueta 05-progreso. Uso: node medir-y-probar.cjs
const fs = require("fs");
const path = require("path");
const { chromium } = require("F:/Proyectos/ProyectoServidor/aprender/node_modules/playwright");

const BASE = "F:/Proyectos/data-school/INFORMES/2026-12-14/MAQUETAS";
const HTML = "file:///" + BASE + "/05-progreso.html";
const CAPTURAS = path.join(BASE, "capturas");
const SALIDA = path.join(BASE, "herramientas", "05-progreso", "resultados.json");
fs.mkdirSync(CAPTURAS, { recursive: true });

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
  const p = m[1].split(",").map(s => parseFloat(s));
  return p;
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
    document.querySelectorAll("button, .boton, .nav-principal a, .barra-movil a, summary, .interruptor").forEach(el => {
      const r = el.getBoundingClientRect();
      if (r.width === 0 || r.height === 0) return;
      const visible = r.top >= 0 && r.bottom <= document.documentElement.scrollHeight + 2000;
      if (!visible) return;
      const estilo = getComputedStyle(el);
      if (estilo.display === "none" || estilo.visibility === "hidden") return;
      objetivos.push({ texto: (el.innerText || el.getAttribute("aria-label") || el.tagName).trim().slice(0, 30), ancho: Math.round(r.width), alto: Math.round(r.height) });
    });
    const pequenos = objetivos.filter(o => o.ancho < 44 || o.alto < 44);
    // Fondo blanco fijo en oscuro: cualquier elemento visible con fondo rgb(255,255,255)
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
    const selectores = ["h1", ".lede", ".nota", ".nav-principal a", ".marca", ".boton", ".boton-primario", ".avance-cuenta", ".avance-ayuda", ".pie", ".opcion-repaso", "summary"];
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
      salida.push({ selector: sel, fg: getComputedStyle(el).color, bg: getComputedStyle(el).backgroundColor, ratio: Math.round(ratio * 100) / 100 });
    }
    return salida;
  });
}

async function nuevaPagina(browser, ancho, alto) {
  const contexto = await browser.newContext({ viewport: { width: ancho, height: alto } });
  const page = await contexto.newPage();
  page.on("pageerror", e => console.log("ERROR DE PAGINA:", e.message));
  await page.goto(HTML);
  await page.evaluate(() => { localStorage.clear(); });
  await page.reload();
  await page.waitForSelector("#lista-avance li");
  return { contexto, page };
}

async function pruebaInteractiva(browser) {
  const { contexto, page } = await nuevaPagina(browser, 1280, 900);
  const res = { pasos: [] };
  const paso = (n, ok, d) => { res.pasos.push({ n, ok: !!ok, d: d || "" }); comprobar(n, ok, d); };

  // Estado vacio
  await page.click("#interruptor-demo");
  await page.waitForSelector("#bloque-vacio:not([hidden])");
  const vacioVisible = await page.isVisible("#bloque-vacio");
  const contenidoOculto = await page.evaluate(() => document.querySelector("#bloque-contenido").hidden);
  paso("Estado vacio al apagar la demostracion", vacioVisible && contenidoOculto, "vacio=" + vacioVisible + " contenidoOculto=" + contenidoOculto);

  // Volver a demo
  await page.click("#interruptor-demo");
  await page.waitForSelector("#lista-avance li");
  const cuentas = await page.$$eval(".avance-cuenta", els => els.map(e => e.textContent.trim()));
  paso("Barras con NN de MM conceptos", cuentas.join(" | ") === "13 de 14 conceptos | 2 de 6 conceptos | 2 de 9 conceptos | 3 de 10 conceptos | 0 de 8 conceptos", cuentas.join(" | "));
  const siguiente = await page.textContent("#siguiente-enlace");
  paso("Siguiente paso recomendado unico y real", /train-val-test|entrenamiento/.test(await page.getAttribute("#siguiente-enlace", "href") || "") && /Conjuntos de entrenamiento/.test(siguiente || ""), siguiente);

  // Repaso: acierto Q1 (reps 2 -> 3, vuelve en 7 dias)
  await page.$$eval(".opcion-repaso", els => els[1].click());
  await page.click("text=Comprobar respuesta");
  await page.waitForSelector("text=volverá en 7 días");
  paso("Repaso Q1 acierta y vuelve en 7 dias", true, "reps 2 a 3");
  await page.click("text=Siguiente pregunta");
  // Q2 acierto (reps 1 -> 2, vuelve en 3 dias)
  await page.waitForSelector(".opcion-repaso");
  await page.$$eval(".opcion-repaso", els => els[1].click());
  await page.click("text=Comprobar respuesta");
  await page.waitForSelector("text=volverá en 3 días");
  paso("Repaso Q2 acierta y vuelve en 3 dias", true, "reps 1 a 2");
  await page.click("text=Siguiente pregunta");
  // Q3 fallo (opcion 0) -> reaparece al final
  await page.waitForSelector(".opcion-repaso");
  await page.$$eval(".opcion-repaso", els => els[0].click());
  await page.click("text=Comprobar respuesta");
  await page.waitForSelector("text=vuelto a la cola");
  paso("Repaso Q3 falla y vuelve hoy a la cola", true, "fallo");
  await page.click("text=Siguiente pregunta");
  await page.waitForSelector(".opcion-repaso");
  const tituloUltima = await page.textContent("#repaso-zona h3");
  paso("La pregunta fallada reaparece al final", /Axiomas/.test(tituloUltima || ""), tituloUltima);
  await page.$$eval(".opcion-repaso", els => els[1].click());
  await page.click("text=Comprobar respuesta");
  await page.waitForSelector("text=volverá en 1 día");
  paso("Repaso Q3 repetida acierta y vuelve en 1 dia", true, "reps 0 a 1");
  await page.click("text=Siguiente pregunta");
  await page.waitForSelector("text=Sesión terminada");
  paso("Sesion de repaso termina", true, "");

  // Exportar de verdad
  const descargaP = page.waitForEvent("download");
  await page.click("#boton-exportar");
  const descarga = await descargaP;
  const rutaDescarga = path.join(BASE, "herramientas", "05-progreso", "exportado-prueba.json");
  await descarga.saveAs(rutaDescarga);
  const copia = JSON.parse(fs.readFileSync(rutaDescarga, "utf8"));
  const nExportados = Object.keys(copia.progreso || {}).length;
  paso("Exportar descarga JSON real con 19 conceptos", copia.aplicacion === "data-school" && copia.version === 1 && nExportados === 19, "n=" + nExportados + " fichero=" + descarga.suggestedFilename());
  res.exportado = { n: nExportados, fichero: descarga.suggestedFilename() };

  // Borrar en dos pasos
  await page.click("#boton-borrar");
  await page.waitForSelector("#zona-confirmar-borrado:not([hidden])");
  paso("Borrar pide confirmacion en dos pasos", true, "primer paso visible");
  await page.click("#boton-confirmar-borrado");
  await page.waitForSelector("#bloque-vacio:not([hidden])");
  const claveTrasBorrar = await page.evaluate(() => localStorage.getItem("ds05.estado.v1"));
  paso("Tras borrar vuelve el estado vacio y no queda clave", claveTrasBorrar === null, "clave=" + claveTrasBorrar);

  // Importar restaura lo mismo
  await page.setInputFiles("#fichero-importar", rutaDescarga);
  await page.waitForSelector("text=Progreso importado: 19 conceptos");
  const cuentasTrasImportar = await page.$$eval(".avance-cuenta", els => els.map(e => e.textContent.trim()));
  paso("Importar restaura lo mismo tras borrar", cuentasTrasImportar[0] === "13 de 14 conceptos", cuentasTrasImportar.join(" | "));
  const repasoTrasImportar = await page.evaluate(() => { const e = JSON.parse(localStorage.getItem("ds05.estado.v1")); return e.repaso; });
  paso("El repaso importado conserva reps/aciertos/fallos", repasoTrasImportar["probabilidad-axiomas"].fallos === 1 && repasoTrasImportar["medidas-de-centralidad"].reps === 3, JSON.stringify(repasoTrasImportar));

  // Importar basura: error claro y sin tocar nada
  const rutaMala = path.join(BASE, "herramientas", "05-progreso", "malo-prueba.json");
  fs.writeFileSync(rutaMala, "{ esto no es json de progreso", "utf8");
  await page.setInputFiles("#fichero-importar", rutaMala);
  await page.waitForSelector("#mensaje-error:not([hidden])");
  const textoError = await page.textContent("#mensaje-error");
  const cuentasTrasError = await page.$$eval(".avance-cuenta", els => els.map(e => e.textContent.trim()));
  paso("Importar fichero invalido avisa y no toca el estado", /no es una copia/.test(textoError || "") && cuentasTrasError[0] === "13 de 14 conceptos", (textoError || "").slice(0, 90));

  await contexto.close();
  return res;
}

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
    await page.waitForSelector("#lista-avance li");
    const medicion = await medirPagina(page, combo.nombre);
    const contrastes = await medirContrastes(page);
    medicion.contrastes = contrastes;
    medicion.contrasteMinimo = Math.min(...contrastes.map(c => c.ratio));
    medidas.push(medicion);
    comprobar("Desbordamiento 0 en " + combo.nombre, medicion.desbordamiento <= 0, "scrollWidth-innerWidth=" + medicion.desbordamiento);
    comprobar("Cabecera 1 linea en " + combo.nombre, medicion.altoCabecera <= 64, "alto=" + medicion.altoCabecera);
    comprobar("Contraste texto en " + combo.nombre, medicion.contrasteMinimo >= 4.5, "minimo=" + medicion.contrasteMinimo + ":1");
    const altoTotal = await page.evaluate(() => document.documentElement.scrollHeight);
    const altoCaptura = Math.min(altoTotal, 2000);
    await page.setViewportSize({ width: combo.ancho, height: altoCaptura });
    await page.evaluate((tema) => document.documentElement.setAttribute("data-tema", tema), combo.tema);
    await page.waitForTimeout(150);
    await page.screenshot({ path: path.join(CAPTURAS, combo.nombre) });
    console.log("Captura guardada:", combo.nombre, "alto=" + altoCaptura);
    await contexto.close();
  }
  return medidas;
}

async function focoYFrailties(browser) {
  const { contexto, page } = await nuevaPagina(browser, 1280, 900);
  const resultados = {};
  resultados.contornoMain = await page.evaluate(async () => {
    const main = document.querySelector("#principal");
    main.focus();
    const estilo = getComputedStyle(main);
    return { outlineWidth: estilo.outlineWidth, outlineStyle: estilo.outlineStyle };
  });
  // Anillo de foco visible: enfocar un boton y comprobar box-shadow no none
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

(async () => {
  const browser = await chromium.launch();
  const interactiva = await pruebaInteractiva(browser);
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
