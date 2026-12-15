// Medicion y capturas de 08-casos.html con Playwright (sin red: file://)
const { chromium } = require('F:/Proyectos/ProyectoServidor/aprender/node_modules/playwright');
const fs = require('fs');
const path = require('path');

const MAQ = 'F:/Proyectos/data-school/INFORMES/2026-12-14/MAQUETAS';
const URL_HTML = 'file:///' + MAQ + '/08-casos.html';
const CAPT = path.join(MAQ, 'capturas');
const HERR = path.join(MAQ, 'herramientas', '08-casos');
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
  const resultados = { configs: {}, interacciones: {}, erroresConsola: [], tamanioHTML: fs.statSync(path.join(MAQ, '08-casos.html')).size };

  const configs = [
    { nombre: '1280-claro', ancho: 1280, tema: null },
    { nombre: '1280-oscuro', ancho: 1280, tema: 'oscuro' },
    { nombre: '390-claro', ancho: 390, tema: null },
    { nombre: '390-oscuro', ancho: 390, tema: 'oscuro' },
  ];

  for (const cfg of configs) {
    const ctx = await browser.newContext({ viewport: { width: cfg.ancho, height: 2000 } });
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
        scrollWidth: de.scrollWidth, innerWidth: window.innerWidth,
        desbordeInner: de.scrollWidth - window.innerWidth,
        cabeceraH: Math.round(cab.height), cabeceraUnaLinea: new Set(navY).size <= 1,
        navFont: navLinks.length ? getComputedStyle(navLinks[0]).fontFamily : '',
        navTextos: navLinks.map((a) => a.innerText.trim()),
        mainOutline: estPrin.outlineStyle + ' / ' + estPrin.outlineWidth,
        btnFocusShadow: estBtn.boxShadow,
        barraLinks,
        blancosFijos: blancos,
        seccionCompleto: (textoCompleto.match(/§/g) || []).length,
        seccionUI: (textoUI.match(/§/g) || []).length,
        lineasPuntosCompleto: textoCompleto.split('\n').filter((l) => (l.match(/·/g) || []).length >= 2).length,
        lineasPuntosUI: textoUI.split('\n').filter((l) => (l.match(/·/g) || []).length >= 2).length,
        altoPagina: de.scrollHeight,
        altoContenido: document.body.offsetHeight,
        nTarjetas: document.querySelectorAll('.caso').length,
        nEnlaces: document.querySelectorAll('.caso-enlace').length,
      };
    });

    const muestras = [
      ['texto body', 'body'],
      ['nav enlace', '.nav-principal a'],
      ['lead', '.lead'],
      ['tag caso', '.caso-tag'],
      ['titulo caso', '.caso h2'],
      ['valor caso', '.caso-cifra .valor'],
      ['unidad caso', '.caso-cifra .unidad'],
      ['fuente caso', '.caso-fuente'],
      ['enlace caso', '.caso-enlace'],
      ['pie', '.site-footer'],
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

    // Captura: scroll 0 y scroll-behavior auto. Escritorio adaptativo; movil pagina completa.
    await page.evaluate(() => { document.documentElement.style.scrollBehavior = 'auto'; window.scrollTo(0, 0); });
    await page.waitForTimeout(250);
    if (cfg.ancho < 1000) {
      await page.setViewportSize({ width: cfg.ancho, height: 844 });
      await page.screenshot({ path: path.join(CAPT, `08-casos-${cfg.nombre}.png`), fullPage: true });
      m.capturaAlto = 'fullPage';
    } else {
      const altoCorte = Math.min(2000, Math.max(900, m.altoContenido));
      await page.setViewportSize({ width: cfg.ancho, height: altoCorte });
      await page.screenshot({ path: path.join(CAPT, `08-casos-${cfg.nombre}.png`) });
      m.capturaAlto = altoCorte;
    }
    await ctx.close();
    console.log('hecha', cfg.nombre, 'desborde', m.desbordeInner, 'minContraste', m.minContraste, 'alto', m.altoPagina, 'captura', m.capturaAlto);
  }

  // Interacciones a 1280 claro
  {
    const ctx = await browser.newContext({ viewport: { width: 1280, height: 900 } });
    const page = await ctx.newPage();
    await page.goto(URL_HTML, { waitUntil: 'load' });
    const inter = {};
    inter.tarjetas = await page.$$eval('.caso', (els) => els.length);
    inter.enlaces = await page.$$eval('.caso-enlace', (els) => els.map((a) => a.getAttribute('href')));
    inter.titulos = await page.$$eval('.caso h2', (els) => els.map((h) => h.textContent));
    inter.dataTemaInicial = await page.evaluate(() => document.documentElement.getAttribute('data-tema'));
    inter.fondoClaro = await page.evaluate(() => getComputedStyle(document.body).backgroundColor);
    await page.click('#btn-tema');
    inter.dataTemaTrasPulso = await page.evaluate(() => document.documentElement.getAttribute('data-tema'));
    inter.fondoOscuro = await page.evaluate(() => getComputedStyle(document.body).backgroundColor);
    inter.ariaPressed = await page.getAttribute('#btn-tema', 'aria-pressed');
    inter.ariaLabels = await page.$$eval('.caso-enlace', (els) => els.map((a) => a.getAttribute('aria-label')));
    inter.titulosEnlazados = await page.$$eval('.caso h2 a', (els) => els.map((a) => a.getAttribute('href')));
    inter.verificacion = await page.$eval('#verificacion', (e) => e.innerText.includes('Cómo se verifica'));
    inter.verificacionArchivos = await page.$$eval('#verificacion code', (els) => els.length);
    inter.undercutValor = await page.evaluate(() => {
      const cards = [...document.querySelectorAll('.caso')];
      const c = cards.find((x) => x.querySelector('h2') && x.querySelector('h2').textContent === 'La ventana de undercut');
      const v = c && c.querySelector('.caso-cifra .valor');
      return v ? v.textContent : null;
    });
    inter.noDisponible = await page.$$eval('.caso-aviso', (els) => els.length);
    inter.migas = await page.$eval('.migas', (e) => e.innerText.trim());
    resultados.interacciones = inter;
    await ctx.close();
  }

  await browser.close();
  const rutaOut = path.join(HERR, 'mediciones.json');
  fs.writeFileSync(rutaOut, JSON.stringify(resultados, null, 2), 'utf8');
  console.log(JSON.stringify(resultados, null, 2));
})().catch((e) => { console.error('ERROR', e); process.exit(1); });
