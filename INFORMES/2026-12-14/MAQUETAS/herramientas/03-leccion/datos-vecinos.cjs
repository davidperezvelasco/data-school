const fs = require('fs');
for (const n of ['sql-agregaciones-y-group-by', 'sql-joins', 'sql-subconsultas-y-cte', 'sql-ventanas', 'sql-modelado-y-normalizacion']) {
  const s = fs.readFileSync('F:/Proyectos/ProyectoServidor/aprender/contenido/f03/' + n + '.md', 'utf8');
  const m = s.match(/titulo: "([^"]+)"/);
  const r = s.match(/resumen: (.+)/);
  console.log(n, '|', m && m[1], '|', r && r[1]);
}
let b = fs.readFileSync('F:/Proyectos/ProyectoServidor/aprender/web/datos/fase-f03.js', 'utf8');
console.log('FASE-HEAD:', b.slice(0, 160));
