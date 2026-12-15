/* Mide los criterios del BRIEF-COMUN y genera las 4 capturas de 01-portada.
   Uso: node medir-capturas.js   (Playwright desde aprender/node_modules, sin descargar nada) */
const fs = require('fs');
const path = require('path');
const { chromium } = require('F:/Proyectos/ProyectoServidor/aprender/node_modules/playwright');

const BASE = path.resolve(__dirname, '..', '..'); // .../MAQUETAS
const HTML = path.join(BASE, '01-portada.html');
const CAPTURAS = path.join(BASE, 'capturas');
fs.mkdirSync(CAPTURAS, { recursive: true });
const urlBase = 'file:///' + HTML.replace(/\\/g, '/');

function luminancia(rgb) {
  const c = rgb.match(/[\d.]+/g).slice(0, 3).map(Number).map((v) => {
    const s = v / 255;
    return s <= 0.03928 ? s / 12.92 : Math.pow((s + 0.055) / 1.055, 2.4);
  });
  return 0.2126 * c[0] + 0.7152 * c[1] + 0.0722 * c[2];
}
function ratio(a, b) {
  const [l1, l2] = [luminancia(a), luminancia(b)].sort((x, y) => y - x);
  return (l1 + 0.05) / (l2 + 0.05);
}

async function medir(browser, vw, vh, tema) {
  const oscuro = tema === 'oscuro';
  const page = await browser.newPage({ viewport: { width: vw, height: vh }, colorScheme: oscuro ? 'dark' : 'light' });
  const peticiones = [];
  page.on('request', (r) => peticiones.push(r.url()));
  await page.goto(urlBase + (oscuro ? '?tema=oscuro' : ''), { waitUntil: 'load' });
  await page.waitForTimeout(150);

  const datos = await page.evaluate(() => {
    const cs = (el) => getComputedStyle(el);
    const fondoEfectivo = (el) => {
      let n = el;
      while (n) {
        const bg = cs(n).backgroundColor;
        if (bg && bg !== 'rgba(0, 0, 0, 0)' && bg !== 'transparent') return bg;
        n = n.parentElement;
      }
      return 'rgb(255, 255, 255)';
    };
    const textos = {};
    const selTexto = {
      titular: 'h1', lead: '.lead', nota: '.nota-inicio', bajada: '.seccion .bajada',
      descripcionRuta: '.rutas .desc', etiquetaCifra: '.cifras .etiqueta', comoObtenido: '.como-se-obtuvo summary',
      pie: '.pie p', enlaceNav: '.principal-nav a', marca: '.marca', sello: '.sello',
      botonPrincipal: '.boton-principal', botonSecundario: '.boton-secundario', irRuta: '.rutas .ir',
      verificaP: '.verifica p', demoP: '.demo p', miniTitulo: '.mini-prueba .mini-titulo',
      miniMes: '.mini-prueba .mes', miniValor: '.mini-prueba .valor',
    };
    for (const [k, sel] of Object.entries(selTexto)) {
      const el = document.querySelector(sel);
      textos[k] = el ? { color: cs(el).color, fondo: fondoEfectivo(el) } : null;
    }
    const blancosFijos = [];
    document.querySelectorAll('*').forEach((el) => {
      if (cs(el).backgroundColor === 'rgb(255, 255, 255)') blancosFijos.push(el.tagName + '.' + (el.className.baseVal ?? el.className ?? ''));
    });
    const cabecera = document.querySelector('.cabecera').getBoundingClientRect();
    const marca = document.querySelector('.marca').getBoundingClientRect();
    const navLink = document.querySelector('.principal-nav a');
    const nav = document.querySelector('.principal-nav').getBoundingClientRect();
    const accionVisible = [...document.querySelectorAll('.cabecera .icono-boton')].find((b) => b.getBoundingClientRect().width > 0);
    const centroMarca = marca.top + marca.height / 2;
    const centroRef = nav.width > 0 ? nav.top + nav.height / 2
      : (accionVisible ? accionVisible.getBoundingClientRect().top + accionVisible.getBoundingClientRect().height / 2 : centroMarca);
    const mismaLinea = Math.abs(centroMarca - centroRef) < 6;
    const monoNav = navLink ? cs(navLink).fontFamily : '';
    const barra = [...document.querySelectorAll('.barra-movil a')].map((a) => {
      const r = a.getBoundingClientRect();
      return { texto: a.textContent.trim(), w: Math.round(r.width), h: Math.round(r.height), visible: r.width > 0 };
    });
    const enlacesNavEscritorio = [...document.querySelectorAll('.principal-nav a')].map((a) => a.textContent.trim());
    const prueba = document.querySelector('.prueba').getBoundingClientRect();
    const botonControl = document.querySelector('.boton-principal');
    const bordeControl = botonControl ? cs(botonControl).borderColor : null;
    const textoPagina = document.body.innerText;
    const mini = document.querySelector('.mini-prueba');
    const miniRect = mini.getBoundingClientRect();
    const barraRect = document.querySelector('.barra-movil').getBoundingClientRect();
    return {
      scrollWidth: document.documentElement.scrollWidth, innerWidth: innerWidth,
      altoCabecera: Math.round(cabecera.height), mismaLinea,
      monoNav, textos, blancosFijos: blancosFijos.length, barra, enlacesNavEscritorio,
      pruebaTop: Math.round(prueba.top), pruebaVisibleEnPrimeraPantalla: prueba.top < innerHeight,
      bordeControl, fondoBody: cs(document.body).backgroundColor,
      tieneAro: (textoPagina.match(/§/g) || []).length,
      cadenasPunto: (textoPagina.match(/·[^·\n]*·/g) || []).length,
      h1count: document.querySelectorAll('h1').length,
      miniVisible: miniRect.width > 0 && miniRect.height > 0,
      miniTop: Math.round(miniRect.top), miniBottom: Math.round(miniRect.bottom),
      barraTop: Math.round(barraRect.top),
      miniSobreBarra: miniRect.bottom > 0 && miniRect.bottom <= barraRect.top,
    };
  });

  // Foco real con teclado: Tab hasta un control y leer su sombra
  let foco = { anilloControl: null, contornoMain: null };
  await page.evaluate(() => document.querySelector('main').focus());
  foco.contornoMain = await page.evaluate(() => {
    const m = document.querySelector('main');
    const s = getComputedStyle(m);
    return { outlineStyle: s.outlineStyle, outlineWidth: s.outlineWidth, boxShadow: s.boxShadow };
  });
  for (let i = 0; i < 14 && !foco.anilloControl; i++) {
    await page.keyboard.press('Tab');
    foco.anilloControl = await page.evaluate(() => {
      const el = document.activeElement;
      if (!el || el === document.body) return null;
      const s = getComputedStyle(el);
      return { tag: el.tagName, clase: (el.className.baseVal ?? el.className ?? '').toString().slice(0, 30), boxShadow: s.boxShadow, outlineStyle: s.outlineStyle };
    });
  }

  // Interaccion: alternancia de demostracion y tema
  const inter = await page.evaluate(() => {
    document.getElementById('vista-progreso').click();
    const continuarVisible = !document.getElementById('acciones-progreso').hidden;
    const visitanteOculto = document.getElementById('acciones-visitante').hidden;
    const textoContinuar = document.getElementById('acciones-progreso').innerText;
    document.getElementById('vista-visitante').click();
    const antes = document.documentElement.dataset.tema || '(sin fijar)';
    document.getElementById('alternar-tema').click();
    const despues = document.documentElement.dataset.tema;
    return { continuarVisible, visitanteOculto, poneDatosEjemplo: textoContinuar.includes('Datos de ejemplo'), antes, despues };
  });

  // Captura (estado visitante por defecto; si quedo en oscuro por la prueba, se recarga)
  await page.goto(urlBase + (oscuro ? '?tema=oscuro' : ''), { waitUntil: 'load' });
  await page.waitForTimeout(150);
  await page.evaluate(() => {
    document.documentElement.style.scrollBehavior = 'auto';
    window.scrollTo(0, 0);
  });
  const salida = path.join(CAPTURAS, `01-portada-${vw}-${tema}.png`);
  const altoPagina = await page.evaluate(() => document.documentElement.scrollHeight);
  // En móvil la barra inferior es fija: se amplía el viewport solo para la captura
  // y así no aparece flotando a mitad de la página cosida.
  if (vw <= 640) await page.setViewportSize({ width: vw, height: 2000 });
  await page.screenshot({ path: salida, fullPage: true, clip: { x: 0, y: 0, width: vw, height: Math.min(2000, altoPagina) } });

  await page.close();
  const contrastes = {};
  for (const [k, v] of Object.entries(datos.textos)) if (v) contrastes[k] = Math.round(ratio(v.color, v.fondo) * 100) / 100;
  return { viewport: `${vw}x${vh}`, tema, datos, contrastes, foco, inter, peticiones, altoPagina, captura: salida };
}

(async () => {
  const browser = await chromium.launch();
  const resultados = [];
  for (const [vw, vh] of [[1280, 900], [390, 844]]) {
    for (const tema of ['claro', 'oscuro']) resultados.push(await medir(browser, vw, vh, tema));
  }
  await browser.close();
  const resumen = resultados.map((r) => ({
    viewport: r.viewport, tema: r.tema,
    desbordamiento: r.datos.scrollWidth - r.datos.innerWidth,
    cabeceraPx: r.datos.altoCabecera, mismaLinea: r.datos.mismaLinea, monoEnNav: /mono|consolas|courier/i.test(r.datos.monoNav),
    contrasteMinimoTexto: Math.min(...Object.values(r.contrastes)),
    contrastes: r.contrastes,
    blancosFijos: r.datos.blancosFijos,
    barraMovil: r.datos.barra,
    pruebaTop: r.datos.pruebaTop, pruebaEnPrimeraPantalla: r.datos.pruebaVisibleEnPrimeraPantalla,
    mini: { visible: r.datos.miniVisible, top: r.datos.miniTop, bottom: r.datos.miniBottom, barraTop: r.datos.barraTop, sobreBarra: r.datos.miniSobreBarra },
    foco: r.foco, interaccion: r.inter,
    seccion: r.datos.tieneAro, cadenasDoblePunto: r.datos.cadenasPunto, h1: r.datos.h1count,
    peticionesRed: r.peticiones.filter((u) => !u.startsWith('file://')),
    peticionesTodas: r.peticiones,
    altoPagina: r.altoPagina,
  }));
  const salida = { html: HTML, tamanoBytes: fs.statSync(HTML).size, resultados: resumen };
  fs.writeFileSync(path.join(__dirname, 'mediciones.json'), JSON.stringify(salida, null, 2), 'utf8');
  console.log(JSON.stringify(salida, null, 2));
})().catch((e) => { console.error(e); process.exit(1); });
