// Medicion y capturas de 09-datasets.html con Playwright (sin red: file://)
const { chromium } = require('F:/Proyectos/ProyectoServidor/aprender/node_modules/playwright');
const fs = require('fs');
const path = require('path');

const MAQ = 'F:/Proyectos/data-school/INFORMES/2026-12-14/MAQUETAS';
const URL_HTML = 'file:///' + MAQ + '/09-datasets.html';
const CAPT = path.join(MAQ, 'capturas');
const HERR = path.join(MAQ, 'herramientas', '09-datasets');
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
  const resultados = { configs: {}, interacciones: {}, erroresConsola: [], tamanioHTML: fs.statSync(path.join(MAQ, '09-datasets.html')).size };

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
      const walker = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT, {
        acceptNode(n) {
          let p = n.parentElement;
          while (p) { if (p.tagName === 'PRE' || p.tagName === 'CODE' || p.tagName === 'SCRIPT') return NodeFilter.FILTER_REJECT; p = p.parentElement; }
          return NodeFilter.FILTER_ACCEPT;
        }
      });
      let textoUI = '';
      while (walker.nextNode()) textoUI += walker.currentNode.textContent + '\n';
      const tablaScroll = document.querySelector('.tabla-scroll');
      const tarjetas = document.querySelector('.tarjetas-datos');
      const filasTabla = document.querySelectorAll('table.datos tbody tr[data-dataset]').length;
      const numTarjetas = document.querySelectorAll('.tarjetas-datos li[data-dataset]').length;
      const primerRotulo = document.querySelector('.tarjeta-dato .campo dt');
      return {
        scrollWidth: de.scrollWidth, innerWidth: window.innerWidth, clientWidth: de.clientWidth,
        desbordeInner: de.scrollWidth - window.innerWidth,
        cabeceraH: Math.round(cab.height), cabeceraUnaLinea: new Set(navY).size <= 1,
        navFont: navLinks.length ? getComputedStyle(navLinks[0]).fontFamily : '',
        navTextos: navLinks.map((a) => a.innerText.trim()),
        navActuales: [...document.querySelectorAll('.nav-principal a[aria-current="page"]')].map((a) => a.innerText.trim()),
        mainOutline: estPrin.outlineStyle + ' / ' + estPrin.outlineWidth,
        btnFocusShadow: estBtn.boxShadow,
        barraLinks,
        blancosFijos: blancos,
        seccion: (textoCompleto.match(/§/g) || []).length,
        lineasPuntosCompleto: textoCompleto.split('\n').filter((l) => (l.match(/·/g) || []).length >= 2).length,
        lineasPuntosUI: textoUI.split('\n').filter((l) => (l.match(/·/g) || []).length >= 2).length,
        seccionUI: (textoUI.match(/§/g) || []).length,
        tablaVisible: tablaScroll ? getComputedStyle(tablaScroll).display !== 'none' : null,
        tarjetasVisible: tarjetas ? getComputedStyle(tarjetas).display !== 'none' : null,
        filasTabla, numTarjetas,
        primerRotulo: primerRotulo ? primerRotulo.textContent.trim() : null,
        altoPagina: de.scrollHeight,
      };
    });

    const muestras = [
      ['texto body', 'body'],
      ['nav enlace', '.nav-principal a'],
      ['texto suave', '.suave'],
      ['migas', '.migas'],
      ['intro', '.intro'],
      ['kpi valor', '.kpi-valor'],
      ['kpi etiqueta', '.kpi-etiqueta'],
      ['tabla th', 'table.datos thead th'],
      ['tabla celda', 'table.datos tbody td'],
      ['tabla hash', 'td.hash'],
      ['tarjeta dt', '.tarjeta-dato .campo dt'],
      ['busqueda borde', '#busqueda'],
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
        return { color: cs.color, fondo: bg, fontSize: cs.fontSize, fontWeight: cs.fontWeight, borderColor: cs.borderColor };
      }, sel);
      if (c) {
        const cf = parseColor(c.color), cb = parseColor(c.fondo);
        const cborde = parseColor(c.borderColor);
        contrastes[nombre] = {
          ratioTexto: cf && cb ? Math.round(ratio(cf, cb) * 100) / 100 : null,
          ratioBorde: cborde && cb ? Math.round(ratio(cborde, cb) * 100) / 100 : null,
          color: c.color, fondo: c.fondo, borde: c.borderColor, px: c.fontSize, peso: c.fontWeight,
        };
      }
    }
    m.contrastes = contrastes;
    const ratiosTexto = Object.values(contrastes).map((c) => c.ratioTexto).filter((x) => x != null);
    m.minContrasteTexto = ratiosTexto.length ? Math.min(...ratiosTexto) : null;
    resultados.configs[cfg.nombre] = m;

    await page.evaluate(() => window.scrollTo(0, 0));
    await page.waitForTimeout(250);
    await page.screenshot({ path: path.join(CAPT, `09-datasets-${cfg.nombre}.png`) });
    await ctx.close();
    console.log('hecha', cfg.nombre, 'desborde', m.desbordeInner, 'minContrasteTexto', m.minContrasteTexto, 'tabla', m.tablaVisible, 'tarjetas', m.tarjetasVisible);
  }

  // Interacciones a 1280 claro
  {
    const ctx = await browser.newContext({ viewport: { width: 1280, height: 900 } });
    const page = await ctx.newPage();
    await page.goto(URL_HTML, { waitUntil: 'load' });
    const inter = {};
    inter.cuentaInicial = await page.innerText('#cuenta');
    inter.tablaVisible1280 = await page.$eval('.tabla-scroll', (e) => getComputedStyle(e).display !== 'none');
    inter.tarjetasOcultas1280 = await page.$eval('.tarjetas-datos', (e) => getComputedStyle(e).display === 'none');
    // Tema
    await page.click('#btn-tema');
    inter.dataTemaTrasPulso = await page.evaluate(() => document.documentElement.getAttribute('data-tema'));
    inter.fondoOscuro = await page.evaluate(() => getComputedStyle(document.body).backgroundColor);
    // Busqueda: filtrar por "fraude" debe dejar 1
    await page.fill('#busqueda', 'fraude');
    await page.waitForTimeout(200);
    inter.cuentaTrasFiltrarFraude = await page.innerText('#cuenta');
    inter.visiblesTrasFraude = await page.evaluate(() => [...document.querySelectorAll('table.datos tbody tr[data-dataset]')].filter((e) => e.style.display !== 'none').length);
    await page.fill('#busqueda', '');
    await page.waitForTimeout(200);
    inter.cuentaTrasLimpiar = await page.innerText('#cuenta');
    // Filtro sin resultados
    await page.fill('#busqueda', 'zzzzzz');
    await page.waitForTimeout(200);
    inter.vacioVisible = await page.$eval('#vacio', (e) => !e.hidden);
    await page.fill('#busqueda', '');
    resultados.interacciones = inter;
    await ctx.close();
  }

  // Movil 390: tabla -> tarjetas
  {
    const ctx = await browser.newContext({ viewport: { width: 390, height: 844 } });
    const page = await ctx.newPage();
    await page.goto(URL_HTML, { waitUntil: 'load' });
    const movil = {};
    movil.tablaOculta390 = await page.$eval('.tabla-scroll', (e) => getComputedStyle(e).display === 'none');
    movil.tarjetasVisibles390 = await page.$eval('.tarjetas-datos', (e) => getComputedStyle(e).display !== 'none');
    movil.numTarjetas390 = await page.evaluate(() => document.querySelectorAll('.tarjetas-datos li').length);
    movil.rotulos390 = await page.evaluate(() => [...document.querySelectorAll('.tarjeta-dato .campo dt')].slice(0, 5).map((d) => d.textContent.trim()));
    movil.desborde390 = await page.evaluate(() => document.documentElement.scrollWidth - window.innerWidth);
    movil.barraVisible390 = await page.$eval('.barra-movil', (e) => getComputedStyle(e).display !== 'none');
    movil.barraLinks390 = await page.evaluate(() => [...document.querySelectorAll('.barra-movil a')].map((a) => { const r = a.getBoundingClientRect(); return { texto: a.innerText.trim(), w: Math.round(r.width), h: Math.round(r.height) }; }));
    resultados.movil = movil;
    await ctx.close();
  }

  await browser.close();
  const rutaOut = path.join(HERR, 'mediciones.json');
  fs.writeFileSync(rutaOut, JSON.stringify(resultados, null, 2), 'utf8');
  console.log(JSON.stringify(resultados, null, 2));
})().catch((e) => { console.error('ERROR', e); process.exit(1); });
