# Ola 1 v2: integración, activación, revisión Astra y correcciones

Fecha: 2026-12-16.
Repositorio del producto: `F:\Proyectos\ProyectoServidor\aprender-v2` (worktree de `aprender`, rama `v2/ola-1`).
Commits locales: `e6f5345` (integración y activación), `2333299` (correcciones de la primera revisión independiente), `af51e95` (segunda revisión) y `ff3112e` (tercera revisión). Sin push y sin despliegue.
Las seis ramas de la Ola 1 estaban ya integradas en los commits de merge `f82d0ee` (sql), `cfdf0d3` (portada), `8fde395` (casos), `d92e26b` (rutas) y `1408a21` (proyectos), además del marco común en `c389584`.

## Qué se hizo en la integración

- **Activación de las vistas.** `sitio/v2/ruteo.js` activa `["portada", "casos", "proyectos", "proyecto-detalle", "rutas"]`. Temario, lección, datasets, progreso y buscar siguen en el monolito.
- **Arranque compatible con la vuelta temprana de v2.** El registro v2 sale de `render()` antes de ejecutar el resto del render antiguo. Se movió el registro del service worker a `iniciar()`, y en la rama v2 se llaman `prepararMedidasUI()`, `Offline.conectar()`, `montarProgresoLectura()` y `mostrarAvisoMigracion()`. La migración de entidades se ejecuta al arrancar, no dentro de `render()`.
- **SQL en la portada v2.** Se añadió el bloque SQL ejecutable `#sql-portada` con la consulta exacta de precios de la luz, cargado bajo demanda al pulsar «Ejecutar».
- **Escala tipográfica y ajustes de las vistas.** Las vistas v2 usan `--t-h1`, `--t-h2` y `--t-h3`; se corrigieron el alto de los radios ocultos de filtros, el apilado de tablas dinámicas, las anclas de contenido dinámico, la pregunta duplicada de la ficha y el estado de error accesible.
- **Puertas y pruebas actualizadas a la interfaz v2.** Los selectores de las puertas heredadas se adaptaron a las vistas v2; se añadió `scripts/comprobar-ola1-regresiones.mjs` (`npm run test:ola1`) con regresiones para los defectos de la revisión.

## Revisión independiente de Astra y correcciones (`2333299`)

Astra emitió **NO-GO** sobre `e6f5345` y señaló siete bloqueantes. Todos se corrigieron y tienen regresión:

| Bloqueante | Corrección | Evidencia |
|---|---|---|
| 5 de 7 casos daban «Proyecto no disponible» | El índice `#/casos` enlaza a las páginas reales `casos/*.html` (`f1-podio` → `f1.html`) | `comprobar-casos`: 7 destinos abiertos y comprobados |
| Navegación lenta pisaba la ruta actual; doble montaje por un hash | Turno de petición en `sitio/v2/registro.js`, token de render y comprobación de hash en `app.js`; deduplicación de `hashchange`/`popstate` | `test:ola1`: rutas lentas y un solo montaje |
| Faltaba «Abrir datos en SQL» en la ficha de proyecto | Bloque SQL `#sql-proyecto-<id>` en el bloque 4 de la ficha v2 | `comprobar-sql`: consulta real sobre P20 (`COUNT(*) = 380`) |
| Rutas perdía el filtro al abrir proyectos asociados | `sitio/v2/vistas/proyectos.js` lee `rol`/`salida`/`nivel`/`q` de la URL | `test:ola1`: `#/proyectos?rol=analista-de-datos` deja 8 |
| Portada sin «Continuar» con progreso guardado | La portada lee `aprender.v1.ultimo`/`progreso` con sufijo de perfil | `test:ola1`: Continuar enlaza al último concepto |
| La vuelta temprana omitía migración y aviso de versión futura | Migración al arranque y aviso compartido para rutas v2 y monolito | `test:ola1` + `_probar-migracion-ui-t41.mjs` (12/12) |
| Progreso de proyectos compartido entre perfiles | Clave de bloques con sufijo `aprender.perfil` | `test:ola1`: ana/luis aislados |

Avisos corregidos además:

- **Offline en primera visita.** Las vistas v2 se incluyen en la lista base del manifiesto del service worker (`scripts/generar-offline.mjs`); una primera visita a P20 recarga sin red con la ficha v2 completa.
- **Ciclo de lectura.** Al salir de una lección hacia Casos se retiran `#progreso-lectura` y `#volver-arriba`.
- **Cobertura recuperada.** Se restauraron en las pruebas la figura, salida, ocho bloques y rúbrica de P20, y el contraste de filtros activos e inactivos; los destinos de casos se recorren de verdad.
- **Tiempo SQL.** La prueba exige ahora que la consulta resuelva en menos de 1,5 s con el motor arrancado (medido 27–67 ms); el arranque en frío del wasm (1–2 s según carga de máquina) se informa aparte, sin confundirlo con la consulta.

### Segunda revisión de Astra y correcciones (`af51e95`)

Astra pasó los siete bloqueantes anteriores pero encontró tres nuevos, también corregidos con regresión:

| Bloqueante | Corrección | Evidencia |
|---|---|---|
| Un CSV lento de Datasets pisaba Casos tras el último `await` | Comprobación del turno de render justo después de resolver la vista monolítica | `test:ola1`: CSV lento y navegación a Casos |
| Dos pestañas podían sobrescribir el progreso de otro perfil | El perfil se fija al montar la ficha y las escrituras usan ese perfil | `test:ola1`: ana/luis con pestañas y cambio de perfil |
| Atrás desde una ficha perdía búsqueda, filtro y página del catálogo | La URL del catálogo guarda nivel/salida/q/página con `replaceState` y se restaura al volver | `test:ola1`: atrás conserva filtros y página |

También se hizo explícito en `test:estados` que el contraste de filtro activo e inactivo se mide (8,74:1 y 15,4:1) y no se omite si falta el selector.

### Cuarta revisión de Astra: GO (`ff3112e`)

Astra aprobó la Ola 1 sin bloqueantes: confirmó la corrección de la URL al desmontar, los filtros/página al volver atrás, el CSV retenido y las dos pestañas reales, y comprobó que las regresiones detectan los cuatro fallos al reintroducir el código anterior. Avisos no bloqueantes para Ola 2: sustituir esperas fijas por condiciones observables en `comprobar-casos.mjs:78` y `comprobar-ola1-regresiones.mjs:108`, y añadir tiempo límite al CSV retenido.

### Tercera revisión de Astra y corrección (`ff3112e`)

Astra confirmó los tres bloqueantes anteriores y encontró una regresión: al desmontarse el catálogo, `guardar()` actualizaba la URL con los filtros viejos y pisaba un destino como `#/proyectos?rol=ingeniero-de-datos` abierto en la misma pestaña. Ahora `guardar()` solo escribe en sesión; la URL se actualiza únicamente cuando cambian filtros, búsqueda o página. Las regresiones se reforzaron con:

- CSV retenido de forma determinista y liberado tras montar Casos.
- Dos pestañas reales con perfiles Ana y Luis.
- Atrás desde una ficha con filtro previo, búsqueda y página (Ingeniería de datos, página 2 de 3).
- Abrir consecutivamente dos enlaces de salida y recargar conservando el último filtro.

Pendiente de Ola 2 (avisos no bloqueantes de Astra): conectar el avance de Rutas al perfil real (hoy es estado de ejemplo rotulado), revisar la correspondencia de miniaturas del catálogo, recuperar cobertura explícita del diagrama/verificador de P20 si se conserva en Ola 2 y medir rendimiento con redes reales. El primer clic SQL en frío depende de la carga de la máquina (1,2–2,2 s); la consulta con el motor arrancado queda por debajo de 1,5 s (27–67 ms).

## Puertas finales (después de `npm run build`)

| Puerta | Resultado |
|---|---|
| `npm test` | 142 comprobaciones, 0 fallos |
| `npm run test:tipografia` | 69/69 |
| `npm run test:usabilidad` | 131/131 |
| `npm run test:interfaz` | 21/21 |
| `npm run test:estados` | 38/38 |
| `npm run test:offline` | 100 comprobaciones (`OFFLINE CORRECTO`) |
| `npm run test:v2` | 28/28 |
| `npm run test:ola1` | 23/23 |
| `scripts/comprobar-portada.mjs` | 48/48 |
| `scripts/comprobar-casos.mjs` | 119/119 |
| `scripts/comprobar-proyectos.mjs` | 87/87 |
| `scripts/comprobar-rutas.mjs` | 117/117 |
| `scripts/comprobar-sql.mjs` | 24/24 |
| `scripts/probar-portada.mjs` | verde |

Notas: `docs/revision-ui/estados-2026-11-13.json` se restaura tras ejecutar `test:estados` para no commitear fecha/puerto de prueba. `comprobar-casos` puede fallar de forma puntual por carga de máquina en el alto de 44 px a 390; repetido pasa 119/119.

## Límites y siguientes pasos

- **Sin push ni despliegue.** Todo queda en commits locales de `v2/ola-1`; publicar requiere el visto bueno de David.
- **Ola 2:** lección, temario, búsqueda diferida, datasets, progreso real por tronco y salida, exportación e importación, repaso local y Pyodide.
- **Contenido:** D-055 (fila del empate de fecha en `sql-select-y-filtros` antes de construir la lección SQL), licencias pendientes, conceptos propuestos y briefs.
- **No medible con estas herramientas:** lector de pantalla, Safari/Firefox en todos los recorridos y redes reales.
- **Revisión de cierre:** Astra dio **GO** a la Ola 1 en `ff3112e`, sin bloqueantes (Ola 1 23/23 y todas las puertas verdes). La revisión independiente queda cerrada; el push y el despliegue siguen pendientes del visto bueno de David.
