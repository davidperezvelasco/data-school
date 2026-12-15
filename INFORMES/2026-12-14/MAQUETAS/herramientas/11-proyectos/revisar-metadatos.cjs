// revisar-metadatos.cjs — qué proyectos carecen de metadatos de proyecto guiado.
const fs = require("fs");
const path = require("path");
const d = JSON.parse(fs.readFileSync(path.join(__dirname, "datos.json"), "utf8"));
const proy = d.proyectos;
const extra = d.extra;
const paq = d.paquetes;

const GUIADO = ["rubrica", "hitos", "roadmap", "criterioTerminado", "referencia", "erronea", "starter", "rutaAprendizaje", "entregable", "tiempoHoras", "roles", "nivel", "resumen", "titulo", "datos", "itinerario"];

const incompletos = {};
for (const id of Object.keys(proy).sort()) {
  const p = proy[id];
  const faltan = GUIADO.filter((f) => p[f] === undefined || p[f] === null || (Array.isArray(p[f]) && p[f].length === 0) || (typeof p[f] === "string" && !p[f].trim()));
  if (faltan.length) incompletos[id] = faltan;
}
console.log("Proyectos con metadatos de guiado incompletos:", Object.keys(incompletos).length);
for (const [id, faltan] of Object.entries(incompletos)) {
  console.log("  " + id + ": falta " + faltan.join(", "));
}

// proyectos con campo paquete propio vs manifiesto
const sinPaquetePropio = Object.keys(proy).filter((id) => !proy[id].paquete);
console.log("\nSin campo 'paquete' propio (pero con ZIP en manifiesto):", sinPaquetePropio.length);

// comprobar coherencia paquete propio vs manifiesto
let dif = 0;
for (const id of Object.keys(proy)) {
  const p = proy[id];
  if (p.paquete && paq[id]) {
    if (p.paquete.archivo !== paq[id].archivo || p.paquete.bytes !== paq[id].bytes || p.paquete.sha256 !== paq[id].sha256) {
      dif++;
      console.log("DIF paquete propio vs manifiesto", id);
    }
  }
}
console.log("Diferencias paquete propio vs manifiesto:", dif);

// roles únicos y su mapeo a salida
const rolesSet = new Set();
for (const id of Object.keys(proy)) for (const r of proy[id].roles || []) rolesSet.add(r);
console.log("\nRoles únicos:", [...rolesSet].join(", "));

// distribución de resultado (tipo de entrega)
const resCount = {};
for (const id of Object.keys(extra)) resCount[extra[id].resultado] = (resCount[extra[id].resultado] || 0) + 1;
console.log("Resultado (tipo):", JSON.stringify(resCount));

// niveles únicos
const niv = {};
for (const id of Object.keys(proy)) niv[proy[id].nivel] = (niv[proy[id].nivel] || 0) + 1;
console.log("Niveles:", JSON.stringify(niv));

// tiempoHoras rango
let minH = 999, maxH = 0;
for (const id of Object.keys(proy)) { const h = proy[id].tiempoHoras; if (h < minH) minH = h; if (h > maxH) maxH = h; }
console.log("tiempoHoras:", minH, "-", maxH);

// hitos y rubrica rangos
let minHi = 999, maxHi = 0, minRu = 999, maxRu = 0;
for (const id of Object.keys(proy)) { const p = proy[id]; const h = (p.hitos||[]).length, r = (p.rubrica||[]).length; minHi=Math.min(minHi,h); maxHi=Math.max(maxHi,h); minRu=Math.min(minRu,r); maxRu=Math.max(maxRu,r); }
console.log("hitos:", minHi, "-", maxHi, "rubrica:", minRu, "-", maxRu);

// proyectos por salida (mapeo roles)
const SALIDAS = { "analista-de-datos": "Analista de datos", "ingeniero-de-datos": "Ingeniería de datos", "cientifico-de-datos": "Ciencia de datos", "ingeniero-de-ia": "Ingeniería de IA" };
const porSalida = {};
for (const id of Object.keys(proy)) for (const r of proy[id].roles || []) { const s = SALIDAS[r]; if (s) (porSalida[s] = porSalida[s] || []).push(id); }
for (const s of Object.keys(porSalida)) console.log("Salida " + s + ":", porSalida[s].length, "proyectos");
