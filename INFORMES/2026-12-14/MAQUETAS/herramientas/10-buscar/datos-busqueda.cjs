/* Lee los conceptos reales de conceptos/f00..f12/*.md y calcula los resultados de una búsqueda.
   Uso: node datos-busqueda.cjs [consulta]
   Imprime JSON con el total de conceptos, los resultados de la consulta (titulo, fase, nivel,
   resumen) y el recuento. No inventa nada: todo sale del frontmatter. */
const fs = require('fs');
const path = require('path');

const RAIZ = 'F:/Proyectos/data-school/conceptos';
const consulta = (process.argv[2] || 'sql').toLowerCase();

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
        // array en una linea (puede seguir en varias)
        out[clave] = v.endsWith(']') && v.length > 2
          ? v.slice(1, -1).split(',').map(s => s.trim()).filter(Boolean)
          : [];
      } else {
        out[clave] = v.replace(/^"(.*)"$/, '$1');
        clave = (v === '') ? clave : null; // si vacia, sigue como lista
      }
      if (v.startsWith('[') && !v.endsWith(']')) clave = clave; // lista multilinea
      continue;
    }
    // continuacion de una lista
    if (clave && Array.isArray(out[clave])) {
      const v = linea.trim().replace(/,\s*$/, '');
      if (v) out[clave].push(v);
      if (linea.trim().endsWith(']')) clave = null;
    }
  }
  return out;
}

const campos = [];
for (let i = 0; i <= 12; i++) {
  const dir = path.join(RAIZ, 'f' + String(i).padStart(2, '0'));
  if (!fs.existsSync(dir)) continue;
  for (const f of fs.readdirSync(dir)) {
    if (!f.endsWith('.md')) continue;
    const fm = parseFrontmatter(fs.readFileSync(path.join(dir, f), 'utf8'));
    if (!fm || !fm.titulo) continue;
    campos.push({
      id: fm.id, titulo: fm.titulo, fase: Number(fm.fase), nivel: fm.nivel,
      rutas: Array.isArray(fm.rutas) ? fm.rutas : [], tags: Array.isArray(fm.tags) ? fm.tags : [],
      resumen: fm.resumen
    });
  }
}

function normalizar(s) { return String(s || '').toLowerCase().normalize('NFD').replace(/[\u0300-\u036f]/g, ''); }
const q = normalizar(consulta);
function coincide(c) {
  return normalizar(c.titulo).includes(q)
    || normalizar(c.resumen).includes(q)
    || c.tags.some(t => normalizar(t).includes(q))
    || normalizar(c.id).includes(q);
}
const resultados = campos.filter(coincide);

resultados.sort((a, b) => {
  const ta = normalizar(a.titulo).includes(q) ? 0 : 1;
  const tb = normalizar(b.titulo).includes(q) ? 0 : 1;
  if (ta !== tb) return ta - tb;
  if (a.fase !== b.fase) return a.fase - b.fase;
  return a.titulo.localeCompare(b.titulo, 'es');
});

console.log(JSON.stringify({ consulta, totalConceptos: campos.length, totalResultados: resultados.length, resultados }, null, 2));
