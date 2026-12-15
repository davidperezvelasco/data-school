# Cimientos del producto v2 — informe

Fecha: 2026-12-15. Rama `v2/ola-1` en `F:\Proyectos\ProyectoServidor\aprender-v2`.
Commit local: `8d9b238fea2d2277840d041efbca2822aca72f42` (sin push).
Sin cambios visibles: con `V2_ACTIVAS` vacía el producto se comporta exactamente igual que antes.

## Qué hay

| Fichero | Contenido |
|---|---|
| `sitio/v2/ruteo.js` | Mapa de las 10 rutas nuevas → nombre de vista que ya devuelve `rutaActual()` + hoja CSS. Define `window.V2_RUTEO` y `window.V2_ACTIVAS` (vacía). |
| `sitio/v2/registro.js` | `window.V2` con `registrar(vista, modulo)`, `activa(vista)`, `pintar(vista, arg, principal, ctx)` (promesa; `true` si montó), `soltar()`/`desmontar()`. Carga perezosa del módulo y de su hoja; modo seguro. |
| `sitio/v2/vistas/README.md` | Contrato de un módulo: `montar({principal, arg, ctx})`, `desmontar()`, cadenas separables, solo `var(--*)`. |
| `sitio/v2/vistas/*.css` | Las 10 hojas congeladas de `v2-cimientos/vistas/` (copia byte a byte). |
| `sitio/v2/vistas/_prueba.js` | Módulo de prueba, inactivo salvo `?v2=prueba`. |
| `sitio/v2/README.md` | Cómo registrar una vista, nombres reales y modo seguro. |
| `scripts/comprobar-v2.mjs` | Puerta Playwright con servidor propio en puerto efímero. |

Enganche en el monolito: bloque de ~24 líneas al principio del `try` de `render()`
(`sitio/app.js`): si `window.V2 && V2.activa(vista)`, `await V2.pintar(...)`; si pinta,
se respeta el mismo ciclo (`body.dataset.vista` ya puesto, foco en `<main>`, `marcarNavegacion`,
`document.title`, scroll y `medirCoste`) y se sale; si no pinta, sigue el render antiguo.
Al volver a una ruta no delegada se llama `V2.soltar()`.

Build: `generar.mjs` copia `sitio/v2/**` a `web/v2/**` sin normalizar saltos de línea y
`web/index.html` carga `v2/ruteo.js` y `v2/registro.js` antes de `assets/paquete.js`.
`scripts/generar-offline.mjs` incluye `v2/ruteo.js` y `v2/registro.js` en la lista base
(verificados al instalar) y sella cada `v2/vistas/*.js|*.css` con su sha256 como archivo
suelto, para cachearlo cuando se pida (no se descargan vistas no visitadas).
`resellarOffline` los rehashea con los bytes publicados.

## Cómo registrar una vista

1. `sitio/v2/vistas/<vista-v2>.js` con `window.V2.registrar("<vista-v2>", { montar, desmontar })`.
2. Completar `sitio/v2/vistas/<vista-v2>.css` si hace falta (solo `var(--*)`).
3. Añadir el nombre v2 a `V2_ACTIVAS`. Hasta entonces el módulo no se carga.
4. Probar sin encenderlo con `?v2=<vista-v2>`.

## Nombres reales de vista (`rutaActual()`)

| Ruta nueva | Vista v2 | `vista` actual |
|---|---|---|
| `#/` | portada | `inicio` |
| `#/temario` | temario | `temario` (arg basico/intermedio/avanzado) |
| `#/c/:id` | leccion | `concepto` (arg = id) |
| `#/proyectos` | proyectos | `proyectos` |
| `#/proyectos/:id` | proyecto-detalle | `proyectos` (arg = id) |
| `#/rutas` | rutas | `rutas` (`datos`/`ingenieria` → `rutaGuiada`; `bi` → `rutaBI`) |
| `#/casos` | casos | `no-encontrada` (el monolito aún no tiene vista de casos) |
| `#/datasets` | datasets | `datasets` (arg opcional) |
| `#/progreso` | progreso | `progreso` |
| `#/buscar` | buscar | `buscar` (arg opcional) |

Las variantes con argumento de `#/rutas` no son una de las diez rutas nuevas: no se delegan.

## Puertas (tras `npm run build`)

| Puerta | Resultado |
|---|---|
| `npm test` | 142 comprobaciones, 0 fallos |
| `npm run test:tipografia` | 69/69 |
| `npm run test:usabilidad` | 133/133 |
| `npm run test:interfaz` | 21/21 |
| `npm run test:estados` | 37/37 |
| `npm run test:offline` | 100 comprobaciones |
| `npm run test:v2` (nueva) | 19/19 |

`docs/revision-ui/estados-2026-11-13.json` quedó modificado por `test:estados` (fecha y
puerto) y se restauró con `git checkout --` antes del commit.

## Notas

- El shell disponible fue PowerShell 5.1, no Git Bash; los comandos se adaptaron sin cambiar lo pedido.
- `?v2=prueba` monta `_prueba`; `?v2=prueba&v2falla=1` hace que `montar()` lance para comprobar
  la caída al render antiguo (`V2.errores()` lo anota; no hay excepción sin capturar).
- `web/v2/` incluye también los `README.md` porque la copia es literal de `sitio/v2/**`; no entran
  en el inventario offline (solo `.js` y `.css`).
- Las vistas v2 se guardan en caché al pedirlas; no van en la lista base para no romper la carga
  bajo demanda. Offline, una vista v2 no visitada no estará disponible (el monolito sigue sirviendo).
