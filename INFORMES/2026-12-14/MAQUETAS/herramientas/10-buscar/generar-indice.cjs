/* Genera un fichero con el índice completo de conceptos para embeberlo en la maqueta de búsqueda.
   Lee conceptos/f00..f12/*.md y escribe herramientas/10-buscar/indice-busqueda.json con
   { total, conceptos:[{id,titulo,fase,nivel,resumen}] }. Todas las cifras salen del frontmatter. */
const fs = require('fs');
const path = require('path');

const RAIZ = 'F:/Proyectos/data-school/conceptos';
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

const conceptos = [];
for (let i = 0; i <= 12; i++) {
  const dir = path.join(RAIZ, 'f' + String(i).padStart(2, '0'));
  if (!fs.existsSync(dir)) continue;
  for (const f of fs.readdirSync(dir)) {
    if (!f.endsWith('.md')) continue;
    const fm = parseFrontmatter(fs.readFileSync(path.join(dir, f), 'utf8'));
    if (!fm || !fm.titulo) continue;
    conceptos.push({ id: fm.id, titulo: fm.titulo, fase: Number(fm.fase), nivel: fm.nivel, resumen: fm.resumen, tags: Array.isArray(fm.tags) ? fm.tags : [] });
  }
}
conceptos.sort((a, b) => a.titulo.localeCompare(b.titulo, 'es'));

const out = { total: conceptos.length, conceptos };
fs.writeFileSync(SALIDA, JSON.stringify(out));
console.log('Escrito', SALIDA, 'con', conceptos.length, 'conceptos,', fs.statSync(SALIDA).size, 'bytes');
