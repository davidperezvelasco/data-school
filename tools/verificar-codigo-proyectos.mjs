#!/usr/bin/env node
// Puerta del código ejecutable de los proyectos: comprueba que cada proyecto tiene su carpeta
// descargable, su README, sus datos de ejemplo, su verificador y su ZIP, y (con --ejecutar) que el
// verificador del proyecto devuelve 0. Contrato: proyectos/COMO-DAR-CODIGO.md
//
// Uso:
//   node tools/verificar-codigo-proyectos.mjs
//   node tools/verificar-codigo-proyectos.mjs --ejecutar
//   node tools/verificar-codigo-proyectos.mjs --solo p66-homelab-docker
//
// Exit 0 solo si no hay fallos.

import { existsSync, readFileSync, readdirSync, statSync } from "node:fs";
import { spawnSync } from "node:child_process";
import { dirname, join, resolve } from "node:path";
import { fileURLToPath } from "node:url";

const RAIZ = resolve(dirname(fileURLToPath(import.meta.url)), "..");
const PROYECTOS = join(RAIZ, "proyectos");
const EJECUTAR = process.argv.includes("--ejecutar");
const iSolo = process.argv.indexOf("--solo");
const SOLO = iSolo === -1 ? null : process.argv[iSolo + 1];

let comprobaciones = 0;
const fallos = [];
const ok = (cond, msg) => { comprobaciones++; if (!cond) fallos.push(msg); return !!cond; };

const norm = (s) => String(s || "").replace(/\s+/g, " ").trim();

function buscarFicha(slug) {
  for (const carpeta of readdirSync(PROYECTOS)) {
    const ruta = join(PROYECTOS, carpeta);
    if (!carpeta.startsWith("fichas-") || !statSync(ruta).isDirectory()) continue;
    const ficha = join(ruta, slug + ".md");
    if (existsSync(ficha)) return ficha;
  }
  return null;
}

function enlacesRelativos(texto) {
  const limpio = String(texto).replace(/```[\s\S]*?```/g, "");
  const salida = [];
  for (const m of limpio.matchAll(/\]\(([^)\s]+)\)/g)) {
    const destino = m[1].split("#")[0];
    if (!destino || /^(https?:|mailto:)/i.test(destino)) continue;
    salida.push(destino);
  }
  return salida;
}

function compilarPython(ruta) {
  const r = spawnSync("python", ["-c", `import ast,pathlib;ast.parse(pathlib.Path(${JSON.stringify(ruta)}).read_text(encoding='utf-8'))`], {
    encoding: "utf8",
    timeout: 30000,
  });
  return r.status === 0;
}

const proyectos = readdirSync(PROYECTOS)
  .filter((n) => n.startsWith("p") && statSync(join(PROYECTOS, n)).isDirectory() && existsSync(join(PROYECTOS, n, "codigo")))
  .filter((n) => (SOLO ? n === SOLO : true))
  .sort();

console.log("== Puerta del código ejecutable de los proyectos ==");
console.log(`Proyectos con carpeta codigo/: ${proyectos.length}${SOLO ? ` (solo ${SOLO})` : ""}`);

for (const slug of proyectos) {
  const base = join(PROYECTOS, slug);
  const codigo = join(base, "codigo");
  const antes = comprobaciones;
  const marca = [];
  const f = (msg) => { fallos.push(`${slug}: ${msg}`); marca.push(msg); };
  const c = (cond, msg) => { comprobaciones++; if (!cond) f(msg); return !!cond; };

  // Ficheros obligatorios
  for (const rel of ["README.md", "requirements.txt", "resultados/ejemplo-salida.txt"]) {
    c(existsSync(join(codigo, rel)), `falta codigo/${rel}`);
  }
  const verificador = ["verificar.py", "verificar.ps1"].find((v) => existsSync(join(codigo, v)));
  c(!!verificador, "falta codigo/verificar.py (o .ps1)");

  const dirDatos = join(codigo, "datos-ejemplo");
  c(existsSync(dirDatos) && readdirSync(dirDatos).length > 0, "falta codigo/datos-ejemplo/ con datos");
  const datos = existsSync(dirDatos) ? readdirSync(dirDatos, { recursive: true }).filter((x) => !String(x).endsWith("/")) : [];
  c(datos.length > 0, "datos-ejemplo/ está vacío");

  // Fuentes (sin contar el verificador) y compilación
  const fuentes = readdirSync(codigo, { recursive: true })
    .map((x) => String(x).replace(/\\/g, "/"))
    .filter((x) => /\.(py|ps1|sql|yml|yaml)$/.test(x) && !x.startsWith("datos-ejemplo/") && !/^verificar\./.test(x));
  c(fuentes.length > 0, "no hay código fuente (.py/.sql/.yml/.ps1)");
  for (const fuente of fuentes.filter((x) => x.endsWith(".py"))) {
    c(compilarPython(join(codigo, fuente)), `codigo/${fuente} no compila`);
  }

  // README: instalación, ejecución, verificación y mapa paso → lección
  const readme = existsSync(join(codigo, "README.md")) ? readFileSync(join(codigo, "README.md"), "utf8") : "";
  c(/pip install|no (hay|tiene) dependencias|docker compose/i.test(readme), "el README no explica la instalación");
  c(/docker compose up|python\s+\S+\.py|pwsh|powershell/i.test(readme), "el README no explica cómo ejecutar");
  c(/verificar\.(py|ps1)/i.test(readme), "el README no explica cómo verificar");
  const lecciones = enlacesRelativos(readme).filter((d) => d.includes("../../conceptos/") || d.includes("../conceptos/"));
  c(lecciones.length >= 3, `el README enlaza ${lecciones.length} lecciones; deben ser al menos 3`);
  for (const d of lecciones) {
    c(existsSync(resolve(codigo, d)), `lección enlazada rota: ${d}`);
  }

  // Comentario paso a paso en las fuentes (se incluye el verificador: también es código del proyecto).
  const conComentarios = readdirSync(codigo, { recursive: true })
    .map((x) => String(x).replace(/\\/g, "/"))
    .filter((x) => /\.(py|sql|ps1)$/.test(x) && !x.startsWith("datos-ejemplo/"));
  const textoFuentes = conComentarios
    .map((x) => readFileSync(join(codigo, x), "utf8")).join("\n");
  const pasos = (textoFuentes.match(/#\s*Paso\s+\d+/g) || []).length + (textoFuentes.match(/--\s*Paso\s+\d+/g) || []).length;
  c(pasos >= 5, `las fuentes tienen ${pasos} marcas de paso; deben ser al menos 5`);
  c((textoFuentes.match(/Salida esperada/gi) || []).length >= 3, "faltan «Salida esperada» en los comentarios");
  c((textoFuentes.match(/Si falla|Fallo t[ií]pico/gi) || []).length >= 1, "falta el fallo típico en los comentarios");

  // ZIP descargable
  const zip = join(base, `${slug}-codigo.zip`);
  c(existsSync(zip), `falta ${slug}-codigo.zip (genera con tools/empaquetar-codigo.ps1)`);
  if (existsSync(zip)) c(statSync(zip).size > 1000, `${slug}-codigo.zip está vacío o es sospechosamente pequeño`);

  // Ficha con la sección de código y lecciones
  const ficha = buscarFicha(slug);
  c(!!ficha, "no se encuentra la ficha del proyecto");
  if (ficha) {
    const tf = readFileSync(ficha, "utf8");
    const seccion = /## Código y lecciones por paso([\s\S]*?)## /.exec(tf + "\n## ");
    c(!!seccion, "la ficha no tiene la sección «Código y lecciones por paso»");
    if (seccion) {
      c(seccion[1].includes(`${slug}-codigo.zip`), "la sección no enlaza el ZIP");
      c(seccion[1].includes(`../${slug}/codigo/README.md`), "la sección no enlaza el README del código");
      const leccionesFicha = enlacesRelativos(seccion[1]).filter((d) => d.includes("conceptos/"));
      c(leccionesFicha.length >= 3, `la sección enlaza ${leccionesFicha.length} lecciones; deben ser al menos 3`);
      for (const d of leccionesFicha) c(existsSync(resolve(dirname(ficha), d)), `lección de la ficha rota: ${d}`);
    }
  }

  // Ejecución del verificador del proyecto
  if (EJECUTAR && verificador && verificador.endsWith(".py")) {
    const r = spawnSync("python", [verificador], { cwd: codigo, encoding: "utf8", timeout: 300000 });
    const salida = `${r.stdout || ""}${r.stderr || ""}`;
    c(r.status === 0, `codigo/${verificador} devolvió ${r.status}`);
    c(/RESULTADO:\s*VERDE/i.test(salida), "el verificador del proyecto no termina en «RESULTADO: VERDE»");
    const resumen = (salida.match(/comprobaciones:\s*\d+/) || ["comprobaciones: (sin resumen)"])[0];
    console.log(`\n${slug}  ${marca.length === 0 ? "OK   " : "FALLA"}  ${comprobaciones - antes} comprobaciones · ${resumen}`);
  } else {
    console.log(`${slug}  ${marca.length === 0 ? "OK   " : "FALLA"}  ${comprobaciones - antes} comprobaciones`);
  }
}

console.log("\n== Resumen ==");
console.log(`proyectos: ${proyectos.length}`);
console.log(`comprobaciones: ${comprobaciones}`);
if (fallos.length === 0) {
  console.log("RESULTADO: VERDE — todas las comprobaciones pasan");
  process.exit(0);
}
console.log(`RESULTADO: ROJO — ${fallos.length} comprobación(es) sin cumplir:`);
for (const f of fallos) console.log(`  - ${f}`);
process.exit(1);
