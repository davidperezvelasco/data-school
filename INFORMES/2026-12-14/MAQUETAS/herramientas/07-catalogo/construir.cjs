/* Lee el datos.json compartido (generado por herramientas/06-temario/generar-datos.py)
   y genera 07-catalogo.html, la lista filtrable dentro de Temario. Reutiliza el mismo
   origen de datos que 06: mismo total, mismos niveles, mismas salidas aprobadas, mismo
   orden topologico por fase y prerequisitos y el mismo estado de evidencia (conceptos
   sin codigo). Uso: node construir.cjs */
const fs = require('fs');
const path = require('path');

const RAIZ = 'F:/Proyectos/data-school/INFORMES/2026-12-14/MAQUETAS';
const HERR = path.join(RAIZ, 'herramientas/07-catalogo');
const PLANTILLA = path.join(HERR, 'plantilla.html');
const SALIDA = path.join(RAIZ, '07-catalogo.html');
const ORIGEN = path.join(RAIZ, 'herramientas/06-temario/datos.json');

const datos = JSON.parse(fs.readFileSync(ORIGEN, 'utf8'));

// Conceptos en el orden topologico (por fase y prerequisitos, desempate por titulo).
const porId = {};
datos.conceptos.forEach(c => { porId[c.i] = c; });
const sinCodigo = {};
datos.sin_codigo.forEach(id => { sinCodigo[id] = true; });

const conceptos = datos.orden.map(id => {
  const c = porId[id];
  return { i: c.i, t: c.t, f: c.f, n: c.n, s: c.s, o: c.o, sin: !!sinCodigo[c.i] };
});

// Fases como array (indice = numero de fase).
const fases = [];
for (let f = 0; f <= 12; f++) fases.push(datos.fases[String(f)]);

const slim = {
  total: datos.total,
  fases: fases,
  nivel_cnt: datos.nivel_cnt,
  salidas: datos.salidas,
  recorrido_cnt: { tronco: datos.recorrido.tronco.length, analista: datos.recorrido.analista.length, de: datos.recorrido.de.length, ds: datos.recorrido.ds.length, ia: datos.recorrido.ia.length },
  sin_codigo: datos.sin_codigo,
  conceptos: conceptos
};

let plantilla = fs.readFileSync(PLANTILLA, 'utf8');
if (plantilla.indexOf('__DATOS_JSON__') === -1) {
  console.error('No se encontró el marcador __DATOS_JSON__ en la plantilla.');
  process.exit(1);
}
plantilla = plantilla.replace('__DATOS_JSON__', JSON.stringify(slim));
fs.writeFileSync(SALIDA, plantilla);
console.log('Total conceptos:', conceptos.length);
console.log('Niveles:', JSON.stringify(datos.nivel_cnt));
console.log('Recorrido (salidas):', JSON.stringify(slim.recorrido_cnt));
console.log('Sin codigo:', JSON.stringify(datos.sin_codigo));
console.log('Escrito:', SALIDA, fs.statSync(SALIDA).size, 'bytes');
