/* Mide los criterios del BRIEF-COMUN, prueba la interaccion y guarda las 4 capturas
   de la maqueta 06-temario. Uso: node medir-y-capturas.cjs */
const fs = require('fs');
const path = require('path');
const { chromium } = require('F:/Proyectos/ProyectoServidor/aprender/node_modules/playwright');

const RAIZ = 'F:/Proyectos/data-school/INFORMES/2026-12-14/MAQUETAS';
const HTML = path.join(RAIZ, '06-temario.html');
const URL = 'file:///' + HTML.split(path.sep).join('/');
const CAPTURAS = path.join(RAIZ, 'capturas');

function buscarChrome() {
  const base = path.join(process.env.LOCALAPPDATA, 'ms-playwright');
  const candidatos = [];
  if (fs.existsSync(base)) {
    for (const d of fs.readdirSync(base)) {
      if (!d.startsWith('chromium-') || d.includes('headless')) continue;
      for (const rel of ['chrome-win/chrome.exe', 'chrome-win/headless_shell.exe']) {
        const p = path.join(base, d, rel);
        if (fs.existsSync(p)) candidatos.push(p);
      }
    }
  }
  candidatos.sort();
  return candidatos[candidatos.length - 1] || undefined;
}

function luminancia(rgb) {
  const c = rgb.map(v => { v /= 255; return v <= 0.03928 ? v / 12.92 : Math.pow((v + 0.055) / 1.055, 2.4); });
  return 0.2126 * c[0] + 0.7152 * c[1] + 0.0722 * c[2];
}
function contraste(a, b) {
  const [l1, l2] = [luminancia(a), luminancia(b)].sort((x, y) => y - x);
  return (l1 + 0.05) / (l2 + 0.05);
}
function parseRGB(s) {
  const m = s.match(/[\d.]+/g).map(Number);
  return m.slice(0, 3);
}

async function medirLayout(page, etiqueta) {
  return page.evaluate(() => {
    const de = document.documentElement;
    const cab = document.querySelector('.cabecera');
    const navA = document.querySelector('.nav-principal a');
    const principal = document.getElementById('principal');
    principal.focus();
    const mainCs = getComputedStyle(principal);
    const texto = document.body.innerText;
    // texto de interfaz: excluye la lista de conceptos (contenido real del repo)
    const interfaz = ['.cabecera', '.migas', '.recorrido', '.filtros', '.resultado-conteo',
      '.progreso', '.nota', 'footer.pie', '.barra-movil', '#lede']
      .map(s => (document.querySelector(s) || {}).innerText || '').join('\n');
    let cajasBlancas = 0;
    document.querySelectorAll('body *').forEach(el => {
      const cs = getComputedStyle(el);
      if (cs.backgroundColor === 'rgb(255, 255, 255)' && el.getClientRects().length) cajasBlancas++;
    });
    const barra = document.querySelector('.barra-movil');
    const visible = barra && getComputedStyle(barra).display !== 'none';
    const enlacesBarra = visible ? Array.from(document.querySelectorAll('.barra-movil a')).map(a => {
      const b = a.getBoundingClientRect();
      return { texto: a.textContent.trim().replace(/\s+/g, ' '), w: Math.round(b.width), h: Math.round(b.height) };
    }) : [];
    return {
      scrollWidth: de.scrollWidth, innerWidth: window.innerWidth,
      desborde: de.scrollWidth - window.innerWidth,
      cabeceraH: Math.round(cab.getBoundingClientRect().height),
      navFuente: getComputedStyle(navA).fontFamily,
      mainOutline: mainCs.outlineWidth + ' / ' + mainCs.outlineStyle,
      conteos: {
        seccionTotal: (texto.match(/§/g) || []).length,
        doblePuntoTotal: (texto.match(/·/g) || []).length,
        seccionInterfaz: (interfaz.match(/§/g) || []).length,
        doblePuntoInterfaz: (interfaz.match(/·/g) || []).length,
        h1: document.querySelectorAll('h1').length
      },
      barraVisible: visible,
      enlacesBarra: enlacesBarra,
      cajasBlancas
    };
  });
}

async function medirContraste(page, etiqueta) {
  const selectores = [
    ['h1', 'titular h1'], ['.lede', 'parrafo principal'],
    ['.nav-principal a[aria-current="page"]', 'navegacion activa'],
    ['.recorrido-fila .nombre', 'nombre de recorrido'],
    ['.recorrido-fila .cuenta', 'cuenta de recorrido'],
    ['.segmento button', 'boton de filtro'],
    ['.segmento button[aria-pressed="true"]', 'filtro activo'],
    ['.etiqueta-ejemplo', 'etiqueta ejemplo'],
    ['.concepto-titulo', 'titulo de concepto'],
    ['.badge-nivel', 'etiqueta de nivel'],
    ['.badge-salida.s-tronco', 'insignia tronco'],
    ['.badge-salida.s-analista', 'insignia analista'],
    ['.badge-salida.s-de', 'insignia ing. datos'],
    ['.badge-salida.s-ds', 'insignia ciencia datos'],
    ['.badge-salida.s-ia', 'insignia ing. ia'],
    ['.concepto-resumen', 'resumen de concepto'],
    ['.fase-meta', 'meta de fase'],
    ['footer.pie p', 'pie'],
    ['.barra-texto', 'texto suave']
  ];
  const out = [];
  for (const [sel, nombre] of selectores) {
    const c = await page.evaluate((s) => {
      const el = document.querySelector(s);
      if (!el) return null;
      const color = getComputedStyle(el).color;
      let nodo = el, fondo = null;
      while (nodo) {
        const bg = getComputedStyle(nodo).backgroundColor;
        if (bg && bg !== 'rgba(0, 0, 0, 0)' && bg !== 'transparent') { fondo = bg; break; }
        nodo = nodo.parentElement;
      }
      return { color, fondo };
    }, sel);
    if (c && c.fondo) out.push({ nombre, ratio: Math.round(contraste(parseRGB(c.color), parseRGB(c.fondo)) * 100) / 100 });
  }
  const min = out.length ? Math.min(...out.map(o => o.ratio)) : null;
  return { etiqueta, contrastes: out, minimo: min };
}

async function abrirTodasLasFases(page) {
  await page.evaluate(() => {
    document.querySelectorAll('details.fase').forEach(d => {
      if (!d.open) { d.open = true; d.dispatchEvent(new Event('toggle')); }
    });
  });
  await page.waitForTimeout(120);
}

(async () => {
  const exe = buscarChrome();
  console.log('Chromium:', exe || '(el de Playwright por defecto)');
  const browser = await chromium.launch(exe ? { executablePath: exe } : {});
  const resultados = {};

  const configs = [
    { ancho: 1280, alto: 900, tema: 'claro', etiqueta: '1280-claro' },
    { ancho: 1280, alto: 900, tema: 'oscuro', etiqueta: '1280-oscuro' },
    { ancho: 390, alto: 844, tema: 'claro', etiqueta: '390-claro' },
    { ancho: 390, alto: 844, tema: 'oscuro', etiqueta: '390-oscuro' }
  ];

  for (const cfg of configs) {
    const ctx = await browser.newContext({
      viewport: { width: cfg.ancho, height: cfg.alto },
      colorScheme: cfg.tema === 'oscuro' ? 'dark' : 'light'
    });
    const page = await ctx.newPage();
    await page.goto(URL, { waitUntil: 'load' });
    await page.evaluate((t) => {
      if (t === 'oscuro') document.documentElement.setAttribute('data-tema', 'oscuro');
      else document.documentElement.removeAttribute('data-tema');
    }, cfg.tema);
    // activa el progreso de ejemplo para que la captura enseñe el estado
    await page.click('#ejemplo-con');
    await page.waitForTimeout(250);
    resultados[cfg.etiqueta] = await medirLayout(page, cfg.etiqueta);
    console.log('\n### ' + cfg.etiqueta);
    console.log(JSON.stringify(resultados[cfg.etiqueta], null, 1));
    const destino = path.join(CAPTURAS, '06-temario-' + cfg.etiqueta + '.png');
    await page.setViewportSize({ width: cfg.ancho, height: 2000 });
    await page.waitForTimeout(200);
    await page.evaluate(() => { document.documentElement.style.scrollBehavior = 'auto'; document.activeElement && document.activeElement.blur(); window.scrollTo(0, 0); document.documentElement.scrollTop = 0; document.body.scrollTop = 0; });
    await page.waitForTimeout(300);
    console.log('scrollY', await page.evaluate(() => window.scrollY));
    await page.screenshot({ path: destino });
    console.log('Captura:', destino, fs.statSync(destino).size, 'bytes');
    await ctx.close();
  }

  // Contraste: dos contextos con todas las fases abiertas (para medir las insignias de salida)
  for (const tema of ['claro', 'oscuro']) {
    const ctx = await browser.newContext({
      viewport: { width: 1280, height: 900 },
      colorScheme: tema === 'oscuro' ? 'dark' : 'light'
    });
    const page = await ctx.newPage();
    await page.goto(URL, { waitUntil: 'load' });
    await page.evaluate((t) => {
      if (t === 'oscuro') document.documentElement.setAttribute('data-tema', 'oscuro');
      else document.documentElement.removeAttribute('data-tema');
    }, tema);
    await abrirTodasLasFases(page);
    const r = await medirContraste(page, 'contraste-' + tema);
    console.log('\n### ' + r.etiqueta + ' minimo=' + r.minimo);
    r.contrastes.forEach(c => console.log('  ' + c.nombre + ': ' + c.ratio));
    resultados['contraste-' + tema] = r;
    await ctx.close();
  }

  // Interaccion a 1280 en claro
  console.log('\n### Interaccion');
  const ctx = await browser.newContext({ viewport: { width: 1280, height: 900 } });
  const page = await ctx.newPage();
  const chequeos = [];
  const ok = (nombre, cond) => chequeos.push((cond ? 'OK  ' : 'FALLO ') + nombre);
  await page.goto(URL, { waitUntil: 'load' });

  let txt = await page.textContent('.fase[data-fase="0"] .fase-meta');
  ok('fase 0 abierta con 14 conceptos', txt.includes('14 conceptos'));

  // filtro de nivel
  await page.click('button[data-nivel="intermedio"]');
  txt = await page.textContent('#resultado-conteo');
  ok('filtro intermedio: 185 conceptos', txt.includes('185 de 464'));

  // alcance solo recorrido
  await page.click('button[data-nivel="todos"]');
  await page.click('button[data-recorrido="solo"]');
  txt = await page.textContent('#resultado-conteo');
  ok('solo recorrido: 46 conceptos', txt.includes('46 de 464'));

  // progreso de ejemplo
  await page.click('button[data-recorrido="todo"]');
  await page.click('#ejemplo-con');
  const val = await page.getAttribute('#barra-global', 'aria-valuenow');
  const progTxt = await page.textContent('.progreso');
  ok('progreso ejemplo: barra > 0 y rotulo', parseInt(val, 10) === 31 && progTxt.includes('Datos de ejemplo'));

  // abrir una fase con salidas y marcar un concepto
  await page.evaluate(() => {
    const d = document.querySelector('.fase[data-fase="3"]');
    d.open = true; d.dispatchEvent(new Event('toggle'));
  });
  await page.waitForTimeout(120);
  const hayInsignias = await page.$$eval('.fase[data-fase="3"] .badge-salida', els => els.length);
  ok('fase 3 muestra insignias de salida', hayInsignias > 0);

  const antes = await page.getAttribute('#barra-global', 'aria-valuenow');
  await page.check('.fase[data-fase="3"] .marcar input');
  const despues = await page.getAttribute('#barra-global', 'aria-valuenow');
  ok('marcar concepto sube la barra', parseInt(despues, 10) === parseInt(antes, 10) + 1);

  // tema
  await page.click('#btnTema');
  const tema = await page.getAttribute('html', 'data-tema');
  ok('tema alterna a oscuro', tema === 'oscuro');

  console.log(chequeos.join('\n'));
  const fallos = chequeos.filter(c => c.startsWith('FALLO')).length;
  console.log('FALLOS:', fallos);
  await ctx.close();
  await browser.close();

  const tam = fs.statSync(HTML).size;
  console.log('\nTamano HTML bytes:', tam);
  const mins = Object.values(resultados).filter(r => r.minimo != null).map(r => r.minimo);
  console.log('Contraste minimo global:', mins.length ? Math.min(...mins) : 'n/a');
  process.exitCode = fallos > 0 ? 2 : 0;
})().catch(e => { console.error(e); process.exit(1); });
