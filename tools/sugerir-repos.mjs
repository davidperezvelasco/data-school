#!/usr/bin/env node
// Consulta el RAG local de Inforepositorios para un proyecto con ficha.
//
// Uso:
//   node tools/sugerir-repos.mjs P54              (consulta el RAG y devuelve candidatos)
//   node tools/sugerir-repos.mjs P54 --json       (salida máquina)
//   node tools/sugerir-repos.mjs P54 --limite 5   (5 resultados; por defecto 5)
//   node tools/sugerir-repos.mjs P54 --seco       (no consulta: imprime la orden y la necesidad)
//   node tools/sugerir-repos.mjs --listar         (las 30 necesidades documentadas)
//
// El comando oficial del catálogo es:
//   python F:\Inforepositorios\consultar.py "<necesidad>" -n 5 --json
//
// La necesidad de cada proyecto vive en proyectos/rag-necesidades.json (una sola verdad: la ficha
// cita la misma). El RAG es local, sin red y sin claves. Si el catálogo no está montado o Python
// falla, se cae a la búsqueda manual y se dice; no se inventan resultados.
//
// Salida: 0 si devuelve candidatos o la búsqueda manual; 1 si el catálogo está configurado y falla.

import { existsSync, readFileSync } from "node:fs";
import { execFileSync } from "node:child_process";
import { dirname, resolve } from "node:path";
import { fileURLToPath } from "node:url";

const RAIZ = resolve(dirname(fileURLToPath(import.meta.url)), "..");
const NECESIDADES = resolve(RAIZ, "proyectos", "rag-necesidades.json");
const CONSULTAR = process.env.INFOREPOSITORIOS_CONSULTAR || "F:\\Inforepositorios\\consultar.py";
const args = process.argv.slice(2);
const id = args.find((a) => !a.startsWith("-") && /^P\d{2}$/i.test(a));
const limiteIdx = args.indexOf("--limite");
const limite = limiteIdx === -1 ? 5 : Math.max(1, parseInt(args[limiteIdx + 1], 10) || 5);
const esJson = args.includes("--json");
const seco = args.includes("--seco");

function leerNecesidades() {
  if (!existsSync(NECESIDADES)) return {};
  try {
    return JSON.parse(readFileSync(NECESIDADES, "utf8")).necesidades || {};
  } catch {
    return {};
  }
}

const necesidades = leerNecesidades();

function salir(datos, codigo = 0) {
  if (esJson) console.log(JSON.stringify(datos, null, 2));
  else console.log(typeof datos === "string" ? datos : JSON.stringify(datos, null, 2));
  process.exit(codigo);
}

if (args.includes("--listar") || !id) {
  const lineas = Object.entries(necesidades).map(([k, v]) => `${k}  ${v}`);
  const texto = [
    "Necesidades documentadas por proyecto (proyectos/rag-necesidades.json):",
    ...lineas,
    "",
    "Consulta: python F:\\Inforepositorios\\consultar.py \"<necesidad>\" -n 5 --json",
    "Ayuda: node tools/sugerir-repos.mjs <id> [--json] [--limite N] [--seco]",
  ].join("\n");
  if (args.includes("--listar") && esJson) salir({ total: lineas.length, necesidades }, 0);
  salir(texto, 0);
}

const clave = id.toUpperCase();
const necesidad = necesidades[clave];
if (!necesidad) {
  salir(`El proyecto ${clave} no tiene necesidad documentada en proyectos/rag-necesidades.json.`, 2);
}

const orden = `python "${CONSULTAR}" "${necesidad}" -n ${limite} --json`;
const manual = [
  `Consulta (${clave}): ${necesidad}`,
  `Comando: ${orden}`,
  "",
  "Búsqueda manual si el RAG no está:",
  `  & "F:\\Inforepositorios\\scripts\\Buscar-Todo.ps1" -Texto "${necesidad}"`,
];

if (seco) {
  salir(
    esJson
      ? { proyecto: clave, necesidad, comando: orden, seco: true }
      : [`Proyecto: ${clave}`, `Necesidad: ${necesidad}`, `Comando: ${orden}`].join("\n"),
    0
  );
}

let resultados = [];
let aviso = null;
try {
  const raw = execFileSync("python", [CONSULTAR, necesidad, "-n", String(limite), "--json", "--quiet"], {
    encoding: "utf8",
    maxBuffer: 8 * 1024 * 1024,
    timeout: 180000,
  });
  const datos = JSON.parse(raw);
  aviso = datos.aviso || null;
  resultados = (datos.resultados || []).map((r) => ({
    puesto: r.puesto,
    nombre: r.nombre,
    url: r.url,
    licencia: r.licencia,
    recomendacion: r.recomendacion,
    categoria: r.categoria,
    tipo: r.tipo,
    para_que: r.para_que,
    limite: r.limite,
    ruta_ficha: r.ruta_ficha,
  }));
} catch (e) {
  const motivo = String(e.message || e).split("\n")[0];
  if (esJson) {
    salir({ proyecto: clave, necesidad, comando: orden, error: motivo, manual }, 1);
  }
  console.log(`El RAG no respondió (${motivo}).`);
  console.log("Se cae a la búsqueda manual; no se inventan resultados.\n");
  salir([`Proyecto: ${clave}`, `Necesidad: ${necesidad}`, `Comando: ${orden}`, "", ...manual].join("\n"), 1);
}

const bloque = [
  `Proyecto: ${clave} — ${necesidad}`,
  `Comando: ${orden}`,
  aviso ? `Aviso del índice: ${aviso}` : null,
  "",
  ...resultados.map(
    (r) =>
      `${r.puesto}. ${r.nombre} (${r.licencia}) — ${r.url}\n   ${(r.para_que || "").split("\n")[0].slice(0, 220)}\n   Límite: ${(r.limite || "").split("\n")[0].slice(0, 200)}`
  ),
  "",
  "Para la ficha: pegar solo los que sirvan de verdad, con licencia y límite, y anotar la fecha.",
].filter(Boolean);

if (esJson) {
  salir({ proyecto: clave, necesidad, comando: orden, aviso, resultados }, 0);
}
salir(bloque.join("\n"), 0);
