# Ola 1 v2: integración, activación y puertas

Fecha: 2026-12-16.
Repositorio del producto: `F:\Proyectos\ProyectoServidor\aprender-v2` (worktree de `aprender`, rama `v2/ola-1`).
Commit local: `e6f5345` (sin push y sin despliegue). Las seis ramas de la Ola 1 estaban ya integradas en los commits de merge `f82d0ee` (sql), `cfdf0d3` (portada), `8fde395` (casos), `d92e26b` (rutas) y `1408a21` (proyectos), además del marco común en `c389584`.

## Qué se hizo

- **Activación de las vistas.** `sitio/v2/ruteo.js` activa `["portada", "casos", "proyectos", "proyecto-detalle", "rutas"]`. Temario, lección, datasets, progreso y buscar siguen en el monolito.
- **Arranque compatible con la vuelta temprana de v2.** El registro v2 sale de `render()` antes de ejecutar el resto del render antiguo. Por eso se movió el registro del service worker a `iniciar()` y, en la rama v2, se llaman `prepararMedidasUI()` (anclas, tablas apiladas, indicadores de desbordes) y `Offline.conectar()` (panel de descarga sin conexión). El service worker vuelve a instalarse aunque la primera ruta sea v2, y la ficha de proyecto v2 conserva su panel offline.
- **SQL en la portada v2.** Se añadió a `sitio/v2/vistas/portada.js` el bloque SQL ejecutable `#sql-portada` con la consulta exacta de precios de la luz, cargado bajo demanda al pulsar «Ejecutar». La ficha de proyecto y los datasets mantienen el componente reutilizable.
- **Escala tipográfica y ajustes de las vistas.** Las vistas v2 usan `--t-h1`, `--t-h2` y `--t-h3` de forma consistente; se corrigió el alto de los radios ocultos de filtros, el apilado de tablas dinámicas en la ficha, los ids de anclas de contenido dinámico, la pregunta duplicada del bloque 1 de la ficha y el estado de error accesible con id, `role="alert"` y dos salidas.
- **Puertas actualizadas a la interfaz v2.** Las puertas de tipografía, usabilidad, interfaz, estados y offline que aún buscaban selectores del monolito en portada, proyectos, ficha de proyecto y rutas se adaptaron a los selectores y contratos v2. No se relajaron los criterios: se comprueban los mismos requisitos sobre la interfaz vigente.
- **Pruebas de vistas.** `comprobar-v2.mjs` añade comprobaciones de que las cinco vistas activas montan sin `?v2` por defecto. `comprobar-portada.mjs`, `comprobar-rutas.mjs` y `probar-offline.mjs` se ajustaron a la activación y a la ficha v2.

## Puertas (después de `npm run build`)

| Puerta | Resultado |
|---|---|
| `npm test` | 142 comprobaciones, 0 fallos |
| `npm run test:tipografia` | 69/69 |
| `npm run test:usabilidad` | 131/131 |
| `npm run test:interfaz` | 21/21 |
| `npm run test:estados` | 35/35 |
| `npm run test:offline` | 100 comprobaciones (`OFFLINE CORRECTO`) |
| `npm run test:v2` | 28/28 (`V2 CORRECTO`) |
| `scripts/comprobar-portada.mjs` | 48/48 |
| `scripts/comprobar-casos.mjs` | 112/112 |
| `scripts/comprobar-proyectos.mjs` | 87/87 |
| `scripts/comprobar-rutas.mjs` | 117/117 |
| `scripts/comprobar-sql.mjs` | 19/19 |
| `scripts/probar-portada.mjs` | verde |

Notas de ejecución:
- `comprobar-casos.mjs` dio un falso fallo puntual en el alto de 44 px de enlaces a 390 coincidiendo con carga de la máquina; repetido de forma aislada y tras la integración pasa 112/112.
- En `test:sql` la primera ejecución fría de la portada midió ~1,2 s (motor ya iniciado y caché caliente ~53 ms); los tiempos dependen de la carga de la máquina, como ya reflejó el informe del prototipo.
- `docs/revision-ui/estados-2026-11-13.json` se restauró tras la última ejecución de `test:estados` para no commitear fecha/puerto de la prueba.

## Límites y pendientes

- **Sin push ni despliegue.** La rama `v2/ola-1` queda con el commit local `e6f5345`; publicar o desplegar necesita el visto bueno de David (regla del ap. 6 de `ESPECIFICACION-v2.md`).
- **Revisión cruzada de otra familia de modelos.** No se pudo lanzar en esta sesión por cuotas agotadas (Claude semanal hasta el 18/12 3:00, Antigravity y OpenCode gratuito). El repaso de integración y las puertas se hicieron en local; queda pendiente la revisión independiente antes de ningún despliegue.
- **No medible con estas herramientas:** ejecución de DuckDB-WASM/Pyodide en todos los navegadores, comportamiento real con lector de pantalla y rendimiento con red lenta. El test SQL sí ejecuta DuckDB-WASM y la prueba offline del service worker, pero no sustituye esas comprobaciones.
- **Ola 2:** temario, lección, búsqueda, progreso, datasets y Pyodide siguen fuera de esta activación.
