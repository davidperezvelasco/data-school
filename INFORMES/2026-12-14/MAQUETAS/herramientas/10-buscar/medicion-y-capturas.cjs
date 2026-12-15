/* Mide los criterios del BRIEF-COMUN, prueba la interacción y guarda las 4 capturas de 10-buscar.
   Uso: node medicion-y-capturas.cjs */
const fs = require('fs');
const path = require('path');
const { chromium } = require('F:/Proyectos/ProyectoServidor/aprender/node_modules/playwright');

const RAIZ = 'F:/Proyectos/data-school/INFORMES/2026-12-14/MAQUETAS';
const HTML = path.join(RAIZ, '10-buscar.html');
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
  const c = rgb.map(v => {
    v /= 255;
    return v <= 0.03928 ? v / 12.92 : Math.pow((v + 0.055) / 1.055, 2.4);
  });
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

async function medirPagina(page, etiqueta) {
  const r = await page.evaluate(() => {
    const de = document.documentElement;
    const cab = document.querySelector('.cabecera');
    const navA = document.querySelector('.nav-principal a');
    const principal = document.getElementById('principal');
    principal.focus();
    const mainCs = getComputedStyle(principal);
    const texto = document.body.innerText;
    const barra = document.querySelector('.barra-movil');
    const enlacesBarra = Array.from(document.querySelectorAll('.barra-movil a')).map(a => {
      const b = a.getBoundingClientRect();
      return { texto: a.textContent.trim().replace(/\s+/g, ' '), w: Math.round(b.width), h: Math.round(b.height) };
    });
    const visible = barra && getComputedStyle(barra).display !== 'none';
    let cajasBlancas = 0;
    document.querySelectorAll('body *').forEach(el => {
      const cs = getComputedStyle(el);
      if (cs.backgroundColor === 'rgb(255, 255, 255)' && el.getClientRects().length) cajasBlancas++;
    });
    const sugerenciaH = (() => {
      const s = document.querySelector('.sugerencia');
      return s ? Math.round(s.getBoundingClientRect().height) : null;
    })();
    return {
      scrollWidth: de.scrollWidth, innerWidth: window.innerWidth,
      desborde: de.scrollWidth - window.innerWidth,
      cabeceraH: Math.round(cab.getBoundingClientRect().height),
      navFuente: getComputedStyle(navA).fontFamily,
      mainOutline: mainCs.outlineWidth + ' / ' + mainCs.outlineStyle,
      mainSombra: mainCs.boxShadow,
      conteos: {
        seccion: (texto.match(/§/g) || []).length,
        doblePunto: (texto.match(/·/g) || []).length,
        h1: document.querySelectorAll('h1').length,
        eyebrow: document.querySelectorAll('[class*="eyebrow"], [class*="upper"]').length
      },
      barraVisible: visible,
      enlacesBarra: visible ? enlacesBarra : [],
      cajasBlancas,
      sugerenciaH
    };
  });

  const selectores = [
    ['h1', 'titular h1'],
    ['.intro', 'texto de introduccion'],
    ['.alcance', 'texto de alcance'],
    ['.meta-resultado strong', 'numero de resultados'],
    ['.resultado-item .titulo', 'titulo de resultado'],
    ['.extracto', 'extracto de resultado'],
    ['.chip', 'chip'],
    ['.grupo-titulo', 'titulo de grupo'],
    ['.nav-principal a', 'navegacion'],
    ['.boton-primario', 'boton primario'],
    ['.sugerencia', 'sugerencia'],
    ['.error-carga .titulo-error', 'titulo de error'],
    ['footer.pie p', 'pie']
  ];
  const contrastes = [];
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
    if (c && c.fondo) contrastes.push({ nombre, ratio: Math.round(contraste(parseRGB(c.color), parseRGB(c.fondo)) * 100) / 100 });
  }
  r.contrastes = contrastes;
  r.contrasteMinimo = contrastes.length ? Math.min(...contrastes.map(c => c.ratio)) : null;
  console.log('\n### ' + etiqueta);
  console.log(JSON.stringify(r, null, 1));
  return r;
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
    // Poblar el estado principal con resultados para que la captura muestre la búsqueda real
    await page.focus('#campoBuscar');
    await page.waitForTimeout(800);
    await page.fill('#campoBuscar', 'sql');
    await page.waitForTimeout(200);
    resultados[cfg.etiqueta] = await medirPagina(page, cfg.etiqueta);
    const destino = path.join(CAPTURAS, '10-buscar-' + cfg.etiqueta + '.png');
    await page.setViewportSize({ width: cfg.ancho, height: 2000 });
    await page.waitForTimeout(200);
    await page.evaluate(() => window.scrollTo(0, 0));
    await page.screenshot({ path: destino });
    console.log('Captura:', destino, fs.statSync(destino).size, 'bytes');
    await ctx.close();
  }

  // Pruebas de interacción a 1280 en claro
  console.log('\n### Interaccion');
  const ctx = await browser.newContext({ viewport: { width: 1280, height: 900 } });
  const page = await ctx.newPage();
  const chequeos = [];
  const ok = (nombre, cond) => chequeos.push((cond ? 'OK  ' : 'FALLO ') + nombre);
  await page.goto(URL, { waitUntil: 'load' });
  await page.waitForTimeout(200);

  let txt = await page.textContent('#zona');
  ok('inicio neutro inicial', txt.includes('Escribe para buscar'));

  await page.fill('#campoBuscar', 'sql');
  await page.waitForTimeout(900);
  txt = await page.textContent('#zona');
  ok('sql: 12 resultados agrupados', txt.includes('12') && txt.includes('Conceptos'));

  await page.fill('#campoBuscar', '  sql  ');
  await page.waitForTimeout(150);
  txt = await page.textContent('#zona');
  ok('sql con espacios: 12 (recorte)', txt.includes('12') && txt.includes('Conceptos'));

  await page.fill('#campoBuscar', 'luz');
  await page.waitForTimeout(150);
  txt = await page.textContent('#zona');
  ok('luz: grupo proyectos', txt.includes('Proyectos'));
  ok('luz: grupo casos', txt.includes('Casos'));
  ok('luz: grupo datos', txt.includes('Datos para practicar'));
  ok('luz: distingue caso real', txt.includes('Caso real'));
  ok('luz: distingue conjunto sintetico', txt.includes('Conjunto sintético'));

  await page.fill('#campoBuscar', 'regresion');
  await page.waitForTimeout(150);
  txt = await page.textContent('#zona');
  ok('regresion: total 12', txt.includes('12'));
  const marks = await page.$$eval('#zona .resultado-item .titulo mark', els => els.map(e => e.textContent));
  ok('regresion: resalta con tilde (Regresión)', marks.some(m => m === 'Regresión'));

  await page.fill('#campoBuscar', 'pyspark');
  await page.waitForTimeout(150);
  txt = await page.textContent('#zona');
  ok('pyspark: vacio', txt.includes('Ningún resultado coincide'));
  const sugH = await page.evaluate(() => {
    const s = document.querySelector('.sugerencia');
    return s ? Math.round(s.getBoundingClientRect().height) : 0;
  });
  ok('sugerencia: >= 44px', sugH >= 44);

  await page.fill('#campoBuscar', '');
  await page.waitForTimeout(100);
  txt = await page.textContent('#zona');
  ok('borrar: vuelve al inicio', txt.includes('Escribe para buscar'));

  await page.fill('#campoBuscar', 'sql');
  await page.waitForTimeout(150);
  await page.click('#btnProbarFallo');
  txt = await page.textContent('#zona');
  ok('fallo: mensaje de error', txt.includes('No se pudo cargar el índice'));
  ok('fallo: consulta conservada', txt.includes('«sql»'));
  await page.click('#btnReintentar');
  await page.waitForTimeout(900);
  txt = await page.textContent('#zona');
  ok('reintentar: recupera 12', txt.includes('12') && txt.includes('Conceptos'));

  // Ver más en el estado sql (12 conceptos > 5)
  await page.fill('#campoBuscar', 'sql');
  await page.waitForTimeout(150);
  txt = await page.textContent('#zona');
  ok('sql: Ver más presente', txt.includes('Ver más'));

  const revision = await page.textContent('#revision-resultados');
  ok('revision: con resultados sql 12', revision.includes('12'));
  const revisionSin = await page.textContent('#revision-sin');
  ok('revision: sin resultados pyspark', revisionSin.includes('Ningún resultado coincide'));

  await page.click('#btnTema');
  const tema = await page.getAttribute('html', 'data-tema');
  ok('tema: alterna a oscuro', tema === 'oscuro');

  console.log(chequeos.join('\n'));
  const fallos = chequeos.filter(c => c.startsWith('FALLO')).length;
  console.log('FALLOS:', fallos);
  await ctx.close();
  await browser.close();

  const tam = fs.statSync(HTML).size;
  console.log('\nTamano HTML bytes:', tam);
  const minContraste = Math.min(...Object.values(resultados).map(r => r.contrasteMinimo));
  console.log('Contraste minimo global:', minContraste);
  process.exitCode = fallos > 0 ? 2 : 0;
})().catch(e => { console.error(e); process.exit(1); });
