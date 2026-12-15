/* Mide los criterios del BRIEF-COMUN, prueba la interaccion y guarda las 4 capturas.
   Uso: node medicion-y-capturas.cjs */
const fs = require('fs');
const path = require('path');
const { chromium } = require('F:/Proyectos/ProyectoServidor/aprender/node_modules/playwright');

const RAIZ = 'F:/Proyectos/data-school/INFORMES/2026-12-14/MAQUETAS';
const HTML = path.join(RAIZ, '03-leccion.html');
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
    // Longitud de linea: caracteres por linea en parrafos del cuerpo
    const lineas = [];
    document.querySelectorAll('.leccion .cuerpo').forEach(p => {
      if (lineas.length >= 10) return;
      const range = document.createRange();
      range.selectNodeContents(p);
      const nRects = range.getClientRects().length;
      if (nRects > 1) lineas.push(Math.round(p.textContent.trim().length / nRects));
    });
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
        doblePunto: (texto.match(/·/g) || []).length,
        h1: document.querySelectorAll('h1').length,
        h2EnNavLeccion: document.querySelectorAll('.nav-leccion h2').length
      },
      barraVisible: visible,
      enlacesBarra: visible ? enlacesBarra : [],
      lineasMin: lineas.length ? Math.min(...lineas) : null,
      lineasMax: lineas.length ? Math.max(...lineas) : null,
      lineasDetalle: lineas,
      cajasBlancas
    };
  });

  const selectores = [
    ['.leccion .cuerpo', 'texto del cuerpo'],
    ['h1', 'titular h1'],
    ['.nav-principal a[aria-current="page"]', 'navegacion activa'],
    ['.boton-primario', 'boton primario'],
    ['.tk-palabra', 'palabra clave SQL'],
    ['.tk-cadena', 'cadena SQL'],
    ['.tk-numero', 'numero SQL'],
    ['.tk-comentario', 'comentario SQL'],
    ['.evidencia strong', 'estado de evidencia'],
    ['footer.pie p', 'pie'],
    ['.barra-texto', 'texto suave'],
    ['table.datos td', 'celda de tabla'],
    ['.nulo', 'nulo en tabla']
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
    const destino = path.join(CAPTURAS, '03-leccion-' + cfg.etiqueta + '.png');
    // Captura de los primeros 2000 px: viewport temporal a 2000 de alto (el ancho es el medido).
    await page.setViewportSize({ width: cfg.ancho, height: 2000 });
    await page.waitForTimeout(200);
    await page.evaluate(() => { document.documentElement.style.scrollBehavior = 'auto'; window.scrollTo(0, 0); });
    await page.screenshot({ path: destino });
    console.log('Captura:', destino, fs.statSync(destino).size, 'bytes');
    await ctx.close();
  }

  // Pruebas de interaccion a 1280 en claro
  console.log('\n### Interaccion');
  const ctx = await browser.newContext({ viewport: { width: 1280, height: 900 } });
  const page = await ctx.newPage();
  const chequeos = [];
  const ok = (nombre, cond) => chequeos.push((cond ? 'OK  ' : 'FALLO ') + nombre);
  await page.goto(URL, { waitUntil: 'load' });

  await page.click('[data-ejecutar="1"]');
  await page.waitForTimeout(120);
  let txt = await page.textContent('[data-resultado="1"]');
  ok('bloque 1: estado ejecutando', txt.includes('Ejecutando en el navegador'));
  await page.waitForTimeout(800);
  txt = await page.textContent('[data-resultado="1"]');
  ok('bloque 1: tabla 200.0', txt.includes('200.0') && txt.includes('Ana'));
  ok('bloque 1: rotulo de maqueta', txt.includes('Maqueta: salida ejecutada de antemano'));
  ok('bloque 1: filas y tiempo', /2 filas/.test(txt) && /ms/.test(txt));

  await page.click('[data-ejecutar="2"]');
  await page.waitForTimeout(900);
  txt = await page.textContent('[data-resultado="2"]');
  ok('bloque 2: suma 445.75', txt.includes('445.75') && txt.includes('111.44'));

  await page.click('[data-error-ejemplo]');
  txt = await page.textContent('[data-resultado-null="1"]');
  ok('= NULL visible con 0 filas (no es error)', txt.includes('0 filas') && txt.includes('IS NULL') && txt.includes('no es un error'));
  await page.click('[data-sintaxis-ejemplo]');
  txt = await page.textContent('[data-resultado-sintaxis="1"]');
  ok('error de sintaxis separado de 0 filas', txt.includes('Parser Error') && txt.includes('Error de sintaxis'));

  // Ejercicio: "Ver resultado esperado" sin veredicto por patrones; solucion con confirmacion
  const accesos = await page.evaluate(() => ({
    a: !!document.querySelector('.accesos-rapidos a[href="#codigo"]'),
    b: !!document.querySelector('.accesos-rapidos a[href="#ejercicio"]')
  }));
  ok('accesos rapidos Probar SQL e Ir al ejercicio', accesos.a && accesos.b);
  await page.click('#btnResultado');
  txt = await page.textContent('#retroEjercicio');
  ok('ejercicio: resultado esperado filas 2 y 5 con empate de fecha', txt.includes('Resultado esperado') && txt.includes('80.00') && txt.includes('45.25') && (txt.match(/2024-01-06/g) || []).length >= 2);
  ok('ejercicio: sin veredicto basado en patrones', !txt.includes('Correcto'));

  let aceptar = false;
  page.on('dialog', d => { if (aceptar) d.accept(); else d.dismiss(); });
  const antes = await page.inputValue('#editorSql');
  await page.click('#btnSolucion');
  const despuesCancelar = await page.inputValue('#editorSql');
  ok('solucion: cancelar no cambia el editor', despuesCancelar === antes);
  aceptar = true;
  await page.click('#btnSolucion');
  const despuesAceptar = await page.inputValue('#editorSql');
  ok('solucion: aceptar pone IS NULL', despuesAceptar.includes('ciudad IS NULL'));

  // Quiz
  await page.click('#formQuiz button[type="submit"]');
  txt = await page.textContent('#retroQuiz');
  ok('quiz: sin opcion pide elegir', txt.includes('Elige una opción'));
  await page.check('#op1');
  await page.click('#formQuiz button[type="submit"]');
  txt = await page.textContent('#retroQuiz');
  ok('quiz: opcion incorrecta explica', txt.includes('No es esa') && txt.includes('count(*)'));
  await page.check('#op2');
  await page.click('#formQuiz button[type="submit"]');
  txt = await page.textContent('#retroQuiz');
  ok('quiz: opcion correcta', txt.includes('Exacto'));

  // Completar
  await page.click('#btnCompletar');
  const presionado = await page.getAttribute('#btnCompletar', 'aria-pressed');
  const valorBarra = await page.getAttribute('.progreso-caja [data-barra-progreso]', 'aria-valuenow');
  txt = await page.textContent('#btnCompletar');
  ok('completar: aria-pressed y barra al 100', presionado === 'true' && valorBarra === '100' && txt.includes('Completada'));

  // Variante "Concepto sin codigo": marcar visto
  await page.click('#btnVisto');
  const visto = await page.getAttribute('#btnVisto', 'aria-pressed');
  txt = await page.textContent('#btnVisto');
  ok('concepto sin codigo: marcar visto', visto === 'true' && txt.includes('Visto'));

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
