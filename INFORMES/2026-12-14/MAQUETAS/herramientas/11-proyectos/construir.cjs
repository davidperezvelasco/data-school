/* construir.cjs — genera 11-proyectos.html desde los datos REALES del producto:
   - sitio/proyectos.js  (PROYECTOS + PROYECTOS_EXTRA: título, pregunta, destinatario, resultado, nivel, roles…)
   - web/datos/paquetes.js (manifiesto de los 63 paquetes ZIP)
   Inyecta los datos y las miniaturas SVG (derivadas de datos reales) en la plantilla.
   Uso: node construir.cjs */
const fs = require('fs');
const vm = require('vm');
const path = require('path');

const RAIZ = 'F:/Proyectos/ProyectoServidor/aprender';
const MQ = 'F:/Proyectos/data-school/INFORMES/2026-12-14/MAQUETAS';
const HERR = path.join(MQ, 'herramientas/11-proyectos');
const PLANTILLA = path.join(HERR, 'plantilla.html');
const SALIDA = path.join(MQ, '11-proyectos.html');
const DATOS = path.join(HERR, 'proyectos.json');

const proyJS = fs.readFileSync(path.join(RAIZ, 'sitio/proyectos.js'), 'utf8');
const paqJS = fs.readFileSync(path.join(RAIZ, 'web/datos/paquetes.js'), 'utf8');

const PAQUETES = JSON.parse(paqJS.match(/window\.PAQUETES\s*=\s*(\{[\s\S]*\})/)[1]);

const ctx = { console };
ctx.globalThis = ctx;
ctx.window = ctx;
vm.createContext(ctx);
vm.runInContext(proyJS, ctx, { filename: 'proyectos.js' });

const PROYECTOS = (ctx.Proyectos && ctx.Proyectos.PROYECTOS) || [];
const EXTRA = ctx.PROYECTOS_EXTRA || {};

const SALIDAS = {
  'analista-de-datos': 'Analista de datos',
  'ingeniero-de-datos': 'Ingeniería de datos',
  'cientifico-de-datos': 'Ciencia de datos',
  'ingeniero-de-ia': 'Ingeniería de IA'
};
const ORDEN_SALIDAS = ['Analista de datos', 'Ingeniería de datos', 'Ciencia de datos', 'Ingeniería de IA'];
const CIERRES = { P66: 'Analista de datos', P47: 'Ingeniería de datos', P37: 'Ciencia de datos', P45: 'Ingeniería de IA' };

// Glyph por tipo de resultado (datos reales: PROYECTOS_EXTRA.resultado)
function glyph(resultado) {
  const s = { stroke: 'currentColor', fill: 'none', 'stroke-width': '2', 'stroke-linecap': 'round', 'stroke-linejoin': 'round' };
  const G = {
    'Informe': '<rect x="18" y="20" width="40" height="32" rx="3"/><path d="M24 28h28M24 34h28M24 40h18"/>',
    'Modelo': '<path d="M18 46l10-16 8 10 8-16 12 22"/><circle cx="18" cy="46" r="2" fill="currentColor" stroke="none"/><circle cx="56" cy="46" r="2" fill="currentColor" stroke="none"/>',
    'Pipeline': '<rect x="18" y="28" width="14" height="10" rx="2"/><rect x="38" y="28" width="14" height="10" rx="2"/><rect x="28" y="42" width="14" height="10" rx="2"/><path d="M32 38v4M45 33h5M38 38h-6"/>',
    'Cuaderno': '<rect x="18" y="22" width="40" height="30" rx="3"/><path d="M18 30h40M24 38h28M24 44h20"/>',
    'Panel': '<rect x="18" y="20" width="18" height="14" rx="2"/><rect x="40" y="20" width="18" height="14" rx="2"/><rect x="18" y="38" width="18" height="14" rx="2"/><rect x="40" y="38" width="18" height="14" rx="2"/>',
    'Tabla': '<rect x="18" y="20" width="40" height="32" rx="3"/><path d="M18 31h40M18 42h40M31 20v32M45 20v32"/>',
    'Memo': '<rect x="18" y="20" width="40" height="32" rx="3"/><path d="M24 28h28M24 34h22M24 40h16M46 20l12 12v20H18V20z"/>',
    'Simulación': '<rect x="20" y="20" width="36" height="36" rx="4"/><circle cx="30" cy="30" r="2" fill="currentColor" stroke="none"/><circle cx="46" cy="30" r="2" fill="currentColor" stroke="none"/><circle cx="30" cy="46" r="2" fill="currentColor" stroke="none"/><circle cx="46" cy="46" r="2" fill="currentColor" stroke="none"/>'
  };
  const cuerpo = G[resultado] || G['Informe'];
  return '<g stroke="' + s.stroke + '" fill="' + s.fill + '" stroke-width="' + s['stroke-width'] + '" stroke-linecap="' + s['stroke-linecap'] + '" stroke-linejoin="' + s['stroke-linejoin'] + '">' + cuerpo + '</g>';
}

const COLOR_RESULTADO = {
  'Informe': '--fig-azul', 'Modelo': '--fig-verde', 'Pipeline': '--fig-cian', 'Cuaderno': '--fig-naranja',
  'Panel': '--fig-morado', 'Tabla': '--fig-rojo', 'Memo': '--fig-rosa', 'Simulación': '--fig-morado'
};

function miniatura(resultado, titulo) {
  const color = COLOR_RESULTADO[resultado] || '--fig-azul';
  const gl = glyph(resultado);
  return '<svg class="mini" viewBox="0 0 120 76" role="img" aria-label="Resultado: ' + resultado + ' — ' + titulo + '">' +
    '<rect style="fill:var(--fondo-suave)" width="120" height="76" rx="6"/>' +
    '<rect style="fill:var(' + color + ')" width="4" height="76" rx="2"/>' +
    '<g transform="translate(10,10)" style="color:var(' + color + ')">' + gl + '</g>' +
    '</svg>';
}

const proyectos = PROYECTOS.map((p) => {
  const extra = EXTRA[p.id] || {};
  const salidas = (p.roles || []).map((r) => SALIDAS[r]).filter(Boolean);
  const paquete = PAQUETES[p.id] || null;
  const tieneRef = typeof p.referencia === 'string' && p.referencia.trim() !== '' && typeof p.erronea === 'string' && p.erronea.trim() !== '';
  return {
    id: p.id,
    t: p.titulo,
    q: extra.pregunta || '',
    dest: extra.destinatario || '',
    res: extra.resultado || '',
    n: p.nivel,
    salidas,
    entrega: p.entregable || '',
    horas: p.tiempoHoras,
    hitos: (p.hitos || []).length,
    rubrica: (p.rubrica || []).length,
    paquete,
    cierre: CIERRES[p.id] || null,
    sinRef: !tieneRef,
    guiado: !!(p.rubrica && p.hitos && p.roadmap && p.criterioTerminado),
    m: miniatura(extra.resultado || 'Informe', p.titulo)
  };
});

proyectos.sort((a, b) => a.id.localeCompare(b.id, undefined, { numeric: true }));

fs.writeFileSync(DATOS, JSON.stringify(proyectos, null, 2));
console.log('Proyectos:', proyectos.length);

const nivelCount = {}, salidaCount = {}, sinPaquete = [], sinRef = [];
for (const c of proyectos) {
  nivelCount[c.n] = (nivelCount[c.n] || 0) + 1;
  for (const s of c.salidas) salidaCount[s] = (salidaCount[s] || 0) + 1;
  if (!c.paquete) sinPaquete.push(c.id);
  if (c.sinRef) sinRef.push(c.id);
}
console.log('Niveles:', JSON.stringify(nivelCount));
console.log('Salidas:', JSON.stringify(salidaCount));
console.log('Cierres:', JSON.stringify(CIERRES));
console.log('Sin paquete (no debería):', sinPaquete.join(',') || 'ninguno');
console.log('Sin referencia/errónea:', sinRef.join(','));
console.log('Guiados:', proyectos.filter((c) => c.guiado).length);

let plantilla = fs.readFileSync(PLANTILLA, 'utf8');
if (plantilla.indexOf('__DATOS_JSON__') === -1) { console.error('Falta __DATOS_JSON__'); process.exit(1); }
plantilla = plantilla.replace('__DATOS_JSON__', JSON.stringify(proyectos));
fs.writeFileSync(SALIDA, plantilla);
console.log('Escrito:', SALIDA, fs.statSync(SALIDA).size, 'bytes');
