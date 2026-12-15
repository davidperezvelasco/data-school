/* aplicar-marco.cjs — Marco común de Data School (M-15, M-16, M-07).
   UNA definición canónica del marco (cabecera de 60 px, marca, miga «Inicio ›»,
   navegación Temario · Proyectos · Rutas · Progreso, lupa, tema, pie y barra móvil)
   que se inyecta en las 12 maquetas entre marcadores, de forma IDEMPOTENTE.

   Uso:
     node aplicar-marco.cjs            -> aplica (o inserta la primera vez) a las 12
     node aplicar-marco.cjs --forzar   -> rehace la primera inserción (quita marco y
                                          lo vuelve a poner desde el contenido actual)

   Cada maqueta queda autocontenida: el marco CSS y el script tema.js se inlinan en
   el propio HTML (sin red). El tema usa la clave común «ds-tema» (ver tema.js). */

"use strict";

const fs = require("fs");
const path = require("path");

const RAIZ = path.resolve(__dirname, "..", ".."); // .../MAQUETAS
const TEMA_JS = fs.readFileSync(path.join(__dirname, "tema.js"), "utf8").trim();

/* ── Iconos SVG canónicos ─────────────────────────────────────────────── */
const ICONOS = {
  lupa: '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" aria-hidden="true"><circle cx="11" cy="11" r="7"/><path d="m21 21-4.3-4.3"/></svg>',
  luna: '<svg class="marco-tema-luna" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M21 12.8A9 9 0 1 1 11.2 3 7 7 0 0 0 21 12.8Z"/></svg>',
  sol: '<svg class="marco-tema-sol" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" aria-hidden="true"><circle cx="12" cy="12" r="4"/><path d="M12 2v2M12 20v2M4.9 4.9l1.4 1.4M17.7 17.7l1.4 1.4M2 12h2M20 12h2M4.9 19.1l1.4-1.4M17.7 6.3l1.4-1.4"/></svg>',
  temario: '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M4 19.5A2.5 2.5 0 0 1 6.5 17H20V2H6.5A2.5 2.5 0 0 0 4 4.5v15Z"/><path d="M4 19.5A2.5 2.5 0 0 0 6.5 22H20v-5"/></svg>',
  proyectos: '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M3 7a2 2 0 0 1 2-2h4l2 2h8a2 2 0 0 1 2 2v9a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2V7Z"/></svg>',
  rutas: '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="5" cy="19" r="2.5"/><circle cx="19" cy="5" r="2.5"/><path d="M7.5 19H15a3 3 0 0 0 0-6H9a3 3 0 0 1 0-6h1.5"/></svg>',
  progreso: '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" aria-hidden="true"><path d="M4 20V10M10 20V4M16 20v-8M22 20H2"/></svg>'
};

/* ── CSS canónico del marco (clases .marco-*, sin colisión con el contenido) ── */
const MARCO_CSS = `/* Marco común Data School (M-15): cabecera, barra móvil y pie idénticos en las 12 maquetas. */
.marco-saltar {
  position: absolute; left: var(--e-4); top: -60px; z-index: 60;
  background: var(--fondo-panel); color: var(--texto);
  border: 1px solid var(--borde-control); border-radius: var(--radio-md);
  padding: var(--e-2) var(--e-4); font-weight: 700; text-decoration: none;
  transition: top var(--transicion);
}
.marco-saltar:focus-visible { top: var(--e-2); }

.marco-cabecera {
  position: sticky; top: 0; z-index: 50; box-sizing: border-box;
  height: 60px; background: var(--fondo); border-bottom: 1px solid var(--borde);
}
.marco-fila {
  box-sizing: border-box;
  max-width: 1120px; margin: 0 auto; padding: 0 var(--e-5);
  height: 100%; display: flex; align-items: center; gap: var(--e-5);
}
.marco-marca {
  font-family: var(--serif); font-size: var(--t-lg); font-weight: 700;
  color: var(--texto); text-decoration: none; white-space: nowrap; line-height: 1.2;
}
.marco-marca:hover { color: var(--acento-tinta); }

.marco-migas { font-size: var(--t-xs); color: var(--texto-suave); }
.marco-migas ol {
  display: flex; align-items: center; list-style: none; margin: 0; padding: 0; gap: var(--e-1);
}
.marco-migas li { display: inline-flex; align-items: center; gap: var(--e-1); }
.marco-migas .marco-sep { color: var(--texto-suave); }
.marco-migas a { color: var(--texto-suave); text-decoration: none; white-space: nowrap; }
.marco-migas a:hover { color: var(--acento-tinta); text-decoration: underline; }
.marco-migas [aria-current="page"] { color: var(--texto); font-weight: 600; white-space: nowrap; }

.marco-nav { margin-left: auto; }
.marco-nav ul { display: flex; gap: var(--e-1); margin: 0; padding: 0; list-style: none; }
.marco-nav a {
  display: inline-flex; align-items: center; min-height: var(--toque);
  padding: 0 var(--e-3); border-radius: var(--radio-md);
  color: var(--texto); text-decoration: none; font-weight: 600; font-size: var(--t-sm);
  border-bottom: 3px solid transparent; white-space: nowrap;
}
.marco-nav a:hover { color: var(--acento-tinta); background: var(--fondo-suave); }
.marco-nav a[aria-current="page"] { color: var(--acento-tinta); border-bottom-color: var(--acento); }

.marco-acciones { display: flex; gap: var(--e-2); align-items: center; }
.marco-boton {
  display: inline-flex; align-items: center; justify-content: center; gap: var(--e-2);
  min-width: var(--toque); min-height: var(--toque); padding: 0 var(--e-2);
  background: transparent; color: var(--texto); cursor: pointer;
  border: 1px solid var(--borde-control); border-radius: var(--radio-md);
  font: inherit; text-decoration: none;
}
.marco-boton:hover { background: var(--fondo-suave); color: var(--acento-tinta); }
.marco-boton svg { width: 20px; height: 20px; flex: none; }
.marco-boton[aria-current="page"] { color: var(--acento-tinta); border-color: var(--acento); }
.marco-tema-texto { font-size: var(--t-xs); font-weight: 600; white-space: nowrap; }
.marco-tema-sol { display: none; }
html[data-tema="oscuro"] .marco-tema-sol { display: inline-flex; }
html[data-tema="oscuro"] .marco-tema-luna { display: none; }

main [id] { scroll-margin-block-start: 80px; }

.marco-pie {
  margin-top: var(--e-7); border-top: 1px solid var(--borde);
  padding: var(--e-4) var(--e-5) var(--e-5);
}
.marco-pie .marco-pie-inner {
  max-width: 1120px; margin: 0 auto;
  display: flex; flex-wrap: wrap; gap: var(--e-1) var(--e-4);
  color: var(--texto-suave); font-size: var(--t-xs);
}
.marco-pie a { color: var(--acento-tinta); font-weight: 600; text-decoration: none; }
.marco-pie a:hover { text-decoration: underline; }

.marco-barra-movil { display: none; }

@media (max-width: 640px) {
  .marco-nav, .marco-migas, .marco-tema-texto { display: none; }
  body { padding-bottom: 72px; }
  .marco-barra-movil {
    display: flex; position: fixed; left: 0; right: 0; bottom: 0; z-index: 50;
    background: var(--fondo-panel); border-top: 1px solid var(--borde-control);
    padding-bottom: env(safe-area-inset-bottom);
  }
  .marco-barra-movil a {
    flex: 1 1 0; min-height: 56px; min-width: 44px;
    display: flex; flex-direction: column; align-items: center; justify-content: center; gap: 2px;
    color: var(--texto); text-decoration: none; font-size: var(--t-xs); font-weight: 600;
    padding: var(--e-1);
  }
  .marco-barra-movil a svg { width: 20px; height: 20px; }
  .marco-barra-movil a[aria-current="page"] { color: var(--acento-tinta); box-shadow: inset 0 3px 0 var(--acento); }
}

@media (prefers-reduced-motion: reduce) {
  .marco-saltar { transition: none; }
}
`;

/* ── Destinos de la navegación (M-07): producto → maqueta ───────────────── */
const DESTINOS = {
  temario: { href: "06-temario.html", ruta: "#/temario", texto: "Temario", icono: "temario" },
  proyectos: { href: "11-proyectos.html", ruta: "#/proyectos", texto: "Proyectos", icono: "proyectos" },
  rutas: { href: "02-ruta.html", ruta: "#/rutas", texto: "Rutas", icono: "rutas" },
  progreso: { href: "05-progreso.html", ruta: "#/progreso", texto: "Progreso", icono: "progreso" }
};
const ORDEN_NAV = ["temario", "proyectos", "rutas", "progreso"];

/* ── Configuración por maqueta ─────────────────────────────────────────── */
const CONFIG = {
  "01-portada.html":  { miga: "Portada", activo: null },
  "02-ruta.html":     { miga: "Rutas", activo: "rutas" },
  "03-leccion.html":  { miga: "Temario", activo: "temario" },
  "04-proyecto.html": { miga: "Proyectos", activo: "proyectos" },
  "05-progreso.html": { miga: "Progreso", activo: "progreso" },
  "06-temario.html":  { miga: "Temario", activo: "temario" },
  "07-catalogo.html": { miga: "Temario", activo: "temario" },
  "08-casos.html":    { miga: "Casos", activo: null },
  "09-datasets.html": { miga: "Datos para practicar", activo: null },
  "10-buscar.html":   { miga: "Buscar", activo: null, esBuscar: true },
  "11-proyectos.html":{ miga: "Proyectos", activo: "proyectos" },
  "12-404.html":      { miga: "Página no encontrada", activo: null }
};

/* ── Generadores del marco ─────────────────────────────────────────────── */
function attrActivo(activo, clave) {
  return activo === clave ? ' aria-current="page"' : "";
}

function marcoSuperior(cfg) {
  const nav = ORDEN_NAV.map((k) => {
    const d = DESTINOS[k];
    return '        <li><a href="' + d.href + '" data-ruta="' + d.ruta + '"' + attrActivo(cfg.activo, k) + ">" + d.texto + "</a></li>";
  }).join("\n");
  const lupaActual = cfg.esBuscar ? ' aria-current="page"' : "";
  return '<!--marco:inicio-->\n' +
    '<a class="marco-saltar" href="#principal">Saltar al contenido</a>\n' +
    '<header class="marco-cabecera">\n' +
    '  <div class="marco-fila">\n' +
    '    <a class="marco-marca" href="01-portada.html" data-ruta="#/">Data School</a>\n' +
    '    <nav class="marco-migas" aria-label="Migas de pan">\n' +
    '      <ol>\n' +
    '        <li><a href="01-portada.html" data-ruta="#/">Inicio</a></li>\n' +
    '        <li class="marco-sep" aria-hidden="true">›</li>\n' +
    '        <li><span aria-current="page">' + cfg.miga + "</span></li>\n" +
    "      </ol>\n" +
    "    </nav>\n" +
    '    <nav class="marco-nav" aria-label="Navegación principal">\n' +
    "      <ul>\n" + nav + "\n      </ul>\n" +
    "    </nav>\n" +
    '    <div class="marco-acciones">\n' +
    '      <a class="marco-boton" href="10-buscar.html" data-ruta="#/buscar" aria-label="Buscar en Data School"' + lupaActual + ">\n" +
    "        " + ICONOS.lupa + "\n" +
    "      </a>\n" +
    '      <button type="button" class="marco-boton" id="marco-tema" aria-pressed="false" aria-label="Cambiar a modo oscuro">\n' +
    "        " + ICONOS.luna + "\n" +
    "        " + ICONOS.sol + "\n" +
    '        <span class="marco-tema-texto" id="marco-tema-texto">Modo oscuro</span>\n' +
    "      </button>\n" +
    "    </div>\n" +
    "  </div>\n" +
    "</header>\n" +
    "<!--marco:fin-->";
}

function marcoInferior(cfg) {
  const barra = ORDEN_NAV.map((k) => {
    const d = DESTINOS[k];
    return '  <a href="' + d.href + '" data-ruta="' + d.ruta + '"' + attrActivo(cfg.activo, k) + ">\n" +
      "    " + ICONOS[d.icono] + "\n" +
      "    " + d.texto + "\n" +
      "  </a>";
  }).join("\n");
  return "<!--marco:pie:inicio-->\n" +
    '<footer class="marco-pie">\n' +
    '  <div class="marco-pie-inner">\n' +
    "    <span>Data School, un proyecto personal de aprendizaje de datos e IA.</span>\n" +
    "    <span>Datos sintéticos CC0-1.0 o reales con licencia indicada.</span>\n" +
    '    <a href="08-casos.html" data-ruta="#/casos">Casos</a>\n' +
    '    <a href="09-datasets.html" data-ruta="#/datasets">Datos para practicar</a>\n' +
    '    <a href="01-portada.html#como-se-verifica" data-ruta="#/?seccion=como-se-verifica">Cómo se verifica</a>\n' +
    "  </div>\n" +
    "</footer>\n" +
    '<nav class="marco-barra-movil" aria-label="Navegación principal en móvil">\n' +
    barra + "\n" +
    "</nav>\n" +
    "<!--marco:pie:fin-->";
}

const MARCO_CSS_BLOQUE = "<!--marco:css:inicio-->\n<style id=\"marco-css\">\n" + MARCO_CSS + "\n</style>\n<!--marco:css:fin-->";
const MARCO_JS_BLOQUE = "<!--marco:js:inicio-->\n<script id=\"marco-js\">\n" + TEMA_JS + "\n</script>\n<!--marco:js:fin-->";

/* ── Utilidades de reemplazo por marcadores ────────────────────────────── */
function reemplazarEntre(html, inicio, fin, contenido) {
  const i = html.indexOf(inicio);
  const j = html.indexOf(fin);
  if (i >= 0 && j > i) {
    return html.slice(0, i) + contenido + html.slice(j + fin.length);
  }
  return null;
}

/* ── M-07: reescritura de enlaces estáticos (rutas → maqueta + data-ruta) ── */
function mapearRuta(ruta) {
  const s = ruta.slice(2); // quitar "#/"
  const base = s.split(/[?#]/)[0];
  const partes = base.split("/").filter(Boolean);
  const head = partes[0] || "";
  if (head === "") return { maqueta: "01-portada.html", ruta: ruta };
  if (head === "c") return { maqueta: "03-leccion.html", ruta: ruta };
  if (head === "temario") return { maqueta: "06-temario.html", ruta: ruta };
  if (head === "proyectos") {
    if (partes[1] === "P66") return { maqueta: "04-proyecto.html", ruta: ruta };
    return { maqueta: "11-proyectos.html", ruta: ruta };
  }
  if (head === "rutas") {
    if (partes[1] === "core") return { maqueta: "02-ruta.html", ruta: "#/rutas" };
    const alias = {
      "analista-datos": "analista-de-datos",
      "ingenieria-datos": "ingenieria-de-datos",
      "ciencia-datos": "ciencia-de-datos",
      "ingenieria-ia": "ingenieria-de-ia"
    };
    if (alias[partes[1]]) return { maqueta: "02-ruta.html", ruta: "#/rutas?salida=" + alias[partes[1]] };
    return { maqueta: "02-ruta.html", ruta: ruta };
  }
  if (head === "casos") return { maqueta: "08-casos.html", ruta: ruta };
  if (head === "caso") return { maqueta: "08-casos.html", ruta: "#/casos?id=" + (partes[1] || "") };
  if (head === "datasets") return { maqueta: "09-datasets.html", ruta: ruta };
  if (head === "progreso") return { maqueta: "05-progreso.html", ruta: ruta };
  if (head === "buscar") return { maqueta: "10-buscar.html", ruta: ruta };
  if (head === "como-se-verifica") return { maqueta: "01-portada.html#como-se-verifica", ruta: "#/?seccion=como-se-verifica" };
  return { maqueta: "01-portada.html", ruta: ruta };
}

function arreglarEnlaces(html) {
  // Solo fuera de <script>, para no tocar strings de JS.
  let out = "";
  let restante = html;
  let idx = restante.search(/<script[\s>]/i);
  while (idx >= 0) {
    out += arreglarFragmento(restante.slice(0, idx));
    const fin = restante.indexOf("</script>", idx);
    if (fin < 0) { out += restante.slice(idx); return out; }
    out += restante.slice(idx, fin + "</script>".length);
    restante = restante.slice(fin + "</script>".length);
    idx = restante.search(/<script[\s>]/i);
  }
  out += arreglarFragmento(restante);
  return out;
}
function arreglarFragmento(frag) {
  return frag.replace(/href="(#\/[^"]*)"/g, function (m, ruta) {
    const r = mapearRuta(ruta);
    return 'href="' + r.maqueta + '" data-ruta="' + r.ruta + '"';
  });
}

/* ── Limpieza de JS: quita un bloque por línea de inicio y de fin ───────── */
function quitarBloqueLineas(lines, inicioRe, finRe, n) {
  n = n || 1;
  let start = -1;
  for (let i = 0; i < lines.length; i++) {
    if (inicioRe.test(lines[i].trim())) { start = i; break; }
  }
  if (start < 0) return false;
  let end = -1, visto = 0;
  for (let i = start + 1; i < lines.length; i++) {
    if (finRe.test(lines[i].trim())) { visto++; if (visto === n) { end = i; break; } }
  }
  if (end < 0) return false;
  lines.splice(start, end - start + 1);
  return true;
}

const CIERRE_HANDLER = /^\}\);\s*$/;
const CIERRE_FUNCION = /^\}\s*$/;
const CIERRE_IIFE = /^\}\)\(\);\s*$/;

function limpiarJs(html, nombre) {
  const EOL = html.includes("\r\n") ? "\r\n" : "\n";
  const lines = html.split(/\r?\n/);

  // Tema «btnTema» (03, 06, 07, 10, 11, 12)
  if (["03-leccion.html", "06-temario.html", "07-catalogo.html", "10-buscar.html", "11-proyectos.html", "12-404.html"].includes(nombre)) {
    quitarBloqueLineas(lines, /Tema claro u oscuro/, CIERRE_HANDLER);
  }
  // Tema «btn-tema» (04, 08, 09)
  if (["04-proyecto.html", "08-casos.html", "09-datasets.html"].includes(nombre)) {
    quitarBloqueLineas(lines, /"btn-tema"/, CIERRE_HANDLER);
  }
  // Tema «boton-tema» (02): click + lectura de localStorage
  if (nombre === "02-ruta.html") {
    quitarBloqueLineas(lines, /"boton-tema"/, /^\}\s*catch\s*\(e\)\s*\{\}\s*$/);
  }
  // Tema (05): clave + sincronizar + init + boton-tema + boton-buscar
  if (nombre === "05-progreso.html") {
    const sinClave = [];
    for (const l of lines) if (!/var\s+CLAVE_TEMA\s*=/.test(l.trim())) sinClave.push(l);
    lines.length = 0; Array.prototype.push.apply(lines, sinClave);
    quitarBloqueLineas(lines, /sincronizarBotonTema/, CIERRE_FUNCION);
    quitarBloqueLineas(lines, /function initTema/, CIERRE_IIFE);
    quitarBloqueLineas(lines, /\$\("#boton-tema"\)\.addEventListener/, CIERRE_HANDLER);
    quitarBloqueLineas(lines, /\$\("#boton-buscar"\)\.addEventListener/, CIERRE_HANDLER);
  }
  // Tema + buscador (01)
  if (nombre === "01-portada.html") {
    quitarBloqueLineas(lines, /Tema claro y oscuro/, CIERRE_HANDLER); // solo el click del tema
    quitarBloqueLineas(lines, /Buscador: al abrirlo/, CIERRE_HANDLER);
    // quitar la línea de estado inicial del tema (conserva la de vista)
    const sinTema = [];
    for (const l of lines) {
      if (/params\.get\('tema'\)/.test(l)) continue;
      if (/Estado inicial desde la URL: #oscuro o \?tema=oscuro/.test(l)) continue;
      sinTema.push(l);
    }
    lines.length = 0; Array.prototype.push.apply(lines, sinTema);
  }
  // Buscador desplegable de cabecera (03, 06): dos manejadores (click + keydown)
  if (["03-leccion.html", "06-temario.html"].includes(nombre)) {
    quitarBloqueLineas(lines, /Buscador desplegable/, CIERRE_HANDLER, 2);
  }
  // Botón «buscar» de cabecera que solo enfocaba el campo (07, 11)
  if (["07-catalogo.html", "11-proyectos.html"].includes(nombre)) {
    quitarBloqueLineas(lines, /getElementById\("btnBuscar"\)/, CIERRE_HANDLER);
  }

  return lines.join(EOL);
}

/* ── M-07: enlaces generados por JS (resultados, recuperación, fichas) ── */
function arreglosJsEspecificos(html, nombre) {
  let h = html;
  if (nombre === "07-catalogo.html") {
    h = h.replace(/href="#\/c\/' \+ escapar\(c\.i\) \+ '\?variante=sin-codigo"/, 'href="03-leccion.html"');
    h = h.replace(/var href = c\.sin \? "#\/c\/" \+ escapar\(c\.i\) \+ "\?variante=sin-codigo" : "#\/c\/" \+ escapar\(c\.i\);/, 'var href = "03-leccion.html";');
  }
  if (nombre === "10-buscar.html") {
    h = h.replace(/href="#\/c\/' \+ escapar\(c\.id\) \+ '"/, 'href="03-leccion.html"');
    h = h.replace(/href="#\/proyectos\/' \+ escapar\(p\.id\) \+ '"/, 'href="11-proyectos.html"');
    h = h.replace(/href="#\/casos\?id=' \+ escapar\(c\.id\) \+ '"/, 'href="08-casos.html"');
    h = h.replace(/href="#\/datasets\?id=' \+ escapar\(d\.id\) \+ '"/, 'href="09-datasets.html"');
  }
  if (nombre === "12-404.html") {
    h = h.replace(/href: '#\/proyectos\/P66'/g, "href: '04-proyecto.html'");
    h = h.replace(/href: '#\/proyectos'/g, "href: '11-proyectos.html'");
    h = h.replace(/href: '#\/temario'/g, "href: '06-temario.html'");
    h = h.replace(/href: '#\/'/g, "href: '01-portada.html'");
    h = h.replace(/href="#\/buscar"/g, 'href="10-buscar.html"');
    h = h.replace(/href="#\/"/g, 'href="01-portada.html"');
  }
  return h;
}

/* ── Primera inserción: retira el marco anterior y aplica el nuevo ─────── */
function insercionInicial(html, nombre, cfg) {
  // 1) Retirar piezas del marco anterior (sin romper el contenido).
  html = html.replace(/<a\b[^>]*class="saltar"[^>]*>[\s\S]*?<\/a>\s*/, "");
  // solo la cabecera del marco (clase .cabecera/.site-header); nunca el <header> de contenido
  html = html.replace(/<header\b[^>]*class="(cabecera|site-header)"[^>]*>[\s\S]*?<\/header>\s*/, "");
  // el buscador de 01 está fuera de la cabecera
  if (nombre === "01-portada.html") {
    html = html.replace(/<div class="buscador" id="buscador"[^>]*>[\s\S]*?\n<\/div>\s*/, "");
  }
  // migas de contenido (nav o párrafo)
  html = html.replace(/<nav\b[^>]*class="migas"[^>]*>[\s\S]*?<\/nav>\s*/, "");
  html = html.replace(/<p\b[^>]*class="migas"[^>]*>[\s\S]*?<\/p>\s*/, "");
  // pie y barra móvil anteriores
  html = html.replace(/<footer\b[\s\S]*?<\/footer>\s*/, "");
  html = html.replace(/<nav\b[^>]*class="barra-movil"[^>]*>[\s\S]*?<\/nav>\s*/, "");

  // 2) Limpiar el JS de tema/buscador antiguo.
  html = limpiarJs(html, nombre);

  // 3) Reescritura de enlaces estáticos (M-07).
  html = arreglarEnlaces(html);

  // 3b) Enlaces generados por JS (M-07).
  html = arreglosJsEspecificos(html, nombre);

  // 4) Insertar marco: CSS en head, cabecera tras <body>, pie tras </main>, JS antes de </body>.
  html = html.replace(/<\/head>/, MARCO_CSS_BLOQUE + "\n</head>");
  html = html.replace(/<body([^>]*)>/, "<body$1>\n" + marcoSuperior(cfg));
  // El pie va justo después de </main>
  html = html.replace(/<\/main>/, "</main>\n" + marcoInferior(cfg));
  html = html.replace(/<\/body>/, MARCO_JS_BLOQUE + "\n</body>");

  return html;
}

/* ── Aplicación idempotente sobre marcadores existentes ────────────────── */
function aplicarIdempotente(html, cfg) {
  let h = reemplazarEntre(html, "<!--marco:css:inicio-->", "<!--marco:css:fin-->", MARCO_CSS_BLOQUE);
  if (h !== null) html = h;
  h = reemplazarEntre(html, "<!--marco:inicio-->", "<!--marco:fin-->", marcoSuperior(cfg));
  if (h !== null) html = h;
  h = reemplazarEntre(html, "<!--marco:pie:inicio-->", "<!--marco:pie:fin-->", marcoInferior(cfg));
  if (h !== null) html = h;
  h = reemplazarEntre(html, "<!--marco:js:inicio-->", "<!--marco:js:fin-->", MARCO_JS_BLOQUE);
  if (h !== null) html = h;
  return html;
}

/* ── Punto de entrada ──────────────────────────────────────────────────── */
function procesarArchivo(nombre, forzar) {
  const ruta = path.join(RAIZ, nombre);
  let html = fs.readFileSync(ruta, "utf8");
  const cfg = CONFIG[nombre];
  const tieneMarco = html.includes("<!--marco:inicio-->");

  if (forzar && tieneMarco) {
    // Revertir: quitar los bloques del marco para reinsertar desde cero.
    html = html.replace(/<!--marco:css:inicio-->[\s\S]*?<!--marco:css:fin-->\s*/g, "");
    html = html.replace(/<!--marco:inicio-->[\s\S]*?<!--marco:fin-->\s*/g, "");
    html = html.replace(/<!--marco:pie:inicio-->[\s\S]*?<!--marco:pie:fin-->\s*/g, "");
    html = html.replace(/<!--marco:js:inicio-->[\s\S]*?<!--marco:js:fin-->\s*/g, "");
  }

  if (!html.includes("<!--marco:inicio-->")) {
    html = insercionInicial(html, nombre, cfg);
    console.log("PRIMERA INSERCION:", nombre);
  } else {
    html = aplicarIdempotente(html, cfg);
    console.log("REAPLICADO (idempotente):", nombre);
  }

  fs.writeFileSync(ruta, html, "utf8");
}

const forzar = process.argv.includes("--forzar");
const solo = process.argv.indexOf("--solo") >= 0 ? process.argv[process.argv.indexOf("--solo") + 1] : null;

const nombres = solo ? [solo] : Object.keys(CONFIG);
for (const n of nombres) {
  procesarArchivo(n, forzar);
}
console.log("Hecho. Marco aplicado a", nombres.length, "maquetas.");
