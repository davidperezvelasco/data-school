#!/usr/bin/env node
// Lee la biblioteca de guardados de Inforepositorios (Instagram, TikTok, YouTube) y la resume.
//
// Uso:
//   node tools/leer-guardados.mjs            (resumen legible)
//   node tools/leer-guardados.mjs --json     (salida máquina)
//
// Solo lee: no copia guardados a este repositorio ni escribe nada. Ruta del fichero configurable con
// INFOREPOSITORIOS_GUARDADOS. Cuando la biblioteca esté vacía, lo dice y recuerda cómo importarla;
// el proceso de conversión a ideas y concepts está en proyectos/GUARDADOS-A-IDEAS.md.
//
// Salida: 0 si lee la biblioteca (aunque esté vacía); 1 si el fichero no existe o no se puede leer.

import { existsSync, readFileSync } from "node:fs";

const RUTA =
  process.env.INFOREPOSITORIOS_GUARDADOS ||
  "F:\\Inforepositorios\\datos\\guardados\\guardados.json";
const esJson = process.argv.includes("--json");

function salir(datos, codigo = 0) {
  console.log(esJson ? JSON.stringify(datos, null, 2) : typeof datos === "string" ? datos : JSON.stringify(datos, null, 2));
  process.exit(codigo);
}

if (!existsSync(RUTA)) {
  salir(
    esJson
      ? { error: "biblioteca no encontrada", ruta: RUTA }
      : `No existe la biblioteca de guardados en ${RUTA}.\nSe importa en Inforepositorios; ver proyectos/GUARDADOS-A-IDEAS.md.`,
    1
  );
}

let datos;
try {
  datos = JSON.parse(readFileSync(RUTA, "utf8"));
} catch (e) {
  salir(`No se pudo leer ${RUTA}: ${e.message}`, 1);
}

const guardados = Array.isArray(datos.guardados) ? datos.guardados : [];
const porPlataforma = {};
const porColeccion = {};
const porAutor = {};
const conGithub = [];
for (const g of guardados) {
  const plataforma = g.plataforma || "(sin plataforma)";
  porPlataforma[plataforma] = (porPlataforma[plataforma] || 0) + 1;
  const coleccion = g.coleccion || "(sin colección)";
  porColeccion[coleccion] = (porColeccion[coleccion] || 0) + 1;
  const autor = g.autor || "(sin autor)";
  porAutor[autor] = (porAutor[autor] || 0) + 1;
  const enlaces = g.enlaces_github || [];
  if (enlaces.length) conGithub.push({ id: g.id, plataforma, titulo: g.titulo, enlaces });
}

const resumen = {
  ruta: RUTA,
  generado_utc: datos.generado_utc || null,
  total: guardados.length,
  por_plataforma: porPlataforma,
  colecciones: porColeccion,
  autores: porAutor,
  con_enlaces_github: conGithub.length,
  enlaces_github_distintos: new Set(conGithub.flatMap((g) => g.enlaces)).size,
  fuentes: datos.fuentes || [],
};

if (datos.total !== undefined && datos.total !== guardados.length) {
  resumen.aviso = `el fichero declara total ${datos.total} pero hay ${guardados.length} registros`;
}

if (esJson) {
  salir({ ...resumen, guardados: guardados.slice(0, 500), con_github: conGithub }, 0);
}

if (guardados.length === 0) {
  const texto = [
    "Biblioteca de guardados: vacía (0 registros).",
    `Fichero: ${RUTA}`,
    datos.generado_utc ? `Generado: ${datos.generado_utc}` : null,
    "",
    "Cuando haya exportaciones, se importan en Inforepositorios:",
    "  python F:\\Inforepositorios\\scripts\\guardados\\importar_takeout.py --entrada <zip o carpeta>",
    "  python F:\\Inforepositorios\\scripts\\guardados\\importar_takeout.py --entrada <instagram.zip> --plataforma instagram",
    "  python F:\\Inforepositorios\\scripts\\guardados\\importar_takeout.py --entrada <tiktok.zip> --plataforma tiktok",
    "",
    "Después: python F:\\Inforepositorios\\consultar.py \"<tema>\" -n 5 --json --tipo guardado",
    "Y la conversión a ideas y concepts: proyectos/GUARDADOS-A-IDEAS.md",
  ].filter(Boolean);
  salir(texto.join("\n"), 0);
}

const lineas = [
  `Biblioteca de guardados: ${resumen.total} registros`,
  `Fichero: ${RUTA}`,
  "",
  "Por plataforma:",
  ...Object.entries(porPlataforma).map(([k, v]) => `  ${k}: ${v}`),
  "",
  "Colecciones:",
  ...Object.entries(porColeccion)
    .sort((a, b) => b[1] - a[1])
    .map(([k, v]) => `  ${k}: ${v}`),
  "",
  `Con enlaces a GitHub: ${resumen.con_enlaces_github} guardados · ${resumen.enlaces_github_distintos} repositorios distintos`,
  "",
  "Siguiente paso: agrupar por necesidad y convertir a ideas/concepts (proyectos/GUARDADOS-A-IDEAS.md).",
];
salir(lineas.join("\n"), 0);
