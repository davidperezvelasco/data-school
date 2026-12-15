// analizar.cjs — extrae el catálogo de proyectos real (proyectos.js + paquetes.js) y lo vuelca a JSON.
const fs = require("fs");
const vm = require("vm");
const path = require("path");

const RAIZ = "F:/Proyectos/ProyectoServidor/aprender";
const proyJS = fs.readFileSync(path.join(RAIZ, "sitio/proyectos.js"), "utf8");
const paqJS = fs.readFileSync(path.join(RAIZ, "web/datos/paquetes.js"), "utf8");
const salidasJS = fs.readFileSync(path.join(RAIZ, "sitio/salidas-paquetes.js"), "utf8");

const paqMatch = paqJS.match(/window\.PAQUETES\s*=\s*(\{[\s\S]*\})/);
const PAQUETES = JSON.parse(paqMatch[1]);

const ctx = { console };
ctx.globalThis = ctx;
ctx.window = ctx;
vm.createContext(ctx);
vm.runInContext(proyJS, ctx, { filename: "proyectos.js" });
vm.runInContext(salidasJS, ctx, { filename: "salidas-paquetes.js" });

const g = ctx.globalThis;
console.log("Exports:", Object.keys(g).filter((k) => k !== "console" && k !== "globalThis").join(", "));

const Proyectos = g.Proyectos || {};
const PROYECTOS = Proyectos.PROYECTOS || [];
const EXTRA = g.PROYECTOS_EXTRA || {};
console.log("Proyectos.PROYECTOS:", PROYECTOS.length);
console.log("PROYECTOS_EXTRA:", Object.keys(EXTRA).length);

const proyMap = {};
for (const p of PROYECTOS) proyMap[p.id] = p;
const proyIds = Object.keys(proyMap).sort();
const paqIds = Object.keys(PAQUETES).sort();
const extraIds = Object.keys(EXTRA).sort();

console.log("ids proyectos:", proyIds.length, "| ids paquetes:", paqIds.length, "| ids extra:", extraIds.length);

const sinPaquete = proyIds.filter((id) => !(id in PAQUETES));
console.log("proyectos sin paquete en manifiesto:", sinPaquete.join(" ") || "(ninguno)");
const paqSinProy = paqIds.filter((id) => !(id in proyMap));
console.log("paquetes sin proyecto:", paqSinProy.join(" ") || "(ninguno)");
const extraSinProy = extraIds.filter((id) => !(id in proyMap));
console.log("extra sin proyecto:", extraSinProy.join(" ") || "(ninguno)");

const conPaquetePropio = proyIds.filter((id) => proyMap[id].paquete);
console.log("proyectos con campo 'paquete' propio:", conPaquetePropio.join(" ") || "(ninguno)");

const cierres = { P66: "Analista de datos", P47: "Ingeniería de datos", P37: "Ciencia de datos", P45: "Ingeniería de IA" };
for (const [id, salida] of Object.entries(cierres)) {
  const p = proyMap[id];
  console.log(`\nCIERRE ${id} -> ${salida}`);
  if (!p) { console.log("  (no existe)"); continue; }
  console.log("  titulo:", p.titulo);
  console.log("  nivel:", p.nivel, "| roles:", JSON.stringify(p.roles), "| ruta:", p.ruta);
  console.log("  extra:", EXTRA[id] ? JSON.stringify(EXTRA[id]) : "no");
}

const muestra = proyMap[proyIds[0]];
console.log("\nCampos de un proyecto:", Object.keys(muestra).join(", "));

const nivelCount = {};
const roleCount = {};
const rutaCount = {};
for (const id of proyIds) {
  const p = proyMap[id];
  nivelCount[p.nivel] = (nivelCount[p.nivel] || 0) + 1;
  for (const r of (p.roles || [])) roleCount[r] = (roleCount[r] || 0) + 1;
  rutaCount[p.ruta] = (rutaCount[p.ruta] || 0) + 1;
}
console.log("\nNiveles:", JSON.stringify(nivelCount));
console.log("Roles:", JSON.stringify(roleCount));
console.log("Rutas:", JSON.stringify(rutaCount));

fs.writeFileSync(path.join(__dirname, "datos.json"), JSON.stringify({ paquetes: PAQUETES, proyectos: proyMap, extra: EXTRA, paqIds, proyIds }, null, 2));
console.log("\nVolcado a datos.json:", proyIds.length, "proyectos");
