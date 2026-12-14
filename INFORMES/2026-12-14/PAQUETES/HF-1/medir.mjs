// Sonda HF-1 (temporal): contrates, foco, logo y capturas. Uso:
//   node _hf1-medida.mjs antes finanzas.html
//   node _hf1-medida.mjs despues pvpc-luz.html
import { chromium } from "playwright";
import { mkdirSync, writeFileSync } from "node:fs";
import { join } from "node:path";

const [etiqueta, casoHtml] = process.argv.slice(2);
const raizWeb = join(process.cwd(), "web");
const outDir = join(process.cwd(), "..", "..", "data-school", "INFORMES", "2026-12-14", "PAQUETES", "HF-1", etiqueta);
mkdirSync(outDir, { recursive: true });
const base = (p) => "file:///" + join(raizWeb, p).replace(/\\/g, "/");
const baseRaiz = (p) => "file:///" + join(process.cwd(), p).replace(/\\/g, "/");

const EXTRACTO = `
(strings) => {
  const parse = (s) => { const m = String(s).match(/[\\d.]+/g); return m ? m.slice(0,3).map(Number) : null; };
  const lum = ([r,g,b]) => { const f = (v) => { v/=255; return v<=0.03928 ? v/12.92 : Math.pow((v+0.055)/1.055,2.4); }; return 0.2126*f(r)+0.7152*f(g)+0.0722*f(b); };
  const contraste = (a,b) => { const x=parse(a), y=parse(b); if(!x||!y) return null; const l1=lum(x), l2=lum(y); return Math.round(((Math.max(l1,l2)+0.05)/(Math.min(l1,l2)+0.05))*100)/100; };
  const fondoEfectivo = (el) => { let n = el; while (n) { const bg = getComputedStyle(n).backgroundColor; if (bg && !bg.endsWith(", 0)") && bg !== "transparent") return bg; n = n.parentElement; } return "rgb(255, 255, 255)"; };
  const mide = (sel, pseudo) => { const el = document.querySelector(sel); if(!el) return {sel, ausente:true};
    const cs = getComputedStyle(el, pseudo||null);
    const fondo = (!pseudo && (cs.backgroundColor === "rgba(0, 0, 0, 0)" || cs.backgroundColor === "transparent")) ? fondoEfectivo(el) : cs.backgroundColor;
    return {sel: sel+(pseudo||""), color: cs.color, fondo, contraste: contraste(cs.color, fondo), texto: (el.textContent||"").trim().slice(0,40)}; };
  const mideLogo = () => { const el = document.querySelector("#barra-superior .marca-titulo"); if(!el) return {ausente:true};
    const cs = getComputedStyle(el); const r = el.getBoundingClientRect();
    return {alto: Math.round(r.height*10)/10, interlineado: cs.lineHeight, lineasAprox: Math.round(r.height/parseFloat(cs.lineHeight)), nowrap: cs.whiteSpace, texto: el.textContent.trim()}; };
  const principal = document.querySelector("#principal");
  const csP = principal ? getComputedStyle(principal) : null;
  return {
    activo: document.activeElement ? (document.activeElement.id || document.activeElement.tagName) : null,
    principalOutline: csP ? csP.outlineStyle + " " + csP.outlineWidth + " " + csP.outlineColor : null,
    logo: mideLogo(),
    pasos: [mide(".portada-pasos li"), mide(".portada-pasos li p"), mide(".portada-pasos li", "::before")],
    pastilla: mide(".proyectos-colecciones .boton.activo"),
    pastillaRol: mide(".proyectos-filtro .boton.activo"),
    biNodo: mide(".bi-nodo"), biNodoSpan: mide(".bi-nodo span"), biKpi: mide(".bi-kpi"),
  };
}`;

const browser = await chromium.launch();
const resultado = {};
for (const tema of ["claro", "oscuro"]) {
  for (const [w, h] of [[1280, 900], [390, 844]]) {
    const ctx = await browser.newContext({ viewport: { width: w, height: h }, locale: "es-ES", serviceWorkers: "block" });
    const page = await ctx.newPage();
    const clave = `${tema}-${w}`;
    resultado[clave] = {};
    const abrir = async (vista, ruta, scrollSel) => {
      await page.goto(base("index.html") + ruta, { waitUntil: "load" });
      await page.evaluate((t) => { document.documentElement.dataset.tema = t; }, tema);
      await page.waitForTimeout(900);
      if (scrollSel) await page.evaluate((s) => { const el = document.querySelector(s); if (el) el.scrollIntoView({ block: "center" }); }, scrollSel).catch(() => {});
      await page.waitForTimeout(250);
      resultado[clave][vista] = await page.evaluate(`(${EXTRACTO})()`);
      await page.screenshot({ path: join(outDir, `${etiqueta}-${vista}-${tema}-${w}x${h}.png`) });
    };
    await abrir("portada", "#/", ".portada-pasos");
    await abrir("proyectos", "#/proyectos", ".proyectos-colecciones");
    await abrir("p20", "#/proyectos/P20", ".bi-diagrama");
    // foco: navegar por hash dentro de la SPA ya cargada
    await page.goto(base("index.html") + "#/", { waitUntil: "load" });
    await page.evaluate((t) => { document.documentElement.dataset.tema = t; }, tema);
    await page.waitForTimeout(700);
    await page.evaluate(() => { location.hash = "#/proyectos"; });
    await page.waitForTimeout(900);
    resultado[clave].focoTrasRuta = await page.evaluate(`(${EXTRACTO})()`);
    // caso autonomo
    const ctx2 = await browser.newContext({ viewport: { width: w, height: h }, locale: "es-ES" });
    const p2 = await ctx2.newPage();
    await p2.goto(baseRaiz(casoHtml), { waitUntil: "load" });
    await p2.waitForTimeout(400);
    resultado[clave].casoTitulo = await p2.title();
    await p2.screenshot({ path: join(outDir, `${etiqueta}-caso-${tema}-${w}x${h}.png`) });
    await ctx2.close();
    await ctx.close();
    console.log("ok", clave);
  }
}
await browser.close();
writeFileSync(join(outDir, "contrastes.json"), JSON.stringify(resultado, null, 2) + "\n", "utf8");
console.log("guardado en", outDir);
