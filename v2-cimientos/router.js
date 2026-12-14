/* Data School v2 — router de cimientos (CONTRATO CONGELADO).
   Fuente de rutas: ESPECIFICACION-v2.md, apartado 4 (mapa de pantallas).
   Reglas: hash routing (`#/...`), sin dependencias, sin motor SQL, sin Pyodide,
   sin indice de busqueda en la carga inicial (criterio de rendimiento, ap. 5).
   Las Olas 1 y 2 implementan cada vista; este fichero no se amplia sin
   descongelar el contrato (ver CONTRATOS.md). */

var RUTAS = {
  "/": { vista: "portada", css: "vistas/portada.css", titulo: "Data School" },
  "/temario": { vista: "temario", css: "vistas/temario.css", titulo: "Temario" },
  "/c/:id": { vista: "leccion", css: "vistas/leccion.css", titulo: "Leccion" },
  "/proyectos": { vista: "proyectos", css: "vistas/proyectos.css", titulo: "Proyectos" },
  "/proyectos/:id": { vista: "proyecto-detalle", css: "vistas/proyecto-detalle.css", titulo: "Proyecto" },
  "/rutas": { vista: "rutas", css: "vistas/rutas.css", titulo: "Rutas" },
  "/casos": { vista: "casos", css: "vistas/casos.css", titulo: "Casos" },
  "/datasets": { vista: "datasets", css: "vistas/datasets.css", titulo: "Datasets" },
  "/progreso": { vista: "progreso", css: "vistas/progreso.css", titulo: "Progreso" },
  "/buscar": { vista: "buscar", css: "vistas/buscar.css", titulo: "Buscar" }
};

var NAVEGACION = ["temario", "proyectos", "rutas", "progreso"];

function normalizarHash(hash) {
  var ruta = (hash || "").replace(/^#/, "") || "/";
  return ruta.split("?")[0];
}

function resolver(ruta) {
  var limpia = normalizarHash(ruta);
  if (RUTAS[limpia]) return { nombre: limpia, params: {}, meta: RUTAS[limpia] };
  var partes = limpia.split("/").filter(Boolean);
  if (partes.length === 2 && partes[0] === "c") {
    return { nombre: "/c/:id", params: { id: partes[1] }, meta: RUTAS["/c/:id"] };
  }
  if (partes.length === 2 && partes[0] === "proyectos") {
    return { nombre: "/proyectos/:id", params: { id: partes[1] }, meta: RUTAS["/proyectos/:id"] };
  }
  return null;
}

function hojaDeVista(nombre) {
  return RUTAS[nombre] ? RUTAS[nombre].css : null;
}

/* La activacion real (cargar css, marcar aria-current, foco en <main>)
   la implementan las Olas 1 y 2. Aqui solo el contrato de resolucion. */
if (typeof module !== "undefined" && module.exports) {
  module.exports = { RUTAS: RUTAS, NAVEGACION: NAVEGACION, resolver: resolver, hojaDeVista: hojaDeVista };
}
