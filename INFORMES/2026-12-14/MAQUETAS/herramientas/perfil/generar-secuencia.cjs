/* Genera la secuencia única (por id) y el perfil de revisión coherente para M-10.
   Lee F:\Proyectos\data-school\conceptos (frontmatter: id, titulo, fase, nivel, rutas, resumen)
   y la secuencia ya usada por 02-ruta.html (tronco de 14 + cuatro salidas con cierre P66/P47/P37/P45).

   Escribe:
   - herramientas/perfil/secuencia.json  (ids, títulos, fase real, nivel, orden, resumen)
   - el bloque <!--perfil:inicio--> … <!--perfil:fin--> inlined (idempotente) en 01, 02, 05 y 06.

   Uso: node generar-secuencia.cjs
*/
"use strict";
const fs = require("fs");
const path = require("path");

const RAIZ = "F:/Proyectos/data-school";
const CONCEPTOS = path.join(RAIZ, "conceptos");
const MAQUETAS = path.join(RAIZ, "INFORMES", "2026-12-14", "MAQUETAS");
const PERFIL_DIR = path.join(MAQUETAS, "herramientas", "perfil");
const HTMLS = ["01-portada.html", "02-ruta.html", "05-progreso.html", "06-temario.html"];

const FASES = {
  0: "Aprender a aprender",
  1: "Fundamentos matemáticos",
  2: "Inferencia y estadística",
  3: "Python, SQL y herramientas",
  4: "Ingeniería de datos",
  5: "Exploración y series temporales",
  6: "Machine learning clásico",
  7: "Deep learning",
  8: "LLMs e IA generativa",
  9: "Finanzas cuantitativas",
  10: "Algoritmos y estructuras",
  11: "Ingeniería de software",
  12: "Comunicación y carrera"
};

// Secuencia canónica: única fuente de verdad por id (igual que 02-ruta.html).
const TRONCO = [
  "como-estudiar", "entorno-python", "tipos-y-estructuras-python", "ficheros-y-encoding",
  "numpy-fundamentos", "pandas-fundamentos", "notacion-matematica", "probabilidad-axiomas",
  "medidas-de-centralidad", "medidas-de-dispersion", "sql-select-y-filtros", "sql-joins",
  "sql-agregaciones-y-group-by", "train-val-test"
];
const SALIDAS = {
  "analista-de-datos": {
    nombre: "Analista de datos", cierre: "P66", corto: "Analista",
    ids: ["sql-subconsultas-y-cte", "pandas-agrupaciones-y-joins", "calidad-de-datos",
      "storytelling-con-datos", "visualizacion-honesta", "escribir-un-informe"]
  },
  "ingenieria-de-datos": {
    nombre: "Ingeniería de datos", cierre: "P47", corto: "Ing. de datos",
    ids: ["calidad-de-datos", "sql-modelado-y-normalizacion", "oltp-vs-olap", "modelado-dimensional",
      "etl-vs-elt", "contratos-de-datos", "orquestacion-y-dag", "apis-y-peticiones-http",
      "idempotencia-y-reintentos"]
  },
  "ciencia-de-datos": {
    nombre: "Ciencia de datos", cierre: "P37", corto: "Ciencia de datos",
    ids: ["probabilidad-condicional", "missing-data", "imputacion-de-datos", "covarianza-y-correlacion",
      "regresion-lineal", "matriz-de-confusion", "metricas-de-clasificacion", "validacion-cruzada",
      "fuga-de-datos", "pipelines-de-ml"]
  },
  "ingenieria-de-ia": {
    nombre: "Ingeniería de IA", cierre: "P45", corto: "Ing. de IA",
    ids: ["embeddings", "tokenizacion", "como-funciona-un-llm", "prompting", "ventanas-de-contexto",
      "structured-output", "rag-arquitectura", "alucinaciones-y-limites"]
  }
};
const ORDEN = ["analista-de-datos", "ingenieria-de-datos", "ciencia-de-datos", "ingenieria-de-ia"];

// --- Leer frontmatter de todos los conceptos ---
function leerFrontmatter(file) {
  const txt = fs.readFileSync(file, "utf8");
  const m = /^---\r?\n([\s\S]*?)\r?\n---/.exec(txt);
  if (!m) return null;
  const fm = {};
  for (const raw of m[1].split(/\r?\n/)) {
    const idx = raw.indexOf(":");
    if (idx < 0) continue;
    const k = raw.slice(0, idx).trim();
    let v = raw.slice(idx + 1).trim();
    if ((v[0] === '"' && v[v.length - 1] === '"') || (v[0] === "'" && v[v.length - 1] === "'")) {
      v = v.slice(1, -1);
    }
    fm[k] = v;
  }
  return fm;
}

function recogerConceptos() {
  const mapa = {};
  function recorrer(dir) {
    for (const ent of fs.readdirSync(dir, { withFileTypes: true })) {
      const p = path.join(dir, ent.name);
      if (ent.isDirectory()) recorrer(p);
      else if (ent.name.endsWith(".md")) {
        const fm = leerFrontmatter(p);
        if (fm && fm.id) mapa[fm.id] = fm;
      }
    }
  }
  recorrer(CONCEPTOS);
  return mapa;
}

function faseNum(fase) {
  const n = parseInt(String(fase).trim(), 10);
  return Number.isFinite(n) ? n : null;
}

function normalizar(listaIds, mapa, etiqueta) {
  return listaIds.map((id) => {
    const fm = mapa[id];
    if (!fm) throw new Error("Falta concepto en conceptos: " + id + " (" + etiqueta + ")");
    const fase = faseNum(fm.fase);
    if (fase === null) throw new Error("Fase inválida en " + id);
    return {
      id: id,
      titulo: fm.titulo || id,
      fase: fase,
      faseNombre: FASES[fase] || ("Fase " + fase),
      nivel: fm.nivel || "",
      resumen: fm.resumen || ""
    };
  });
}

function construirSecuencia(mapa) {
  const tronco = normalizar(TRONCO, mapa, "tronco");
  const salidas = {};
  for (const slug of ORDEN) {
    const s = SALIDAS[slug];
    salidas[slug] = {
      nombre: s.nombre,
      corto: s.corto,
      cierre: s.cierre,
      pasos: normalizar(s.ids, mapa, slug)
    };
  }
  // total único: ids distintos en tronco + las cuatro salidas (Calidad de datos cuenta una vez)
  const unicos = new Set(TRONCO);
  for (const slug of ORDEN) for (const id of SALIDAS[slug].ids) unicos.add(id);
  return { tronco: tronco, salidas: salidas, orden: ORDEN, fases: FASES, totalUnico: unicos.size };
}

// --- Estados de continuidad (perfil ficticio coherente) ---
function construirPerfil(sec) {
  const t = sec.tronco.map((c) => c.id);
  const de = sec.salidas["ingenieria-de-datos"].pasos.map((c) => c.id);
  const an = sec.salidas["analista-de-datos"].pasos.map((c) => c.id);
  const domTronco = ["como-estudiar", "notacion-matematica", "medidas-de-centralidad", "sql-select-y-filtros"];
  const estados = [
    { id: "sin-datos", etiqueta: "Sin datos", salida: null, vistos: [], dominados: [] },
    { id: "leccion-a-medias", etiqueta: "Lección a medias", salida: null, vistos: t.slice(0, 1), dominados: [] },
    { id: "tronco-12", etiqueta: "Primeros 12 del tronco", salida: null, vistos: t.slice(0, 12), dominados: domTronco },
    { id: "tronco-13", etiqueta: "13 del tronco", salida: null, vistos: t.slice(0, 13), dominados: domTronco },
    { id: "tronco-completo", etiqueta: "Tronco completo", salida: null, vistos: t.slice(0, 14), dominados: domTronco },
    { id: "salida-a-medias", etiqueta: "Tronco + Ing. de datos (5)", salida: "ingenieria-de-datos", vistos: t.slice(0, 14).concat(de.slice(0, 5)), dominados: domTronco.concat(["calidad-de-datos"]) },
    { id: "salida-completa", etiqueta: "Analista completa", salida: "analista-de-datos", vistos: t.slice(0, 14).concat(an), dominados: domTronco.concat(["calidad-de-datos", "storytelling-con-datos"]) }
  ];
  return { estados: estados };
}

// --- Funciones de derivación compartidas (se inlinean con el bloque) ---
function codigoDerivacion() {
  return `
/* Derivación compartida del perfil (M-10). Recibe un estado y devuelve
   numerador, denominador, porcentaje y el siguiente paso derivado. */
window.estadoPerfil = function (id) {
  var es = window.PERFIL.perfil.estados;
  for (var i = 0; i < es.length; i++) if (es[i].id === id) return es[i];
  return es[0];
};
window.derivarPerfil = function (estado) {
  var sec = window.PERFIL.secuencia;
  var visto = {};
  (estado.vistos || []).forEach(function (id) { visto[id] = true; });
  var salida = estado.salida;
  var tronco = sec.tronco;
  var hechosTronco = 0;
  for (var i = 0; i < tronco.length; i++) if (visto[tronco[i].id]) hechosTronco++;
  var totalTronco = tronco.length;
  var pctTronco = totalTronco ? Math.round(100 * hechosTronco / totalTronco) : 0;

  var salidaDatos = salida ? sec.salidas[salida] : null;
  var hechosSalida = 0, totalSalida = 0, pctSalida = 0;
  if (salidaDatos) {
    totalSalida = salidaDatos.pasos.length;
    for (var j = 0; j < salidaDatos.pasos.length; j++) if (visto[salidaDatos.pasos[j].id]) hechosSalida++;
    pctSalida = totalSalida ? Math.round(100 * hechosSalida / totalSalida) : 0;
  }

  var siguiente = null;
  var i, c;
  for (i = 0; i < tronco.length; i++) { c = tronco[i]; if (!visto[c.id]) { siguiente = { tipo: "concepto", tramo: "tronco", posicion: i + 1, total: totalTronco, concepto: c }; break; } }
  if (!siguiente && salidaDatos) {
    var pasos = salidaDatos.pasos;
    for (i = 0; i < pasos.length; i++) { c = pasos[i]; if (!visto[c.id]) { siguiente = { tipo: "concepto", tramo: "salida", posicion: i + 1, total: pasos.length, concepto: c, salida: salida }; break; } }
    if (!siguiente) siguiente = { tipo: "proyecto", salida: salida, cierre: salidaDatos.cierre, nombre: salidaDatos.nombre };
  }
  if (!siguiente) siguiente = { tipo: "elegir-salida" };

  return {
    estado: estado.id,
    etiqueta: estado.etiqueta,
    salida: salida,
    salidaNombre: salidaDatos ? salidaDatos.nombre : null,
    cierre: salidaDatos ? salidaDatos.cierre : null,
    hechosTronco: hechosTronco, totalTronco: totalTronco, pctTronco: pctTronco,
    hechosSalida: hechosSalida, totalSalida: totalSalida, pctSalida: pctSalida,
    siguiente: siguiente
  };
};
window.faseNombre = function (n) { return window.PERFIL.secuencia.fases[String(n)] || ("Fase " + n); };
/* Sella en window.__perfilActual el estado derivado, para que el validador
   lea de las cuatro maquetas el mismo numerador, denominador, porcentaje y
   siguiente paso (ids iguales) sin depender del DOM de cada una. */
window.resumenPerfil = function (d) {
  var s = d.siguiente;
  var sig = s.tipo === "concepto" ? "c:" + s.concepto.id : (s.tipo === "proyecto" ? "p:" + s.cierre : "elegir-salida");
  window.__perfilActual = {
    estado: d.estado,
    tronco: d.hechosTronco + "/" + d.totalTronco,
    pct: d.pctTronco,
    salida: (d.salida || "") + ":" + d.hechosSalida + "/" + d.totalSalida,
    siguiente: sig
  };
  return window.__perfilActual;
};
`;
}

function construirBloque(perfil) {
  const json = JSON.stringify(perfil).replace(/</g, "\\u003c");
  return "<!--perfil:inicio-->\n" +
    "<script id=\"perfil-comun\">\n" +
    "/* Perfil común de revisión (M-10): secuencia única por id + estados de continuidad.\n" +
    "   Generado por herramientas/perfil/generar-secuencia.cjs. No editar a mano. */\n" +
    "window.PERFIL = " + json + ";\n" +
    codigoDerivacion() +
    "</script>\n" +
    "<!--perfil:fin-->";
}

function inyectar(nombre, bloque) {
  const p = path.join(MAQUETAS, nombre);
  let html = fs.readFileSync(p, "utf8");
  const ini = html.indexOf("<!--perfil:inicio-->");
  const fin = html.indexOf("<!--perfil:fin-->");
  if (ini !== -1 && fin !== -1 && fin > ini) {
    html = html.slice(0, ini) + bloque + html.slice(fin + "<!--perfil:fin-->".length);
  } else {
    // Insertar antes del primer <script> de la maqueta (tras el cierre del main/pie, justo antes del script propio).
    const marca = /<!--marco:pie:fin-->/.test(html) ? "<!--marco:pie:fin-->" : "</body>";
    const pos = html.lastIndexOf(marca);
    html = html.slice(0, pos + marca.length) + "\n" + bloque + "\n" + html.slice(pos + marca.length);
  }
  fs.writeFileSync(p, html, "utf8");
  return p;
}

// --- main ---
const mapa = recogerConceptos();
const secuencia = construirSecuencia(mapa);
const perfilEstados = construirPerfil(secuencia);
const perfil = { secuencia: secuencia, perfil: perfilEstados };

fs.mkdirSync(PERFIL_DIR, { recursive: true });
fs.writeFileSync(path.join(PERFIL_DIR, "secuencia.json"), JSON.stringify(perfil, null, 2) + "\n", "utf8");

const bloque = construirBloque(perfil);
for (const h of HTMLS) {
  const p = inyectar(h, bloque);
  console.log("perfil inyectado en " + p);
}

// Resumen de coherencia (se imprime para el que lo pida)
console.log("\nSecuencia: tronco " + secuencia.tronco.length +
  " | salidas " + ORDEN.map((s) => secuencia.salidas[s].pasos.length).join("/") +
  " | total único " + secuencia.totalUnico);
console.log("Estados: " + perfilEstados.estados.map((e) => e.id + "(" + e.vistos.length + " vistos, salida " + (e.salida || "-") + ")").join("  "));
