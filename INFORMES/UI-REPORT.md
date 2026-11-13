# UI-REPORT — Data School: sistema tipográfico y tres pantallas

Fecha: 2026-11-13. Alcance: portal SPA (`F:\Proyectos\ProyectoServidor\aprender\sitio` → build
`web/`), publicado en <https://erdeivih.github.io/data-school-site/>. Contrato previo:
`aprender\ESPECIFICACION.md` (pantallas, estados y tokens tipográficos). Esta entrega vive aquí:
`UI-REPORT.md`, `medicion.json` y `capturas/` (40 PNG: 10 pantallas × 2 anchos × antes/después).

## 1. Qué se ha construido

| Pantalla | Ruta | Antes | Después |
|---|---|---|---|
| Portada | `#/` | «eyebrow» de marca encima del H1; frase y franja con las mismas 5 cifras | H1 y una sola definición con las cifras una vez; buscador; «Ver el temario» + «Ver los proyectos»; fuera la franja duplicada y el eyebrow |
| Índice de paquetes | `#/proyectos` | H1 y una lista plana: 0 H2, 0 H3; 8 filas de filtros a 390 | H1 «Proyectos», H2 «Catálogo», **63 H3** (uno por proyecto); 4 filas de filtro recorribles en horizontal (44 px por control, 16 px entre grupos); el primer proyecto asoma a 390 (y=724 en una ventana de 844) |
| Ficha P20 | `#/proyectos/P20` | pregunta de negocio y datos de ejemplo **repetidos**; tabla sin `thead`; 13 encabezados sin `id`; leyenda de tabla encogida a 3 palabras a 390 | pregunta y datos una sola vez en el bloque superior; tabla con `thead` («Salida»/«Valor»); 15 encabezados con ancla estable; leyenda a todo el ancho; ayuda offline plegada debajo |
| Sistema | tres pantallas + artículo + tabla ancha | escala sin token único; medida variable (58–72 ch); `pre` desbordando sin aviso; anclas `seccion-N` | tokens `--t-h1…--t-h4`, `--medida-lectura*`; `pre` con «desliza →» y `tabindex=0`; `id` derivado del texto y `scroll-margin-top` |

## 2. Antes / después medido (`npm run measure:tipografia`)

Medidor: `scripts/medida-tipografia.mjs` sobre la página renderizada (Playwright, Chromium), a
**390×844** y **1280×900**. Datos completos: `medicion.json` (pasada «antes» 14:39, «después»
15:10 del 2026-11-13; 10 filas comparadas). Portada / índice / P20:

| Medida | Antes | Después | Por qué |
|---|---|---|---|
| H1 a 390 | 29,8 px | **34 px** | El titular no crecía con el token: 34 px es el paso real del `clamp` a 390 |
| H1 a 1280 | 43,5 px | 43,5 px | Ya estaba en el paso alto; el token lo hace estable en las tres pantallas |
| H2 / H3 (1280 y 390) | índice: **sin H2 ni H3**; resto 24,7 / 19 | 24,7 / 19 en las tres | Jerarquía real medida, no clases: 63 entradas sin H3 no se recorren |
| Caracteres por línea a 1280 | portada 72 · índice **58** · P20 72 | 69 · **69** · 69 | Banda 66–72 con tres tokens `--medida-lectura*`; `ch` cambia con el tamaño |
| Caracteres por línea a 390 | 42 · 42 · 50 | 42 · 44 · 50 | En móvil no se impone banda: manda el ancho de la pantalla |
| Tablas que desbordan a 390 (3 pantallas) | 0 de 4 | **0 de 4** | Ya no desbordaban; se añade el apilado con rótulo para >4 columnas |
| Tabla de 9 columnas a 390 | 9 columnas apretadas | **apilada** con `data-etiqueta` | Se pierde la rejilla, no el dato; la página no desplaza (ancho = 390) |
| `pre` que desbordan / con indicador (artículo, 390) | 2 / **0** | 2 / **2** | «desliza →» visible + `tabindex=0` con foco: contenido que se sale, declarado |
| `pre` que desbordan / con indicador (ficha ancha, 390) | 3 / **0** | 3 / **3** | Íd. |
| Encabezados sin `id` (portada · P20 · artículo · tabla ancha) | 3 · 13 · 4 · 7 | **0 · 0 · 0 · 0** | `id` derivado del texto, único y estable entre cargas; `scroll-margin-top: 80 px` |
| «Eyebrow» en portada | sí | **no** | Texto de andamio (GUIA-UI §1); el H1 ya dice qué es |
| Alto de página (1280) | 2282 · 17153 · 5544 px | **2149 · 16635 · 5142 px** | Menos relleno; P20 −402 px al no repetir pregunta y datos |
| Alto de página (390) | 3395 · 20392 · 6845 px | 3260 · 20095 · 6331 px | Íd. |

Medido además en las dos pantallas que **no** se rediseñan: artículo 1280: 69 ch y 2/2 `pre` con
indicador (antes 0/2); tabla ancha 1280: 69 ch y 1 `pre` con indicador (antes 0). El sistema se
cumple fuera de las tres pantallas: eso es lo que lo hace sistema.

## 3. Estados (§3 del contrato)

| Estado | Cómo se comprueba | Resultado real |
|---|---|---|
| Cargando | los datos viajan dentro del paquete de scripts: no hay espera que simular; `#principal` se pinta sin `aria-busy` colgado | `#principal[aria-busy]` = `null` tras pintar (puerta de estados) |
| Vacío sin datos (índice) | `#proyectos-vacio` existe en el código; **no alcanzable** en el artefacto paquetado (los datos van en `assets/paquete.js`: no hay petición que cortar sin falsear el producto) | declarado no alcanzable, no se inventa captura |
| Vacío con filtros (índice) | interacción real: se busca una combinación área+rol sin resultados | `#proyectos-sin-filtro` con «Quitar filtros»; al pulsarlo vuelven los **63** |
| Error de catálogo | `estadoNoDisponible()` con «Reintentar» en el código; no alcanzable en el artefacto por el mismo motivo | declarado no alcanzable |
| Proyecto inexistente | `#/proyectos/NO-EXISTE` a 390 y 1280 | `#proyecto-no-existe`, `role="alert"`, nombra el id y ofrece «Volver al catálogo» y «Buscar» |
| Dato ausente (P20) | si falta `window.SALIDAS_PAQUETES`, el bloque «Resultado esperado» no se pinta; no se rellena con ejemplo | ruta de código + puerta de tipografía (P20 sin inventar) |
| Enlace caído | proyecto sin paquete no pinta enlace de descarga | cubierto por el catálogo (0 huecos) |

Puerta nueva y repetible: `npm run test:estados` → `_comprobar-estados-ui.mjs` (37 comprobaciones:
jerarquía del índice, vacío con filtros, proyecto inexistente a dos anchos, foco visible con teclado,
contraste calculado y no inventado — 9 tipos de texto, mínimo medido 5,46:1 — y la pregunta de P20
una sola vez).

## 4. Puertas ejecutadas (salida literal)

| Puerta | Comando | Resultado |
|---|---|---|
| Build | `npm run build` | salida 0; `web/` regenerado |
| Pruebas base | `npm test` | **142 comprobaciones, 0 fallos**; salida 0 |
| Layout | `npm run test:interfaz` | **21/21**; VERDE |
| Recorrido | `npm run test:usabilidad` | **133/133**; VERDE |
| Tipografía (nueva) | `npm run test:tipografia` | **64/64**; «Tipografía y lectura: puerta en verde» |
| Estados (nueva) | `npm run test:estados` | **37/37**; «Estados, foco y contraste: puerta en verde» |
| Diseño | `npx @enmera/ai-design-check` | **0 errores**, 322 avisos, 1 nota; salida 0 (`ai-design-check.json` limita el escaneo a `sitio/`, que es la interfaz; contenido y paquetes quedan fuera por §1) |
| Diseño en navegador | `npx @enmera/ai-design-check scan <url>` | portada **0 errores**; P20 **0 errores**; índice 9 errores de `text-not-covered` que son **falsos positivos** de la tabla plegada por diseño: `details#proyectos-descargas[open=false]` y `table.checkVisibility() = false` (contenido en `content-visibility: hidden` para el buscador del navegador). Sus avisos de contraste (2,2:1 y 1,3:1) no coinciden con la medida real: **6,07:1** (botón activo) y **5,46:1** (rótulos), medidos sobre los colores renderizados |
| Slop | auditoría `heydamir/unslop` (criterio) | **0 hallazgos nuevos**: el diff no añade degradados, ni emoji, ni mayúsculas decorativas, ni texto de relleno. Preexistentes y fuera de alcance, documentados: la cuadrícula de fondo (2 `linear-gradient`, aviso «grid-line wallpaper») y los símbolos de estado ✓/✕ (no son emoji pictográficos) |
| Publicación | URL pública | **HTTP 200**; commit publicado `d794b67`, `deploy=success`; **7/7 ficheros byte a byte** con el build local (sha256, incluido `paquetes/P20-codigo.zip`); la puerta de tipografía contra la URL: **64/64**. Republicado tras la construcción final: `paquete.js` lleva la marca de generación, así que se publica después de cada `build` para que el hash publicado sea el del árbol final |

Ajuste de una puerta anterior: `_comprobar-usabilidad.mjs` T14-2 buscaba la pregunta de negocio
dentro de `#proyecto-p20-caso`. §2.1 la deja solo en `#p20-top`; el criterio no cambia (pregunta y
datos, una sola vez) y el check ahora exige además que no se repita. De **132/133 a 133/133**.

## 5. Ojos frescos

- **Fase 1 (antes):** `INFORMES/revision-ojos-frescos-2026-11-13.md` §1–§5, revisor externo a ciegas
  con las capturas del build de partida. Diez objeciones con evidencia; las que entraban en este
  encargo están resueltas (eyebrow, duplicación de P20, jerarquía del índice, cifras repetidas de la
  portada, tabla sin cabecera, 13 anclas, `pre` sin aviso, recuentos de rol que no cuadraban).
- **Fase 2 (después):** §6 del mismo informe. En este modo de sesión no hay subagentes ni lectura de
  capturas por imagen, así que la pasada se hace sobre el sitio servido: texto visible de la primera
  pantalla, recortes, geometría (nada se sale a 390 salvo los carriles de filtro que **deben**
  desplazarse), jerarquía y foco. **Limitación declarada**: no es una revisión visual humana.

## 6. Lo que no se toca

Contenido de los paquetes, verificadores, lógica de progreso/entrega y cobro, dependencias y las
otras pantallas (heredan el sistema). Tema oscuro: fuera de esta tanda (no se ha medido).

## 7. Reproducir

```bash
cd F:\\Proyectos\\ProyectoServidor\\aprender
npm run build
npm run test:tipografia && npm run test:estados && npm run test:interfaz && npm run test:usabilidad
npm run measure:tipografia -- --prefijo despues   # -> medicion-despues.json + capturas/ui-despues-*
PORTAL=https://erdeivih.github.io/data-school-site node _comprobar-tipografia.mjs
node _verificar-publicacion-2026-11-13.mjs        # hash local vs publicado
```
