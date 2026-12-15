/* Inyecta el índice real de conceptos dentro de 10-buscar.html, sustituyendo la marca __DATOS_BUSQUEDA__.
   Uso: node montar-html.cjs  (lee indice-busqueda.json y escribe el HTML final). */
const fs = require('fs');
const path = require('path');

const DIR = __dirname;
const htmlPath = path.join(DIR, '..', '..', '10-buscar.html');
const jsonPath = path.join(DIR, 'indice-busqueda.json');

let html = fs.readFileSync(htmlPath, 'utf8');
const indice = JSON.parse(fs.readFileSync(jsonPath, 'utf8'));
const jsonTxt = JSON.stringify(indice);

const re = /(<script id="indice-json" type="application\/json">)[\s\S]*?(<\/script>)/;
if (re.test(html)) {
  html = html.replace(re, '$1' + jsonTxt + '$2');
} else if (html.includes('__DATOS_BUSQUEDA__')) {
  html = html.replace('__DATOS_BUSQUEDA__', jsonTxt);
} else {
  console.error('No se encontró ni la marca __DATOS_BUSQUEDA__ ni el bloque indice-json en el HTML.');
  process.exit(1);
}
fs.writeFileSync(htmlPath, html);
const t = indice.total || {};
console.log('Montado', htmlPath,
  'con', t.conceptos, 'conceptos,', t.proyectos, 'proyectos,', t.casos, 'casos,', t.datasets, 'datasets;',
  fs.statSync(htmlPath).size, 'bytes');
