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
    await page.focus('#campoBuscar');
    await page.waitForTimeout(800);
    await page.fill('#campoBuscar', 'sql');
    await page.waitForTimeout(200);
    const info = await page.evaluate(() => {
      const grupos = {};
      document.querySelectorAll('.grupo').forEach((g, i) => {
        const t = g.querySelector('.grupo-titulo');
        grupos[i + 1] = { titulo: t.textContent.trim(), top: Math.round(g.getBoundingClientRect().top + window.scrollY) };
      });
      const revision = document.getElementById('revision');
      return {
        altoTotal: document.documentElement.scrollHeight,
        grupos,
        revisionTop: Math.round(revision.getBoundingClientRect().top + window.scrollY),
        numResultados: document.querySelectorAll('#zona .resultado-item').length
      };
    });
    console.log('ancho', ancho, JSON.stringify(info, null, 1));
    await page.close();
  }
  await browser.close();
})().catch(e => { console.error(e); process.exit(1); });
