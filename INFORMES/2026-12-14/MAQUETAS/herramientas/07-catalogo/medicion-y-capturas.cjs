/* Mide los criterios del BRIEF-COMUN, prueba la interacción y guarda las 4 capturas
   de la lista filtrable del Temario (07-catalogo). Uso: node medicion-y-capturas.cjs */
const fs = require('fs');
const path = require('path');
const { chromium } = require('F:/Proyectos/ProyectoServidor/aprender/node_modules/playwright');

const RAIZ = 'F:/Proyectos/data-school/INFORMES/2026-12-14/MAQUETAS';
const HTML = path.join(RAIZ, '07-catalogo.html');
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
    const tarjetas = document.querySelectorAll('.tarjeta').length;
    return {
      scrollWidth: de.scrollWidth, innerWidth: window.innerWidth,
      desborde: de.scrollWidth - window.innerWidth,
      cabeceraH: Math.round(cab.getBoundingClientRect().height),
      navFuente: getComputedStyle(navA).fontFamily,
      mainOutline: mainCs.outlineWidth + ' / ' + mainCs.outlineStyle,
      mainSombra: mainCs.boxShadow,
      conteos: {
        seccion: (texto.match(/§/g) || []).length,
        puntoMedio: (texto.match(/·/g) || []).length,
        h1: document.querySelectorAll('h1').length
      },
      totalConceptos: (document.getElementById('totalConceptos') || {}).textContent,
      tarjetasPrimeraPagina: tarjetas,
      barraVisible: visible,
      enlacesBarra: visible ? enlacesBarra : [],
      cajasBlancas
    };
  });

  const selectores = [
    ['.encabezado-pagina h1', 'titular h1'],
    ['.encabezado-pagina .lead', 'texto intro'],
    ['.tarjeta h3 a', 'titulo de tarjeta'],
    ['.tarjeta .resumen', 'resumen de tarjeta'],
    ['.tarjeta .fase', 'etiqueta de fase'],
    ['.chip-nivel', 'chip de nivel'],
    ['.chip-salida', 'chip de salida'],
    ['.chips-filtro label', 'chip de filtro'],
    ['.chips-filtro input:checked + label', 'chip de filtro activo'],
    ['.paginacion button', 'boton de paginacion'],
    ['.paginacion .info-pagina', 'texto de paginacion'],
    ['.resumen-resultados h2', 'encabezado de resultados'],
    ['.resumen-resultados p', 'contador de resultados'],
    ['.migas', 'migas de pan'],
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
    await page.waitForTimeout(300);
    await page.evaluate((t) => {
      if (t === 'oscuro') document.documentElement.setAttribute('data-tema', 'oscuro');
      else document.documentElement.removeAttribute('data-tema');
    }, cfg.tema);
    await page.waitForTimeout(200);
    resultados[cfg.etiqueta] = await medirPagina(page, cfg.etiqueta);
    const destino = path.join(CAPTURAS, '07-catalogo-' + cfg.etiqueta + '.png');
    await page.setViewportSize({ width: cfg.ancho, height: 2000 });
    await page.waitForTimeout(200);
    await page.evaluate(() => { document.documentElement.style.scrollBehavior = 'auto'; document.activeElement && document.activeElement.blur(); window.scrollTo(0, 0); document.documentElement.scrollTop = 0; document.body.scrollTop = 0; });
    await page.waitForTimeout(300);
    console.log('scrollY', await page.evaluate(() => window.scrollY));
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
  await page.waitForTimeout(300);
  await page.evaluate(() => { try { localStorage.removeItem('temario-lista-07'); } catch (e) {} });
  await page.reload({ waitUntil: 'load' });
  await page.waitForTimeout(300);

  let txt = await page.textContent('#textoRango');
  ok('primera pagina: 1-24 de 464', txt.includes('1–24 de 464'));
  ok('total real 464', (await page.textContent('#totalConceptos')).trim() === '464');
  ok('primera pagina tiene 24 tarjetas', (await page.locator('.tarjeta').count()) === 24);

  const migas = await page.textContent('.migas');
  ok('miga Inicio/Temario (sin Catalogo)', migas.includes('Temario') && !migas.includes('Catálogo'));

  const salidas = await page.textContent('#filtroSalida');
  ok('salida Analista de datos', salidas.includes('Analista de datos'));
  ok('salida Ingenieria de datos', salidas.includes('Ingeniería de datos'));
  ok('salida Ciencia de datos', salidas.includes('Ciencia de datos'));
  ok('salida Ingenieria de IA', salidas.includes('Ingeniería de IA'));
  ok('sin etiquetas antiguas en salidas', !/Data engineer|Data scientist|Quant|IA y algoritmos/.test(salidas));

  await page.fill('#busqueda', 'sql');
  await page.waitForTimeout(150);
  txt = await page.textContent('#textoRango');
  ok('busqueda "sql" filtra', /Mostrando 1–\d+ de \d+ conceptos/.test(txt) && !txt.includes('de 464'));
  await page.fill('#busqueda', '');
  await page.waitForTimeout(150);

  await page.click('label[for="nivel-básico"]');
  await page.waitForTimeout(150);
  txt = await page.textContent('#textoRango');
  ok('filtro nivel basico -> 81', txt.includes('de 81'));
  await page.click('label[for="nivel-todos"]');
  await page.waitForTimeout(150);

  await page.click('label[for="salida-tronco"]');
  await page.waitForTimeout(150);
  txt = await page.textContent('#textoRango');
  ok('filtro salida tronco -> 14', txt.includes('de 14'));
  await page.click('label[for="salida-todas"]');
  await page.waitForTimeout(150);

  txt = await page.textContent('#infoPagina');
  ok('paginacion pagina 1 de 20', txt.includes('Página 1 de 20'));
  await page.click('#btnSiguiente');
  await page.waitForTimeout(150);
  txt = await page.textContent('#textoRango');
  ok('siguiente -> 25-48 de 464', txt.includes('25–48 de 464'));
  const enfocado = await page.evaluate(() => document.activeElement && document.activeElement.id);
  ok('foco en cabecera de resultados', enfocado === 'cabecera-resultados');
  await page.click('#btnAnterior');
  await page.waitForTimeout(150);
  txt = await page.textContent('#infoPagina');
  ok('anterior -> pagina 1', txt.includes('Página 1 de 20'));

  await page.fill('#busqueda', 'zzzznada');
  await page.waitForTimeout(150);
  txt = await page.textContent('#textoRango');
  ok('sin resultados muestra 0', txt.includes('0 conceptos'));
  ok('vacio visible', await page.isVisible('#vacio'));
  ok('paginacion oculta', !(await page.isVisible('#paginacion')));
  await page.click('#limpiar-filtros');
  await page.waitForTimeout(150);
  txt = await page.textContent('#textoRango');
  ok('limpiar filtros -> 1-24 de 464', txt.includes('1–24 de 464'));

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
