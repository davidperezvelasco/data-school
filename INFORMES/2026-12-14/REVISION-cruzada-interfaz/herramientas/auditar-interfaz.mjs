// auditar-interfaz.mjs — Auditoría automatizada de interfaz (WCAG, tema oscuro, foco, cabecera,
// desbordamiento, objetivos táctiles, regresiones HF-1, consola y red) sobre web/.
// Uso: node F:\Proyectos\data-school\INFORMES\2026-12-14\REVISION-cruzada-interfaz\herramientas\auditar-interfaz.mjs

import { createServer } from "node:http";
import { readFile, stat, mkdir, writeFile } from "node:fs/promises";
import { join, extname, normalize } from "node:path";
import { createRequire } from "node:module";

const RAIZ_APRENDER = "F:\\Proyectos\\ProyectoServidor\\aprender";
const RAIZ_WEB = join(RAIZ_APRENDER, "web");
const SALIDA_BASE = "F:\\Proyectos\\data-school\\INFORMES\\2026-12-14\\REVISION-cruzada-interfaz";
const DIR_CAPTURAS = join(SALIDA_BASE, "capturas");
const DIR_HERRAMIENTAS = join(SALIDA_BASE, "herramientas");

const require = createRequire(join(RAIZ_APRENDER, "package.json"));
const { chromium } = require("playwright");

const TIPOS = {
  ".html": "text/html; charset=utf-8",
  ".css": "text/css; charset=utf-8",
  ".js": "text/javascript; charset=utf-8",
  ".json": "application/json; charset=utf-8",
  ".webmanifest": "application/manifest+json; charset=utf-8",
  ".zip": "application/zip",
  ".svg": "image/svg+xml",
  ".png": "image/png",
  ".ico": "image/x-icon",
  ".woff2": "font/woff2",
  ".csv": "text/csv; charset=utf-8",
};

async function iniciarServidor() {
  const servidor = createServer(async (req, res) => {
    try {
      const url = new URL(req.url, "http://127.0.0.1");
      let rel = decodeURIComponent(url.pathname);
      if (rel === "/" || rel.endsWith("/")) rel += "index.html";
      const ruta = join(RAIZ_WEB, normalize(rel).replace(/^(\.\.[/\\])+/, ""));
      if (!ruta.startsWith(RAIZ_WEB)) { res.writeHead(403).end("403"); return; }
      const info = await stat(ruta);
      if (!info.isFile()) { res.writeHead(404).end("404"); return; }
      const cuerpo = await readFile(ruta);
      res.writeHead(200, {
        "Content-Type": TIPOS[extname(ruta)] || "application/octet-stream",
        "Cache-Control": "no-store",
      });
      res.end(cuerpo);
    } catch {
      res.writeHead(404, { "Content-Type": "text/plain; charset=utf-8" });
      res.end("404");
    }
  });
  await new Promise((resolve) => servidor.listen(0, "127.0.0.1", resolve));
  const { port } = servidor.address();
  return { servidor, baseUrl: `http://127.0.0.1:${port}` };
}

// Función inyectada en el navegador para medir todo sobre estilos calculados reales.
const MEDIR_PAGINA_FN = ({ tema, ancho, alto, esCasoEstatico }) => {
  const parseRGBA = (str) => {
    if (!str || str === "transparent" || str === "none") return [0, 0, 0, 0];
    const m = str.match(/rgba?\(\s*([\d.]+)\s*[,\s]\s*([\d.]+)\s*[,\s]\s*([\d.]+)(?:\s*[,/]\s*([\d.]+%?))?\s*\)/i);
    if (!m) return null;
    let a = 1;
    if (m[4] !== undefined) a = m[4].endsWith("%") ? parseFloat(m[4]) / 100 : parseFloat(m[4]);
    return [parseFloat(m[1]), parseFloat(m[2]), parseFloat(m[3]), a];
  };

  const blend = (fg, bg) => {
    const a = fg[3];
    return [
      fg[0] * a + bg[0] * (1 - a),
      fg[1] * a + bg[1] * (1 - a),
      fg[2] * a + bg[2] * (1 - a),
      1,
    ];
  };

  const lum = ([r, g, b]) => {
    const f = (v) => {
      v /= 255;
      return v <= 0.03928 ? v / 12.92 : Math.pow((v + 0.055) / 1.055, 2.4);
    };
    return 0.2126 * f(r) + 0.7152 * f(g) + 0.0722 * f(b);
  };

  const contraste = (c1, c2) => {
    if (!c1 || !c2) return null;
    const l1 = lum(c1);
    const l2 = lum(c2);
    return Math.round(((Math.max(l1, l2) + 0.05) / (Math.min(l1, l2) + 0.05)) * 100) / 100;
  };

  const toHex = ([r, g, b]) =>
    "#" + [r, g, b].map((v) => Math.round(v).toString(16).padStart(2, "0")).join("");

  const fondoEfectivo = (el, excluirPropio = false) => {
    const cadena = [];
    let n = excluirPropio ? el.parentElement : el;
    while (n && n.nodeType === 1) {
      const cs = getComputedStyle(n);
      const rgba = parseRGBA(cs.backgroundColor);
      if (rgba && rgba[3] > 0) {
        const op = parseFloat(cs.opacity);
        cadena.push([rgba[0], rgba[1], rgba[2], rgba[3] * (isNaN(op) ? 1 : op)]);
      }
      n = n.parentElement;
    }
    // Base del viewport del navegador (blanco por defecto en light/canvas)
    let res = [255, 255, 255, 1];
    for (let i = cadena.length - 1; i >= 0; i--) {
      res = blend(cadena[i], res);
    }
    return res;
  };

  const opacidadAcumulada = (el) => {
    let op = 1;
    let n = el;
    while (n && n.nodeType === 1) {
      const v = parseFloat(getComputedStyle(n).opacity);
      if (!isNaN(v)) op *= v;
      n = n.parentElement;
    }
    return op;
  };

  const esVisible = (el) => {
    if (!el || el.nodeType !== 1) return false;
    let n = el;
    while (n && n.nodeType === 1) {
      const cs = getComputedStyle(n);
      if (cs.display === "none" || cs.visibility === "hidden" || parseFloat(cs.opacity) === 0) return false;
      if (n.hidden) return false;
      n = n.parentElement;
    }
    const r = el.getBoundingClientRect();
    if (r.width <= 0.5 || r.height <= 0.5) return false;
    // Ignorar enlaces "saltar al contenido" ocultos fuera de pantalla (top < -100 o clip)
    if (el.classList.contains("saltar") && r.bottom <= 0) return false;
    return true;
  };

  const selectorDe = (el) => {
    if (!el || el.nodeType !== 1) return "";
    if (el.id) return `#${el.id}`;
    const partes = [];
    let n = el;
    let profundidad = 0;
    while (n && n.nodeType === 1 && profundidad < 4) {
      let p = n.tagName.toLowerCase();
      if (n.id) {
        partes.unshift(`#${n.id}`);
        break;
      }
      const cls = typeof n.className === "string"
        ? n.className.trim().split(/\s+/).filter(Boolean).slice(0, 3)
        : (n.getAttribute("class") || "").trim().split(/\s+/).filter(Boolean).slice(0, 3);
      if (cls.length) p += "." + cls.join(".");
      partes.unshift(p);
      n = n.parentElement;
      profundidad++;
    }
    return partes.join(" > ");
  };

  const tieneTextoDirecto = (el) => {
    for (const ch of el.childNodes) {
      if (ch.nodeType === 3 && ch.nodeValue.trim().length > 0) return true;
    }
    return false;
  };

  // 1. Contraste de textos (nodos HTML, ::before/::after con texto, y SVG <text>)
  const fallosTexto = [];
  const vistosTexto = new Set();

  const registrarTexto = (el, fgRgba, bgRgba, fontSize, fontWeight, texto, pseudo = "") => {
    const op = opacidadAcumulada(el);
    const fgEfectivo = blend([fgRgba[0], fgRgba[1], fgRgba[2], fgRgba[3] * op], bgRgba);
    const ratio = contraste(fgEfectivo, bgRgba);
    if (ratio === null || ratio >= 4.5) return;
    const grande = fontSize >= 24 || (fontSize >= 18.66 && fontWeight >= 700);
    const sel = selectorDe(el) + pseudo;
    const clave = `${sel}|${toHex(fgEfectivo)}|${toHex(bgRgba)}|${Math.round(fontSize)}`;
    if (vistosTexto.has(clave)) return;
    vistosTexto.add(clave);
    fallosTexto.push({
      selector: sel,
      texto: texto.slice(0, 60),
      fg: toHex(fgEfectivo),
      bg: toHex(bgRgba),
      ratio,
      fontSize: Math.round(fontSize * 10) / 10,
      fontWeight,
      esTextoGrande: grande,
      pasaGrande: grande && ratio >= 3.0,
    });
  };

  const todos = Array.from(document.querySelectorAll("body *"));
  for (const el of todos) {
    if (!esVisible(el)) continue;
    const tag = el.tagName.toLowerCase();
    const cs = getComputedStyle(el);

    if (tag === "text" || tag === "tspan") {
      const txt = (el.textContent || "").trim();
      if (!txt) continue;
      const fill = parseRGBA(cs.fill);
      if (fill && fill[3] > 0) {
        const bg = fondoEfectivo(el.closest("svg") || el);
        registrarTexto(el, fill, bg, parseFloat(cs.fontSize) || 12, parseInt(cs.fontWeight, 10) || 400, txt);
      }
      continue;
    }

    if (tieneTextoDirecto(el)) {
      const txt = Array.from(el.childNodes)
        .filter((c) => c.nodeType === 3)
        .map((c) => c.nodeValue.trim())
        .filter(Boolean)
        .join(" ");
      const fg = parseRGBA(cs.color);
      if (fg && fg[3] > 0) {
        const bg = fondoEfectivo(el);
        registrarTexto(el, fg, bg, parseFloat(cs.fontSize) || 16, parseInt(cs.fontWeight, 10) || 400, txt);
      }
    }

    // Pseudo-elementos ::before y ::after con texto visible
    for (const ps of ["::before", "::after"]) {
      const pcs = getComputedStyle(el, ps);
      const content = pcs.content;
      if (content && content !== "none" && content !== "normal" && content !== '""' && content !== "''") {
        const fg = parseRGBA(pcs.color);
        const pbg = parseRGBA(pcs.backgroundColor);
        if (fg && fg[3] > 0) {
          const baseBg = fondoEfectivo(el);
          const bg = pbg && pbg[3] > 0 ? blend(pbg, baseBg) : baseBg;
          registrarTexto(el, fg, bg, parseFloat(pcs.fontSize) || 14, parseInt(pcs.fontWeight, 10) || 400, content, ps);
        }
      }
    }

    // Placeholder de inputs/textarea
    if ((tag === "input" || tag === "textarea") && el.getAttribute("placeholder")) {
      const pcs = getComputedStyle(el, "::placeholder");
      const fg = parseRGBA(pcs.color);
      if (fg && fg[3] > 0) {
        const bg = fondoEfectivo(el);
        registrarTexto(el, fg, bg, parseFloat(pcs.fontSize) || 16, parseInt(pcs.fontWeight, 10) || 400, `[placeholder] ${el.getAttribute("placeholder")}`, "::placeholder");
      }
    }
  }

  // 2. Contraste de bordes de controles e iconos (< 3:1)
  const fallosControles = [];
  const vistosCtrl = new Set();
  const controlesSel = "button, input:not([type=hidden]), select, textarea, a.boton, a.boton-cuenta, .marca-verificable, #boton-tema, #boton-menu, .codigo-cabecera .copiar";
  for (const el of document.querySelectorAll(controlesSel)) {
    if (!esVisible(el)) continue;
    const cs = getComputedStyle(el);
    const bgParent = fondoEfectivo(el, true);
    const bgSelf = fondoEfectivo(el, false);
    const bw = parseFloat(cs.borderTopWidth) || 0;
    const bStyle = cs.borderTopStyle;
    const bc = parseRGBA(cs.borderTopColor);
    const ratioBg = contraste(bgSelf, bgParent);
    let ratioBorde = null;
    if (bw > 0 && bStyle !== "none" && bc && bc[3] > 0) {
      const bcEf = blend(bc, bgParent);
      ratioBorde = contraste(bcEf, bgParent);
    }
    const sel = selectorDe(el);
    // Falla si tiene borde < 3:1 Y su propio fondo tampoco alcanza 3:1 contra el fondo padre
    const fallaLimites = (ratioBorde !== null && ratioBorde < 3.0) && (ratioBg === null || ratioBg < 3.0);
    if (fallaLimites) {
      const clave = `${sel}|${ratioBorde}|${ratioBg}`;
      if (!vistosCtrl.has(clave)) {
        vistosCtrl.add(clave);
        fallosControles.push({
          tipo: "borde-control",
          selector: sel,
          texto: (el.textContent || el.getAttribute("aria-label") || el.getAttribute("placeholder") || "").trim().slice(0, 40),
          borde: bc ? toHex(blend(bc, bgParent)) : null,
          fondoControl: toHex(bgSelf),
          fondoPadre: toHex(bgParent),
          ratioBorde,
          ratioFondo: ratioBg,
        });
      }
    }
  }

  // Iconos explícitos (tema-icono, barra-inferior spans, svg paths/lines con stroke/fill en botones)
  for (const el of document.querySelectorAll(".tema-icono, #barra-inferior a span, #boton-menu")) {
    if (!esVisible(el)) continue;
    const cs = getComputedStyle(el);
    const fg = parseRGBA(cs.color);
    const bg = fondoEfectivo(el);
    if (fg) {
      const ratio = contraste(blend(fg, bg), bg);
      if (ratio < 3.0) {
        fallosControles.push({
          tipo: "icono",
          selector: selectorDe(el),
          texto: (el.textContent || "").trim(),
          fg: toHex(blend(fg, bg)),
          bg: toHex(bg),
          ratio,
        });
      }
    }
  }

  // 3. Superficies claras/blancas fijas en modo oscuro
  const cajasBlancasOscuro = [];
  if (tema === "oscuro") {
    const vistosCaja = new Set();
    for (const el of todos) {
      if (!esVisible(el)) continue;
      const tag = el.tagName.toLowerCase();
      if (tag === "svg" || el.closest("svg")) continue;
      const cs = getComputedStyle(el);
      const bgRaw = parseRGBA(cs.backgroundColor);
      if (!bgRaw || bgRaw[3] < 0.2) continue;
      const bgEf = fondoEfectivo(el, false);
      const l = lum(bgEf);
      if (l > 0.55) {
        const fg = parseRGBA(cs.color);
        const ratio = fg ? contraste(blend(fg, bgEf), bgEf) : null;
        const sel = selectorDe(el);
        const clave = `${sel}|${toHex(bgEf)}`;
        if (vistosCaja.has(clave)) continue;
        vistosCaja.add(clave);
        cajasBlancasOscuro.push({
          selector: sel,
          bg: toHex(bgEf),
          luminancia: Math.round(l * 1000) / 1000,
          fg: fg ? toHex(blend(fg, bgEf)) : null,
          ratioTexto: ratio,
          texto: (el.textContent || "").trim().slice(0, 50),
        });
      }
    }
  }

  // 4. Cabecera: altura, líneas del logotipo y enlaces nav
  const barra = document.querySelector("#barra-superior");
  let cabecera = null;
  if (barra && esVisible(barra)) {
    const br = barra.getBoundingClientRect();
    const logo = barra.querySelector(".marca-titulo");
    let logoInfo = null;
    if (logo) {
      const lr = logo.getBoundingClientRect();
      const lcs = getComputedStyle(logo);
      // Medir solo nodos visibles dentro del logo (ignorar .marca-nombre sr-only 1x1 en móvil)
      const filasY = [];
      const walker = document.createTreeWalker(logo, NodeFilter.SHOW_TEXT);
      let tn;
      while ((tn = walker.nextNode())) {
        if (!tn.nodeValue.trim()) continue;
        const p = tn.parentElement;
        if (p) {
          const pr = p.getBoundingClientRect();
          if (pr.width <= 2 && pr.height <= 2) continue;
        }
        const range = document.createRange();
        range.selectNodeContents(tn);
        for (const r of Array.from(range.getClientRects()).filter((x) => x.width > 0.5 && x.height > 0.5)) {
          if (!filasY.some((y) => Math.abs(y - r.top) < 4)) filasY.push(r.top);
        }
      }
      logoInfo = {
        alto: Math.round(lr.height * 10) / 10,
        ancho: Math.round(lr.width * 10) / 10,
        whiteSpace: lcs.whiteSpace,
        lineHeight: lcs.lineHeight,
        lineas: filasY.length || 1,
        texto: logo.textContent.trim(),
      };
    }
    const navLinks = Array.from(barra.querySelectorAll(".barra-nav a")).filter(esVisible).map((a) => {
      const r = a.getBoundingClientRect();
      const range = document.createRange();
      range.selectNodeContents(a);
      const rects = Array.from(range.getClientRects()).filter((x) => x.width > 0.5);
      const filasY = [];
      for (const x of rects) if (!filasY.some((y) => Math.abs(y - x.top) < 4)) filasY.push(x.top);
      return { texto: a.textContent.trim(), alto: Math.round(r.height * 10) / 10, lineas: filasY.length };
    });
    const navMultilinea = navLinks.filter((x) => x.lineas > 1);
    // Comprobar si los hijos directos de la cabecera caen en más de 1 fila
    const hijosBarra = Array.from(barra.children).filter(esVisible).map((c) => {
      const r = c.getBoundingClientRect();
      return { sel: selectorDe(c), top: Math.round(r.top), bottom: Math.round(r.bottom), left: Math.round(r.left), right: Math.round(r.right), alto: Math.round(r.height), ancho: Math.round(r.width) };
    });
    const filasBarra = [];
    for (const h of hijosBarra) {
      const cy = (h.top + h.bottom) / 2;
      if (!filasBarra.some((y) => Math.abs(y - cy) < 16)) filasBarra.push(cy);
    }
    cabecera = {
      alto: Math.round(br.height * 10) / 10,
      scrollWidth: barra.scrollWidth,
      clientWidth: barra.clientWidth,
      desbordaBarra: barra.scrollWidth > barra.clientWidth + 1,
      filasHijos: filasBarra.length,
      logo: logoInfo,
      navMultilinea,
      hijos: hijosBarra,
    };
  }

  // 5. Foco en <main> tras navegación
  const main = document.querySelector("#principal") || document.querySelector("main");
  let focoMain = null;
  if (main) {
    const mcs = getComputedStyle(main);
    focoMain = {
      activeElement: document.activeElement ? selectorDe(document.activeElement) : null,
      esMainActivo: document.activeElement === main,
      outline: `${mcs.outlineStyle} ${mcs.outlineWidth} ${mcs.outlineColor}`,
      boxShadow: mcs.boxShadow,
    };
  }

  // 6. Desbordamiento horizontal
  const docScrollW = document.documentElement.scrollWidth;
  const bodyScrollW = document.body.scrollWidth;
  const winW = window.innerWidth;
  const desbordamientos = [];
  if (docScrollW > winW + 1 || bodyScrollW > winW + 1) {
    for (const el of todos) {
      if (!esVisible(el)) continue;
      const r = el.getBoundingClientRect();
      if (r.right > winW + 2) {
        // Ignorar hijos dentro de un contenedor con overflow-x auto/scroll
        let p = el.parentElement;
        let dentroScroll = false;
        while (p && p !== document.body) {
          const ox = getComputedStyle(p).overflowX;
          if (ox === "auto" || ox === "scroll" || ox === "hidden") { dentroScroll = true; break; }
          p = p.parentElement;
        }
        if (!dentroScroll && desbordamientos.length < 15) {
          desbordamientos.push({
            selector: selectorDe(el),
            right: Math.round(r.right * 10) / 10,
            winW,
            exceso: Math.round((r.right - winW) * 10) / 10,
            texto: (el.textContent || "").trim().slice(0, 40),
          });
        }
      }
    }
  }

  // 7. Objetivos táctiles < 44 px (barra móvil, cabecera en móvil, y resumen en main)
  const tactilesBarraMovil = [];
  const barraInf = document.querySelector("#barra-inferior");
  if (barraInf && esVisible(barraInf)) {
    for (const a of barraInf.querySelectorAll("a, button")) {
      const r = a.getBoundingClientRect();
      tactilesBarraMovil.push({
        selector: selectorDe(a),
        texto: a.textContent.trim(),
        ancho: Math.round(r.width * 10) / 10,
        alto: Math.round(r.height * 10) / 10,
        ok44: r.width >= 44 && r.height >= 44,
      });
    }
  }
  const tactilesCabeceraMovil = [];
  if (ancho <= 480 && barra && esVisible(barra)) {
    for (const el of barra.querySelectorAll("a, button, input")) {
      if (!esVisible(el)) continue;
      const r = el.getBoundingClientRect();
      if (r.width < 44 || r.height < 44) {
        tactilesCabeceraMovil.push({
          selector: selectorDe(el),
          texto: (el.textContent || el.getAttribute("aria-label") || el.getAttribute("placeholder") || "").trim().slice(0, 30),
          ancho: Math.round(r.width * 10) / 10,
          alto: Math.round(r.height * 10) / 10,
        });
      }
    }
  }
  const tactilesMainBajo24 = [];
  if (ancho <= 480 && main) {
    for (const el of main.querySelectorAll("button, input, select, a.boton")) {
      if (!esVisible(el)) continue;
      const r = el.getBoundingClientRect();
      if (r.width < 44 || r.height < 44) {
        if (tactilesMainBajo24.length < 25) {
          tactilesMainBajo24.push({
            selector: selectorDe(el),
            texto: (el.textContent || el.getAttribute("aria-label") || "").trim().slice(0, 30),
            ancho: Math.round(r.width * 10) / 10,
            alto: Math.round(r.height * 10) / 10,
          });
        }
      }
    }
  }

  // 8. Textos truncados, imágenes rotas, enlaces a finanzas, tarjetas descuadradas
  const truncados = [];
  for (const el of todos) {
    if (!esVisible(el)) continue;
    const cs = getComputedStyle(el);
    if ((cs.overflowX === "hidden" || cs.textOverflow === "ellipsis") && el.scrollWidth > el.clientWidth + 3 && el.clientWidth > 10) {
      if (el.tagName.toLowerCase() === "svg" || el.closest("svg")) continue;
      if (truncados.length < 20) {
        truncados.push({
          selector: selectorDe(el),
          clientW: el.clientWidth,
          scrollW: el.scrollWidth,
          texto: (el.textContent || "").trim().slice(0, 50),
        });
      }
    }
  }

  const enlacesFinanzas = Array.from(document.querySelectorAll("a[href]"))
    .filter((a) => /finanzas\.html|#\/caso\/finanzas/i.test(a.getAttribute("href") || ""))
    .map((a) => ({ href: a.getAttribute("href"), texto: a.textContent.trim().slice(0, 50) }));

  const enlacesCuentaVieja = Array.from(document.querySelectorAll("a[href]"))
    .filter((a) => /github\.io|github\.com/i.test(a.getAttribute("href") || "") && !/davidperezvelasco/i.test(a.getAttribute("href") || ""))
    .map((a) => ({ href: a.getAttribute("href"), texto: a.textContent.trim().slice(0, 50) }));

  const imagenesRotas = Array.from(document.querySelectorAll("img"))
    .filter((img) => !img.complete || img.naturalWidth === 0)
    .map((img) => ({ src: img.getAttribute("src"), alt: img.getAttribute("alt") }));

  // Comprobar solapamiento o descuadre en tarjetas/KPIs
  const tarjetasProblema = [];
  const gruposTarjetas = [
    ".portada-pasos > li",
    ".proyectos-rejilla > li",
    ".kpis > .kpi",
    ".panel-kpis > .panel-kpi",
    ".bi-diagrama > .bi-nodo",
    ".rutas-rejilla > *",
  ];
  for (const g of gruposTarjetas) {
    const items = Array.from(document.querySelectorAll(g)).filter(esVisible);
    if (items.length < 2) continue;
    const rects = items.map((el) => ({ el, r: el.getBoundingClientRect() }));
    for (let i = 0; i < rects.length; i++) {
      for (let j = i + 1; j < rects.length; j++) {
        const a = rects[i].r, b = rects[j].r;
        const overlapX = Math.min(a.right, b.right) - Math.max(a.left, b.left);
        const overlapY = Math.min(a.bottom, b.bottom) - Math.max(a.top, b.top);
        if (overlapX > 2 && overlapY > 2) {
          tarjetasProblema.push({ grupo: g, tipo: "solapamiento", i, j, overlapX: Math.round(overlapX), overlapY: Math.round(overlapY) });
        }
      }
      // Desborde de texto fuera de la tarjeta
      const it = rects[i].el;
      if (it.scrollWidth > it.clientWidth + 4) {
        tarjetasProblema.push({ grupo: g, tipo: "desborde-interno", i, clientW: it.clientWidth, scrollW: it.scrollWidth, texto: it.textContent.trim().slice(0, 40) });
      }
    }
  }

  // En casos estáticos (pvpc-luz.html): comprobar celdas sin data-label en móvil
  let tablaSinDataLabel = 0;
  if (esCasoEstatico) {
    const tds = Array.from(document.querySelectorAll("tbody td"));
    tablaSinDataLabel = tds.filter((td) => !td.hasAttribute("data-label")).length;
  }

  return {
    titulo: document.title,
    url: location.href,
    temaAttr: document.documentElement.dataset.tema || null,
    docScrollW,
    bodyScrollW,
    winW,
    desbordeHorizontalPx: Math.max(0, Math.max(docScrollW, bodyScrollW) - winW),
    desbordamientos,
    cabecera,
    focoMain,
    tactilesBarraMovil,
    tactilesCabeceraMovil,
    tactilesMainBajo44: tactilesMainBajo24,
    fallosTextoCount: fallosTexto.length,
    fallosTexto,
    fallosControlesCount: fallosControles.length,
    fallosControles,
    cajasBlancasOscuroCount: cajasBlancasOscuro.length,
    cajasBlancasOscuro,
    truncados,
    enlacesFinanzas,
    enlacesCuentaVieja,
    imagenesRotas,
    tarjetasProblema,
    tablaSinDataLabel,
    textoVisibleSample: (main ? main.innerText : document.body.innerText).slice(0, 300),
  };
};

// Recorrido real con Tab para comprobar el anillo de foco en controles
async function medirTabFoco(page, pasos = 14) {
  const focoPasos = [];
  for (let i = 0; i < pasos; i++) {
    await page.keyboard.press("Tab");
    const info = await page.evaluate(() => {
      const el = document.activeElement;
      if (!el || el === document.body) return { tag: "body" };
      const cs = getComputedStyle(el);
      const parseRGBA = (str) => {
        if (!str || str === "transparent" || str === "none") return [0, 0, 0, 0];
        const m = str.match(/rgba?\(\s*([\d.]+)\s*[,\s]\s*([\d.]+)\s*[,\s]\s*([\d.]+)(?:\s*[,/]\s*([\d.]+%?))?\s*\)/i);
        if (!m) return null;
        return [parseFloat(m[1]), parseFloat(m[2]), parseFloat(m[3]), m[4] !== undefined ? parseFloat(m[4]) : 1];
      };
      const lum = ([r, g, b]) => {
        const f = (v) => { v /= 255; return v <= 0.03928 ? v / 12.92 : Math.pow((v + 0.055) / 1.055, 2.4); };
        return 0.2126 * f(r) + 0.7152 * f(g) + 0.0722 * f(b);
      };
      const ctr = (a, b) => a && b ? Math.round(((Math.max(lum(a), lum(b)) + 0.05) / (Math.min(lum(a), lum(b)) + 0.05)) * 100) / 100 : null;
      const tieneOutline = cs.outlineStyle !== "none" && parseFloat(cs.outlineWidth) > 0;
      const tieneShadow = cs.boxShadow && cs.boxShadow !== "none";
      const bgParent = (() => {
        let n = el.parentElement;
        while (n) {
          const c = parseRGBA(getComputedStyle(n).backgroundColor);
          if (c && c[3] > 0.5) return c;
          n = n.parentElement;
        }
        return [255, 255, 255, 1];
      })();
      const outColor = tieneOutline ? parseRGBA(cs.outlineColor) : null;
      return {
        tag: el.tagName.toLowerCase(),
        id: el.id || null,
        clase: typeof el.className === "string" ? el.className.trim().slice(0, 40) : "",
        texto: (el.textContent || el.getAttribute("aria-label") || el.getAttribute("placeholder") || "").trim().slice(0, 35),
        outline: `${cs.outlineStyle} ${cs.outlineWidth} ${cs.outlineColor}`,
        boxShadow: cs.boxShadow,
        visibleAnillo: tieneOutline || tieneShadow,
        contrasteOutline: outColor ? ctr(outColor, bgParent) : null,
      };
    });
    focoPasos.push(info);
  }
  return focoPasos;
}

async function main() {
  await mkdir(DIR_CAPTURAS, { recursive: true });
  await mkdir(DIR_HERRAMIENTAS, { recursive: true });

  const { servidor, baseUrl } = await iniciarServidor();
  const browser = await chromium.launch({ headless: true });

  try {
    // 0. Descubrir un concepto real con código (.codigo) desde la propia SPA
    const ctxDesc = await browser.newContext({ viewport: { width: 1280, height: 900 }, locale: "es-ES", serviceWorkers: "block" });
    const pageDesc = await ctxDesc.newPage();
    await pageDesc.goto(`${baseUrl}/index.html#/temario`, { waitUntil: "networkidle" });
    await pageDesc.waitForTimeout(500);
    const conceptoElegido = await pageDesc.evaluate(async () => {
      // Buscar el primer enlace #/c/<id> en el árbol o temario que tenga código en los datos offline
      const enlaces = Array.from(document.querySelectorAll('a[href^="#/c/"]')).map((a) => a.getAttribute("href").replace("#/c/", ""));
      const unicos = [...new Set(enlaces)];
      // Probar los primeros o buscar en window.__DATOS__ si existe
      return { totalEnlaces: unicos.length, candidatos: unicos.slice(0, 30) };
    });

    let conceptoId = null;
    for (const cand of conceptoElegido.candidatos) {
      await pageDesc.goto(`${baseUrl}/index.html#/c/${cand}`, { waitUntil: "load" });
      await pageDesc.waitForTimeout(250);
      const tieneCodigo = await pageDesc.evaluate(() => document.querySelectorAll(".codigo pre code").length);
      if (tieneCodigo > 0) {
        conceptoId = cand;
        break;
      }
    }
    if (!conceptoId) conceptoId = conceptoElegido.candidatos[0] || "python-variables";
    await ctxDesc.close();
    console.log("Concepto con código elegido:", conceptoId);

    const rutasSPA = [
      { id: "portada", hash: "#/", captura: true },
      { id: "temario", hash: "#/temario", captura: true },
      { id: "concepto", hash: `#/c/${conceptoId}`, captura: true },
      { id: "proyectos", hash: "#/proyectos", captura: true },
      { id: "p20", hash: "#/proyectos/P20", captura: true },
      { id: "rutas", hash: "#/rutas", captura: true },
      { id: "progreso", hash: "#/progreso", captura: true },
      { id: "datasets", hash: "#/datasets", captura: true },
      { id: "paneles", hash: "#/paneles", captura: true },
      { id: "caso-pvpc-spa", hash: "#/caso/pvpc-luz", captura: true },
      { id: "caso-finanzas-alias", hash: "#/caso/finanzas", captura: false },
      { id: "buscar", hash: "#/buscar", captura: false },
      { id: "laboratorios", hash: "#/laboratorios", captura: false },
    ];

    const informe = {
      fecha: new Date().toISOString(),
      conceptoElegido: conceptoId,
      baseUrl,
      resultados: {},
      tabFoco: {},
      redireccionFinanzas: null,
      regresionesHF1: {},
    };

    // 1. Probar redirección de casos/finanzas.html
    {
      const ctx = await browser.newContext({ viewport: { width: 1280, height: 900 }, locale: "es-ES", serviceWorkers: "block" });
      const page = await ctx.newPage();
      const consola = [];
      const redFallos = [];
      page.on("console", (m) => { if (m.type() === "error" || m.type() === "warning") consola.push({ tipo: m.type(), texto: m.text() }); });
      page.on("pageerror", (e) => consola.push({ tipo: "pageerror", texto: String(e) }));
      page.on("requestfailed", (r) => redFallos.push({ url: r.url(), fallo: r.failure()?.errorText }));
      page.on("response", (r) => { if (r.status() >= 400) redFallos.push({ url: r.url(), status: r.status() }); });

      await page.goto(`${baseUrl}/casos/finanzas.html`, { waitUntil: "load" });
      await page.waitForTimeout(1200);
      informe.redireccionFinanzas = {
        urlInicial: `${baseUrl}/casos/finanzas.html`,
        urlFinal: page.url(),
        redirigioAPvpc: page.url().endsWith("/casos/pvpc-luz.html"),
        tituloFinal: await page.title(),
        consola,
        redFallos,
      };
      await ctx.close();
    }

    // 2. Recorrer las 4 combinaciones: (claro, oscuro) × (1280×900, 390×844)
    const escenarios = [
      { tema: "claro", colorScheme: "light", ancho: 1280, alto: 900 },
      { tema: "oscuro", colorScheme: "dark", ancho: 1280, alto: 900 },
      { tema: "claro", colorScheme: "light", ancho: 390, alto: 844 },
      { tema: "oscuro", colorScheme: "dark", ancho: 390, alto: 844 },
    ];

    for (const esc of escenarios) {
      const claveEsc = `${esc.tema}-${esc.ancho}x${esc.alto}`;
      informe.resultados[claveEsc] = {};

      const ctx = await browser.newContext({
        viewport: { width: esc.ancho, height: esc.alto },
        colorScheme: esc.colorScheme,
        locale: "es-ES",
        serviceWorkers: "block",
      });

      // Fijar el tema del portal igual que hace el selector de tema (localStorage + data-tema)
      const page = await ctx.newPage();
      let consolaRuta = [];
      let redFallosRuta = [];
      page.on("console", (m) => { if (m.type() === "error" || m.type() === "warning") consolaRuta.push({ tipo: m.type(), texto: m.text() }); });
      page.on("pageerror", (e) => consolaRuta.push({ tipo: "pageerror", texto: String(e) }));
      page.on("requestfailed", (r) => redFallosRuta.push({ url: r.url(), fallo: r.failure()?.errorText }));
      page.on("response", (r) => { if (r.status() >= 400) redFallosRuta.push({ url: r.url(), status: r.status() }); });

      // Carga inicial para establecer tema
      await page.goto(`${baseUrl}/index.html#/`, { waitUntil: "networkidle" });
      await page.evaluate((t) => {
        document.documentElement.dataset.tema = t;
        try { localStorage.setItem("aprender_tema", t); } catch {}
      }, esc.tema);
      // También comprobar el clic real del botón de tema una vez (en claro->oscuro en 1280)
      if (esc.tema === "oscuro" && esc.ancho === 1280) {
        const attrActual = await page.evaluate(() => document.documentElement.dataset.tema);
        if (attrActual !== "oscuro") {
          await page.click("#boton-tema");
        }
      }

      for (const r of rutasSPA) {
        consolaRuta = [];
        redFallosRuta = [];
        // Navegar por hash (como SPA real, para que salte principal.focus())
        await page.evaluate((h) => { location.hash = h; }, r.hash);
        await page.waitForTimeout(450);
        // Asegurar tema activo
        await page.evaluate((t) => { document.documentElement.dataset.tema = t; }, esc.tema);
        await page.waitForTimeout(150);

        const med = await page.evaluate(MEDIR_PAGINA_FN, {
          tema: esc.tema,
          ancho: esc.ancho,
          alto: esc.alto,
          esCasoEstatico: false,
        });
        med.consola = [...consolaRuta];
        med.redFallos = [...redFallosRuta];

        // Comprobaciones específicas de HF-1 (en 1280 claro bastan para texto, pero las guardamos siempre en claro-1280)
        if (esc.tema === "claro" && esc.ancho === 1280) {
          const textoTodo = await page.evaluate(() => document.body.innerText);
          if (r.id === "progreso") {
            const tieneFechaExamen = /fecha del examen/i.test(textoTodo);
            const inputsDate = await page.locator('input[type="date"]').count();
            informe.regresionesHF1.progreso = { tieneFechaExamen, inputsDate };
          }
          if (r.id === "datasets") {
            const sinTilde = (textoTodo.match(/\bsintetico\b/gi) || []).length;
            const conTilde = (textoTodo.match(/\bsintético\b/gi) || []).length;
            informe.regresionesHF1.datasets = { sinTilde, conTilde };
          }
          if (r.id === "temario") {
            const dobleDosPuntos = /ninguno:\s*se empieza/i.test(textoTodo);
            const comaOk = /ninguno,\s*se empieza/i.test(textoTodo);
            informe.regresionesHF1.temario = { dobleDosPuntos, comaOk };
          }
          if (r.id === "buscar") {
            const nivelTodas = /nivel:\s*todas/i.test(textoTodo);
            const nivelTodos = /nivel:\s*todos/i.test(textoTodo);
            informe.regresionesHF1.buscar = { nivelTodas, nivelTodos };
          }
          if (r.id === "laboratorios") {
            const yIngresos = /unidades y ingresos/i.test(textoTodo);
            const eIngresos = /unidades e ingresos/i.test(textoTodo);
            informe.regresionesHF1.laboratorios = { yIngresos, eIngresos };
          }
          if (r.id === "caso-pvpc-spa" || r.id === "caso-finanzas-alias") {
            const migas = await page.locator(".migas").innerText().catch(() => "");
            const h1 = await page.locator("h1").innerText().catch(() => "");
            informe.regresionesHF1[r.id] = { migas, h1 };
          }
        }

        informe.resultados[claveEsc][r.id] = med;

        if (r.captura) {
          const nombreImg = `${r.id}-${esc.tema}-${esc.ancho}x${esc.alto}.png`;
          await page.screenshot({ path: join(DIR_CAPTURAS, nombreImg), fullPage: false });
          // Captura adicional centrada en el bloque problemático/clave si aplica
          if (r.id === "caso-pvpc-spa") {
            const kpis = page.locator(".panel-kpis").first();
            if (await kpis.count() > 0) {
              await kpis.scrollIntoViewIfNeeded();
              await page.waitForTimeout(150);
              await page.screenshot({ path: join(DIR_CAPTURAS, `caso-pvpc-spa-kpis-${esc.tema}-${esc.ancho}x${esc.alto}.png`) });
            }
          }
          if (r.id === "concepto" && esc.tema === "oscuro" && esc.ancho === 1280) {
            const cod = page.locator(".codigo").first();
            if (await cod.count() > 0) {
              await cod.scrollIntoViewIfNeeded();
              await page.waitForTimeout(150);
              await page.screenshot({ path: join(DIR_CAPTURAS, `concepto-codigo-${esc.tema}-${esc.ancho}x${esc.alto}.png`) });
            }
            const nf = page.locator("#nota-ficha").first();
            if (await nf.count() > 0) {
              await nf.scrollIntoViewIfNeeded();
              await page.waitForTimeout(150);
              await page.screenshot({ path: join(DIR_CAPTURAS, `concepto-inputs-${esc.tema}-${esc.ancho}x${esc.alto}.png`) });
            }
          }
          if (r.id === "p20" && esc.tema === "oscuro") {
            const diag = page.locator(".bi-diagrama").first();
            if (await diag.count() > 0) {
              await diag.scrollIntoViewIfNeeded();
              await page.waitForTimeout(150);
              await page.screenshot({ path: join(DIR_CAPTURAS, `p20-diagrama-${esc.tema}-${esc.ancho}x${esc.alto}.png`) });
            }
          }
          if (r.id === "rutas" && esc.tema === "oscuro" && esc.ancho === 1280) {
            const lista = page.locator(".lista-ruta").first();
            if (await lista.count() > 0) {
              await lista.scrollIntoViewIfNeeded();
              await page.waitForTimeout(150);
              await page.screenshot({ path: join(DIR_CAPTURAS, `rutas-pasos-${esc.tema}-${esc.ancho}x${esc.alto}.png`) });
            }
          }
        }
      }

      // 2b. Recorrido Tab en portada, proyectos y progreso a 1280×900 (después de capturas para no dejar abierto el buscador)
      if (esc.ancho === 1280) {
        for (const rTab of [{ id: "portada", hash: "#/" }, { id: "proyectos", hash: "#/proyectos" }, { id: "progreso", hash: "#/progreso" }]) {
          await page.evaluate((h) => { location.hash = h; }, rTab.hash);
          await page.waitForTimeout(350);
          await page.keyboard.press("Escape").catch(() => {});
          informe.tabFoco[`${rTab.id}-${esc.tema}`] = await medirTabFoco(page, 14);
          await page.keyboard.press("Escape").catch(() => {});
        }
      }

      // 3. Página estática casos/pvpc-luz.html
      {
        consolaRuta = [];
        redFallosRuta = [];
        await page.goto(`${baseUrl}/casos/pvpc-luz.html`, { waitUntil: "networkidle" });
        await page.waitForTimeout(300);
        const med = await page.evaluate(MEDIR_PAGINA_FN, {
          tema: esc.tema,
          ancho: esc.ancho,
          alto: esc.alto,
          esCasoEstatico: true,
        });
        med.consola = [...consolaRuta];
        med.redFallos = [...redFallosRuta];
        informe.resultados[claveEsc]["casos-pvpc-luz"] = med;
        await page.screenshot({ path: join(DIR_CAPTURAS, `casos-pvpc-luz-${esc.tema}-${esc.ancho}x${esc.alto}.png`), fullPage: false });
        if (esc.ancho === 390 && esc.tema === "claro") {
          const tbl = page.locator(".tabla").first();
          if (await tbl.count() > 0) {
            await tbl.scrollIntoViewIfNeeded();
            await page.waitForTimeout(150);
            await page.screenshot({ path: join(DIR_CAPTURAS, `casos-pvpc-luz-tabla-${esc.tema}-${esc.ancho}x${esc.alto}.png`) });
          }
        }
      }

      await ctx.close();
    }

    const rutaJson = join(DIR_HERRAMIENTAS, "resultados-auditoria.json");
    await writeFile(rutaJson, JSON.stringify(informe, null, 2), "utf8");
    console.log("Auditoría completada. Resultados en:", rutaJson);
  } finally {
    await browser.close();
    servidor.close();
  }
}

main().catch((err) => {
  console.error(err);
  process.exit(1);
});
