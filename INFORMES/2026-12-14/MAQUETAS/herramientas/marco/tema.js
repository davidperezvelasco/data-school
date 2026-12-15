/* Data School — marco común (M-16): resolución del tema efectivo.
   Un único script, compartido por las 12 maquetas (se inlina en cada HTML
   para que cada fichero siga siendo autónomo, sin red).

   Reglas:
   - El tema EFECTIVO es la preferencia guardada en la clave común «ds-tema»
     (con try/catch por si el almacenamiento está bloqueado) o, si no hay,
     matchMedia('(prefers-color-scheme: dark)').
   - El icono y el nombre accesible del botón («Cambiar a modo oscuro» /
     «Cambiar a modo claro») reflejan el tema efectivo.
   - Al pulsar se invierte el tema efectivo y se guarda.
   - Se aplica color-scheme a los controles nativos.
   - En un sistema oscuro sin clave, la primera pulsación pasa a claro. */
(function () {
  "use strict";

  var CLAVE = "ds-tema";

  function leer() {
    try { return window.localStorage.getItem(CLAVE); }
    catch (e) { return null; }
  }
  function guardar(valor) {
    try { window.localStorage.setItem(CLAVE, valor); }
    catch (e) { /* almacenamiento bloqueado: el tema sigue funcionando en memoria */ }
  }

  function temaEfectivo() {
    var guardado = leer();
    if (guardado === "oscuro" || guardado === "claro") return guardado;
    var oscuroSistema = window.matchMedia && window.matchMedia("(prefers-color-scheme: dark)").matches;
    return oscuroSistema ? "oscuro" : "claro";
  }

  function aplicar(tema) {
    var oscuro = tema === "oscuro";
    var raiz = document.documentElement;
    raiz.setAttribute("data-tema", oscuro ? "oscuro" : "claro");
    raiz.style.colorScheme = oscuro ? "dark" : "light";

    var btn = document.getElementById("marco-tema");
    var texto = document.getElementById("marco-tema-texto");
    if (btn) {
      btn.setAttribute("aria-pressed", oscuro ? "true" : "false");
      btn.setAttribute("aria-label", oscuro ? "Cambiar a modo claro" : "Cambiar a modo oscuro");
    }
    if (texto) texto.textContent = oscuro ? "Modo claro" : "Modo oscuro";
  }

  aplicar(temaEfectivo());

  var btn = document.getElementById("marco-tema");
  if (btn) {
    btn.addEventListener("click", function () {
      var siguiente = temaEfectivo() === "oscuro" ? "claro" : "oscuro";
      guardar(siguiente);
      aplicar(siguiente);
    });
  }
})();
