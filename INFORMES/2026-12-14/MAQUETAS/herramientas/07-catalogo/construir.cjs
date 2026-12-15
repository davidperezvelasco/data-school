/* Lee los ficheros reales de conceptos/f00..f12, extrae el frontmatter de cada
   concepto y genera 07-catalogo.html inyectando los datos en la plantilla.
   Uso: node construir.cjs */
const fs = require('fs');
const path = require('path');

const RAIZ = 'F:/Proyectos/data-school';
const CONCEPTOS = path.join(RAIZ, 'conceptos');
const HERR = path.join(RAIZ, 'INFORMES/2026-12-14/MAQUETAS/herramientas/07-catalogo');
const PLANTILLA = path.join(HERR, 'plantilla.html');
const SALIDA = path.join(RAIZ, 'INFORMES/2026-12-14/MAQUETAS', '07-catalogo.html');
const DATOS = path.join(HERR, 'datos.json');

function leerFrontmatter(txt) {
  const m = txt.match(/^---\n([\s\S]*?)\n---/);
  if (!m) return null;
  const fm = {};
  for (const line of m[1].split('\n')) {
    const k = line.match(/^([a-z_]+):\s*(.*)$/);
    if (k) fm[k[1]] = k[2].trim();
  }
  return fm;
}

const conceptos = [];
for (let f = 0; f <= 12; f++) {
  const dir = path.join(CONCEPTOS, 'f' + String(f).padStart(2, '0'));
  if (!fs.existsSync(dir)) continue;
  for (const nombre of fs.readdirSync(dir)) {
    if (!nombre.endsWith('.md')) continue;
    const txt = fs.readFileSync(path.join(dir, nombre), 'utf8');
    const fm = leerFrontmatter(txt);
    if (!fm) continue;
    const rutas = (fm.rutas || '').replace(/[\[\]]/g, '').split(',').map(s => s.trim()).filter(Boolean);
    conceptos.push({
      i: fm.id || nombre.replace(/\.md$/, ''),
      t: fm.titulo || '',
      f: parseInt(fm.fase, 10) || 0,
      n: fm.nivel || '',
      r: rutas,
      s: fm.resumen || ''
    });
  }
}

conceptos.sort((a, b) => a.f - b.f || a.t.localeCompare(b.t, 'es'));

fs.writeFileSync(DATOS, JSON.stringify(conceptos));
console.log('Total conceptos:', conceptos.length);

const niveles = {}, rutas = {};
conceptos.forEach(c => {
  niveles[c.n] = (niveles[c.n] || 0) + 1;
  c.r.forEach(r => { rutas[r] = (rutas[r] || 0) + 1; });
});
console.log('Niveles:', JSON.stringify(niveles));
console.log('Rutas:', JSON.stringify(rutas));

const json = JSON.stringify(conceptos);
let plantilla = fs.readFileSync(PLANTILLA, 'utf8');
if (plantilla.indexOf('__DATOS_JSON__') === -1) {
  console.error('No se encontró el marcador __DATOS_JSON__ en la plantilla.');
  process.exit(1);
}
plantilla = plantilla.replace('__DATOS_JSON__', json);
fs.writeFileSync(SALIDA, plantilla);
console.log('Escrito:', SALIDA, fs.statSync(SALIDA).size, 'bytes');
