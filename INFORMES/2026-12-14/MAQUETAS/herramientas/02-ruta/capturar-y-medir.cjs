const { chromium } = require('F:/Proyectos/ProyectoServidor/aprender/node_modules/playwright');
const fs = require('fs');
const path = require('path');

const BASE = 'F:/Proyectos/data-school/INFORMES/2026-12-14/MAQUETAS';
const URL = 'file:///' + BASE + '/02-ruta.html';
const OUT = path.join(BASE, 'capturas');

function lum(r, g, b) {
  const f = (c) => { c /= 255; return c <= 0.03928 ? c / 12.92 : Math.pow((c + 0.055) / 1.055, 2.4); };
  return 0.2126 * f(r) + 0.7152 * f(g) + 0.0722 * f(b);
}
function parseRGB(s) {
  const m = s.match(/rgba?\(([^)]+)\)/);
  if (!m) return null;
  const p = m[1].split(',').map((x) => parseFloat(x));
  return { r: p[0], g: p[1], b: p[2], a: p.length > 3 ? p[3] : 1 };
}
function contraste(fg, bg) {
  const L1 = lum(fg.r, fg.g, fg.b), L2 = lum(bg.r, bg.g, bg.b);
  const hi = Math.max(L1, L2), lo = Math.min(L1, L2);
  return (hi + 0.05) / (lo + 0.05);
}

async function medirContrastes(page) {
  return page.evaluate(() => {
    function rgb(s) {
      const m = s.match(/rgba?\(([^)]+)\)/);
      if (!m) return null;
      const p = m[1].split(',').map((x) => parseFloat(x));
      return { r: p[0], g: p[1], b: p[2], a: p.length > 3 ? p[3] : 1 };
    }
    function fondoEfectivo(elm) {
      let n = elm;
      while (n) {
        const bg = getComputedStyle(n).backgroundColor;
        const c = rgb(bg);
        if (c && c.a >= 0.99) return c;
        n = n.parentElement;
      }
      return { r: 255, g: 255, b: 255, a: 1 };
    }
    const sels = ['h1', '.bajada', '.nav-principal a', '.marca', '#texto-siguiente', '.porque', '.nivel', '.boton-continuar', 'footer .pie', '.selector button', '.selector button small', '#titulo-salida', '.demo-label', '.etiqueta-ejemplo', '.antes-de-empezar'];
    const out = [];
    for (const sel of sels) {
      const elm = document.querySelector(sel);
      if (!elm) { out.push({ sel, error: 'ausente' }); continue; }
      const cs = getComputedStyle(elm);
      out.push({ sel, ratio: null, fg: cs.color, bg: null, _fg: rgb(cs.color), _bg: fondoEfectivo(elm) });
    }
    return out;
  }).then((rows) => rows.map((r) => {
    if (r._fg) { r.ratio = Math.round(contraste(r._fg, r._bg) * 100) / 100; r.bg = `rgb(${r._bg.r},${r._bg.g},${r._bg.b})`; }
    delete r._fg; delete r._bg;
    return r;
  }));
}

(async () => {
  const resultados = { capturas: [], medidas: {} };
  const browser = await chromium.launch();
  for (const ancho of [1280, 390]) {
    for (const tema of ['claro', 'oscuro']) {
      const page = await browser.newPage({ viewport: { width: ancho, height: ancho === 1280 ? 900 : 844 } });
      await page.goto(URL + '#/rutas?salida=ingenieria-de-datos', { waitUntil: 'load' });
      await page.waitForTimeout(400);
      if (tema === 'oscuro') {
        await page.evaluate(() => document.documentElement.setAttribute('data-tema', 'oscuro'));
        await page.waitForTimeout(300);
      } else {
        await page.evaluate(() => document.documentElement.setAttribute('data-tema', 'claro'));
        await page.waitForTimeout(300);
      }
      // interaccion: con progreso (visible en la captura)
      await page.click('#ver-progreso');
      await page.waitForTimeout(250);
      // captura desde el principio: scroll en 0 y sin desplazamiento suave
      await page.evaluate(() => {
        document.documentElement.style.scrollBehavior = 'auto';
        window.scrollTo(0, 0);
      });
      await page.waitForTimeout(100);
      const nombre = `02-ruta-${ancho}-${tema}.png`;
      await page.addStyleTag({ content: '.cabecera{position:static!important}.barra-movil{position:static!important}' });
      await page.screenshot({ path: path.join(OUT, nombre), fullPage: true, clip: { x: 0, y: 0, width: ancho, height: 2000 } });
      resultados.capturas.push(nombre);

      const m = await page.evaluate(() => {
        const de = document.documentElement;
        const cab = document.querySelector('.cabecera');
        const navA = document.querySelector('.nav-principal a');
        const barraLinks = [...document.querySelectorAll('.barra-movil a')].map((a) => {
          const r = a.getBoundingClientRect();
          return { texto: a.textContent.trim(), w: Math.round(r.width), h: Math.round(r.height) };
        });
        const cuerpo = document.body.innerText;
        const blancos = [...document.querySelectorAll('*')].filter((e) => {
          const cs = getComputedStyle(e);
          return cs.backgroundColor === 'rgb(255, 255, 255)';
        }).length;
        const selectorVisible = (() => {
          const s = document.getElementById('selector-salidas');
          return s ? getComputedStyle(s).display !== 'none' : false;
        })();
        const desplegables = [...document.querySelectorAll('#esquema-movil details')].map((d) => {
          const b = d.querySelector('button');
          return { resumen: d.querySelector('summary').textContent.trim(), boton: b ? b.textContent.trim() : null };
        });
        return {
          scrollWidth: de.scrollWidth, innerWidth: window.innerWidth,
          desborde: Math.max(0, de.scrollWidth - window.innerWidth),
          cabeceraH: Math.round(cab.getBoundingClientRect().height),
          cabeceraUnaLinea: cab.getBoundingClientRect().height <= 64,
          navFont: navA ? getComputedStyle(navA).fontFamily : '',
          barraMovil: barraLinks,
          tituloSalida: document.getElementById('titulo-salida').textContent,
          hash: location.hash,
          continuar: document.getElementById('boton-continuar').textContent.trim(),
          textoTronco: document.getElementById('texto-tronco').textContent,
          blancosFijos: blancos,
          tieneSeccion: cuerpo.includes('§'),
          cadenasDoblePunto: (cuerpo.match(/·[^·]*·/g) || []).length,
          h1: (document.querySelectorAll('h1') || []).length,
          selectorVisible, desplegables,
          sinRecorridoCurado: !cuerpo.includes('recorrido curado') && !cuerpo.includes('se recorta') && !cuerpo.includes('localStorage'),
          primerPasoY: (() => { const b = document.getElementById('boton-continuar'); return b ? Math.round(b.getBoundingClientRect().top) : null; })(),
        };
      });
      const contr = await medirContrastes(page);
      resultados.medidas[`${ancho}-${tema}`] = { ...m, contrastes: contr };

      // foco sobre main: contorno propio
      const focoMain = await page.evaluate(async () => {
        const main = document.getElementById('principal');
        main.focus();
        const cs = getComputedStyle(main);
        return { outlineStyle: cs.outlineStyle, outlineWidth: cs.outlineWidth };
      });
      resultados.medidas[`${ancho}-${tema}`].focoMain = focoMain;
      // anillo en un control: foco por teclado real (Tab), no programatico
      await page.evaluate(() => document.body.focus());
      let anillo = 'sin foco por teclado';
      let focoId = '';
      for (let i = 0; i < 40; i++) {
        await page.keyboard.press('Tab');
        const cur = await page.evaluate(() => {
          const e = document.activeElement;
          return { id: e && e.id, shadow: e ? getComputedStyle(e).boxShadow : '' };
        });
        if (cur.id === 'ver-progreso') { anillo = cur.shadow; focoId = cur.id; break; }
      }
      resultados.medidas[`${ancho}-${tema}`].anilloControl = { elemento: focoId, boxShadow: anillo };

      // prueba hash: recarga con otra salida + atras
      if (ancho === 1280 && tema === 'claro') {
        await page.goto(URL + '#/rutas?salida=ciencia-de-datos', { waitUntil: 'load' });
        await page.waitForTimeout(300);
        const trasRecarga = await page.evaluate(() => document.getElementById('titulo-salida').textContent);
        await page.click('.sel-ia');
        await page.waitForTimeout(300);
        const trasClick = await page.evaluate(() => ({ t: document.getElementById('titulo-salida').textContent, h: location.hash }));
        await page.goBack();
        await page.waitForTimeout(300);
        const trasAtras = await page.evaluate(() => ({ t: document.getElementById('titulo-salida').textContent, h: location.hash }));
        resultados.medidas.hash = { trasRecarga, trasClick, trasAtras };

        // M-01: la tarjeta de Analista (P66) no promete los valores viejos y lleva los correctos
        await page.goto(URL + '#/rutas?salida=analista-de-datos', { waitUntil: 'load' });
        await page.waitForTimeout(300);
        resultados.medidas.p66 = await page.evaluate(() => {
          const d = document.getElementById('descripcion-proyecto').textContent;
          const p = document.getElementById('enlace-proyecto');
          return {
            codigo: p ? p.textContent.trim() : '',
            prometeViejos: d.includes('3,13') || d.includes('23,9'),
            trasladoCorrecto: d.includes('20 %') && d.includes('4 horas más caras'),
            cifras: { dia: d.includes('0,0174'), mes: d.includes('0,52'), pct: d.includes('3,98') },
          };
        });

        // editorial: abrir sin parámetros no preselecciona ninguna salida
        await page.goto(URL, { waitUntil: 'load' });
        await page.waitForTimeout(300);
        resultados.medidas.visitaNueva = await page.evaluate(() => {
          const prensados = [...document.querySelectorAll('#selector-salidas button')].filter((b) => b.getAttribute('aria-pressed') === 'true').map((b) => b.textContent.trim());
          return {
            titulo: document.getElementById('titulo-salida').textContent,
            continuar: document.getElementById('boton-continuar').textContent.trim(),
            prensados,
            detalleOculto: document.getElementById('detalle-salida').hidden,
          };
        });

        // M-17: previsualizar (Ver como) no cambia la salida guardada
        await page.goto(URL + '#/rutas?salida=analista-de-datos', { waitUntil: 'load' });
        await page.waitForTimeout(300);
        await page.click('#ver-progreso');
        await page.waitForTimeout(250);
        resultados.medidas.previsualizar = await page.evaluate(() => ({
          tituloTrasVer: document.getElementById('titulo-salida').textContent,
          hashTrasVer: location.hash,
        }));

        // M-17: elegir en móvil enfoca el título de la salida
        const movil = await browser.newPage({ viewport: { width: 390, height: 844 } });
        await movil.goto(URL + '#/rutas', { waitUntil: 'load' });
        await movil.waitForTimeout(400);
        await movil.evaluate(() => document.documentElement.setAttribute('data-tema', 'claro'));
        await movil.evaluate(() => { document.querySelector('#esquema-movil details:nth-of-type(1)').open = true; });
        await movil.click('#esquema-movil details:nth-of-type(1) button');
        await movil.waitForTimeout(400);
        resultados.medidas.elegirMovil = await movil.evaluate(() => ({
          titulo: document.getElementById('titulo-salida').textContent,
          hash: location.hash,
          foco: document.activeElement && document.activeElement.id,
        }));
        await movil.close();
      }
      await page.close();
    }
  }
  await browser.close();
  const html = fs.readFileSync(path.join(BASE, '02-ruta.html'));
  const textoHtml = html.toString('utf8');
  resultados.medidas.tamanoKB = Math.round(html.length / 1024 * 10) / 10;
  resultados.medidas.bytes = html.length;
  resultados.medidas.refsRed = (textoHtml.match(/https?:\/\//g) || []).length;
  resultados.medidas.enlazaTokens = textoHtml.includes('href="tokens.css"');
  console.log(JSON.stringify(resultados, null, 1));
  fs.writeFileSync(path.join(__dirname, 'mediciones.json'), JSON.stringify(resultados, null, 1));
})().catch((e) => { console.error(e); process.exit(1); });
