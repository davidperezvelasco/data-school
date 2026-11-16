#!/usr/bin/env python
"""Mide y captura las páginas de casos a 390×844 y a escritorio.

    python medir.py antes     # escribe data/mediciones-antes.json y capturas
    python medir.py despues

Mide lo que se puede discutir con números: líneas del titular, desbordamiento horizontal,
caracteres por línea, tamaño de letra más pequeño, contraste del texto secundario y altura
de los enlaces (objetivo táctil). No juzga estética: eso lo mira Codex con las capturas.
"""

from __future__ import annotations

import json
import pathlib
import sys

from playwright.sync_api import sync_playwright

RAIZ = pathlib.Path(__file__).resolve().parents[2]
PAGINAS = {
    "finanzas": RAIZ / "INFORMES" / "_revision-finanzas.html",
    "f1": RAIZ / "INFORMES" / "f1.html",
    "futbol": RAIZ / "INFORMES" / "futbol.html",
}
VISTAS = {"movil": (390, 844), "escritorio": (1280, 800)}
SALIDA = pathlib.Path(__file__).resolve().parent / "data"
CAPTURAS = RAIZ / "INFORMES" / "capturas-ui"

MEDIDAS_JS = """
() => {
  const px = (v) => Math.round(v * 10) / 10;
  const h1 = document.querySelector('h1');
  const estiloH1 = h1 ? getComputedStyle(h1) : null;
  const altoH1 = h1 ? h1.getBoundingClientRect().height : 0;
  const interlineado = estiloH1 ? parseFloat(estiloH1.lineHeight) : 1;
  // ancho medio de carácter con la fuente real de los párrafos
  const p = document.querySelector('main p:not(.nota)') || document.querySelector('main p');
  const sonda = document.createElement('span');
  sonda.textContent = 'x'.repeat(100);
  sonda.style.cssText = 'position:absolute;visibility:hidden;white-space:nowrap';
  if (p) { const cs = getComputedStyle(p); sonda.style.font = cs.font; }
  document.body.appendChild(sonda);
  const anchoCaracter = sonda.getBoundingClientRect().width / 100;
  sonda.remove();
  // tamaño de letra más pequeño visible
  let minimo = 99, minimoTexto = '';
  document.querySelectorAll('main p, main li, main td, main th, main .nota').forEach((el) => {
    if (!el.offsetParent && getComputedStyle(el).position !== 'fixed') return;  // oculto (thead apilado)
    const cs = getComputedStyle(el);
    const t = parseFloat(cs.fontSize);
    if (t < minimo) { minimo = t; minimoTexto = (el.textContent || '').trim().slice(0, 40); }
  });
  // contraste del texto secundario (.nota) frente al fondo
  const nota = document.querySelector('.nota');
  const colorNota = nota ? getComputedStyle(nota).color : '';
  const fondo = getComputedStyle(document.body).backgroundColor;
  const aRgb = (s) => (s.match(/\\d+/g) || [0,0,0]).slice(0,3).map(Number);
  const lum = ([r,g,b]) => { const f = (c) => { c/=255; return c <= 0.03928 ? c/12.92 : Math.pow((c+0.055)/1.055, 2.4); };
    return 0.2126*f(r) + 0.7152*f(g) + 0.0722*f(b); };
  const cr = (a, b) => { const l1 = lum(aRgb(a)), l2 = lum(aRgb(b)); const hi = Math.max(l1,l2), lo = Math.min(l1,l2);
    return Math.round(((hi + 0.05) / (lo + 0.05)) * 100) / 100; };
  // enlaces: altura mínima (objetivo táctil)
  const enlaces = [...document.querySelectorAll('main a')].map((a) => a.getBoundingClientRect().height);
  return {
    titulo: document.title,
    anchoVentana: window.innerWidth,
    anchoDocumento: document.documentElement.scrollWidth,
    desbordaHorizontal: document.documentElement.scrollWidth > window.innerWidth + 1,
    h1Texto: h1 ? h1.textContent.trim() : '',
    h1Alto: px(altoH1),
    h1Lineas: estiloH1 ? Math.round(altoH1 / interlineado) : 0,
    h1Tamano: estiloH1 ? estiloH1.fontSize : '',
    seccionesH2: document.querySelectorAll('h2').length,
    kpis: document.querySelectorAll('.kpi').length,
    tablas: document.querySelectorAll('table').length,
    barras: document.querySelectorAll('ul.barras li').length,
    anchoCaracter: px(anchoCaracter),
    caracteresPorLinea: p ? Math.round(p.getBoundingClientRect().width / anchoCaracter) : 0,
    letraMasPequena: minimo,
    letraMasPequenaTexto: minimoTexto,
    colorNota,
    fondo,
    contrasteNota: colorNota ? cr(colorNota, fondo) : 0,
    enlaces: enlaces.length,
    enlaceMasBajo: enlaces.length ? px(Math.min(...enlaces)) : 0,
    altoPagina: document.documentElement.scrollHeight,
  };
}
"""


def medir(nombre: str) -> None:
    SALIDA.mkdir(parents=True, exist_ok=True)
    CAPTURAS.mkdir(parents=True, exist_ok=True)
    resultado = {}
    with sync_playwright() as p:
        navegador = p.chromium.launch(channel="msedge")
        for pagina, ruta in PAGINAS.items():
            if not ruta.exists():
                raise SystemExit(f"Falta {ruta}")
            resultado[pagina] = {}
            for vista, (ancho, alto) in VISTAS.items():
                contexto = navegador.new_context(viewport={"width": ancho, "height": alto},
                                                 device_scale_factor=1)
                hoja = contexto.new_page()
                hoja.goto(ruta.resolve().as_uri(), wait_until="load")
                resultado[pagina][vista] = hoja.evaluate(MEDIDAS_JS)
                destino = CAPTURAS / f"{nombre}-{pagina}-{vista}.png"
                hoja.screenshot(path=str(destino), full_page=True)
                hoja.screenshot(path=str(CAPTURAS / f"{nombre}-{pagina}-{vista}-pantalla.png"))
                contexto.close()
        navegador.close()
    (SALIDA / f"mediciones-{nombre}.json").write_text(
        json.dumps(resultado, ensure_ascii=False, indent=1), encoding="utf-8")
    for pagina, vistas in resultado.items():
        for vista, m in vistas.items():
            print(f"{pagina:<9} {vista:<10} h1={m['h1Lineas']} líneas ({m['h1Alto']} px) · "
                  f"desborda={m['desbordaHorizontal']} · {m['caracteresPorLinea']} car/lin · "
                  f"letra mín {m['letraMasPequena']} px · contraste nota {m['contrasteNota']} · "
                  f"enlace más bajo {m['enlaceMasBajo']} px · alto {m['altoPagina']} px")


if __name__ == "__main__":
    if len(sys.argv) != 2 or sys.argv[1] not in ("antes", "despues"):
        raise SystemExit(__doc__)
    medir(sys.argv[1])
