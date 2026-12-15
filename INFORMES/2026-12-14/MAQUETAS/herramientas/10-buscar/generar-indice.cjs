/* Genera el índice combinado de búsqueda para la maqueta 10-buscar.
   Lee cuatro fuentes reales y escribe herramientas/10-buscar/indice-busqueda.json:
   - conceptos: F:/Proyectos/data-school/conceptos/f00..f12/*.md (titulo, resumen, fase, nivel, tags)
   - proyectos: aprender/sitio/proyectos.js (Proyectos.PROYECTOS: id, titulo, resumen, nivel, roles)
   - casos:     herramientas/08-casos/datos-casos.json (7 casos reales)
   - datasets:  herramientas/09-datasets/datasets-datos.json (23 conjuntos sinteticos)
   Ninguna cifra se inventa: todo sale del frontmatter o de los JSON ya verificados. */
const fs = require('fs');
const path = require('path');
const vm = require('vm');

const RAIZ_CONCEPTOS = 'F:/Proyectos/data-school/conceptos';
const PROY_JS = 'F:/Proyectos/ProyectoServidor/aprender/sitio/proyectos.js';
const CASOS_JSON = path.join(__dirname, '..', '08-casos', 'datos-casos.json');
const DATASETS_JSON = path.join(__dirname, '..', '09-datasets', 'datasets-datos.json');
const SALIDA = path.join(__dirname, 'indice-busqueda.json');

function parseFrontmatter(txt) {
  const m = txt.match(/^---\r?\n([\s\S]*?)\r?\n---/);
  if (!m) return null;
  const out = {};
  let clave = null;
  for (const linea of m[1].split(/\r?\n/)) {
    const cm = linea.match(/^(\w+):\s*(.*)$/);
    if (cm) {
      clave = cm[1];
      let v = cm[2].trim();
      if (v.startsWith('[')) {
        out[clave] = (v.endsWith(']') && v.length > 2) ? v.slice(1, -1).split(',').map(s => s.trim()).filter(Boolean) : [];
      } else {
        out[clave] = v.replace(/^"(.*)"$/, '$1');
        clave = (v === '') ? clave : null;
      }
      continue;
    }
    if (clave && Array.isArray(out[clave])) {
      const v = linea.trim().replace(/,\s*$/, '');
      if (v) out[clave].push(v);
      if (linea.trim().endsWith(']')) clave = null;
    }
  }
  return out;
}

// 1) Conceptos
const conceptos = [];
for (let i = 0; i <= 12; i++) {
  const dir = path.join(RAIZ_CONCEPTOS, 'f' + String(i).padStart(2, '0'));
  if (!fs.existsSync(dir)) continue;
  for (const f of fs.readdirSync(dir)) {
    if (!f.endsWith('.md')) continue;
    const fm = parseFrontmatter(fs.readFileSync(path.join(dir, f), 'utf8'));
    if (!fm || !fm.titulo) continue;
    conceptos.push({
      id: fm.id, titulo: fm.titulo, fase: Number(fm.fase), nivel: fm.nivel,
      resumen: fm.resumen, tags: Array.isArray(fm.tags) ? fm.tags : []
    });
  }
}
conceptos.sort((a, b) => a.titulo.localeCompare(b.titulo, 'es'));

// 2) Proyectos guiados (P11..P73)
const ctx = { console };
ctx.globalThis = ctx;
vm.createContext(ctx);
vm.runInContext(fs.readFileSync(PROY_JS, 'utf8'), ctx, { filename: 'proyectos.js' });
const arrProy = ctx.globalThis.Proyectos && ctx.globalThis.Proyectos.PROYECTOS;
if (!Array.isArray(arrProy)) throw new Error('no se pudo leer Proyectos.PROYECTOS');
const proyectos = arrProy.map(p => ({
  id: p.id, titulo: p.titulo, resumen: p.resumen || '', nivel: p.nivel || '',
  roles: Array.isArray(p.roles) ? p.roles : []
})).sort((a, b) => a.id.localeCompare(b.id));

// 3) Casos reales (7)
const casosRaw = JSON.parse(fs.readFileSync(CASOS_JSON, 'utf8'));
const casos = casosRaw.map(c => ({
  id: c.slug, tag: c.tag, titulo: c.titulo, desc: c.desc || ''
}));

// 4) Datasets sintéticos (23)
const datasetsRaw = JSON.parse(fs.readFileSync(DATASETS_JSON, 'utf8'));
const datasets = datasetsRaw.datasets.map(d => ({
  id: d.id, titulo: d.titulo, filas: d.filas, procedencia: d.procedencia || '', origen: d.origen || ''
}));

const out = {
  total: { conceptos: conceptos.length, proyectos: proyectos.length, casos: casos.length, datasets: datasets.length },
  conceptos, proyectos, casos, datasets
};
fs.writeFileSync(SALIDA, JSON.stringify(out));
console.log('Escrito', SALIDA);
console.log('  conceptos:', conceptos.length, '| proyectos:', proyectos.length, '| casos:', casos.length, '| datasets:', datasets.length);
console.log('  bytes:', fs.statSync(SALIDA).size);
