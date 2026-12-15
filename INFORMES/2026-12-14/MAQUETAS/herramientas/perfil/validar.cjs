/* Valida M-10: una única secuencia por id y un único perfil coherente en 01, 02, 05 y 06.
   Comprueba, sin tocar nada:
   1. El bloque <!--perfil:inicio-->…<!--perfil:fin--> es idéntico en las cuatro maquetas.
   2. secuencia.json coincide con ese bloque.
   3. Cada id de la secuencia existe en F:\Proyectos\data-school\conceptos y su
      titulo/fase/nivel coinciden.
   4. «Calidad de datos» suma en las dos salidas (Analista e Ing. de datos) y una sola vez
      en el total único (46). Cambiar de salida conserva el tronco.
   5. Con Playwright, cada maqueta muestra para cada estado el mismo numerador, denominador,
      porcentaje y siguiente paso (ids iguales), leyendo window.__perfilActual.
   Uso: node validar.cjs
*/
"use strict";
const fs = require("fs");
const path = require("path");

const RAIZ = "F:/Proyectos/data-school";
const CONCEPTOS = path.join(RAIZ, "conceptos");
const MAQUETAS = path.join(RAIZ, "INFORMES", "2026-12-14", "MAQUETAS");
const PERFIL_DIR = path.join(MAQUETAS, "herramientas", "perfil");
const HTMLS = ["01-portada.html", "02-ruta.html", "05-progreso.html", "06-temario.html"];

let fallos = 0;
function fallo(msg) { fallos++; console.log("  FALLO: " + msg); }
function ok(msg) { console.log("  ok: " + msg); }

function extraerBloque(nombre) {
  const html = fs.readFileSync(path.join(MAQUETAS, nombre), "utf8");
  const ini = html.indexOf("<!--perfil:inicio-->");
  const fin = html.indexOf("<!--perfil:fin-->");
  if (ini === -1 || fin === -1) { fallo(nombre + " sin bloque perfil"); return null; }
  return html.slice(ini, fin + "<!--perfil:fin-->".length);
}

// 1. bloque idéntico
console.log("1) Bloque de perfil idéntico en las cuatro maquetas:");
const bloques = {};
for (const h of HTMLS) bloques[h] = extraerBloque(h);
const ref = bloques[HTMLS[0]];
let identicos = true;
for (const h of HTMLS) { if (bloques[h] !== ref) { identicos = false; fallo(h + " difiere"); } }
if (identicos) ok("bloques idénticos (" + ref.length + " bytes)");

// 2. coincide con secuencia.json
console.log("2) secuencia.json coincide con el bloque:");
const secuencia = JSON.parse(fs.readFileSync(path.join(PERFIL_DIR, "secuencia.json"), "utf8"));
const m = /window\.PERFIL = (.*?);\n/.exec(ref);
const inline = JSON.parse(m[1].replace(/\\u003c/g, "<"));
if (JSON.stringify(inline) === JSON.stringify(secuencia)) ok("secuencia.json == bloque inlined");
else fallo("secuencia.json difiere del bloque inlined");

const sec = secuencia.secuencia;
const perfil = secuencia.perfil;

// 3. ids contra conceptos
console.log("3) Ids contra ficheros de conceptos:");
function leerFrontmatter(file) {
  const txt = fs.readFileSync(file, "utf8");
  const mm = /^---\r?\n([\s\S]*?)\r?\n---/.exec(txt);
  if (!mm) return null;
  const fm = {};
  for (const raw of mm[1].split(/\r?\n/)) {
    const i = raw.indexOf(":");
    if (i < 0) continue;
    const k = raw.slice(0, i).trim();
    let v = raw.slice(i + 1).trim();
    if ((v[0] === '"' && v[v.length - 1] === '"') || (v[0] === "'" && v[v.length - 1] === "'")) v = v.slice(1, -1);
    fm[k] = v;
  }
  return fm;
}
function recoger() {
  const mapa = {};
  (function rec(dir) {
    for (const ent of fs.readdirSync(dir, { withFileTypes: true })) {
      const p = path.join(dir, ent.name);
      if (ent.isDirectory()) rec(p);
      else if (ent.name.endsWith(".md")) { const fm = leerFrontmatter(p); if (fm && fm.id) mapa[fm.id] = fm; }
    }
  })(CONCEPTOS);
  return mapa;
}
const mapa = recoger();
let idsOk = 0, idsTot = 0;
function verificarConcepto(c, tramo) {
  idsTot++;
  const fm = mapa[c.id];
  if (!fm) { fallo("concepto ausente en conceptos: " + c.id + " (" + tramo + ")"); return; }
  if (fm.titulo !== c.titulo) fallo(c.id + " titulo difiere: '" + fm.titulo + "' vs '" + c.titulo + "'");
  if (String(parseInt(fm.fase, 10)) !== String(c.fase)) fallo(c.id + " fase difiere: " + fm.fase + " vs " + c.fase);
  if (fm.nivel !== c.nivel) fallo(c.id + " nivel difiere: " + fm.nivel + " vs " + c.nivel);
  idsOk++;
}
sec.tronco.forEach((c) => verificarConcepto(c, "tronco"));
for (const slug of sec.orden) for (const c of sec.salidas[slug].pasos) verificarConcepto(c, slug);
ok(idsOk + "/" + idsTot + " ids verificados contra conceptos");

// 4. Calidad de datos + total único
console.log("4) Calidad de datos en ambas salidas y una vez en el total único:");
const enAnalista = sec.salidas["analista-de-datos"].pasos.some((c) => c.id === "calidad-de-datos");
const enDe = sec.salidas["ingenieria-de-datos"].pasos.some((c) => c.id === "calidad-de-datos");
if (enAnalista && enDe) ok("calidad-de-datos está en Analista y en Ing. de datos");
else fallo("calidad-de-datos no está en ambas salidas");
const unicos = new Set(sec.tronco.map((c) => c.id));
for (const slug of sec.orden) for (const c of sec.salidas[slug].pasos) unicos.add(c.id);
if (unicos.size === sec.totalUnico && sec.totalUnico === 46) ok("total único = " + sec.totalUnico + " (calidad-de-datos una sola vez)");
else fallo("total único inesperado: " + unicos.size + " / declarado " + sec.totalUnico);
// cambiar de salida conserva el tronco: los ids del tronco no aparecen en ninguna salida
let troncoInvasor = false;
for (const slug of sec.orden) for (const c of sec.salidas[slug].pasos) if (sec.tronco.some((t) => t.id === c.id)) troncoInvasor = true;
if (!troncoInvasor) ok("el tronco no se repite en las salidas (cambiar de salida conserva el tronco)");
else fallo("hay ids del tronco repetidos en alguna salida");

// derivación (réplica de window.derivarPerfil)
function derivar(estado) {
  const visto = {}; (estado.vistos || []).forEach((id) => { visto[id] = true; });
  const salida = estado.salida;
  const tronco = sec.tronco;
  let hechosTronco = 0; for (const c of tronco) if (visto[c.id]) hechosTronco++;
  const totalTronco = tronco.length;
  const pctTronco = totalTronco ? Math.round(100 * hechosTronco / totalTronco) : 0;
  const sd = salida ? sec.salidas[salida] : null;
  let hechosSalida = 0, totalSalida = 0, pctSalida = 0;
  if (sd) { totalSalida = sd.pasos.length; for (const c of sd.pasos) if (visto[c.id]) hechosSalida++; pctSalida = totalSalida ? Math.round(100 * hechosSalida / totalSalida) : 0; }
  let siguiente = null;
  for (let i = 0; i < tronco.length; i++) { const c = tronco[i]; if (!visto[c.id]) { siguiente = { tipo: "concepto", tramo: "tronco", posicion: i + 1, total: totalTronco, concepto: c }; break; } }
  if (!siguiente && sd) {
    for (let i = 0; i < sd.pasos.length; i++) { const c = sd.pasos[i]; if (!visto[c.id]) { siguiente = { tipo: "concepto", tramo: "salida", posicion: i + 1, total: sd.pasos.length, concepto: c, salida: salida }; break; } }
    if (!siguiente) siguiente = { tipo: "proyecto", salida: salida, cierre: sd.cierre, nombre: sd.nombre };
  }
  if (!siguiente) siguiente = { tipo: "elegir-salida" };
  return { hechosTronco, totalTronco, pctTronco, hechosSalida, totalSalida, pctSalida, salida, siguiente };
}
function sigNorm(s) { return s.tipo === "concepto" ? "c:" + s.concepto.id : (s.tipo === "proyecto" ? "p:" + s.cierre : "elegir-salida"); }

console.log("5) Derivación por estado (tronco, %, siguiente):");
const esperado = {};
for (const e of perfil.estados) {
  const d = derivar(e);
  esperado[e.id] = { estado: e.id, tronco: d.hechosTronco + "/" + d.totalTronco, pct: d.pctTronco, salida: (d.salida || "") + ":" + d.hechosSalida + "/" + d.totalSalida, siguiente: sigNorm(d.siguiente) };
  console.log("  " + e.id + " -> " + esperado[e.id].tronco + " (" + esperado[e.id].pct + " %) siguiente " + esperado[e.id].siguiente + " | salida " + esperado[e.id].salida);
}

// 6. Playwright: mismo resumen en las cuatro maquetas
async function comprobarNavegador() {
  const { chromium } = require("F:/Proyectos/ProyectoServidor/aprender/node_modules/playwright");
  const base = path.join(process.env.LOCALAPPDATA, "ms-playwright");
  let exe = null;
  if (fs.existsSync(base)) {
    const c = [];
    for (const d of fs.readdirSync(base)) {
      if (!d.startsWith("chromium-") || d.includes("headless")) continue;
      for (const rel of ["chrome-win/chrome.exe", "chrome-win/headless_shell.exe"]) { const p = path.join(base, d, rel); if (fs.existsSync(p)) c.push(p); }
    }
    c.sort(); exe = c[c.length - 1];
  }
  const browser = await chromium.launch(exe ? { executablePath: exe } : {});
  const porMaqueta = {};
  for (const h of HTMLS) {
    const ctx = await browser.newContext({ viewport: { width: 1280, height: 900 } });
    const page = await ctx.newPage();
    const errores = [];
    page.on("console", (m) => { if (m.type() === "error") errores.push(m.text()); });
    page.on("pageerror", (e) => errores.push(String(e)));
    await page.goto("file:///" + path.join(MAQUETAS, h).split(path.sep).join("/"), { waitUntil: "load" });
    const res = await page.evaluate(() => {
      const sel = document.getElementById("ver-como");
      const out = {};
      for (const id of window.PERFIL.perfil.estados.map((x) => x.id)) {
        sel.value = id; sel.dispatchEvent(new Event("change"));
        out[id] = window.__perfilActual;
      }
      return out;
    });
    porMaqueta[h] = { errores, res };
    await ctx.close();
  }
  let dif = 0;
  for (const e of perfil.estados) {
    const id = e.id;
    const base = porMaqueta[HTMLS[0]].res[id];
    for (const h of HTMLS) {
      const r = porMaqueta[h].res[id];
      if (JSON.stringify(r) !== JSON.stringify(base)) { dif++; fallo("estado " + id + " difiere en " + h + ": " + JSON.stringify(r) + " vs " + JSON.stringify(base)); }
      if (JSON.stringify(r) !== JSON.stringify(esperado[id])) { dif++; fallo("estado " + id + " en " + h + " no coincide con la derivación: " + JSON.stringify(r) + " vs " + JSON.stringify(esperado[id])); }
    }
    if (porMaqueta[HTMLS[0]].errores.length || porMaqueta[HTMLS[1]].errores.length || porMaqueta[HTMLS[2]].errores.length || porMaqueta[HTMLS[3]].errores.length) {
      for (const h of HTMLS) if (porMaqueta[h].errores.length) { fallo(h + " errores de consola: " + porMaqueta[h].errores.slice(0, 2).join(" | ")); }
    }
  }
  if (dif === 0) ok("las cuatro maquetas muestran el mismo numerador, denominador, porcentaje y siguiente paso por estado");
  await browser.close();
}

(async () => {
  try { await comprobarNavegador(); } catch (e) { fallo("Playwright no disponible: " + e.message); }
  console.log("\nResultado: " + (fallos === 0 ? "TODO CORRECTO" : fallos + " fallos"));
  process.exit(fallos === 0 ? 0 : 1);
})();
