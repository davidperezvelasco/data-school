// Medicion y capturas de 04-proyecto.html con Playwright (sin red: file://)
const { chromium } = require('F:/Proyectos/ProyectoServidor/aprender/node_modules/playwright');
const fs = require('fs');
const path = require('path');

const MAQ = 'F:/Proyectos/data-school/INFORMES/2026-12-14/MAQUETAS';
const URL_HTML = 'file:///' + MAQ + '/04-proyecto.html';
const CAPT = path.join(MAQ, 'capturas');
const HERR = path.join(MAQ, 'herramientas', '04-proyecto');
fs.mkdirSync(CAPT, { recursive: true });

function parseColor(s) {
  const m = s.match(/rgba?\(([^)]+)\)/);
  if (!m) return null;
  const p = m[1].split(',').map((x) => parseFloat(x));
  return { r: p[0], g: p[1], b: p[2], a: p.length > 3 ? p[3] : 1 };
}
function lum({ r, g, b }) {
  const f = (c) => { c /= 255; return c <= 0.03928 ? c / 12.92 : Math.pow((c + 0.055) / 1.055, 2.4); };
  return 0.2126 * f(r) + 0.7152 * f(g) + 0.0722 * f(b);
}
function ratio(c1, c2) {
  const l1 = lum(c1), l2 = lum(c2);
  return (Math.max(l1, l2) + 0.05) / (Math.min(l1, l2) + 0.05);
}

(async () => {
  const browser = await chromium.launch();
  const resultados = { configs: {}, interacciones: {}, erroresConsola: [], tamanioHTML: fs.statSync(path.join(MAQ, '04-proyecto.html')).size };

  const configs = [
    { nombre: '1280-claro', ancho: 1280, altoViewport: 2000, tema: null },
    { nombre: '1280-oscuro', ancho: 1280, altoViewport: 2000, tema: 'oscuro' },
    { nombre: '390-claro', ancho: 390, altoViewport: 2000, tema: null },
    { nombre: '390-oscuro', ancho: 390, altoViewport: 2000, tema: 'oscuro' },
  ];

  for (const cfg of configs) {
    const ctx = await browser.newContext({ viewport: { width: cfg.ancho, height: cfg.altoViewport } });
    const page = await ctx.newPage();
    page.on('console', (msg) => { if (msg.type() === 'error') resultados.erroresConsola.push(cfg.nombre + ': ' + msg.text()); });
    page.on('pageerror', (err) => resultados.erroresConsola.push(cfg.nombre + ': ' + err.message));
    await page.goto(URL_HTML, { waitUntil: 'load' });
    if (cfg.tema) await page.evaluate(() => document.documentElement.setAttribute('data-tema', 'oscuro'));
    await page.waitForTimeout(350);

    const m = await page.evaluate(() => {
      const de = document.documentElement;
      const cab = document.querySelector('.site-header').getBoundingClientRect();
      const navLinks = [...document.querySelectorAll('.nav-principal a')];
      const navY = navLinks.map((a) => Math.round(a.getBoundingClientRect().top));
      const principal = document.getElementById('principal');
      principal.focus();
      const estPrin = getComputedStyle(principal);
      const btn = document.getElementById('btn-tema');
      btn.focus();
      const estBtn = getComputedStyle(btn);
      const barra = document.querySelector('.barra-movil');
      const barraLinks = [...barra.querySelectorAll('a')].map((a) => {
        const r = a.getBoundingClientRect();
        return { texto: a.innerText.trim(), w: Math.round(r.width), h: Math.round(r.height), visible: r.height > 0 };
      });
      let blancos = 0;
      document.querySelectorAll('body *').forEach((el) => {
        const bg = getComputedStyle(el).backgroundColor;
        if (bg === 'rgb(255, 255, 255)') blancos++;
      });
      const textoCompleto = document.body.innerText;
      // texto de interfaz: nodos fuera de pre/code/script
      const walker = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT, {
        acceptNode(n) {
          let p = n.parentElement;
          while (p) { if (p.tagName === 'PRE' || p.tagName === 'CODE' || p.tagName === 'SCRIPT') return NodeFilter.FILTER_REJECT; p = p.parentElement; }
          return NodeFilter.FILTER_ACCEPT;
        }
      });
      let textoUI = '';
      while (walker.nextNode()) textoUI += walker.currentNode.textContent + '\n';
      return {
        scrollWidth: de.scrollWidth, innerWidth: window.innerWidth, clientWidth: de.clientWidth,
        desbordeInner: de.scrollWidth - window.innerWidth,
        cabeceraH: Math.round(cab.height), cabeceraUnaLinea: new Set(navY).size <= 1,
        navFont: navLinks.length ? getComputedStyle(navLinks[0]).fontFamily : '',
        navTextos: navLinks.map((a) => a.innerText.trim()),
        mainOutline: estPrin.outlineStyle + ' / ' + estPrin.outlineWidth,
        btnFocusShadow: estBtn.boxShadow,
        barraLinks,
        blancosFijos: blancos,
        seccion: (textoCompleto.match(/§/g) || []).length,
        lineasPuntosCompleto: textoCompleto.split('\n').filter((l) => (l.match(/·/g) || []).length >= 2).length,
        lineasPuntosUI: textoUI.split('\n').filter((l) => (l.match(/·/g) || []).length >= 2).length,
        seccionUI: (textoUI.match(/§/g) || []).length,
        altoPagina: de.scrollHeight,
      };
    });

    // Contrastes sobre elementos reales
    const muestras = [
      ['texto body', 'body'],
      ['nav enlace', '.nav-principal a'],
      ['nav actual', '.nav-principal a[aria-current="page"]'],
      ['texto suave', '.suave'],
      ['migas', '.migas'],
      ['boton primario', '.btn-primario'],
      ['boton secundario', '.btn-secundario'],
      ['estado sin empezar', '.estado-btn[data-bloque="1"]'],
      ['marcar hecho', '.marcar-hecho'],
      ['pie', '.site-footer'],
      ['tabla th', 'table.datos thead th'],
      ['kpi etiqueta', '.kpi-etiqueta'],
    ];
    const contrastes = {};
    for (const [nombre, sel] of muestras) {
      const c = await page.evaluate((s) => {
        const el = document.querySelector(s);
        if (!el) return null;
        const cs = getComputedStyle(el);
        let bg = cs.backgroundColor, p = el;
        while ((bg === 'rgba(0, 0, 0, 0)' || bg === 'transparent') && p.parentElement) { p = p.parentElement; bg = getComputedStyle(p).backgroundColor; }
        return { color: cs.color, fondo: bg, fontSize: cs.fontSize, fontWeight: cs.fontWeight };
      }, sel);
      if (c) {
        const cf = parseColor(c.color), cb = parseColor(c.fondo);
        contrastes[nombre] = { ratio: Math.round(ratio(cf, cb) * 100) / 100, color: c.color, fondo: c.fondo, px: c.fontSize, peso: c.fontWeight };
      }
    }
    m.contrastes = contrastes;
    m.minContraste = Math.min(...Object.values(contrastes).map((c) => c.ratio));
    resultados.configs[cfg.nombre] = m;

    await page.evaluate(() => { document.documentElement.style.scrollBehavior = 'auto'; window.scrollTo(0, 0); });
    await page.waitForTimeout(250);
    await page.screenshot({ path: path.join(CAPT, `04-proyecto-${cfg.nombre}.png`) });
    await ctx.close();
    console.log('hecha', cfg.nombre, 'desborde', m.desbordeInner, 'minContraste', m.minContraste);
  }

  // Interacciones a 1280 claro
  {
    const ctx = await browser.newContext({ viewport: { width: 1280, height: 900 } });
    const page = await ctx.newPage();
    let dialogo = null;
    page.on('dialog', async (d) => { dialogo = d.message(); await d.accept(); });
    await page.goto(URL_HTML, { waitUntil: 'load' });
    await page.evaluate(() => { document.documentElement.style.scrollBehavior = 'auto'; });
    const inter = {};
    inter.ctaInicial = await page.innerText('#cta-principal');
    inter.progresoInicial = await page.innerText('#progreso-texto');
    inter.rubricaAbiertaInicial = await page.$eval('#rubrica', (d) => d.open);
    inter.reiniciarOcultoInicial = await page.$eval('#btn-reiniciar', (b) => b.hidden);
    // estado-btn cicla: sin empezar -> en curso -> hecho
    await page.click('.estado-btn[data-bloque="1"]');
    inter.bloque1TrasClic = await page.innerText('.estado-btn[data-bloque="1"]');
    // marcar como hecho y seguir (bloque 1)
    await page.click('.marcar-hecho[data-bloque="1"]');
    await page.waitForTimeout(80);
    inter.bloque1TrasMarcar = await page.innerText('.estado-btn[data-bloque="1"]');
    inter.ctaTrasBloque1 = await page.innerText('#cta-principal');
    inter.progresoTrasBloque1 = await page.innerText('#progreso-texto');
    inter.indiceOpenEscritorio = await page.$eval('#indice', (d) => d.open);
    // marcar del 2 al 8
    for (let n = 2; n <= 8; n++) {
      await page.click('.marcar-hecho[data-bloque="' + n + '"]');
      await page.waitForTimeout(40);
    }
    inter.cta8de8 = await page.innerText('#cta-principal');
    inter.progreso8de8 = await page.innerText('#progreso-texto');
    inter.reiniciarVisible8de8 = await page.$eval('#btn-reiniciar', (b) => !b.hidden);
    inter.ariaBloque1Hecho = await page.$eval('.estado-btn[data-bloque="1"]', (b) => b.getAttribute('aria-label'));
    // reinicio con confirmacion
    await page.click('#btn-reiniciar');
    await page.waitForTimeout(80);
    inter.dialogoReinicio = dialogo;
    inter.ctaTrasReinicio = await page.innerText('#cta-principal');
    inter.progresoTrasReinicio = await page.innerText('#progreso-texto');
    inter.ariaBloque1TrasReinicio = await page.$eval('.estado-btn[data-bloque="1"]', (b) => b.getAttribute('aria-label'));
    // Tema
    await page.click('#btn-tema');
    inter.dataTemaTrasPulso = await page.evaluate(() => document.documentElement.getAttribute('data-tema'));
    inter.fondoOscuro = await page.evaluate(() => getComputedStyle(document.body).backgroundColor);
    // CSV descarga
    const dlPromise = page.waitForEvent('download', { timeout: 8000 });
    await page.click('#btn-csv');
    const dl = await dlPromise;
    const rutaDl = path.join(HERR, 'descarga-medicion.csv');
    await dl.saveAs(rutaDl);
    const contenido = fs.readFileSync(rutaDl, 'utf8');
    inter.csvDescargado = { nombre: dl.suggestedFilename(), lineas: contenido.trim().split('\n').length, bytes: fs.statSync(rutaDl).size };
    resultados.interacciones = inter;
    await ctx.close();
  }

  await browser.close();
  const rutaOut = path.join(HERR, 'mediciones.json');
  fs.writeFileSync(rutaOut, JSON.stringify(resultados, null, 2), 'utf8');
  console.log(JSON.stringify(resultados, null, 2));
})().catch((e) => { console.error('ERROR', e); process.exit(1); });
