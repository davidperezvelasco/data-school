#!/usr/bin/env node
// Puerta de las fichas de proyecto por proyecto (lote de ideas P49–P64 y tanda de portfolio P35–P48).
//
// Uso:
//   node tools/verificar-fichas-proyecto.mjs                       (comprueba los dos lotes)
//   node tools/verificar-fichas-proyecto.mjs --lote portfolio      (solo P35–P48)
//   node tools/verificar-fichas-proyecto.mjs --lote ideas          (solo P49–P64)
//   node tools/verificar-fichas-proyecto.mjs --sin-catalogo        (sin el catálogo del portal)
//
// Qué comprueba, contra la verdad del catálogo del portal (`sitio/proyectos.js`, solo lectura):
//   · las fichas existen con el nombre del índice del lote;
//   · el título y la cabecera (id, ruta, nivel, roles, horas, dataset, API, entregable) son los del
//     catálogo, no una copia a mano que se pueda desviar;
//   · las once secciones están y en orden;
//   · el roadmap son las tres fases, los hitos los 4–6 y la rúbrica los 4–6 criterios con su peso;
//   · la columna % de la rúbrica suma 100;
//   · el criterio de terminado del catálogo aparece literal;
//   · el tamaño del CSV (filas × columnas) coincide con el manifiesto local;
//   · DATOS DECLARADOS (regla de la casa): un proyecto con `datos` de catálogo o tiene el CSV en un
//     manifiesto local o su ficha dice que la copia local está pendiente; un proyecto con `datos: null`
//     declara sus datos propios y su semilla y NO enlaza un CSV; un proyecto sin API dice que solo usa
//     el CSV local;
//   · cada API citada está en el catálogo de APIs con su URL y su nombre;
//   · el hueco del RAG de Inforepositorios está documentado en la ficha, con su comando;
//   · los enlaces relativos resuelven y no quedan marcadores pendientes;
//   · el catálogo del portal cumple la misma regla por su lado (dataset del generador o `datosPropios`).
//
// Exit 0 solo si no hay ningún fallo. Si el catálogo del portal no está montado, avisa y sigue con
// lo que se puede comprobar sin él (`--sin-catalogo` fuerza ese modo).

import { existsSync, readFileSync } from "node:fs";
import { dirname, join, resolve } from "node:path";
import { fileURLToPath } from "node:url";
import { createRequire } from "node:module";

const RAIZ = resolve(dirname(fileURLToPath(import.meta.url)), "..");
const PORTAL = process.env.DATA_SCHOOL_PORTAL || "F:/Proyectos/ProyectoServidor/aprender";
const SIN_CATALOGO = process.argv.includes("--sin-catalogo");
const LOTE = (() => {
  const i = process.argv.indexOf("--lote");
  return i === -1 ? null : (process.argv[i + 1] || "").toLowerCase();
})();

const SECCIONES = [
  "Qué demuestra",
  "Enunciado",
  "Datos y preparación",
  "Roadmap de 3 fases",
  "Hitos",
  "Criterios de terminado",
  "Entregables",
  "Rúbrica",
  "Riesgos típicos",
  "Repositorios que te sirven para esto",
  "Enlaces",
];

/** Las secciones de un lote: los nuevos pueden exigir una sección más (el «cómo se hace»). */
function seccionesDe(lote) {
  const extra = lote.seccionesExtra || [];
  const salida = [];
  for (const s of SECCIONES) {
    if (s === "Roadmap de 3 fases") salida.push(...extra);
    salida.push(s);
  }
  return salida;
}

const ROLES = {
  "cientifico-de-datos": "científico de datos",
  "ingeniero-de-datos": "ingeniero de datos",
  "ingeniero-de-ia": "ingeniero de IA",
};

const LOTES = [
  {
    clave: "ideas",
    nombre: "lote de ideas",
    carpeta: "proyectos/fichas-ideas",
    fichas: [
      ["P49", "p49-empresa-y-sector-con-ratios"],
      ["P50", "p50-modelo-financiero-tres-estados"],
      ["P51", "p51-valoracion-dcf-y-comparables"],
      ["P52", "p52-riesgo-de-credito"],
      ["P53", "p53-dashboard-de-cartera"],
      ["P54", "p54-simulador-de-dados"],
      ["P55", "p55-simulador-de-kelly"],
      ["P56", "p56-backtest-de-media-movil"],
      ["P57", "p57-opciones-black-scholes-y-monte-carlo"],
      ["P58", "p58-ecuacion-de-onda"],
      ["P59", "p59-red-neuronal-desde-cero"],
      ["P60", "p60-regresion-por-kernel"],
      ["P61", "p61-metricas-en-datos-desbalanceados"],
      ["P62", "p62-frenada-de-dos-pilotos"],
      ["P63", "p63-ventana-de-undercut"],
      ["P64", "p64-futbol-probabilidad-y-monte-carlo"],
    ],
    indice: {
      palabras: ["yfinance", "FastF1", "UCI", "Roadmap ML Engineer"],
      enlaces: ["PLANTILLA.md", "../RUTAS-ML-ENGINEER.md"],
      patrones: [/descarta|descartad/i, /nivel/i, /roles/i, /horas/i, /rúbrica/i],
    },
  },
  {
    clave: "portfolio",
    nombre: "tanda de portfolio",
    carpeta: "proyectos/fichas-portfolio",
    fichas: [
      ["P35", "p35-numpy-de-verdad"],
      ["P36", "p36-pandas-sin-perder-filas"],
      ["P37", "p37-scikit-learn-sin-autoengano"],
      ["P38", "p38-xgboost-desequilibrado"],
      ["P39", "p39-embudo-y-cohortes"],
      ["P40", "p40-ab-test-completo"],
      ["P41", "p41-limpieza-con-contrato"],
      ["P42", "p42-ingesta-incremental"],
      ["P43", "p43-nlp-clasico-a-embeddings"],
      ["P44", "p44-llm-por-dentro"],
      ["P45", "p45-rag-sobre-el-temario"],
      ["P46", "p46-agentes-con-herramientas"],
      ["P47", "p47-dag-con-reintentos"],
      ["P48", "p48-imagenes-8x8"],
    ],
    indice: {
      palabras: ["dataset", "API"],
      enlaces: ["../fichas-ideas/PLANTILLA.md", "../RAG-REPOSITORIOS.md"],
      patrones: [/nivel/i, /roles/i, /horas/i, /rúbrica/i],
    },
  },
  {
    clave: "guardados",
    nombre: "lote de guardados",
    carpeta: "proyectos/fichas-guardados",
    // Proyectos nuevos que aún no están en el catálogo del portal: se validan por su propio formato
    // y, si mañana el portal los registra, la misma puerta comprueba además la literalidad.
    permitirSinCatalogo: true,
    seccionesExtra: ["Cómo se hace, paso a paso"],
    fichas: [
      ["P66", "p66-homelab-docker"],
      ["P67", "p67-lakehouse-duckdb"],
      ["P68", "p68-github-fuente-de-datos"],
      ["P69", "p69-auditoria-seguridad"],
      ["P70", "p70-modelos-locales"],
      ["P74", "p74-mapa-biblioteca-guardados"],
    ],
    indice: {
      palabras: ["guardados", "Cómo se hace", "dataset", "API"],
      enlaces: ["../fichas-ideas/PLANTILLA.md", "../RAG-REPOSITORIOS.md"],
      patrones: [/nivel/i, /roles/i, /horas/i, /rúbrica/i, /paso a paso/i],
    },
  },
];

let comprobaciones = 0;
const fallos = [];
const avisos = [];

function check(cond, msg) {
  comprobaciones++;
  if (!cond) fallos.push(msg);
  return cond;
}

const norm = (s) => String(s ?? "").replace(/\s+/g, " ").trim();
const plano = (t) => norm(String(t).split("\n").map((l) => l.replace(/^\s*>\s?/, "")).join("\n"));

function seccion(texto, titulo) {
  const re = new RegExp("^## " + titulo.replace(/[.*+?^${}()|[\]\\]/g, "\\$&") + "\\s*$", "m");
  const m = re.exec(texto);
  if (!m) return null;
  const desde = m.index + m[0].length;
  const resto = texto.slice(desde);
  const fin = resto.search(/^## /m);
  return fin === -1 ? resto : resto.slice(0, fin);
}

function filasTabla(bloque) {
  const filas = [];
  for (const linea of String(bloque || "").split("\n")) {
    const t = linea.trim();
    if (!t.startsWith("|")) continue;
    const celdas = t.replace(/^\|/, "").replace(/\|$/, "").split("|").map(norm);
    if (celdas.every((c) => /^:?-{2,}:?$/.test(c))) continue;
    filas.push(celdas);
  }
  return filas;
}

function cabecera(texto) {
  const corte = texto.search(/^## /m);
  const bloque = corte === -1 ? texto : texto.slice(0, corte);
  const mapa = new Map();
  for (const c of filasTabla(bloque)) if (c.length >= 2) mapa.set(c[0], c.slice(1).join(" | "));
  return mapa;
}

function enlacesRelativos(texto) {
  // Los bloques de código son ejemplos: sus enlaces no se comprueban como si fueran del documento.
  const limpio = String(texto || "").replace(/```[\s\S]*?```/g, "");
  const salida = [];
  for (const m of limpio.matchAll(/\]\(([^)\s]+)\)/g)) {
    const destino = m[1].split("#")[0];
    if (!destino || /^(https?:|mailto:)/i.test(destino)) continue;
    salida.push(destino);
  }
  return salida;
}

// ── Catálogo del portal, manifiestos locales y generador ──────────────────────
let catalogo = null;
let apisCatalogo = null;
let generador = "";
if (!SIN_CATALOGO) {
  try {
    const P = createRequire(import.meta.url)(join(PORTAL, "sitio", "proyectos.js"));
    catalogo = new Map(P.PROYECTOS.map((p) => [p.id, p]));
    apisCatalogo = { ...(P.APIS || {}) };
  } catch (e) {
    avisos.push(`catálogo del portal no disponible en ${PORTAL}: ${e.message}`);
  }
  // El catálogo de APIs completo del portal tiene más fuentes que las citadas por sus proyectos;
  // los lotes nuevos pueden citar cualquiera de sus 37 (p. ej. github-api).
  try {
    const extra = JSON.parse(readFileSync(join(PORTAL, "docs", "apis-gratuitas.json"), "utf8"));
    apisCatalogo = apisCatalogo || {};
    for (const a of extra.apis || []) {
      if (a.id && !apisCatalogo[a.id]) apisCatalogo[a.id] = { nombre: a.nombre, licencia: a.licencia, url: a.url };
    }
  } catch {
    avisos.push("no se pudo leer docs/apis-gratuitas.json del portal");
  }
  try {
    generador = readFileSync(join(PORTAL, "datos", "generar-datasets.mjs"), "utf8");
  } catch {
    avisos.push("no se pudo leer el generador de datasets del portal");
  }
}

const datasets = new Map();
for (const nombre of ["datasets.json", "datasets-nuevos-2026-11-05.json"]) {
  const ruta = join(RAIZ, "datasets", nombre);
  if (!existsSync(ruta)) continue;
  try {
    const m = JSON.parse(readFileSync(ruta, "utf8"));
    for (const c of m.conjuntos || []) if (!datasets.has(c.id)) datasets.set(c.id, c);
  } catch (e) {
    avisos.push(`no se pudo leer datasets/${nombre}: ${e.message}`);
  }
}

// La necesidad con la que se consulta el RAG de Inforepositorios, una sola verdad por proyecto.
const necesidades = new Map();
{
  const ruta = join(RAIZ, "proyectos", "rag-necesidades.json");
  if (!existsSync(ruta)) avisos.push("falta proyectos/rag-necesidades.json");
  else {
    try {
      const m = JSON.parse(readFileSync(ruta, "utf8")).necesidades || {};
      for (const [id, texto] of Object.entries(m)) necesidades.set(id, texto);
    } catch (e) {
      avisos.push(`no se pudo leer proyectos/rag-necesidades.json: ${e.message}`);
    }
  }
}

// ── Comprobaciones por ficha ─────────────────────────────────────────────────
const RUTAS_VALIDAS = new Set(["datos", "ciencia", "quant"]);
const NIVELES_VALIDOS = new Set(["básico", "intermedio", "avanzado"]);
const ROLES_VALIDOS = ["científico de datos", "ingeniero de datos", "ingeniero de IA"];

/** La lección de los proyectos nuevos: «Cómo se hace, paso a paso» tiene que ser ejecutable. */
function comprobarPasos(texto, ok) {
  const pasos = seccion(texto, "Cómo se hace, paso a paso") || "";
  const numerados = (pasos.match(/^\*\*Paso \d+/gm) || []).length + (pasos.match(/^\d+\.\s/gm) || []).length;
  ok(numerados >= 5, `«Cómo se hace» tiene ${numerados} pasos numerados; deben ser al menos 5`);
  ok((pasos.match(/```/g) || []).length >= 4, "«Cómo se hace» necesita al menos dos bloques de código");
  ok(/salida esperada/i.test(pasos), "«Cómo se hace» no dice qué salida se espera de cada paso");
  ok(/docker|python|pip|npm|node|curl|git|sql|duckdb|ollama/i.test(pasos),
    "«Cómo se hace» no trae comandos ejecutables (docker, python, curl, git...)");
  ok(/(fallo típico|error típico|si falla)/i.test(pasos), "«Cómo se hace» no avisa de ningún fallo típico");
}

/** Proyecto nuevo que aún no está en el catálogo del portal: se valida por su propio formato. */
function comprobarGenerica(id, texto, cab, ok) {
  ok(RUTAS_VALIDAS.has(cab.get("Ruta") || ""), `Ruta «${cab.get("Ruta")}» no válida (datos, ciencia o quant)`);
  ok(NIVELES_VALIDOS.has(cab.get("Nivel") || ""), `Nivel «${cab.get("Nivel")}» no válido`);
  const roles = (cab.get("Roles") || "").split(",").map((s) => s.trim()).filter(Boolean);
  ok(roles.length >= 1 && roles.length <= 3 && roles.every((r) => ROLES_VALIDOS.includes(r)),
    `Roles no válidos: «${cab.get("Roles")}»`);
  const tiempo = /(\d+)\s*h/.exec(cab.get("Tiempo") || "");
  ok(tiempo && Number(tiempo[1]) >= 4 && Number(tiempo[1]) <= 20,
    `Tiempo «${cab.get("Tiempo")}» fuera de la horquilla 4–20 h`);
  ok(norm(cab.get("Entregable")).length >= 20, "Entregable demasiado corto para ser observable");

  // Dataset: o datos propios declarados, o un id que exista en los manifiestos.
  const ds = cab.get("Dataset local") || "";
  if (/propios|generad/i.test(ds)) {
    ok(!/\]\([^)]*datasets\/csv\//.test(texto), "sin CSV, la ficha no debe enlazar un CSV");
  } else {
    const ids = [...ds.matchAll(/`([a-z0-9-]+)`/g)].map((m) => m[1]);
    ok(ids.length > 0, "Dataset local sin id de dataset");
    for (const d of ids) {
      const mf = datasets.get(d);
      ok(!!mf, `el dataset «${d}» no está en ningún manifiesto local`);
      if (mf) {
        ok(ds.includes(`${mf.filas} filas`) && ds.includes(`${mf.columnas.length} columnas`),
          `no declara ${mf.filas} filas × ${mf.columnas.length} columnas de «${d}»`);
      }
    }
  }

  // API: cada id entre comillas invertidas tiene que estar en el catálogo de APIs del portal.
  const apiCelda = cab.get("API real") || "";
  const idsApi = [...apiCelda.matchAll(/`([a-z0-9-]+)`/g)].map((m) => m[1]);
  for (const a of idsApi) {
    const info = apisCatalogo && apisCatalogo[a];
    ok(!!info, `la API «${a}» no está en el catálogo del portal`);
    if (info) {
      ok(texto.includes(info.url), `no aparece la URL de ${a} (${info.url})`);
      ok(texto.includes(info.nombre), `no aparece el nombre de la API «${info.nombre}»`);
    }
  }
  if (idsApi.length === 0) ok(/ninguna/i.test(apiCelda), "sin API, la cabecera debe decir «Ninguna»");

  const roadmap = filasTabla(seccion(texto, "Roadmap de 3 fases")).slice(1);
  ok(roadmap.length === 3, `el roadmap tiene ${roadmap.length} fases; deben ser 3`);
  for (const f of roadmap) ok(f.length >= 3 && f.slice(0, 3).every((c) => c.length > 0), "fase del roadmap incompleta");

  const hitos = filasTabla(seccion(texto, "Hitos")).slice(1);
  ok(hitos.length >= 4 && hitos.length <= 6, `hitos: ${hitos.length}; deben ser 4–6`);

  const rubrica = filasTabla(seccion(texto, "Rúbrica")).slice(1);
  ok(rubrica.length >= 4 && rubrica.length <= 6, `rúbrica: ${rubrica.length} criterios; deben ser 4–6`);
  let totalPct = 0;
  for (const r of rubrica) {
    const peso = Number(r[2]);
    ok(peso >= 1 && peso <= 3, `peso de rúbrica «${r[2]}» fuera de 1–3`);
    totalPct += Number(String(r[3] || "").replace(/[^\d.]/g, ""));
  }
  ok(totalPct === 100, `la columna % de la rúbrica suma ${totalPct}; debe sumar 100`);
  ok(/>\s*\*\*Criterio/.test(seccion(texto, "Criterios de terminado") || ""),
    "no hay criterio en cita al principio de «Criterios de terminado»");
}

function comprobarFicha(lote, id, slug) {
  const marca = [];
  const fallo = (msg) => { fallos.push(`${id}: ${msg}`); marca.push(msg); };
  const ok = (cond, msg) => { comprobaciones++; if (!cond) fallo(msg); return !!cond; };

  const ruta = join(RAIZ, lote.carpeta, slug + ".md");
  if (!existsSync(ruta)) {
    fallo(`no existe ${lote.carpeta}/${slug}.md`);
    return marca;
  }
  const texto = readFileSync(ruta, "utf8");
  const p = catalogo ? catalogo.get(id) : null;
  if (!p && !lote.permitirSinCatalogo) {
    ok(false, `el catálogo del portal no tiene ${id} y este lote exige que exista`);
  }

  const primera = texto.split("\n").find((l) => l.startsWith("# ")) || "";
  if (p) {
    ok(primera === `# ${id} · ${p.titulo}`, `título «${primera}» distinto del catálogo «# ${id} · ${p.titulo}»`);
  } else {
    ok(new RegExp(`^# ${id} · `).test(primera), `título sin el id ${id}`);
  }

  const cab = cabecera(texto);
  for (const campo of ["ID", "Ruta", "Nivel", "Roles", "Tiempo", "Dataset local", "API real", "Entregable"]) {
    ok(cab.has(campo), `la cabecera no tiene el campo «${campo}»`);
  }
  if (p) {
    ok(cab.get("ID") === p.id, `cabecera ID «${cab.get("ID")}» ≠ catálogo «${p.id}»`);
    ok(cab.get("Ruta") === p.ruta, `cabecera Ruta «${cab.get("Ruta")}» ≠ catálogo «${p.ruta}»`);
    ok(cab.get("Nivel") === p.nivel, `cabecera Nivel «${cab.get("Nivel")}» ≠ catálogo «${p.nivel}»`);
    const rolesEsperados = (p.roles || []).map((r) => ROLES[r] || r);
    const rolesCelda = (cab.get("Roles") || "").toLowerCase();
    for (const rol of rolesEsperados) ok(rolesCelda.includes(rol.toLowerCase()), `cabecera Roles no nombra «${rol}»`);
    ok(new RegExp(`(^|\\D)${p.tiempoHoras} h`).test(cab.get("Tiempo") || ""), `cabecera Tiempo «${cab.get("Tiempo")}» ≠ «${p.tiempoHoras} h»`);
    ok(norm(cab.get("Entregable")) === norm(p.entregable), "cabecera Entregable distinto del catálogo");
    ok(/^\d{2,4}$/.test(String(p.tiempoHoras)) || p.tiempoHoras >= 4, `tiempo del catálogo fuera de rango (${p.tiempoHoras} h)`);

    // Regla de la casa: dataset donde corresponde, datos propios donde no hay CSV.
    const dsCelda = cab.get("Dataset local") || "";
    if (p.datos) {
      ok(dsCelda.includes("`" + p.datos + "`"), `Dataset local no cita \`${p.datos}\``);
      ok(/CC0-1\.0/.test(dsCelda), "Dataset local no declara CC0-1.0");
      ok(/\d+ filas/.test(dsCelda) && /\d+ columnas/.test(dsCelda), "Dataset local no declara filas y columnas");
      const d = datasets.get(p.datos);
      if (d) {
        ok(dsCelda.includes(String(d.filas)) && dsCelda.includes(String(d.columnas.length)),
          `Dataset local no declara ${d.filas} filas × ${d.columnas.length} columnas del manifiesto`);
      } else {
        ok(/copia local|no está copiado|sin copiar|pendiente de copia/i.test(texto),
          `«${p.datos}» no está en ningún manifiesto local y la ficha no dice que la copia esté pendiente`);
        avisos.push(`${id}: «${p.datos}» sin manifiesto local (copia pendiente declarada)`);
      }
    } else {
      ok(/propios/i.test(dsCelda), "sin CSV, Dataset local debe decir «datos propios»");
      ok(/semilla/i.test(dsCelda), "sin CSV, Dataset local debe declarar la semilla fija");
      ok(plano(texto).includes(norm(p.datosPropios).slice(0, 60)), "no aparece el texto de datosPropios del catálogo");
      ok(!/\]\([^)]*datasets\/csv\//.test(texto), "proyecto sin CSV: la ficha no debe enlazar un CSV");
    }

    // Regla de la casa: si no hay API, se dice.
    const apiCelda = cab.get("API real") || "";
    if ((p.api || []).length === 0) {
      if (p.datos) {
        ok(/ninguna|solo el csv local/i.test(apiCelda), "sin API, la cabecera debe decir «Ninguna: solo el CSV local»");
        ok(/solo el csv local/i.test(texto), "sin API, la ficha debe decir que solo usa el CSV local");
      } else {
        ok(/ninguna|datos propios|los datos los genera/i.test(apiCelda),
          "sin API ni CSV, la cabecera debe decir que los datos los genera el propio proyecto");
      }
    }
    for (const apiId of p.api || []) {
      ok(apiCelda.includes("`" + apiId + "`"), `API real no cita \`${apiId}\``);
      const api = apisCatalogo && apisCatalogo[apiId];
      if (api) {
        ok(texto.includes(api.url), `no aparece la URL de ${apiId} (${api.url})`);
        ok(texto.includes(api.nombre), `no aparece el nombre de la API «${api.nombre}»`);
      }
    }
  }

  if (!p && lote.permitirSinCatalogo) comprobarGenerica(id, texto, cab, ok);

  let anterior = -1;
  for (const s of seccionesDe(lote)) {
    const pos = texto.indexOf("\n## " + s);
    ok(pos !== -1, `falta la sección «## ${s}»`);
    ok(pos > anterior, `la sección «## ${s}» está fuera de orden`);
    anterior = pos;
  }
  if ((lote.seccionesExtra || []).includes("Cómo se hace, paso a paso")) comprobarPasos(texto, ok);

  // El hueco del RAG de Inforepositorios: consulta real y documentada en todas las fichas.
  const rag = seccion(texto, "Repositorios que te sirven para esto") || "";
  ok(rag.includes("consultar.py"), "la sección de repositorios no documenta `consultar.py`");
  ok(rag.includes("--json"), "la sección de repositorios no documenta la consulta con `--json`");
  ok(rag.includes("sugerir-repos.mjs"), "la sección de repositorios no documenta `tools/sugerir-repos.mjs`");
  ok(/RAG-REPOSITORIOS\.md/.test(rag), "la sección de repositorios no enlaza su documento de uso");
  ok(/\d{4}-\d{2}-\d{2}/.test(rag), "la sección de repositorios no lleva la fecha de la consulta");
  ok(/(https:\/\/github\.com\/|no devolvió)/.test(rag),
    "la sección de repositorios no trae repositorios que sirvan ni dice que la consulta no devolvió ninguno");
  const necesidad = necesidades.get(id);
  if (necesidad) {
    ok(rag.includes(necesidad), `la sección de repositorios no cita la necesidad documentada del proyecto («${necesidad}»)`);
  } else {
    ok(false, `falta la necesidad de ${id} en proyectos/rag-necesidades.json`);
  }

  if (p) {
    const roadmap = filasTabla(seccion(texto, "Roadmap de 3 fases")).slice(1);
    ok(roadmap.length === p.roadmap.length, `roadmap de ${roadmap.length} filas; el catálogo tiene ${p.roadmap.length}`);
    p.roadmap.forEach((f, i) => {
      const fila = roadmap[i] || [];
      ok(norm(fila[0]) === norm(f.fase), `roadmap fase ${i + 1}: «${fila[0]}» ≠ «${f.fase}»`);
      ok(norm(fila[1]) === norm(f.objetivo), `roadmap objetivo ${i + 1} distinto del catálogo`);
      ok(norm(fila[2]) === norm(f.entregable), `roadmap entregable ${i + 1} distinto del catálogo`);
    });

    const hitos = filasTabla(seccion(texto, "Hitos")).slice(1);
    ok(hitos.length === p.hitos.length, `hitos: ${hitos.length} filas; el catálogo tiene ${p.hitos.length}`);
    p.hitos.forEach((h, i) => {
      const fila = hitos[i] || [];
      ok(norm(fila[0]) === norm(h.id), `hito ${i + 1}: id «${fila[0]}» ≠ «${h.id}»`);
      ok(norm(fila[1]) === norm(h.titulo), `hito ${i + 1}: título distinto del catálogo`);
      ok(norm(fila[2]) === norm(h.criterio), `hito ${i + 1}: criterio distinto del catálogo`);
    });

    const rubrica = filasTabla(seccion(texto, "Rúbrica")).slice(1);
    ok(rubrica.length === p.rubrica.length, `rúbrica: ${rubrica.length} criterios; el catálogo tiene ${p.rubrica.length}`);
    const sumaPesos = p.rubrica.reduce((a, r) => a + r.peso, 0);
    let totalPct = 0;
    p.rubrica.forEach((r, i) => {
      const fila = rubrica[i] || [];
      ok(norm(fila[0]) === norm(r.id), `rúbrica ${i + 1}: id «${fila[0]}» ≠ «${r.id}»`);
      ok(norm(fila[1]) === norm(r.criterio), `rúbrica ${i + 1}: criterio distinto del catálogo`);
      ok(Number(fila[2]) === r.peso, `rúbrica ${i + 1}: peso «${fila[2]}» ≠ «${r.peso}»`);
      const pct = Number(String(fila[3] || "").replace(/[^\d.]/g, ""));
      totalPct += pct;
      const esperado = (r.peso / sumaPesos) * 100;
      ok(Math.abs(pct - esperado) <= 1.5, `rúbrica ${i + 1}: % «${fila[3]}» no corresponde al peso ${r.peso}/${sumaPesos}`);
      if (r.automatico) ok(/automátic/i.test(fila[4] || ""), `rúbrica ${i + 1}: debería ser automática`);
      else ok(/autoevaluad/i.test(fila[4] || ""), `rúbrica ${i + 1}: debería ser autoevaluada`);
    });
    ok(totalPct === 100, `la columna % de la rúbrica suma ${totalPct}; debe sumar 100`);

    const criterios = plano(seccion(texto, "Criterios de terminado") || "");
    ok(criterios.includes(norm(p.criterioTerminado)), "no aparece literal el criterio de terminado del catálogo");

    ok(/no (hay|trae|incluye|se puede)|no es|no permite|no está/i.test(texto),
      "no declara ninguna limitación de los datos (qué no trae o qué no permite)");
  }

  for (const destino of enlacesRelativos(texto)) {
    ok(existsSync(join(RAIZ, lote.carpeta, destino)), `enlace relativo roto: ${destino}`);
  }
  ok(!/\b(TODO|PENDIENTE|FIXME|XXX)\b/.test(texto), "quedan marcadores pendientes (TODO/PENDIENTE/FIXME/XXX)");

  return marca;
}

// ── Índices y documentos de apoyo ───────────────────────────────────────────
function comprobarIndice(lote) {
  const ruta = join(RAIZ, lote.carpeta, "README.md");
  if (!check(existsSync(ruta), `falta ${lote.carpeta}/README.md`)) return;
  const texto = readFileSync(ruta, "utf8");

  for (const [id, slug] of lote.fichas) {
    check(texto.includes(id), `${lote.carpeta}: el índice no nombra el proyecto ${id}`);
    check(texto.includes(slug + ".md"), `${lote.carpeta}: el índice no enlaza la ficha ${slug}.md`);
  }
  for (const palabra of lote.indice.palabras) {
    check(texto.includes(palabra), `${lote.carpeta}: el índice no cubre «${palabra}»`);
  }
  for (const patron of lote.indice.patrones) {
    check(patron.test(texto), `${lote.carpeta}: el índice no explica el formato (${patron})`);
  }
  for (const enlace of lote.indice.enlaces) {
    check(texto.includes(enlace), `${lote.carpeta}: el índice no enlaza ${enlace}`);
  }
  for (const destino of enlacesRelativos(texto)) {
    check(existsSync(join(RAIZ, lote.carpeta, destino)), `${lote.carpeta}: enlace relativo roto: ${destino}`);
  }
}

function comprobarApoyo() {
  const rag = join(RAIZ, "proyectos", "RAG-REPOSITORIOS.md");
  check(existsSync(rag), "falta proyectos/RAG-REPOSITORIOS.md");
  if (existsSync(rag)) {
    const t = readFileSync(rag, "utf8");
    for (const palabra of [
      "consultar.py",
      "sugerir-repos.mjs",
      "rag-necesidades.json",
      "guardados",
      "Buscar-Todo.ps1",
    ]) {
      check(t.includes(palabra), `RAG-REPOSITORIOS.md no documenta «${palabra}»`);
    }
    for (const destino of enlacesRelativos(t)) {
      check(existsSync(join(RAIZ, "proyectos", destino)), `RAG-REPOSITORIOS.md: enlace relativo roto: ${destino}`);
    }
  }
  const guardados = join(RAIZ, "proyectos", "GUARDADOS-A-IDEAS.md");
  check(existsSync(guardados), "falta proyectos/GUARDADOS-A-IDEAS.md");
  if (existsSync(guardados)) {
    const t = readFileSync(guardados, "utf8");
    for (const palabra of ["guardados.json", "leer-guardados.mjs", "consultar.py"]) {
      check(t.includes(palabra), `GUARDADOS-A-IDEAS.md no documenta «${palabra}»`);
    }
  }
  check(existsSync(join(RAIZ, "tools", "leer-guardados.mjs")), "falta tools/leer-guardados.mjs");
  const rutas = join(RAIZ, "proyectos", "RUTAS-ML-ENGINEER.md");
  check(existsSync(rutas), "falta proyectos/RUTAS-ML-ENGINEER.md");
  if (existsSync(rutas)) {
    const t = readFileSync(rutas, "utf8");
    for (const id of [
      "ml-ingeniero-1-fundamentos",
      "ml-ingeniero-2-ml-clasico",
      "ml-ingeniero-3-deep-learning",
      "ml-ingeniero-4-mlops",
    ]) check(t.includes(id), `las rutas no citan el itinerario ${id}`);
    for (const destino of enlacesRelativos(t)) {
      check(existsSync(join(RAIZ, "proyectos", destino)), `rutas: enlace relativo roto: ${destino}`);
    }
  }
}

// El mismo invariante que rompía la generación offline del portal: un proyecto con `datos: null` no
// puede acabar pidiendo un CSV, y uno con `datos` tiene que estar en el generador.
function comprobarCatalogo(lotes) {
  if (!catalogo) return;
  const ids = lotes.flatMap((l) => l.fichas.map(([id]) => id));
  let sinDatos = 0;
  for (const id of ids) {
    const p = catalogo.get(id);
    if (!p) { avisos.push(`catálogo: ${id} aún no está en el portal (lote nuevo); se validó por su formato`); continue; }
    if (p.datos) {
      check(generador.includes(`"${p.datos}"`) || generador.includes(`'${p.datos}'`) || generador.includes(`${p.datos}:`),
        `catálogo: «${p.datos}» de ${id} no aparece en el generador del portal`);
    } else {
      sinDatos++;
      check(typeof p.datosPropios === "string" && p.datosPropios.length >= 25,
        `catálogo: ${id} no tiene CSV y le falta «datosPropios» (≥25 caracteres)`);
    }
    for (const apiId of p.api || []) {
      check(apisCatalogo && apisCatalogo[apiId], `catálogo: ${id} cita la API «${apiId}», que no está en el catálogo`);
    }
  }
  console.log(`catálogo: ${ids.length} proyectos documentados · ${sinDatos} sin CSV y con datos propios`);
}

// ── Ejecución ───────────────────────────────────────────────────────────────
const lotes = LOTE ? LOTES.filter((l) => l.clave === LOTE) : LOTES;
if (lotes.length === 0) {
  console.log(`Lote desconocido: «${LOTE}». Usa --lote ideas o --lote portfolio.`);
  process.exit(2);
}

console.log("== Puerta de las fichas de proyecto ==");
if (catalogo) console.log(`Catálogo: ${PORTAL} (${catalogo.size} proyectos)`);
else console.log("AVISO: sin catálogo del portal; solo se comprueba el formato y los datos locales.");

const resumen = [];
for (const lote of lotes) {
  console.log(`\n-- ${lote.nombre} (${lote.carpeta}) --`);
  for (const [id, slug] of lote.fichas) {
    const antes = comprobaciones;
    const marca = comprobarFicha(lote, id, slug);
    resumen.push({ lote: lote.clave, id, hechas: comprobaciones - antes, falla: marca.length > 0 });
    console.log(`${id}  ${marca.length === 0 ? "OK   " : "FALLA"}  ${comprobaciones - antes} comprobaciones`);
  }
  const antesIndice = comprobaciones;
  const fallosAntes = fallos.length;
  comprobarIndice(lote);
  console.log(`índice  ${fallos.length === fallosAntes ? "OK   " : "FALLA"}  ${comprobaciones - antesIndice} comprobaciones`);
}

console.log("\n== Documentos de apoyo y catálogo ==");
const antesApoyo = comprobaciones;
const fallosAntesApoyo = fallos.length;
comprobarApoyo();
console.log(`apoyo   ${fallos.length === fallosAntesApoyo ? "OK   " : "FALLA"}  ${comprobaciones - antesApoyo} comprobaciones`);
comprobarCatalogo(lotes);

console.log("\n== Resumen ==");
const conFicha = resumen.filter((r) => r.hechas > 0).length;
const totalFichas = resumen.length;
console.log(`fichas presentes: ${conFicha}/${totalFichas}`);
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
