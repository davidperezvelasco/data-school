#!/usr/bin/env python
"""Aplica el rediseño de la página de proyectos en sitio/app.js (fuente) y sitio/estilo.css.

Plan: INFORMES/CODEX-PROYECTOS-PLAN.md. Rejilla de tarjetas, seis colecciones, filtros con
recuento cruzado y paginación de 12 con estado en la URL.
"""

from __future__ import annotations

import pathlib
import re

RAIZ = pathlib.Path(r"F:/Proyectos/ProyectoServidor/aprender")
APP = RAIZ / "sitio" / "app.js"
CSS = RAIZ / "sitio" / "estilo.css"

COLECCIONES = """
  // Curaduría editorial: seis colecciones por intereses, con ids fijos (no búsquedas por título).
  const COLECCIONES_PROYECTOS = [
    { clave: "f1", nombre: "Fórmula 1", descripcion: "Telemetría, clasificación y frenadas",
      ids: ["P11", "P12", "P13", "P17", "P18", "P19", "P42", "P62", "P63"] },
    { clave: "deportes", nombre: "Otros deportes", descripcion: "Fútbol, NBA, ciclismo y tenis",
      ids: ["P20", "P21", "P23", "P24", "P32", "P33", "P34", "P64", "P69", "P70"] },
    { clave: "finanzas", nombre: "Finanzas y mercados", descripcion: "Cartera, valoración y riesgo",
      ids: ["P14", "P15", "P16", "P22", "P25", "P26", "P49", "P50", "P51", "P52", "P53", "P56", "P57", "P68"] },
    { clave: "datos", nombre: "Del dato al resultado", descripcion: "Limpiar, modelar y entregar",
      ids: ["P11", "P12", "P17", "P20", "P27", "P29", "P31", "P32", "P35", "P36", "P39", "P41", "P42", "P47", "P62", "P66", "P67", "P71", "P72", "P73"] },
    { clave: "ia", nombre: "Modelos e IA", descripcion: "Aprender, evaluar y desplegar",
      ids: ["P18", "P23", "P30", "P37", "P38", "P43", "P44", "P45", "P46", "P47", "P48", "P59", "P61", "P65"] },
    { clave: "simular", nombre: "Experimentar y simular", descripcion: "Predicción y simulación",
      ids: ["P28", "P40", "P54", "P55", "P58", "P60"] },
  ];
  const TAMANO_PAGINA_PROYECTOS = 12;

  function consultaProyectos() {
    const p = new URLSearchParams();
    if (filtroProyectos.coleccion) p.set("coleccion", filtroProyectos.coleccion);
    if (filtroProyectos.rol) p.set("rol", filtroProyectos.rol);
    if (filtroProyectos.nivel) p.set("nivel", filtroProyectos.nivel);
    if (filtroProyectos.area) p.set("area", filtroProyectos.area);
    if (filtroProyectos.orden && filtroProyectos.orden !== "relevancia") p.set("orden", filtroProyectos.orden);
    if (filtroProyectos.pagina > 1) p.set("pagina", String(filtroProyectos.pagina));
    const q = p.toString();
    return q ? "?" + q : "";
  }

  function irAProyectos() {
    const destino = "#/proyectos" + consultaProyectos();
    if (location.hash !== destino) history.pushState(null, "", destino);
    render();
  }

  function leerConsultaProyectos(consulta) {
    const p = new URLSearchParams(consulta || "");
    filtroProyectos.coleccion = p.get("coleccion") || "";
    filtroProyectos.rol = p.get("rol") || "";
    filtroProyectos.nivel = p.get("nivel") || "";
    filtroProyectos.area = p.get("area") || "";
    filtroProyectos.orden = p.get("orden") || "relevancia";
    const pagina = Number(p.get("pagina"));
    filtroProyectos.pagina = Number.isFinite(pagina) && pagina > 0 ? Math.floor(pagina) : 1;
  }
"""

NUEVA_LISTA = r'''
    // ── Lista: colecciones, filtros con recuento cruzado y paginación ─────────
    const conPaquete = (id) => (window.PAQUETES && window.PAQUETES[id]) || null;
    const nDescargables = lista.filter((p) => p.paquete || (window.PAQUETES && window.PAQUETES[p.id])).length;
    const rolesDisponibles = [...new Set(lista.flatMap((p) => comoLista(p.roles)))].sort((a, b) => rolLegible(a).localeCompare(rolLegible(b), "es"));
    const nivelesDisponibles = [...new Set(lista.map((p) => comoTexto(p.nivel)).filter(Boolean))];
    const areasDisponibles = [...new Set(lista.map((p) => comoTexto(p.ruta)).filter(Boolean))];
    const ETIQUETA_AREA = { datos: "Datos", ciencia: "Ciencia", quant: "Quant" };
    const coleccionSel = COLECCIONES_PROYECTOS.some((c) => c.clave === filtroProyectos.coleccion) ? filtroProyectos.coleccion : "";
    const rolSel = rolesDisponibles.includes(filtroProyectos.rol) ? filtroProyectos.rol : "";
    const nivelSel = nivelesDisponibles.includes(filtroProyectos.nivel) ? filtroProyectos.nivel : "";
    const areaSel = areasDisponibles.includes(filtroProyectos.area) ? filtroProyectos.area : "";
    const ORDENES = [["relevancia", "Recomendado"], ["horas", "Horas"], ["nivel", "Nivel"], ["alfabetico", "A–Z"]];
    const ordenSel = (ORDENES.some(([v]) => v === filtroProyectos.orden) ? filtroProyectos.orden : "relevancia");
    const idsColeccion = new Set((COLECCIONES_PROYECTOS.find((c) => c.clave === coleccionSel) || { ids: [] }).ids);

    const cumple = (p, campo, valor) => {
      if (campo === "coleccion") return !valor || idsColeccion.has(p.id);
      if (campo === "rol") return !valor || comoLista(p.roles).includes(valor);
      if (campo === "nivel") return !valor || comoTexto(p.nivel) === valor;
      if (campo === "area") return !valor || comoTexto(p.ruta) === valor;
      return true;
    };
    // Recuento cruzado: cada opción cuenta con los demás filtros puestos, salvo el suyo.
    const cuenta = (campo, valor) => {
      const idsCol = campo === "coleccion" ? new Set((COLECCIONES_PROYECTOS.find((c) => c.clave === valor) || { ids: [] }).ids) : idsColeccion;
      return lista.filter((p) => {
        const okRol = campo === "rol" ? (!valor || comoLista(p.roles).includes(valor)) : (!rolSel || comoLista(p.roles).includes(rolSel));
        const okNivel = campo === "nivel" ? (!valor || comoTexto(p.nivel) === valor) : (!nivelSel || comoTexto(p.nivel) === nivelSel);
        const okArea = campo === "area" ? (!valor || comoTexto(p.ruta) === valor) : (!areaSel || comoTexto(p.ruta) === areaSel);
        const okCol = campo === "coleccion" ? (!valor || idsCol.has(p.id)) : (!coleccionSel || idsCol.has(p.id));
        return okRol && okNivel && okArea && okCol;
      }).length;
    };

    const visibles = lista.filter((p) => cumple(p, "coleccion", coleccionSel) && cumple(p, "rol", rolSel)
      && cumple(p, "nivel", nivelSel) && cumple(p, "area", areaSel));
    const nivelOrden = { "básico": 0, "intermedio": 1, "avanzado": 2, "experto": 3 };
    if (ordenSel === "horas") visibles.sort((a, b) => (Number(a.tiempoHoras) || 999) - (Number(b.tiempoHoras) || 999));
    else if (ordenSel === "nivel") visibles.sort((a, b) => (nivelOrden[comoTexto(a.nivel)] ?? 9) - (nivelOrden[comoTexto(b.nivel)] ?? 9));
    else if (ordenSel === "alfabetico") visibles.sort((a, b) => String(a.titulo || "").localeCompare(String(b.titulo || ""), "es"));

    const totalPaginas = Math.max(1, Math.ceil(visibles.length / TAMANO_PAGINA_PROYECTOS));
    const pagina = Math.min(Math.max(1, filtroProyectos.pagina || 1), totalPaginas);
    const desde = (pagina - 1) * TAMANO_PAGINA_PROYECTOS;
    const enPagina = visibles.slice(desde, desde + TAMANO_PAGINA_PROYECTOS);

    const botonFiltro = (campo, valor, etiqueta, activo, cuentaValor) =>
      `<button type="button" class="boton${activo ? " activo" : ""}" data-proyecto-filtro="${campo}" data-valor="${esc(valor)}" aria-pressed="${activo ? "true" : "false"}">${esc(etiqueta)}${Number.isFinite(cuentaValor) ? ` (${cuentaValor})` : ""}</button>`;

    const colecciones = `<nav class="proyectos-colecciones" aria-label="Colecciones de proyectos">
      <p class="proyectos-colecciones-rotulo">Empieza por una colección o mira todos:</p>
      ${botonFiltro("coleccion", "", "Todos", !coleccionSel, lista.length)}
      ${COLECCIONES_PROYECTOS.map((c) => botonFiltro("coleccion", c.clave, c.nombre, coleccionSel === c.clave, cuenta("coleccion", c.clave))).join("")}
    </nav>`;

    const filtrosRol = rolesDisponibles.length
      ? `<p class="proyectos-filtro" role="group" aria-label="Filtrar por rol">
          <span class="proyectos-filtro-rotulo">Rol:</span>
          ${botonFiltro("rol", "", "Todos", !rolSel, cuenta("rol", ""))}
          ${rolesDisponibles.map((r) => botonFiltro("rol", r, rolLegible(r), rolSel === r, cuenta("rol", r))).join("")}
        </p>`
      : "";
    const filtrosNivel = nivelesDisponibles.length
      ? `<p class="proyectos-filtro" role="group" aria-label="Filtrar por nivel">
          <span class="proyectos-filtro-rotulo">Nivel:</span>
          ${botonFiltro("nivel", "", "Todos", !nivelSel, cuenta("nivel", ""))}
          ${nivelesDisponibles.map((n) => botonFiltro("nivel", n, n, nivelSel === n, cuenta("nivel", n))).join("")}
        </p>`
      : "";
    const filtrosArea = areasDisponibles.length
      ? `<p class="proyectos-filtro" role="group" aria-label="Filtrar por área">
          <span class="proyectos-filtro-rotulo">Área:</span>
          ${botonFiltro("area", "", "Todas", !areaSel, cuenta("area", ""))}
          ${areasDisponibles.map((a) => botonFiltro("area", a, ETIQUETA_AREA[a] || a, areaSel === a, cuenta("area", a))).join("")}
        </p>`
      : "";
    const filtrosOrden = `<p class="proyectos-filtro proyectos-orden" role="group" aria-label="Ordenar el catálogo">
        <span class="proyectos-filtro-rotulo">Orden:</span>
        ${ORDENES.map(([valor, etiqueta]) => `<button type="button" class="boton${ordenSel === valor ? " activo" : ""}" data-proyecto-orden="${valor}" aria-pressed="${ordenSel === valor}">${etiqueta}</button>`).join("")}
      </p>`;
    const rango = visibles.length ? `${desde + 1}–${Math.min(desde + TAMANO_PAGINA_PROYECTOS, visibles.length)} de ${visibles.length}` : "0 de 0";
    const cuentaProyectos = `<p class="proyectos-cuenta nota-pie" role="status" aria-live="polite">${rango} proyectos${coleccionSel || rolSel || nivelSel || areaSel ? " con los filtros puestos" : ""}.</p>`;

    const tarjeta = (p) => {
      const paq = p.paquete || conPaquete(p.id);
      const nivel = comoTexto(p.nivel);
      const horas = Number(p.tiempoHoras);
      const herramientas = comoLista(p.herramientas).slice(0, 3);
      const coleccion = COLECCIONES_PROYECTOS.find((c) => c.ids.includes(p.id));
      return `<li class="proyecto-tarjeta">
        ${coleccion ? `<span class="proyecto-tarjeta-coleccion">${esc(coleccion.nombre)}</span>` : ""}
        <h3 class="proyecto-tarjeta-titulo"><a href="#/proyectos/${esc(p.id)}">${esc(p.tituloCorto || p.titulo)}</a></h3>
        <p class="proyecto-tarjeta-resumen">${esc(p.resumen || "")}</p>
        ${comoTexto(p.entregable) ? `<p class="proyecto-tarjeta-entregable"><strong>Se entrega:</strong> ${esc(comoTexto(p.entregable))}</p>` : ""}
        <p class="proyecto-tarjeta-meta">
          ${nivel ? `<span class="pastilla nivel-${esc(nivel)}">${esc(nivel)}</span>` : ""}
          ${Number.isFinite(horas) && horas > 0 ? `<span>${horas} h</span>` : ""}
          ${herramientas.length ? `<span>${herramientas.map((h) => esc(h)).join(" · ")}</span>` : ""}
        </p>
        <p class="proyecto-tarjeta-acciones">
          <a class="boton primario" href="#/proyectos/${esc(p.id)}">Ver proyecto</a>
          ${paq ? `<a class="enlace-descarga" href="paquetes/${esc(paq.archivo)}" download>Descargar código${Number.isFinite(Number(paq.bytes)) ? ` · ${Math.round(Number(paq.bytes) / 1024)} KB` : ""}</a>` : ""}
        </p>
      </li>`;
    };

    const paginacion = totalPaginas > 1 ? `<nav class="proyectos-paginacion" aria-label="Páginas del catálogo">
      <button type="button" class="boton" data-proyecto-pagina="anterior" ${pagina === 1 ? "disabled" : ""}>Anterior</button>
      ${Array.from({ length: totalPaginas }, (_, i) => i + 1).map((n) =>
        `<button type="button" class="boton${n === pagina ? " activo" : ""}" data-proyecto-pagina="${n}" ${n === pagina ? 'aria-current="page"' : ""}>${n}</button>`).join("")}
      <button type="button" class="boton" data-proyecto-pagina="siguiente" ${pagina === totalPaginas ? "disabled" : ""}>Siguiente</button>
    </nav>` : "";

    return `<div class="migas"><a href="#/">Inicio</a> › Proyectos</div>
      <h1>Proyectos</h1>
      <p class="proyectos-intro">${lista.length} proyectos para practicar con datos: cada uno trae su pregunta, sus hitos, su rúbrica y una entrega de referencia.${nDescargables ? ` <strong>${nDescargables} incluyen el código descargable.</strong>` : ""}</p>
      <section class="proyectos-catalogo" aria-labelledby="proyectos-catalogo-titulo">
        <h2 id="proyectos-catalogo-titulo">Elige uno y empieza</h2>
        ${colecciones}
        <div class="proyectos-filtros" role="group" aria-label="Filtrar el catálogo">${filtrosRol}${filtrosArea}${filtrosNivel}${filtrosOrden}</div>
        ${cuentaProyectos}
        ${!lista.length
          ? `<div class="estado-vacio" id="proyectos-vacio"><p class="estado-titulo">Todavía no hay proyectos en esta copia</p><p>Puedes seguir con las <a href="#/laboratorios">prácticas de laboratorio</a> o <a href="#/buscar">buscar un concepto</a>.</p></div>`
          : (visibles.length
            ? `<ul class="proyectos-rejilla" id="lista-proyectos">${enPagina.map(tarjeta).join("")}</ul>${paginacion}`
            : `<div class="estado-vacio" id="proyectos-sin-filtro"><p class="estado-titulo">Ningún proyecto con esos filtros</p><p>Prueba a quitar alguno: hay ${lista.length} proyectos en total.</p><p class="acciones-fila"><button type="button" class="boton" data-proyecto-filtro="reset" data-valor="">Quitar filtros</button></p></div>`)}
      </section>`;
'''

MANEJADOR = r'''
  // Filtros, colecciones y paginación de proyectos: el estado vive en la URL (#/proyectos?rol=...).
  alDocumento("click", (ev) => {
    const objetivo = ev.target && ev.target.closest ? ev.target : null;
    if (!objetivo) return;
    const orden = objetivo.closest("[data-proyecto-orden]");
    if (orden) {
      filtroProyectos.orden = orden.dataset.proyectoOrden || "relevancia";
      filtroProyectos.pagina = 1;
      irAProyectos();
      return;
    }
    const pagina = objetivo.closest("[data-proyecto-pagina]");
    if (pagina) {
      const valor = pagina.dataset.proyectoPagina;
      const actual = filtroProyectos.pagina || 1;
      if (valor === "anterior") filtroProyectos.pagina = Math.max(1, actual - 1);
      else if (valor === "siguiente") filtroProyectos.pagina = actual + 1;
      else filtroProyectos.pagina = Number(valor) || 1;
      irAProyectos();
      return;
    }
    const boton = objetivo.closest("[data-proyecto-filtro]");
    if (!boton) return;
    const campo = boton.dataset.proyectoFiltro;
    if (campo === "reset") {
      filtroProyectos.rol = ""; filtroProyectos.nivel = ""; filtroProyectos.area = ""; filtroProyectos.coleccion = "";
    } else if (["rol", "nivel", "area", "coleccion"].includes(campo)) {
      filtroProyectos[campo] = boton.dataset.valor || "";
    } else return;
    filtroProyectos.pagina = 1;
    irAProyectos();
  });
'''

CSS_NUEVO = """

/* ── Página de proyectos: rejilla de tarjetas, colecciones y paginación ───── */
.proyectos-colecciones { display: flex; flex-wrap: wrap; gap: .4rem; margin: .3rem 0 .9rem; align-items: center; }
.proyectos-colecciones-rotulo { flex-basis: 100%; font-size: .85rem; color: var(--suave); margin: 0 0 .1rem; }
.proyectos-colecciones .boton { min-height: 40px; }
.proyectos-rejilla { list-style: none; padding: 0; margin: 1rem 0; display: grid; gap: 1rem; grid-template-columns: repeat(auto-fill, minmax(min(100%, 20rem), 1fr)); }
.proyecto-tarjeta { display: flex; flex-direction: column; gap: .45rem; border: 1px solid var(--borde); border-radius: 10px; padding: .9rem 1rem; background: var(--papel); }
.proyecto-tarjeta-coleccion { font-size: .72rem; letter-spacing: .04em; text-transform: uppercase; color: var(--acento); }
.proyecto-tarjeta-titulo { margin: 0; font-size: 1.08rem; line-height: 1.3; }
.proyecto-tarjeta-titulo a { color: var(--tinta); text-decoration: none; }
.proyecto-tarjeta-titulo a:hover, .proyecto-tarjeta-titulo a:focus { text-decoration: underline; }
.proyecto-tarjeta-resumen { margin: 0; font-size: .92rem; color: var(--tinta); }
.proyecto-tarjeta-entregable { margin: 0; font-size: .86rem; color: var(--suave); }
.proyecto-tarjeta-meta { display: flex; flex-wrap: wrap; gap: .35rem .7rem; font-size: .8rem; color: var(--suave); margin: 0; }
.proyecto-tarjeta-acciones { display: flex; flex-wrap: wrap; gap: .6rem; align-items: center; margin: auto 0 0; padding-top: .5rem; }
.proyectos-paginacion { display: flex; flex-wrap: wrap; gap: .4rem; align-items: center; justify-content: center; margin: 1.2rem 0; }
.proyectos-paginacion .boton { min-width: 44px; min-height: 44px; }
@media (max-width: 640px) {
  .proyecto-tarjeta { padding: .8rem; }
  .proyecto-tarjeta-acciones .boton { flex: 1 1 auto; text-align: center; }
}
"""


def main() -> None:
    s = APP.read_text(encoding="utf-8")

    # 1) estado y utilidades junto a filtroProyectos
    s = s.replace(
        'const filtroProyectos = { rol: "", nivel: "", area: "", orden: "relevancia" };',
        'const filtroProyectos = { rol: "", nivel: "", area: "", coleccion: "", orden: "relevancia", pagina: 1 };'
        + COLECCIONES, 1)

    # 2) router: separa consulta y la aplica
    s = s.replace(
        '''  function rutaActual() {
    const h = (location.hash || "#/").replace(/^#\\/?/, "");
    const [parte, arg] = h.split("/");''',
        '''  function rutaActual() {
    let h = (location.hash || "#/").replace(/^#\\/?/, "");
    let consulta = "";
    const interrogacion = h.indexOf("?");
    if (interrogacion >= 0) { consulta = h.slice(interrogacion + 1); h = h.slice(0, interrogacion); }
    const [parte, arg] = h.split("/");
    if (parte === "proyectos") leerConsultaProyectos(consulta);''', 1)

    # 3) bloque de lista: desde el comentario de lista hasta el cierre de la vista
    inicio = s.index("    // ── Lista: filtro por rol y por nivel (estado de pantalla, no ruta) ────────")
    fin = s.index("  };\n\n  // T35 · Descargar el starter", inicio)
    s = s[:inicio] + NUEVA_LISTA + s[fin:]

    # 4) navegación: popstate para Atrás/Adelante con pushState
    s = s.replace('window.addEventListener("hashchange", render);',
                  'window.addEventListener("hashchange", render);\n    window.addEventListener("popstate", render);', 1)

    # 5) manejadores: sustituye los dos bloques antiguos de filtros
    inicio = s.index("  // T14 · Filtro del catálogo de proyectos por rol y por nivel.")
    fin = s.index("    // ── Informe y portafolio (T40) ──────────────────────────────────────────────", inicio)
    s = s[:inicio] + MANEJADOR + "\n" + s[fin:]

    APP.write_text(s, encoding="utf-8")

    css = CSS.read_text(encoding="utf-8")
    if ".proyectos-rejilla" not in css:
        CSS.write_text(css + CSS_NUEVO, encoding="utf-8")
    print("app.js y estilo.css actualizados")


if __name__ == "__main__":
    main()
