#!/usr/bin/env node
// Deja los README de un paquete ZIP autónomos: los enlaces relativos a la ficha, los conceptos o los
// datasets del repositorio no existen dentro del ZIP, así que se convierten en su texto. Los enlaces
// internos del propio paquete (datos-ejemplo/, resultados/, etc.) y las URLs se conservan.
//
// Uso: node tools/preparar-readme-zip.mjs <carpeta-temporal-del-paquete>

import { readFileSync, writeFileSync, readdirSync, existsSync } from "node:fs";
import { join, resolve } from "node:path";

const dir = process.argv[2];
if (!dir || !existsSync(dir)) {
  console.error("Uso: node tools/preparar-readme-zip.mjs <carpeta>");
  process.exit(1);
}

let tocados = 0;
for (const nombre of readdirSync(dir)) {
  if (!nombre.endsWith(".md")) continue;
  const ruta = join(dir, nombre);
  let texto = readFileSync(ruta, "utf8");
  let cambios = 0;
  texto = texto.replace(/\[([^\]]+)\]\(([^)\s]+)\)/g, (original, etiqueta, destino) => {
    if (/^(https?:|mailto:|#)/i.test(destino)) return original;
    const soloRuta = destino.split("#")[0];
    if (!soloRuta) return original;
    let decodificada = soloRuta;
    try { decodificada = decodeURIComponent(soloRuta); } catch (e) { /* se queda como está */ }
    if (existsSync(resolve(dir, decodificada))) return original;
    cambios++;
    return etiqueta;
  });
  if (cambios) {
    writeFileSync(ruta, texto, "utf8");
    tocados++;
    console.log(`  ${nombre}: ${cambios} enlaces externos convertidos en texto`);
  }
}
console.log(`  README autónomos: ${tocados} fichero(s) ajustado(s)`);
