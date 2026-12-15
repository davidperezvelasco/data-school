/* Calcula los recuentos reales de la búsqueda combinada sobre el índice real.
   Uso: node datos-busqueda.cjs [consulta]   (sin argumento: tabla de consultas clave)
   Imprime, para cada consulta, los resultados por tipo (conceptos, proyectos, casos, datasets).
   Es la MISMA lógica de coincidencia que usa 10-buscar.html, para que las cifras de la
   memoria coincidan con lo que pinta la maqueta. */
const fs = require('fs');
const path = require('path');

const INDICE = JSON.parse(fs.readFileSync(path.join(__dirname, 'indice-busqueda.json'), 'utf8'));

function normalizar(s) { return String(s || '').toLowerCase().normalize('NFD').replace(/[\u0300-\u036f]/g, ''); }

// Campos en los que se busca por tipo (título, resumen, etiqueta/rol/tag, id)
function buscarEn(q) {
  const nq = normalizar(String(q).trim());
  const out = { conceptos: [], proyectos: [], casos: [], datasets: [] };
  if (!nq) return out;

  const coincide = (campos) => campos.some(c => normalizar(c).includes(nq));

  out.conceptos = INDICE.conceptos.filter(c =>
    coincide([c.titulo, c.resumen, c.id]) || (c.tags || []).some(t => normalizar(t).includes(nq))
  );
  out.proyectos = INDICE.proyectos.filter(p =>
    coincide([p.titulo, p.resumen, p.id]) || (p.roles || []).some(r => normalizar(r).includes(nq))
  );
  out.casos = INDICE.casos.filter(c =>
    coincide([c.titulo, c.desc, c.id, c.tag])
  );
  out.datasets = INDICE.datasets.filter(d =>
    coincide([d.titulo, d.id, d.procedencia])
  );
  return out;
}

function ordenar(lista) {
  // título que empieza por la consulta primero, después alfabético
  return lista;
}

function resumen(q) {
  const r = buscarEn(q);
  return {
    consulta: q,
    conceptos: r.conceptos.length, proyectos: r.proyectos.length,
    casos: r.casos.length, datasets: r.datasets.length,
    total: r.conceptos.length + r.proyectos.length + r.casos.length + r.datasets.length
  };
}

if (process.argv[2]) {
  const q = process.argv[2];
  const r = buscarEn(q);
  const fila = (c) => c.id + ' | ' + c.titulo;
  console.log('consulta:', JSON.stringify(q));
  console.log('  conceptos:', r.conceptos.length);
  r.conceptos.slice(0, 40).forEach(c => console.log('    -', fila(c)));
  console.log('  proyectos:', r.proyectos.length);
  r.proyectos.forEach(c => console.log('    -', fila(c)));
  console.log('  casos:', r.casos.length);
  r.casos.forEach(c => console.log('    -', fila(c)));
  console.log('  datasets:', r.datasets.length);
  r.datasets.forEach(c => console.log('    -', fila(c)));
} else {
  const consultas = ['sql', ' sql ', 'luz', 'regresion', 'pyspark', 'python', 'a'];
  console.log('consulta | conceptos | proyectos | casos | datasets | total');
  for (const q of consultas) {
    const r = resumen(q);
    console.log(JSON.stringify(q).padEnd(10), '|', r.conceptos, '|', r.proyectos, '|', r.casos, '|', r.datasets, '|', r.total);
  }
}
