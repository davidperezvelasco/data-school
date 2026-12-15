const path = require('path');
const { chromium } = require('F:/Proyectos/ProyectoServidor/aprender/node_modules/playwright');
const HTML = 'F:/Proyectos/data-school/INFORMES/2026-12-14/MAQUETAS/10-buscar.html';
const URL = 'file:///' + HTML.split(path.sep).join('/');

(async () => {
  const browser = await chromium.launch({});
  for (const ancho of [1280, 390]) {
    const page = await browser.newPage({ viewport: { width: ancho, height: 900 } });
    await page.goto(URL, { waitUntil: 'load' });
    await page.waitForTimeout(200);
    const info = await page.evaluate(() => {
      const secciones = {};
      document.querySelectorAll('.estado').forEach((s, i) => {
        const h2 = s.querySelector('h2');
        secciones[i + 1] = { titulo: h2.textContent, top: Math.round(s.getBoundingClientRect().top + window.scrollY) };
      });
      return {
        altoTotal: document.documentElement.scrollHeight,
        altoContenido: document.querySelector('.contenido').scrollHeight,
        secciones,
        numResultados: document.querySelectorAll('.resultado-item').length
      };
    });
    console.log('ancho', ancho, JSON.stringify(info, null, 1));
    await page.close();
  }
  await browser.close();
})().catch(e => { console.error(e); process.exit(1); });
