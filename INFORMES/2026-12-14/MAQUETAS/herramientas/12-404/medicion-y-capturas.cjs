/* Mide los criterios del BRIEF-COMUN, prueba la interacción y guarda las 4 capturas de 12-404.
   Uso: node medicion-y-capturas.cjs */
const fs = require('fs');
const path = require('path');
const { chromium } = require('F:/Proyectos/ProyectoServidor/aprender/node_modules/playwright');

const RAIZ = 'F:/Proyectos/data-school/INFORMES/2026-12-14/MAQUETAS';
const HTML = path.join(RAIZ, '12-404.html');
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
    return {
      scrollWidth: de.scrollWidth, innerWidth: window.innerWidth,
      desborde: de.scrollWidth - window.innerWidth,
      cabeceraH: Math.round(cab.getBoundingClientRect().height),
      navFuente: getComputedStyle(navA).fontFamily,
      mainOutline: mainCs.outlineWidth + ' / ' + mainCs.outlineStyle,
      conteos: {
        seccion: (texto.match(/§/g) || []).length,
        doblePunto: (texto.match(/·/g) || []).length,
        h1: document.querySelectorAll('h1').length
      },
      barraVisible: visible,
      enlacesBarra: visible ? enlacesBarra : [],
      cajasBlancas
    };
  });

  const selectores = [
    ['h1', 'titular h1'],
    ['.mensaje', 'mensaje'],
    ['.mensaje code', 'codigo en mensaje'],
    ['.boton', 'boton'],
    ['.boton-primario', 'boton primario'],
    ['.nav-principal a', 'navegacion'],
    ['.migas', 'migas'],
    ['.variantes h2', 'titulo variantes'],
    ['.variantes .nota', 'nota variantes'],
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
    await page.waitForTimeout(250);
    resultados[cfg.etiqueta] = await medirPagina(page, cfg.etiqueta);
    const destino = path.join(CAPTURAS, '12-404-' + cfg.etiqueta + '.png');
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

  let txt = await page.textContent('#mensaje404');
  ok('ruta desconocida: mensaje inicial', txt.includes('taller-de-carpinteria'));
  let foco = await page.evaluate(() => document.activeElement && document.activeElement.id);
  ok('foco inicial en titulo', foco === 'titulo404');

  await page.click('[data-variante="concepto"]');
  txt = await page.textContent('#mensaje404');
  ok('concepto inexistente: mensaje', txt.includes('telepatia-cuantica'));
  let origen = await page.getAttribute('#acciones404 .boton-primario', 'href');
  ok('concepto: origen a temario', origen === '#/temario');
  foco = await page.evaluate(() => document.activeElement && document.activeElement.id);
  ok('concepto: foco en titulo', foco === 'titulo404');

  await page.click('[data-variante="proyecto"]');
  txt = await page.textContent('#mensaje404');
  ok('proyecto inexistente: mensaje', txt.includes('P99'));
  origen = await page.getAttribute('#acciones404 .boton-primario', 'href');
  ok('proyecto: origen a proyectos', origen === '#/proyectos');

  await page.click('[data-variante="paquete"]');
  txt = await page.textContent('#mensaje404');
  ok('paquete ausente: mensaje', txt.includes('P66-codigo.zip'));
  ok('paquete: tiene reintentar', (await page.textContent('#acciones404')).includes('Reintentar descarga'));

  await page.click('[data-variante="fallo"]');
  txt = await page.textContent('#mensaje404');
  ok('fallo de carga: mensaje', txt.includes('No se pudo cargar'));
  await page.click('#btnReintentar404');
  txt = await page.textContent('#btnReintentar404');
  ok('fallo: reintentando', txt.includes('Reintentando'));
  await page.waitForTimeout(900);
  txt = await page.textContent('#retro404');
  ok('fallo: recuperado', txt.includes('Recuperado'));

  // Buscar e Inicio presentes
  const accionesTxt = await page.textContent('#acciones404');
  ok('acciones: Buscar', accionesTxt.includes('Buscar'));
  ok('acciones: Inicio', accionesTxt.includes('Inicio'));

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
