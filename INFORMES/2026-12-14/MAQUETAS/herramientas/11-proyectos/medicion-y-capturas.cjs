/* Mide los criterios del BRIEF-COMUN, prueba la interacción (incluida la vuelta de la ficha
   con estado conservado) y guarda las 4 capturas. Uso: node medicion-y-capturas.cjs */
const fs = require('fs');
const path = require('path');
const { chromium } = require('F:/Proyectos/ProyectoServidor/aprender/node_modules/playwright');

const RAIZ = 'F:/Proyectos/data-school/INFORMES/2026-12-14/MAQUETAS';
const HTML = path.join(RAIZ, '11-proyectos.html');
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
      mainSombra: mainCs.boxShadow,
      conteos: {
        seccion: (texto.match(/§/g) || []).length,
        puntoMedio: (texto.match(/·/g) || []).length,
        h1: document.querySelectorAll('h1').length
      },
      totalProyectos: (document.getElementById('totalProyectos') || {}).textContent,
      tarjetas: document.querySelectorAll('.tarjeta').length,
      barraVisible: visible,
      enlacesBarra: visible ? enlacesBarra : [],
      cajasBlancas
    };
  });

  const selectores = [
    ['.encabezado-pagina h1', 'titular h1'],
    ['.encabezado-pagina .lead', 'texto intro'],
    ['.tarjeta h3 a', 'titulo de tarjeta'],
    ['.tarjeta .pregunta', 'pregunta'],
    ['.tarjeta .destinatario', 'destinatario'],
    ['.tarjeta .entrega', 'entrega'],
    ['.tarjeta-id', 'id de proyecto'],
    ['.chip-nivel', 'chip de nivel'],
    ['.chip-salida', 'chip de salida'],
    ['.badge-guiado', 'badge guiado'],
    ['.tarjeta-accion a', 'enlace ver proyecto'],
    ['.chips-filtro label', 'chip de filtro'],
    ['.chips-filtro input:checked + label', 'chip de filtro activo'],
    ['.paginacion button', 'boton de paginacion'],
    ['.paginacion .info-pagina', 'texto de paginacion'],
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
    const destino = path.join(CAPTURAS, '11-proyectos-' + cfg.etiqueta + '.png');
    await page.setViewportSize({ width: cfg.ancho, height: 2000 });
    await page.waitForTimeout(200);
    await page.evaluate(() => window.scrollTo({ top: 0, behavior: 'auto' }));
    await page.screenshot({ path: destino });
    console.log('Captura:', destino, fs.statSync(destino).size, 'bytes');
    await ctx.close();
  }

  console.log('\n### Interaccion');
  const ctx = await browser.newContext({ viewport: { width: 1280, height: 900 } });
  const page = await ctx.newPage();
  const chequeos = [];
  const ok = (nombre, cond) => chequeos.push((cond ? 'OK  ' : 'FALLO ') + nombre);
  await page.goto(URL, { waitUntil: 'load' });
  await page.waitForTimeout(300);
  await page.evaluate(() => { sessionStorage.clear(); location.hash = '#/proyectos'; });
  await page.waitForTimeout(300);

  let txt = await page.textContent('.resumen-resultados');
  ok('primera pagina: 1–12 de 63', txt.includes('1–12 de 63'));
  ok('total real 63', (await page.textContent('#totalProyectos')).trim() === '63');
  ok('12 tarjetas en pagina 1', (await page.locator('.tarjeta').count()) === 12);

  // Filtro nivel básico -> 5
  await page.click('label[for="nivel-basico"]');
  await page.waitForTimeout(150);
  txt = await page.textContent('.resumen-resultados');
  ok('filtro nivel básico -> 5', txt.includes('de 5'));
  await page.click('label[for="nivel-todos"]');
  await page.waitForTimeout(150);

  // Filtro salida Analista de datos -> 8
  await page.click('label[for="salida-analista"]');
  await page.waitForTimeout(150);
  txt = await page.textContent('.resumen-resultados');
  ok('filtro salida Analista -> 8', txt.includes('de 8'));
  await page.click('label[for="salida-todas"]');
  await page.waitForTimeout(150);

  // Cierre: P66 marcado como cierre de Analista
  await page.click('label[for="salida-analista"]');
  await page.click('label[for="nivel-intermedio"]');
  await page.waitForTimeout(200);
  const cierreTxt = await page.textContent('.rejilla-tarjetas');
  ok('P66 visible y marcado cierre Analista', cierreTxt.includes('P66') && cierreTxt.includes('Cierre de la salida — Analista de datos'));

  // Abrir P66 y volver conservando filtros y página
  await page.evaluate(() => { window.scrollTo(0, 400); });
  await page.waitForTimeout(150);
  const enlaceP66 = page.locator('a[href="#/proyectos/P66"]').first();
  ok('existe enlace a la ficha de P66', (await enlaceP66.count()) > 0);
  await enlaceP66.click();
  await page.waitForTimeout(300);
  txt = await page.textContent('#ficha');
  ok('abre la ficha de P66', txt.includes('P66'));
  await page.click('#ficha .volver');
  await page.waitForTimeout(300);
  txt = await page.textContent('.resumen-resultados');
  ok('vuelve al catálogo con filtros conservados', txt.includes('de ') && (await page.locator('#filtroSalida input[value="Analista de datos"]').isChecked()) && (await page.locator('#filtroNivel input[value="intermedio"]').isChecked()));
  ok('P66 sigue visible tras volver', (await page.textContent('.rejilla-tarjetas')).includes('P66'));

  // Estado vacío con Limpiar filtros
  await page.fill('#busqueda', 'zzzznada');
  await page.waitForTimeout(200);
  txt = await page.textContent('.resumen-resultados');
  ok('búsqueda sin coincidencias -> 0 proyectos', txt.includes('0 proyectos'));
  ok('muestra Limpiar filtros', (await page.textContent('.rejilla-tarjetas')).includes('Limpiar filtros'));
  await page.click('#btnLimpiar');
  await page.waitForTimeout(200);
  txt = await page.textContent('.resumen-resultados');
  ok('Limpiar filtros -> 63', txt.includes('de 63'));

  // Paginación
  txt = await page.textContent('#infoPagina');
  ok('paginacion pagina 1 de 6', txt.includes('Página 1 de 6'));
  await page.click('#btnSiguiente');
  await page.waitForTimeout(150);
  txt = await page.textContent('#infoPagina');
  ok('siguiente -> pagina 2', txt.includes('Página 2 de 6'));
  await page.click('#btnAnterior');
  await page.waitForTimeout(150);
  txt = await page.textContent('#infoPagina');
  ok('anterior -> pagina 1', txt.includes('Página 1 de 6'));

  // Nota "sin solución de referencia" en la última página (P66-P73)
  await page.evaluate(() => { document.querySelector('#numerosPagina button[data-pagina="6"]').click(); });
  await page.waitForTimeout(200);
  txt = await page.textContent('.rejilla-tarjetas');
  ok('última página marca los proyectos sin solución de referencia', txt.includes('Ficha sin solución de referencia todavía.'));
  const nota = await page.evaluate(() => {
    const el = document.querySelector('.nota-sinref');
    if (!el) return null;
    const color = getComputedStyle(el).color;
    let n = el, f = null;
    while (n) { const bg = getComputedStyle(n).backgroundColor; if (bg && bg !== 'rgba(0, 0, 0, 0)' && bg !== 'transparent') { f = bg; break; } n = n.parentElement; }
    return { color, f };
  });
  const notaRatio = nota && nota.f ? Math.round(contraste(parseRGB(nota.color), parseRGB(nota.f)) * 100) / 100 : null;
  console.log('nota-sinref:', JSON.stringify({ color: nota && nota.color, f: nota && nota.f, ratio: notaRatio }));
  ok('nota-sinref contraste >= 4.5', notaRatio !== null && notaRatio >= 4.5);

  // Tema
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
