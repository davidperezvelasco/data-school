#!/usr/bin/env node
// Genera proyectos/DESCARGAS.md: el índice único de los paquetes de código descargables, con la ficha,
// el README del código, el ZIP y las comprobaciones que declara su salida real.
//
// Uso: node tools/indice-descargas.mjs

import { existsSync, readFileSync, readdirSync, writeFileSync, statSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";

const RAIZ = join(dirname(fileURLToPath(import.meta.url)), "..");
const PROYECTOS = join(RAIZ, "proyectos");
const LOTS = ["fichas-portfolio", "fichas-ideas", "fichas-guardados"];

const fichaDe = (slug) => {
  for (const lote of LOTS) {
    if (existsSync(join(PROYECTOS, lote, `${slug}.md`))) return `${lote}/${slug}.md`;
  }
  return null;
};

const comprobacionesDe = (slug) => {
  const ruta = join(PROYECTOS, slug, "codigo", "resultados", "ejemplo-salida.txt");
  if (!existsSync(ruta)) return null;
  // Algunas salidas se capturaron con redirección de PowerShell en UTF-16LE: se decodifican bien.
  const bytes = readFileSync(ruta);
  let texto;
  if (bytes[0] === 0xff && bytes[1] === 0xfe) texto = bytes.toString("utf16le");
  else if (bytes[0] === 0xfe && bytes[1] === 0xff) texto = bytes.swap16().toString("utf16le");
  else texto = bytes.toString("utf8");
  texto = texto.replace(/^\uFEFF/, "");
  if ((texto.match(/\u0000/g) || []).length > texto.length / 4) {
    texto = bytes.toString("utf16le").replace(/^\uFEFF/, "");
  }
  const m = texto.match(/comprobaciones:\s*(\d+)/) || texto.match(/(\d+)\s+comprobaciones pasan/);
  if (m) return Number(m[1]);
  // Algunos verificadores no repiten el total: se cuentan las líneas OK de la salida real.
  const oks = texto.match(/^OK\s/gm);
  return oks ? oks.length : null;
};

const filas = [];
for (const entrada of readdirSync(PROYECTOS).sort()) {
  if (!/^p\d\d-/.test(entrada)) continue;
  const dir = join(PROYECTOS, entrada);
  if (!statSync(dir).isDirectory()) continue;
  if (!existsSync(join(dir, `${entrada}-codigo.zip`))) continue;
  filas.push({
    slug: entrada,
    ficha: fichaDe(entrada),
    lee: `${entrada}/codigo/README.md`,
    zip: `${entrada}/${entrada}-codigo.zip`,
    comprobaciones: comprobacionesDe(entrada),
  });
}

const total = filas.reduce((s, f) => s + (f.comprobaciones || 0), 0);
const lineas = [
  "# Descargas de código de los proyectos",
  "",
  "**Qué es.** El índice de los paquetes de código descargable: cada fila lleva a la ficha del proyecto, al",
  "README del código (dentro de `codigo/`), al ZIP y a las comprobaciones que su verificador declara en la",
  "salida real. Los paquetes incluyen datos de ejemplo y `verificar.py`, y se ejecutan sin el repositorio",
  "alrededor: `node tools/verificar-descargas.mjs --ejecutar` abre los 35 y ejecuta su verificador.",
  "",
  `**Total: ${filas.length} paquetes · ${total} comprobaciones declaradas.** Generado por`,
  "`tools/indice-descargas.mjs`; no editar a mano.",
  "",
  "| Proyecto | Código | Descarga | Comprobaciones |",
  "| --- | --- | --- | ---: |",
];
for (const f of filas) {
  const proyecto = f.ficha ? `[${f.slug}](${f.ficha})` : f.slug;
  const comp = f.comprobaciones === null ? "—" : f.comprobaciones;
  lineas.push(`| ${proyecto} | [README](${f.lee}) | [ZIP](${f.zip}) | ${comp} |`);
}
lineas.push("");
writeFileSync(join(PROYECTOS, "DESCARGAS.md"), lineas.join("\n"), "utf8");
console.log(`proyectos: ${filas.length} · comprobaciones: ${total} · proyectos/DESCARGAS.md`);
