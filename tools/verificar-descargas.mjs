#!/usr/bin/env node
// Comprueba que los ZIP descargables de los proyectos son autónomos: se abren, traen lo necesario, su
// README no tiene enlaces muertos al repositorio y (con --ejecutar) su verificador pasa desde el ZIP
// extraído, sin el repositorio alrededor.
//
// Uso:
//   node tools/verificar-descargas.mjs
//   node tools/verificar-descargas.mjs --ejecutar
//   node tools/verificar-descargas.mjs --carpeta <ruta-con-zips>   (por defecto, proyectos/*/)

import { existsSync, readFileSync, readdirSync, statSync, mkdtempSync, rmSync } from "node:fs";
import { join, basename } from "node:path";
import { tmpdir } from "node:os";
import { spawnSync } from "node:child_process";

const RAIZ = process.cwd();
const EJECUTAR = process.argv.includes("--ejecutar");
const iCarpeta = process.argv.indexOf("--carpeta");
const CARPETA = iCarpeta === -1 ? join(RAIZ, "proyectos") : process.argv[iCarpeta + 1];

let comprobaciones = 0;
const fallos = [];
const ok = (cond, msg) => { comprobaciones++; if (!cond) fallos.push(msg); return !!cond; };

function zips() {
  const salida = [];
  // Dos formas de carpeta: proyectos/<slug>/<slug>-codigo.zip (data-school) o una carpeta plana de ZIP
  // (por ejemplo, las copias servidas por el portal en recursos/paquetes).
  const entradas = readdirSync(CARPETA);
  if (entradas.some((f) => f.endsWith(".zip") && statSync(join(CARPETA, f)).isFile())) {
    for (const f of entradas) if (f.endsWith(".zip") && statSync(join(CARPETA, f)).isFile()) salida.push(join(CARPETA, f));
    return salida.sort();
  }
  for (const entrada of entradas) {
    const ruta = join(CARPETA, entrada);
    if (!statSync(ruta).isDirectory()) continue;
    for (const f of readdirSync(ruta)) {
      if (f.endsWith("-codigo.zip")) salida.push(join(ruta, f));
    }
  }
  return salida.sort();
}

function extraer(zip, destino) {
  const r = spawnSync("python", ["-c", "import sys,zipfile; zipfile.ZipFile(sys.argv[1]).extractall(sys.argv[2])", zip, destino], { encoding: "utf8", timeout: 60000 });
  return r.status === 0;
}

const lista = zips();
console.log(`== Descargas autónomas ==\nZIP encontrados: ${lista.length}${EJECUTAR ? " · ejecutando verificadores" : ""}`);

for (const zip of lista) {
  const nombre = basename(zip);
  const etiqueta = nombre.replace(/-codigo\.zip$/, "");
  const antes = comprobaciones;
  const marca = [];
  const c = (cond, msg) => { comprobaciones++; if (!cond) fallos.push(`${nombre}: ${msg}`); if (!cond) marca.push(msg); return !!cond; };
  const tmp = mkdtempSync(join(tmpdir(), "descarga-"));
  try {
    c(extraer(zip, tmp), "el ZIP no se puede extraer");
    const esP65 = existsSync(join(tmp, "p65.py")) && existsSync(join(tmp, "LEEME.md"));
    if (esP65) {
      // El piloto de P65 tiene otra forma: LEEME, CSV en la raíz y controles con --caso, sin verificar.py.
      c(existsSync(join(tmp, "LEEME.md")), "falta LEEME.md");
      c(existsSync(join(tmp, "requirements.txt")), "falta requirements.txt");
      const csvs = readdirSync(tmp).filter((f) => f.endsWith(".csv"));
      c(csvs.length > 0, "falta el CSV de ejemplo");
      c(!existsSync(join(tmp, ".env")), "el ZIP lleva un .env (no debe viajar)");
      const leeme = readFileSync(join(tmp, "LEEME.md"), "utf8");
      c(!/\]\(\.\.\//.test(leeme), "el LEEME conserva enlaces relativos al repositorio");
      c(/pip install|no (hay|tiene) dependencias/i.test(leeme), "el LEEME no explica la instalación");
      c(/--caso/i.test(leeme), "el LEEME no explica los controles");
      if (EJECUTAR) {
        const casos = [
          ["identico", 0, /"decision":\s*"aprobar"/],
          ["invertido", 2, /"decision":\s*"rechazar"/],
          ["sin-id", 3, /ausentes|no cubre|identificador/i],
        ];
        for (const [caso, codigo, patron] of casos) {
          const r = spawnSync("python", ["p65.py", "--caso", caso], { cwd: tmp, encoding: "utf8", timeout: 120000 });
          const salida = `${r.stdout || ""}${r.stderr || ""}`;
          c(r.status === codigo, `p65.py --caso ${caso} devolvió ${r.status} (esperado ${codigo})`);
          c(patron.test(salida), `p65.py --caso ${caso} no da la salida esperada`);
        }
        console.log(`${etiqueta}  ${marca.length ? "FALLA" : "OK   "}  controles: idéntico 0 · invertido 2 · sin-id 3`);
      } else {
        console.log(`${etiqueta}  ${marca.length ? "FALLA" : "OK   "}  (paquete P65)`);
      }
    } else {
      c(existsSync(join(tmp, "README.md")), "falta README.md");
      c(existsSync(join(tmp, "requirements.txt")), "falta requirements.txt");
      const dirDatos = join(tmp, "datos-ejemplo");
      c(existsSync(dirDatos) && readdirSync(dirDatos).length > 0, "falta datos-ejemplo/ con datos");
      c(!existsSync(join(tmp, ".env")), "el ZIP lleva un .env (no debe viajar)");
      const verificador = ["verificar.py", "verificar.ps1"].find((v) => existsSync(join(tmp, v)));
      c(!!verificador, "falta verificar.py");
      if (existsSync(join(tmp, "README.md"))) {
        const readme = readFileSync(join(tmp, "README.md"), "utf8");
        c(!/\]\(\.\.\//.test(readme), "el README conserva enlaces relativos al repositorio");
        c(/pip install|no (hay|tiene) dependencias|docker compose/i.test(readme), "el README no explica la instalación");
        c(/verificar\.(py|ps1)/i.test(readme), "el README no explica cómo verificar");
      }
      if (EJECUTAR && verificador === "verificar.py") {
        const r = spawnSync("python", ["verificar.py"], { cwd: tmp, encoding: "utf8", timeout: 300000 });
        const salida = `${r.stdout || ""}${r.stderr || ""}`;
        c(r.status === 0, `verificar.py del ZIP devolvió ${r.status}`);
        c(/RESULTADO:\s*VERDE/i.test(salida), "el verificador del ZIP no termina en RESULTADO: VERDE");
        const fila = (salida.match(/comprobaciones:\s*\d+/) || ["comprobaciones: (sin resumen)"])[0];
        console.log(`${etiqueta}  ${marca.length ? "FALLA" : "OK   "}  ${fila}`);
      } else {
        console.log(`${etiqueta}  ${marca.length ? "FALLA" : "OK   "}`);
      }
    }
  } finally {
    rmSync(tmp, { recursive: true, force: true });
  }
}

console.log("\n== Resumen ==");
console.log(`comprobaciones: ${comprobaciones}`);
if (!fallos.length) {
  console.log("RESULTADO: VERDE — los ZIP son autónomos y sus verificadores pasan");
  process.exit(0);
}
console.log(`RESULTADO: ROJO — ${fallos.length} fallo(s):`);
for (const f of fallos) console.log(`  - ${f}`);
process.exit(1);
