/* Captura las 12 maquetas (4 PNG cada una) y mide el marco común.
   Uso: node capturar-todas.cjs [prefijo]   (p. ej. «06» para una sola)
   Escribe capturas/NN-*-{1280,390}-{claro,oscuro}.png y herramientas/marco/mediciones-marco.json */
const fs = require('fs');
const path = require('path');
const { chromium } = require('F:/Proyectos/ProyectoServidor/aprender/node_modules/playwright');

const RAIZ = 'F:/Proyectos/data-school/INFORMES/2026-12-14/MAQUETAS';
const CAPTURAS = path.join(RAIZ, 'capturas');
const RESUMEN = process.argv.includes('--resumen');
const SOLO = process.argv.find((a, i) => i > 1 && !a.startsWith('--')) || '';
const MAQUETAS = fs.readdirSync(RAIZ).filter(f => /^\d\d-.*\.html$/.test(f) && f.startsWith(SOLO)).sort();

function buscarChrome() {
  const base = path.join(process.env.LOCALAPPDATA, 'ms-playwright');
  const c = [];
  if (fs.existsSync(base)) for (const d of fs.readdirSync(base)) {
    if (!d.startsWith('chromium-') || d.includes('headless')) continue;
    for (const rel of ['chrome-win/chrome.exe', 'chrome-win/headless_shell.exe']) {
      const p = path.join(base, d, rel); if (fs.existsSync(p)) c.push(p);
    }
  }
  c.sort(); return c[c.length - 1];
}

const CONFIGS = [
  { ancho: 1280, alto: 900, tema: 'claro', et: '1280-claro' },
  { ancho: 1280, alto: 900, tema: 'oscuro', et: '1280-oscuro' },
  { ancho: 390, alto: 844, tema: 'claro', et: '390-claro' },
  { ancho: 390, alto: 844, tema: 'oscuro', et: '390-oscuro' }
];

// Se ejecuta dentro de la página.
function medir() {
  const lum = (rgb) => { const c = rgb.map(v => { v /= 255; return v <= 0.03928 ? v / 12.92 : Math.pow((v + 0.055) / 1.055, 2.4); }); return 0.2126 * c[0] + 0.7152 * c[1] + 0.0722 * c[2]; };
  const ratio = (a, b) => { const [x, y] = [lum(a), lum(b)].sort((p, q) => q - p); return (x + 0.05) / (y + 0.05); };
  const rgba = (s) => { const m = s.match(/[\d.]+/g).map(Number); return { c: m.slice(0, 3), a: m.length > 3 ? m[3] : 1 }; };
  const fondoDe = (el) => { let n = el; while (n) { const b = rgba(getComputedStyle(n).backgroundColor); if (b.a > 0.95) return b.c; n = n.parentElement; } return [255, 255, 255]; };
  const de = document.documentElement;
  const cab = document.querySelector('.marco-cabecera');
  const marca = document.querySelector('.marco-marca');
  const barra = document.querySelector('.marco-barra-movil');
  const barraVisible = barra && getComputedStyle(barra).display !== 'none';
  const enlacesBarra = barraVisible ? Array.from(barra.querySelectorAll('a')).map(a => { const b = a.getBoundingClientRect(); return { w: Math.round(b.width), h: Math.round(b.height) }; }) : [];
  // contraste de texto: peor caso entre elementos visibles con texto propio
  let peor = { r: 99, el: '' }; let n = 0;
  document.querySelectorAll('body *').forEach(el => {
    if (!el.getClientRects().length) return;
    const cs = getComputedStyle(el);
    if (cs.visibility === 'hidden' || cs.display === 'none' || parseFloat(cs.opacity) === 0) return;
    const propio = Array.from(el.childNodes).some(x => x.nodeType === 3 && x.textContent.trim().length > 1);
    if (!propio) return;
    const col = rgba(cs.color); if (col.a < 0.95) return;
    const bg = fondoDe(el);
    const r = ratio(col.c, bg); n++;
    if (r < peor.r) peor = { r: Math.round(r * 100) / 100, el: (el.tagName + '.' + (el.className || '')).slice(0, 60) + ' «' + el.textContent.trim().slice(0, 30) + '»' };
  });
  // borde de controles
  let peorB = { r: 99, el: '' };
  document.querySelectorAll('button, input, select, textarea, .marco-boton').forEach(el => {
    if (!el.getClientRects().length) return;
    if (el.type === 'checkbox' || el.type === 'radio' || el.type === 'file' || el.type === 'hidden') return;
    const cs = getComputedStyle(el);
    if (parseFloat(cs.borderTopWidth) < 1) return;
    const col = rgba(cs.borderTopColor); if (col.a < 0.5) return;
    const padre = el.parentElement ? fondoDe(el.parentElement) : [255, 255, 255];
    const r = ratio(col.c, padre);
    if (r < peorB.r) peorB = { r: Math.round(r * 100) / 100, el: (el.tagName + '#' + (el.id || '') + '.' + (el.className || '')).slice(0, 60) };
  });
  let blancas = 0;
  if (de.getAttribute('data-tema') === 'oscuro') document.querySelectorAll('body *').forEach(el => { if (el.getClientRects().length && getComputedStyle(el).backgroundColor === 'rgb(255, 255, 255)') blancas++; });
  const enlacesMuertos = Array.from(document.querySelectorAll('a')).filter(a => { const h = a.getAttribute('href'); return !h || h === '#' || h === ''; }).length;
  const tabs = Array.from(document.querySelectorAll('.marco-nav a')).map(a => a.getAttribute('aria-current') === 'page' ? '*' + a.textContent.trim() : a.textContent.trim());
  return {
    desborde: de.scrollWidth - window.innerWidth,
    cabeceraH: Math.round(cab.getBoundingClientRect().height),
    marcaX: Math.round(marca.getBoundingClientRect().left),
    barraVisible, enlacesBarra,
    contrasteTexto: peor, contrasteBorde: peorB, textosMedidos: n,
    cajasBlancas: blancas, enlacesMuertos, pestanas: tabs.join(' | '),
    titulo: document.title
  };
}

(async () => {
  const exe = buscarChrome();
  const jsonPath = path.join(RAIZ, 'herramientas', 'marco', 'mediciones-marco' + (SOLO ? '-' + SOLO : '') + '.json');
  const browser = RESUMEN ? null : await chromium.launch(exe ? { executablePath: exe } : {});
  let salida = {};
  if (RESUMEN) salida = JSON.parse(fs.readFileSync(jsonPath, 'utf8'));
  for (const f of (RESUMEN ? [] : MAQUETAS)) {
    const nombre = f.replace('.html', '');
    const url = 'file:///' + path.join(RAIZ, f).split(path.sep).join('/');
    salida[nombre] = {};
    for (const cfg of CONFIGS) {
      const ctx = await browser.newContext({ viewport: { width: cfg.ancho, height: cfg.alto }, colorScheme: cfg.tema === 'oscuro' ? 'dark' : 'light' });
      const page = await ctx.newPage();
      const errores = []; const red = [];
      page.on('console', m => { if (m.type() === 'error') errores.push(m.text()); });
      page.on('pageerror', e => errores.push(String(e)));
      page.on('request', r => { if (!/^(file|data|blob|about):/.test(r.url())) red.push(r.url()); });
      await page.goto(url, { waitUntil: 'load' });
      // tema explícito para la captura (el marco ya sigue prefers-color-scheme; se fija igual)
      await page.evaluate((t) => { if (t === 'oscuro') document.documentElement.setAttribute('data-tema', 'oscuro'); else document.documentElement.setAttribute('data-tema', 'claro'); }, cfg.tema);
      await page.waitForTimeout(250);
      await page.evaluate(() => { document.documentElement.style.scrollBehavior = 'auto'; if (document.activeElement && document.activeElement.blur) document.activeElement.blur(); window.scrollTo(0, 0); });
      await page.waitForTimeout(150);
      const m = await page.evaluate(medir);
      m.erroresConsola = errores.length; m.peticionesRed = red.length;
      if (errores.length) m.erroresDetalle = errores.slice(0, 3);
      const alto = Math.min(2000, await page.evaluate(() => document.documentElement.scrollHeight));
      await page.setViewportSize({ width: cfg.ancho, height: Math.max(alto, cfg.alto) });
      await page.evaluate(() => window.scrollTo(0, 0));
      await page.waitForTimeout(150);
      const destino = path.join(CAPTURAS, nombre + '-' + cfg.et + '.png');
      await page.screenshot({ path: destino });
      salida[nombre][cfg.et] = m;
      await ctx.close();
    }
    // prueba de tema: sistema oscuro sin clave → una pulsación pasa a claro; con almacenamiento bloqueado también
    const ctx = await browser.newContext({ viewport: { width: 1280, height: 900 }, colorScheme: 'dark' });
    const page = await ctx.newPage();
    await page.goto(url, { waitUntil: 'load' });
    const antes = await page.evaluate(() => ({ tema: document.documentElement.getAttribute('data-tema'), etiqueta: document.getElementById('marco-tema').getAttribute('aria-label') }));
    await page.click('#marco-tema');
    const despues = await page.evaluate(() => ({ tema: document.documentElement.getAttribute('data-tema'), etiqueta: document.getElementById('marco-tema').getAttribute('aria-label'), fondo: getComputedStyle(document.body).backgroundColor }));
    salida[nombre].tema = { antes, despues, ok: despues.tema !== antes.tema };
    await ctx.close();
    const ctx2 = await browser.newContext({ viewport: { width: 1280, height: 900 }, colorScheme: 'dark' });
    await ctx2.addInitScript(() => { Object.defineProperty(window, 'localStorage', { get() { throw new Error('bloqueado'); } }); });
    const p2 = await ctx2.newPage(); const err2 = [];
    p2.on('pageerror', e => err2.push(String(e)));
    await p2.goto(url, { waitUntil: 'load' });
    const t0 = await p2.evaluate(() => document.documentElement.getAttribute('data-tema'));
    await p2.click('#marco-tema');
    const t1 = await p2.evaluate(() => document.documentElement.getAttribute('data-tema'));
    salida[nombre].temaSinAlmacenamiento = { antes: t0, despues: t1, errores: err2.length, ok: t0 !== t1 && err2.length === 0 };
    await ctx2.close();
    console.log('capturada ' + nombre);
  }
  if (browser) { await browser.close(); fs.writeFileSync(jsonPath, JSON.stringify(salida, null, 1)); }

  // resumen
  let fallos = 0;
  for (const [nombre, d] of Object.entries(salida)) {
    const fl = [];
    for (const cfg of CONFIGS) {
      const m = d[cfg.et];
      if (m.desborde > 0) fl.push(cfg.et + ' desborde ' + m.desborde);
      if (m.cabeceraH < 56 || m.cabeceraH > 64) fl.push(cfg.et + ' cabecera ' + m.cabeceraH);
      if (m.contrasteTexto.r < 4.5) fl.push(cfg.et + ' texto ' + m.contrasteTexto.r + ' ' + m.contrasteTexto.el);
      if (m.contrasteBorde.r < 3 && m.contrasteBorde.r !== 99) fl.push(cfg.et + ' borde ' + m.contrasteBorde.r + ' ' + m.contrasteBorde.el);
      if (m.erroresConsola) fl.push(cfg.et + ' consola ' + m.erroresConsola);
      if (m.peticionesRed) fl.push(cfg.et + ' red ' + m.peticionesRed);
      if (m.cajasBlancas) fl.push(cfg.et + ' blancas ' + m.cajasBlancas);
      if (m.enlacesMuertos) fl.push(cfg.et + ' enlaces muertos ' + m.enlacesMuertos);
      if (cfg.ancho === 390) { if (!m.barraVisible || m.enlacesBarra.length !== 4 || m.enlacesBarra.some(e => e.w < 44 || e.h < 44)) fl.push(cfg.et + ' barra ' + JSON.stringify(m.enlacesBarra)); }
    }
    if (!d.tema.ok) fl.push('tema no cambia'); if (!d.temaSinAlmacenamiento.ok) fl.push('tema sin almacenamiento');
    if (fl.length) fallos++;
    console.log((fl.length ? 'FALLA ' : 'pasa  ') + nombre + (fl.length ? '  ' + fl.join('; ') : '') + '  pestañas: ' + d['1280-claro'].pestanas);
  }
  const xs = Array.from(new Set(Object.values(salida).map(d => d['1280-claro'].marcaX)));
  console.log('x de la marca (1280):', xs.join(', '), xs.length === 1 ? 'IDÉNTICA' : 'DISTINTA');
  console.log('Maquetas con fallos:', fallos, 'de', MAQUETAS.length);
})();
