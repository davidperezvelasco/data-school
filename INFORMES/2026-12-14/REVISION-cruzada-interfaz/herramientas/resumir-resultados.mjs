// resumir-resultados.mjs — Resume los hallazgos de resultados-auditoria.json para inspección y reproducción.
import { readFileSync } from "node:fs";

const ruta = "F:\\Proyectos\\data-school\\INFORMES\\2026-12-14\\REVISION-cruzada-interfaz\\herramientas\\resultados-auditoria.json";
const d = JSON.parse(readFileSync(ruta, "utf8"));

console.log("=== META ===");
console.log(JSON.stringify({
  conceptoElegido: d.conceptoElegido,
  redireccionFinanzas: d.redireccionFinanzas,
  regresionesHF1: d.regresionesHF1,
}, null, 2));

console.log("\n=== RESUMEN POR ESCENARIO Y RUTA ===");
for (const [esc, rutas] of Object.entries(d.resultados)) {
  console.log(`\n--- ${esc} ---`);
  for (const [rid, m] of Object.entries(rutas)) {
    const flags = [];
    if (m.fallosTextoCount) flags.push(`txt<4.5:${m.fallosTextoCount}`);
    if (m.fallosControlesCount) flags.push(`ctrl<3:${m.fallosControlesCount}`);
    if (m.cajasBlancasOscuroCount) flags.push(`blancasOsc:${m.cajasBlancasOscuroCount}`);
    if (m.desbordeHorizontalPx > 0) flags.push(`overflowX:${m.desbordeHorizontalPx}px`);
    if (m.cabecera) {
      flags.push(`cab:${m.cabecera.alto}px/filas${m.cabecera.filasHijos}/logoL${m.cabecera.logo?.lineas}/navML${m.cabecera.navMultilinea.length}${m.cabecera.desbordaBarra ? "/DESBORDA" : ""}`);
    }
    if (m.focoMain) {
      flags.push(`mainFoco:${m.focoMain.esMainActivo ? "activo" : m.focoMain.activeElement}(${m.focoMain.outline})`);
    }
    if (m.tactilesBarraMovil.length) {
      const mal = m.tactilesBarraMovil.filter((x) => !x.ok44);
      flags.push(`barraMovil:${m.tactilesBarraMovil.length - mal.length}/${m.tactilesBarraMovil.length}ok`);
    }
    if (m.tactilesCabeceraMovil.length) flags.push(`cabMovil<44:${m.tactilesCabeceraMovil.length}`);
    if (m.tactilesMainBajo44?.length) flags.push(`mainMovil<44:${m.tactilesMainBajo44.length}`);
    if (m.truncados.length) flags.push(`trunc:${m.truncados.length}`);
    if (m.enlacesFinanzas.length) flags.push(`linksFin:${m.enlacesFinanzas.length}`);
    if (m.enlacesCuentaVieja.length) flags.push(`linksOldGH:${m.enlacesCuentaVieja.length}`);
    if (m.imagenesRotas.length) flags.push(`imgRotas:${m.imagenesRotas.length}`);
    if (m.tarjetasProblema.length) flags.push(`tarjProb:${m.tarjetasProblema.length}`);
    if (m.tablaSinDataLabel) flags.push(`tdSinLabel:${m.tablaSinDataLabel}`);
    if (m.consola.length) flags.push(`consola:${m.consola.length}`);
    if (m.redFallos.length) flags.push(`redFallos:${m.redFallos.length}`);
    console.log(`  ${rid.padEnd(20)} | ${flags.join(" | ")}`);
  }
}

console.log("\n=== DETALLE DE FALLOS DE TEXTO (<4.5) AGRUPADOS ===");
const grupoTxt = new Map();
for (const [esc, rutas] of Object.entries(d.resultados)) {
  for (const [rid, m] of Object.entries(rutas)) {
    for (const f of m.fallosTexto) {
      const k = `${f.selector} || ${f.fg} sobre ${f.bg} || ${f.ratio}`;
      if (!grupoTxt.has(k)) grupoTxt.set(k, { ...f, donde: [] });
      grupoTxt.get(k).donde.push(`${rid}(${esc})`);
    }
  }
}
for (const v of [...grupoTxt.values()].sort((a, b) => a.ratio - b.ratio)) {
  console.log(`  ratio=${v.ratio} fg=${v.fg} bg=${v.bg} size=${v.fontSize}px w=${v.fontWeight} grande=${v.esTextoGrande} | ${v.selector} | "${v.texto}" | en: ${v.donde.slice(0, 6).join(", ")}${v.donde.length > 6 ? ` (+${v.donde.length - 6})` : ""}`);
}

console.log("\n=== DETALLE DE FALLOS DE CONTROLES/ICONOS (<3.0) AGRUPADOS ===");
const grupoCtrl = new Map();
for (const [esc, rutas] of Object.entries(d.resultados)) {
  for (const [rid, m] of Object.entries(rutas)) {
    for (const f of m.fallosControles) {
      const k = `${f.tipo} || ${f.selector} || borde=${f.borde} ratioB=${f.ratioBorde ?? f.ratio} fondo=${f.fondoControl}/${f.fondoPadre}`;
      if (!grupoCtrl.has(k)) grupoCtrl.set(k, { ...f, donde: [] });
      grupoCtrl.get(k).donde.push(`${rid}(${esc})`);
    }
  }
}
for (const v of [...grupoCtrl.values()].sort((a, b) => (a.ratioBorde ?? a.ratio ?? 9) - (b.ratioBorde ?? b.ratio ?? 9))) {
  console.log(`  [${v.tipo}] ratioBorde=${v.ratioBorde ?? v.ratio} ratioFondo=${v.ratioFondo ?? "-"} borde=${v.borde ?? v.fg} fondo=${v.fondoControl ?? v.bg}/${v.fondoPadre ?? "-"} | ${v.selector} | "${v.texto}" | en: ${v.donde.slice(0, 4).join(", ")}${v.donde.length > 4 ? ` (+${v.donde.length - 4})` : ""}`);
}

console.log("\n=== CAJAS CLARAS/BLANCAS EN OSCURO ===");
const grupoBlancas = new Map();
for (const [esc, rutas] of Object.entries(d.resultados)) {
  if (!esc.startsWith("oscuro")) continue;
  for (const [rid, m] of Object.entries(rutas)) {
    for (const c of m.cajasBlancasOscuro) {
      const k = `${c.selector} || bg=${c.bg} fg=${c.fg} ratio=${c.ratioTexto}`;
      if (!grupoBlancas.has(k)) grupoBlancas.set(k, { ...c, donde: [] });
      grupoBlancas.get(k).donde.push(`${rid}(${esc})`);
    }
  }
}
for (const v of grupoBlancas.values()) {
  console.log(`  bg=${v.bg} (L=${v.luminancia}) fg=${v.fg} ratio=${v.ratioTexto} | ${v.selector} | "${v.texto}" | en: ${v.donde.slice(0, 6).join(", ")}${v.donde.length > 6 ? ` (+${v.donde.length - 6})` : ""}`);
}

console.log("\n=== DESBORDAMIENTO, TACTILES, TRUNCADOS, TARJETAS, CONSOLA, RED ===");
for (const [esc, rutas] of Object.entries(d.resultados)) {
  for (const [rid, m] of Object.entries(rutas)) {
    if (m.desbordeHorizontalPx > 0) console.log(`  [OVERFLOW] ${rid}(${esc}): +${m.desbordeHorizontalPx}px`, JSON.stringify(m.desbordamientos.slice(0, 5)));
    if (m.tactilesBarraMovil.some((x) => !x.ok44)) console.log(`  [BARRA-MOVIL<44] ${rid}(${esc}):`, JSON.stringify(m.tactilesBarraMovil));
    if (m.tactilesCabeceraMovil.length && rid === "portada") console.log(`  [CAB-MOVIL<44] ${rid}(${esc}):`, JSON.stringify(m.tactilesCabeceraMovil));
    if (m.truncados.length) console.log(`  [TRUNCADO] ${rid}(${esc}):`, JSON.stringify(m.truncados.slice(0, 5)));
    if (m.enlacesFinanzas.length) console.log(`  [LINK-FINANZAS] ${rid}(${esc}):`, JSON.stringify(m.enlacesFinanzas));
    if (m.enlacesCuentaVieja.length) console.log(`  [LINK-OLD-GH] ${rid}(${esc}):`, JSON.stringify(m.enlacesCuentaVieja));
    if (m.imagenesRotas.length) console.log(`  [IMG-ROTA] ${rid}(${esc}):`, JSON.stringify(m.imagenesRotas));
    if (m.tarjetasProblema.length) console.log(`  [TARJETA] ${rid}(${esc}):`, JSON.stringify(m.tarjetasProblema));
    if (m.consola.length) console.log(`  [CONSOLA] ${rid}(${esc}):`, JSON.stringify(m.consola));
    if (m.redFallos.length) console.log(`  [RED] ${rid}(${esc}):`, JSON.stringify(m.redFallos));
  }
}

console.log("\n=== RECORRIDO TAB FOCO ===");
for (const [k, pasos] of Object.entries(d.tabFoco)) {
  const sinAnillo = pasos.filter((p) => p.tag !== "body" && !p.visibleAnillo);
  const bajoContraste = pasos.filter((p) => p.contrasteOutline !== null && p.contrasteOutline < 3.0);
  console.log(`  ${k}: ${pasos.length} pasos, sinAnillo=${sinAnillo.length}, outline<3=${bajoContraste.length}`);
  if (sinAnillo.length) console.log("    sinAnillo:", JSON.stringify(sinAnillo.slice(0, 5)));
  console.log("    muestra:", JSON.stringify(pasos.slice(0, 5)));
}
