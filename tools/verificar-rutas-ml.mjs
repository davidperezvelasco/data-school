#!/usr/bin/env node
// Puerta de las 4 rutas ML Engineer: `proyectos/RUTAS-ML-ENGINEER.md`.
//
// Uso:
//   node tools/verificar-rutas-ml.mjs                (comprueba todo)
//   node tools/verificar-rutas-ml.mjs --sin-fuente   (sin el portal, solo estructura y ficheros locales)
//
// Qué comprueba:
//   · el documento existe y tiene exactamente las 4 rutas, numeradas 1–4, con el id de su itinerario
//     del portal (`ml-ingeniero-1-fundamentos` … `ml-ingeniero-4-mlops`);
//   · el título y el nivel de cada ruta son los del itinerario del portal (si la fuente está montada);
//   · cada ruta enlaza entre 8 y 12 conceptos, numerados en orden, sin repetir dentro de la ruta y
//     sin repetir entre rutas; cada enlace `../conceptos/fXX/<id>.md` resuelve a un fichero real cuyo
//     frontmatter `id:` coincide con el nombre del fichero, y el texto del enlace es ese mismo id;
//   · si el itinerario del portal está disponible, la secuencia de conceptos es EXACTAMENTE la suya:
//     ni inventados, ni reordenados, ni omitidos;
//   · cada ruta cita entre 2 y 4 proyectos del catálogo (P35–P64), con el título literal del catálogo
//     del portal (`sitio/proyectos.js`); si el portal no está montado, avisa y salta esa comprobación;
//   · la tabla de comprobación del documento cuadra con lo que el verificador ha contado;
//   · todos los enlaces relativos del documento resuelven;
//   · no quedan marcadores pendientes (TODO/PENDIENTE/FIXME/XXX).
//
// Exit 0 solo si no hay ningún fallo. Sin dependencias: solo Node (fs, path, url, module).

import { existsSync, readFileSync } from "node:fs";
import { dirname, join, resolve } from "node:path";
import { fileURLToPath } from "node:url";
import { createRequire } from "node:module";

const RAIZ = resolve(dirname(fileURLToPath(import.meta.url)), "..");
const DIR_PROYECTOS = join(RAIZ, "proyectos");
const DOC = join(DIR_PROYECTOS, "RUTAS-ML-ENGINEER.md");
const PORTAL = process.env.DATA_SCHOOL_PORTAL || "F:/Proyectos/ProyectoServidor/aprender";
const SIN_FUENTE = process.argv.includes("--sin-fuente");

// Las 4 rutas, en el orden en que las publica el portal; el id es el del itinerario.
const RUTAS = [
  { numero: 1, id: "ml-ingeniero-1-fundamentos" },
  { numero: 2, id: "ml-ingeniero-2-ml-clasico" },
  { numero: 3, id: "ml-ingeniero-3-deep-learning" },
  { numero: 4, id: "ml-ingeniero-4-mlops" },
];
const MIN_CONCEPTOS = 8;
const MAX_CONCEPTOS = 12;
const MIN_PROYECTOS = 2;
const MAX_PROYECTOS = 4;
const P_MIN = 35;
const P_MAX = 64;

let comprobaciones = 0;
const fallos = [];
const avisos = [];

function check(cond, msg) {
  comprobaciones++;
  if (!cond) fallos.push(msg);
  return !!cond;
}

const norm = (s) => String(s ?? "").replace(/\s+/g, " ").trim();

// ── Fuentes de solo lectura: itinerarios del portal y catálogo de proyectos ──
let fuente = null; // id de itinerario → { titulo, nivel, ruta, conceptos }
let catalogo = null; // id de proyecto → { titulo, ruta, nivel }

if (!SIN_FUENTE) {
  const rutaItinerarios = join(PORTAL, "itinerarios.json");
  if (!existsSync(rutaItinerarios)) {
    avisos.push(
      `itinerarios.json no está en ${PORTAL}: se omiten las comprobaciones de orden, título y nivel de cada ruta`,
    );
  } else {
    try {
      const j = JSON.parse(readFileSync(rutaItinerarios, "utf8"));
      fuente = new Map(
        (j.itinerarios || [])
          .filter((i) => String(i.id || "").startsWith("ml-ingeniero"))
          .map((i) => [i.id, i]),
      );
    } catch (e) {
      avisos.push(`no se pudo leer itinerarios.json: ${e.message}; se omiten las comprobaciones de la fuente`);
    }
  }

  try {
    const P = createRequire(import.meta.url)(join(PORTAL, "sitio", "proyectos.js"));
    catalogo = new Map(P.PROYECTOS.map((p) => [p.id, p]));
  } catch (e) {
    avisos.push(`catálogo del portal no disponible en ${PORTAL}: ${e.message}; se omite la comprobación de los ids de proyecto`);
  }
}

// ── Utilidades ───────────────────────────────────────────────────────────────
function idFrontmatter(ruta) {
  const texto = readFileSync(ruta, "utf8");
  const m = /^---\r?\n([\s\S]*?)\r?\n---/.exec(texto);
  if (!m) return null;
  const id = /^id:\s*(.+)$/m.exec(m[1]);
  return id ? id[1].trim() : null;
}

function enlacesRelativos(texto) {
  const salida = [];
  for (const m of texto.matchAll(/\]\(([^)\s]+)\)/g)) {
    const destino = m[1].split("#")[0];
    if (!destino || /^(https?:|mailto:)/i.test(destino)) continue;
    salida.push(destino);
  }
  return salida;
}

function filasTabla(bloque) {
  const filas = [];
  for (const linea of String(bloque || "").split("\n")) {
    const t = linea.trim();
    if (!t.startsWith("|")) continue;
    const celdas = t
      .replace(/^\|/, "")
      .replace(/\|$/, "")
      .split("|")
      .map(norm);
    if (celdas.every((c) => /^:?-{2,}:?$/.test(c))) continue;
    filas.push(celdas);
  }
  return filas;
}

// ── Comprobaciones del documento ────────────────────────────────────────────
function comprobarDocumento(texto) {
  // Cabeceras de segundo nivel: las rutas y la tabla final viven en ellas.
  const cabeceras = [...texto.matchAll(/^## (.+)$/gm)].map((m) => ({
    titulo: m[1].trim(),
    inicio: m.index,
  }));
  const bloqueDe = (cabecera) => {
    const siguiente = cabeceras.find((c) => c.inicio > cabecera.inicio);
    return texto.slice(cabecera.inicio, siguiente ? siguiente.inicio : texto.length);
  };

  const resumen = [];
  for (const r of RUTAS) {
    const etiqueta = `ruta ${r.numero} (${r.id})`;
    const cabecera = cabeceras.find((c) => new RegExp(`^Ruta ${r.numero} ·`).test(c.titulo));
    if (!check(cabecera, `falta la sección «## Ruta ${r.numero} · …»`)) continue;
    const bloque = bloqueDe(cabecera);
    const fallosAntes = fallos.length;
    const comprobacionesAntes = comprobaciones;
    const esperado = fuente ? fuente.get(r.id) : null;

    // Título y metadatos de la ruta contra el itinerario del portal.
    if (esperado) {
      check(
        cabecera.titulo === `Ruta ${r.numero} · ${esperado.titulo}`,
        `${etiqueta}: título «${cabecera.titulo}» ≠ itinerario «Ruta ${r.numero} · ${esperado.titulo}»`,
      );
    }
    const nivel = (/\*\*Nivel:\*\*\s*([^·\n]+)/.exec(bloque) || [])[1];
    if (esperado) {
      check(norm(nivel) === esperado.nivel, `${etiqueta}: nivel «${norm(nivel)}» ≠ itinerario «${esperado.nivel}»`);
    } else {
      check(/^(básico|intermedio|avanzado|experto)$/.test(norm(nivel)), `${etiqueta}: sin nivel legible en «**Nivel:**»`);
    }
    const idCitado = (/`(ml-ingeniero-[a-z0-9-]+)`/.exec(bloque) || [])[1];
    check(idCitado === r.id, `${etiqueta}: la ruta no cita su itinerario (encontrado «${idCitado || "nada"}»)`);
    const rutaPortal = (/\*\*Ruta de estudio del portal:\*\*\s*`?([a-z]+)`?/.exec(bloque) || [])[1];
    if (esperado) {
      check(rutaPortal === esperado.ruta, `${etiqueta}: ruta del portal «${rutaPortal || "nada"}» ≠ «${esperado.ruta}»`);
    }

    // Conceptos: lista numerada de enlaces a ../conceptos/fXX/<id>.md
    const rxConcepto = /^\s*(\d+)\.\s+\[([^\]]+)\]\((\.\.\/conceptos\/(f\d{2})\/([a-z0-9-]+)\.md)\)/gm;
    const conceptos = [];
    for (const m of bloque.matchAll(rxConcepto)) {
      conceptos.push({ numero: Number(m[1]), texto: m[2].trim(), rel: m[3], carpeta: m[4], id: m[5] });
    }
    check(
      conceptos.length >= MIN_CONCEPTOS && conceptos.length <= MAX_CONCEPTOS,
      `${etiqueta}: ${conceptos.length} conceptos enlazados; deben ser ${MIN_CONCEPTOS}–${MAX_CONCEPTOS}`,
    );
    const vistos = new Set();
    conceptos.forEach((c, i) => {
      check(c.numero === i + 1, `${etiqueta}: la lista de conceptos salta el número ${i + 1} (tiene ${c.numero})`);
      check(!vistos.has(c.id), `${etiqueta}: concepto repetido dentro de la ruta: ${c.id}`);
      vistos.add(c.id);
      check(c.texto === c.id, `${etiqueta}: el texto del enlace «${c.texto}» no es el id «${c.id}»`);
      const destino = join(DIR_PROYECTOS, c.rel);
      check(existsSync(destino), `${etiqueta}: enlace roto ${c.rel}`);
      if (existsSync(destino)) {
        const declarado = idFrontmatter(destino);
        check(
          declarado === c.id,
          `${etiqueta}: el frontmatter de ${c.rel} declara id «${declarado === null ? "sin id" : declarado}», no «${c.id}»`,
        );
      }
    });
    if (esperado) {
      const esperados = (esperado.conceptos || []).map((x) => String(x));
      check(
        esperados.length === conceptos.length,
        `${etiqueta}: el itinerario del portal tiene ${esperados.length} conceptos y el documento ${conceptos.length}`,
      );
      esperados.forEach((idEsperado, i) => {
        check(
          conceptos[i] && conceptos[i].id === idEsperado,
          `${etiqueta}: posición ${i + 1} del itinerario es «${idEsperado}» y el documento tiene «${conceptos[i] ? conceptos[i].id : "nada"}»; no se inventan ni se reordenan conceptos`,
        );
      });
    }

    // Proyectos del catálogo que demuestran la ruta.
    const filas = filasTabla(bloque).filter((f) => /^`?P\d{2}`?$/.test(f[0] || ""));
    check(
      filas.length >= MIN_PROYECTOS && filas.length <= MAX_PROYECTOS,
      `${etiqueta}: ${filas.length} proyectos citados; deben ser ${MIN_PROYECTOS}–${MAX_PROYECTOS}`,
    );
    const proyectos = new Set();
    filas.forEach((f) => {
      const idProyecto = (f[0] || "").replace(/`/g, "");
      const numero = Number(idProyecto.slice(1));
      check(!proyectos.has(idProyecto), `${etiqueta}: proyecto repetido en la ruta: ${idProyecto}`);
      proyectos.add(idProyecto);
      check(
        numero >= P_MIN && numero <= P_MAX,
        `${etiqueta}: el proyecto ${idProyecto} está fuera del catálogo P${P_MIN}–P${P_MAX}`,
      );
      if (catalogo) {
        const p = catalogo.get(idProyecto);
        check(p, `${etiqueta}: el proyecto ${idProyecto} no existe en el catálogo del portal`);
        if (p) {
          check(f[1] === norm(p.titulo), `${etiqueta}: título de ${idProyecto} «${f[1]}» ≠ catálogo «${norm(p.titulo)}»`);
          check(
            f[2] === `${p.ruta} · ${p.nivel}`,
            `${etiqueta}: ruta y nivel de ${idProyecto} «${f[2]}» ≠ catálogo «${p.ruta} · ${p.nivel}»`,
          );
        }
      }
    });

    resumen.push({
      numero: r.numero,
      id: r.id,
      conceptos: conceptos.length,
      unicos: vistos.size,
      proyectos: proyectos.size,
      nivel: norm(nivel),
      comprobaciones: comprobaciones - comprobacionesAntes,
      ok: fallos.length === fallosAntes,
    });
  }

  // Las 4 rutas, sin sobra ni falta.
  const cabecerasRuta = cabeceras.filter((c) => /^Ruta \d+\b/.test(c.titulo));
  check(
    cabecerasRuta.length === RUTAS.length,
    `hay ${cabecerasRuta.length} secciones «## Ruta N»; deben ser exactamente ${RUTAS.length}`,
  );
  for (const r of RUTAS) check(texto.includes(`\`${r.id}\``), `el documento no cita el itinerario ${r.id}`);

  // Conceptos: todos los enlaces ../conceptos/ son de la forma esperada y no se repiten entre rutas.
  const totalEnlacesConcepto = (texto.match(/\]\(\.\.\/conceptos\//g) || []).length;
  const totalConceptos = resumen.reduce((a, x) => a + x.conceptos, 0);
  check(
    totalEnlacesConcepto === totalConceptos,
    `${totalEnlacesConcepto} enlaces a ../conceptos/ frente a ${totalConceptos} conceptos reconocidos en las 4 rutas`,
  );
  const todos = [];
  for (const r of RUTAS) {
    const cabecera = cabeceras.find((c) => new RegExp(`^Ruta ${r.numero} ·`).test(c.titulo));
    if (!cabecera) continue;
    for (const m of bloqueDe(cabecera).matchAll(/\]\(\.\.\/conceptos\/f\d{2}\/([a-z0-9-]+)\.md\)/g)) todos.push(m[1]);
  }
  check(
    new Set(todos).size === todos.length,
    `hay conceptos repetidos entre rutas: ${todos.length} enlaces y ${new Set(todos).size} conceptos distintos`,
  );

  // Tabla de comprobación: cuadra con lo contado arriba.
  const tabla = cabeceras.find((c) => /^(?:\d+\.\s*)?Tabla de comprobación/i.test(c.titulo));
  if (check(tabla, "falta la sección «## Tabla de comprobación»")) {
    const filas = filasTabla(bloqueDe(tabla));
    let totales = null;
    for (const r of RUTAS) {
      const fila = filas.find((f) => f[0] === String(r.numero));
      const dato = resumen.find((x) => x.numero === r.numero);
      if (!check(fila, `la tabla de comprobación no tiene fila para la ruta ${r.numero}`)) continue;
      if (!dato) continue;
      check((fila[1] || "").replace(/`/g, "") === r.id, `tabla: fila ${r.numero} con itinerario «${fila[1]}»`);
      check(Number(fila[3]) === dato.conceptos, `tabla: ruta ${r.numero} declara ${fila[3]} conceptos; el documento enlaza ${dato.conceptos}`);
      check(Number(fila[4]) === dato.unicos, `tabla: ruta ${r.numero} declara ${fila[4]} conceptos únicos; hay ${dato.unicos}`);
      check(Number(fila[5]) === dato.proyectos, `tabla: ruta ${r.numero} declara ${fila[5]} proyectos; cita ${dato.proyectos}`);
      if (totales === null) {
        const total = filas.find((f) => /total/i.test(f[0] || ""));
        totales = total
          ? { conceptos: Number(total[3]), unicos: Number(total[4]), proyectos: Number(total[5]) }
          : { conceptos: NaN, unicos: NaN, proyectos: NaN };
        check(total, "la tabla de comprobación no tiene fila de totales");
      }
      check(Boolean(totales), `tabla: falta la fila de totales`);
    }
    if (totales) {
      const sumaConceptos = resumen.reduce((a, x) => a + x.conceptos, 0);
      const sumaUnicos = resumen.reduce((a, x) => a + x.unicos, 0);
      const sumaProyectos = resumen.reduce((a, x) => a + x.proyectos, 0);
      check(totales.conceptos === sumaConceptos, `tabla: total de conceptos ${totales.conceptos} ≠ ${sumaConceptos}`);
      check(totales.unicos === sumaUnicos, `tabla: total de únicos ${totales.unicos} ≠ ${sumaUnicos}`);
      check(totales.proyectos === sumaProyectos, `tabla: total de proyectos ${totales.proyectos} ≠ ${sumaProyectos}`);
    }
  }

  // Enlaces relativos del documento y marcadores pendientes.
  for (const destino of enlacesRelativos(texto)) {
    check(existsSync(join(DIR_PROYECTOS, destino)), `enlace relativo roto: ${destino}`);
  }
  check(!/\b(TODO|PENDIENTE|FIXME|XXX)\b/.test(texto), "quedan marcadores pendientes (TODO/PENDIENTE/FIXME/XXX)");

  return resumen;
}

// ── Ejecución ───────────────────────────────────────────────────────────────
console.log("== Puerta de las rutas ML Engineer (4 mundos) ==");
if (fuente) console.log(`Fuente: ${join(PORTAL, "itinerarios.json")} (${fuente.size} itinerarios ml-ingeniero)`);
else console.log("AVISO: sin itinerarios del portal; solo se comprueba la estructura y los ficheros locales.");
if (catalogo) console.log(`Catálogo: ${join(PORTAL, "sitio", "proyectos.js")} (${catalogo.size} proyectos)`);
else console.log("AVISO: sin catálogo del portal; se omite la comprobación de los ids de proyecto.");

let resumen = [];
if (check(existsSync(DOC), "falta proyectos/RUTAS-ML-ENGINEER.md")) {
  const texto = readFileSync(DOC, "utf8");
  resumen = comprobarDocumento(texto);
  console.log("");
  for (const r of resumen) {
    console.log(
      `Ruta ${r.numero}  ${r.ok ? "OK   " : "FALLA"}  ${r.comprobaciones} comprobaciones · ` +
        `${r.conceptos} conceptos (${r.unicos} únicos) · ${r.proyectos} proyectos · ${r.nivel}`,
    );
  }
}

console.log("\n== Resumen ==");
console.log(`rutas comprobadas: ${resumen.length}/${RUTAS.length}`);
console.log(`conceptos enlazados: ${resumen.reduce((a, x) => a + x.conceptos, 0)}`);
console.log(`proyectos citados: ${resumen.reduce((a, x) => a + x.proyectos, 0)}`);
console.log(`comprobaciones: ${comprobaciones}`);
if (avisos.length) {
  console.log(`avisos: ${avisos.length}`);
  for (const a of avisos) console.log(`  · ${a}`);
}
if (fallos.length === 0) {
  console.log("RESULTADO: VERDE — todas las comprobaciones pasan");
  process.exit(0);
}
console.log(`RESULTADO: ROJO — ${fallos.length} comprobación(es) sin cumplir:`);
for (const f of fallos) console.log(`  - ${f}`);
process.exit(1);
