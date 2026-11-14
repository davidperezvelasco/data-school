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
| **Controles tapados** (§2.1) | 0 de 26 · 0 de 145 · 0 de 16 | **0 de 26 · 0 de 145 · 0 de 16** | La métrica nueva entra en el medidor y en la puerta; cero en las tres pantallas y también en artículo y tabla ancha |

Medido además en las dos pantallas que **no** se rediseñan: artículo 1280: 69 ch y 2/2 `pre` con
indicador (antes 0/2); tabla ancha 1280: 69 ch y 1 `pre` con indicador (antes 0). El sistema se
cumple fuera de las tres pantallas: eso es lo que lo hace sistema.

### 2.1 Controles tapados

Un control (`a`, `button`, `summary`, `input`, `select`, `textarea`, `[role=button]`) cuenta como **tapado** cuando, tras llevarlo al centro de la ventana con `scrollIntoView({ block: "center", behavior: "instant" })`, el punto central de su caja lo ocupa otro elemento (`document.elementFromPoint` no es él ni un descendiente ni un ascendiente suyo). Los controles ocultos a propósito —la tabla de descargas dentro de su `<details>` cerrado— no entran. La medida está en `scripts/medida-tipografia.mjs` y la puerta la exige en las tres pantallas a 390 y 1280 (check `9 · … ningún control tapado`).

**Rojo → verde de la métrica:** la primera versión dio **1 tapado** en portada 390 y la puerta se puso en **69/70**. No era un defecto de la pantalla: `html { scroll-behavior: smooth }` hace que `scrollIntoView` sea asíncrono, así que la caja seguía en su sitio y su centro caía bajo la barra inferior fija. El medidor se corrigió con `behavior: "instant"` y la puerta volvió a verde **70/70**. El falso positivo queda documentado porque es la trampa que tenía la métrica, no un cambio de criterio.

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
| Tipografía (nueva) | `npm run test:tipografia` | **70/70**; «Tipografía y lectura: puerta en verde». Seis comprobaciones nuevas: ningún control tapado en las tres pantallas a 390 y 1280 |
| Estados (nueva) | `npm run test:estados` | **37/37**; «Estados, foco y contraste: puerta en verde» |
| Pantallas heredadas (nueva) | `npm run test:pantallas` | **532/532** (14 comprobaciones × 19 pantallas × 2 anchos); «las 19 pantallas heredadas cumplen el sistema tipográfico y los objetivos táctiles» |
| Diseño | `npx @enmera/ai-design-check` | **0 errores**, 322 avisos, 1 nota; salida 0 (`ai-design-check.json` limita el escaneo a `sitio/`, que es la interfaz; contenido y paquetes quedan fuera por §1) |
| Diseño en navegador | `npx @enmera/ai-design-check scan <url>` | portada **0 errores**; P20 **0 errores**; índice 9 errores de `text-not-covered` que son **falsos positivos** de la tabla plegada por diseño: `details#proyectos-descargas[open=false]` y `table.checkVisibility() = false` (contenido en `content-visibility: hidden` para el buscador del navegador). Sus avisos de contraste (2,2:1 y 1,3:1) no coinciden con la medida real: **6,07:1** (botón activo) y **5,46:1** (rótulos), medidos sobre los colores renderizados |
| Slop (medido) | `_auditar-slop.mjs` sobre 3 pantallas × 2 anchos (checklist `heydamir/unslop`) | **0 degradados, 0 mayúsculas con tracking, 0 pastillas con caja, 0 sombras de color, 0 emoji, 0 «!», 0 reclamos, 0 puntos finales, 0 pesos ≥800, 0 datos falsos**. Signos cerrados en la segunda ronda (§8); movimiento: 0 `transition: all`, 0 `hover: scale`, 0 `pulse/ping` |
| Tarjeta OG | `npm run og:check` | **1200×630 · 52.411 B · sha256 f54359dde2ec55b3…**; el PNG publicado es el versionado en `recursos/og/` |
| Previas | `npm run audit:previas` | **0 SVG anunciadas como previa**; 1 tarjeta PNG absoluta en `index.html` y `todo.html`; 349 SVG de contenido tratadas como «sin previa» |
| Publicación | URL pública | **HTTP 200**; commit publicado `bd078db`, `deploy=success`; **8/8 ficheros byte a byte** con el build local (sha256, incluidos `paquetes/P20-codigo.zip` y `og/tarjeta-og.png`); la puerta de tipografía contra la URL: **70/70**. Republicado tras la construcción final: `paquete.js` lleva la marca de generación, así que se publica después de cada `build`. |

### 4.1 Puertas de diseño: `ai-design-check` y `unslop`

**`ai-design-check`.** Sobre el código de interfaz (`sitio/`, con `ai-design-check.json`): **0 errores**, 322 avisos, 1 nota. En navegador (`scan`): portada **0 errores**, P20 **0 errores**, índice 9 errores `text-not-covered` que son falsos positivos de la tabla plegada por diseño (`details[open=false]`, `checkVisibility()=false`) y avisos de contraste desmentidos por la medida real (6,07:1 y 5,46:1).

**`unslop` (heydamir/unslop, CC BY 4.0).** No es un CLI de auditoría: es un checklist. Se aplicó el checklist de `references/signs.md` **midiendo** sobre la página renderizada (`_auditar-slop.mjs`, 3 pantallas × 2 anchos) y guardando la instantánea del sitio (`docs/revision-ui/unslop-original.html` y `unslop-live-390|1280.png`, con `scripts/snapshot.mjs` de la skill). Resultado signo a signo:

| Signo (checklist) | Medido después | Veredicto |
|---|---|---|
| Degradados púrpura/violeta, texto con degradado, blobs | 0 elementos con `background-image: gradient` visibles en 6 mediciones | pasa (la retícula de papel de `#app` es `linear-gradient` neutro, preexistente, documentado) |
| Brillos o sombras de color | 0 `box-shadow` no-`inset` en contenido; 1 sombra neutra `rgba(0,0,0,.12)` en una barra | pasa |
| Bordes neón / muchas tintas | 322 avisos de escala de espaciado de 4 px en el escaneo de código, preexistentes | abierto, fuera de alcance |
| Titulares a peso 800/900 | **0** elementos con peso ≥800; pesos usados: 400, 600, 700 | pasa |
| Mayúsculas con tracking ancho | 4 en índice (`Rol:`, `Área:`, `Nivel:`, `Orden:`) y 8 en P20 (pastillas, `rotulo`, `Qué se entrega:`), todas preexistentes | hallazgo abierto (no introducido por la tanda) |
| Demasiados tamaños en una pantalla | portada 6 y índice 5 tamaños (escala de 4 pasos + cuerpo + nota); P20 10, por componentes heredados (pastillas, diagrama) | parcial: la escala de los tres títulos es única; los tamaños sueltos son de componentes que no se rediseñan |
| Emoji de interfaz / iconos multicolor | **0** emoji pictográficos; ✓/✕ de estado son glifos de texto | pasa |
| Copy: hype, exclamaciones, puntos finales, datos falsos | **0** palabras de reclamo, **0** «!», **0** botones con punto final, **0** datos falsos | pasa |
| Badges `PRO`/`New ✨`, pastillas en todo | 0 badges; 6 pastillas de metadatos en P20 (preexistentes) | abierto, preexistente |
| Pill/badge encima del titular (landing) | **0**: el «eyebrow» se eliminó en esta tanda | pasa (cerrado aquí) |
| Movimiento: `transition-all`, `hover:scale`, `pulse` | **0** `transition: all`, **0** `hover: scale`, **0** `pulse/ping` | pasa |

**Lectura honesta:** la tanda no introduce ninguno de los signos ruidosos (degradados, brillos, emoji, reclamos, mayúsculas nuevas, movimiento); los hallazgos que quedan son de componentes heredados y se documentan, no se tocan aquí.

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
npm run test:tipografia && npm run test:estados && npm run test:interfaz && npm run test:usabilidad && npm run test:pantallas
npm run measure:tipografia -- --prefijo despues   # -> medicion-despues.json + capturas/ui-despues-*
PORTAL=https://erdeivih.github.io/data-school-site node _comprobar-tipografia.mjs
node _verificar-publicacion-2026-11-13.mjs        # hash local vs publicado
PORTAL=http://127.0.0.1:8788 node _auditar-slop.mjs  # 0 degradados, 0 brillos, 0 emoji, 0 reclamos...
npm run og:tarjeta && npm run og:check && npm run audit:previas
node _unslop-snapshot.mjs http://127.0.0.1:8788/ docs/revision-ui/unslop-original.html data-school --width 1280 --height 900 --light
```

## 8. Segunda ronda: cierre de signos y previa social (2026-11-13, tarde)

Las tres cosas que quedaron abiertas en la primera ronda **se cierran, no se justifican**; y el portal
estrena la previa social que no existía.

### 8.1 Los tres signos, medidos antes y después

Medido con `_auditar-slop.mjs` sobre la página renderizada (3 pantallas × 2 anchos) con la **misma
definición en las dos pasadas**: el «antes» se reconstruyó del commit `d605f87` en un árbol aparte y
el «después» es el build publicado. JSON en `unslop-antes-2026-11-13.json` y
`unslop-despues-2026-11-13.json` de esta carpeta.

| Signo | Antes (portada · índice · P20) | Después | Qué se hizo |
|---|---|---|---|
| Degradados (retícula de papel de `#app`) | 1 elemento con 2 `linear-gradient` en las tres pantallas | **0 · 0 · 0** | Fuera la retícula; fondo liso, claro y oscuro |
| Mayúsculas con tracking | 4 · 8 · 12 | **0 · 0 · 0** | Caja de frase y tracking normal en todo el armazón (`estilo.css`); el HTML ya estaba en caja de frase |
| Pastillas de P20 | 6 componentes, **5 con caja** (borde + fondo + relleno) | 6 componentes, **0 con caja** | Se conserva la clase y el color semántico (nivel, rol, herramientas); se retira la caja: borde, fondo, radio y relleno a 0, con separador «·» |

Por qué se quitan: los tres son signos del checklist (`Uppercase labels with wide tracking`, `Every
element a full pill`, `Floating grids behind the hero`) y ninguno informa: los rótulos se leen igual
en caja de frase, el color semántico de las pastillas sobrevive sin caja y la retícula era decoración.

### 8.2 Previa social: de «sin previa» a una tarjeta PNG versionada

**Antes:** el artefacto **no declaraba ninguna `og:image`** (0 previas). Las únicas imágenes SVG son
las figuras del temario: **349 referencias SVG** en `todo.html`, que un crawler social no renderiza y
por tanto cuentan como «sin previa». (El encargo hablaba de 47: la auditoría del artefacto no
reproduce esa cifra; da 349 referencias y 0 previas declaradas.)

**Después:** una tarjeta PNG de **1200×630** (52.411 B, sha256 `f54359dde2ec55b3…`) generada por
`scripts/generar-tarjeta-og.mjs` y versionada en `recursos/og/tarjeta-og.png` + `tarjeta-og.json`
(versión, hash del generador, hash del PNG, datos 459 fichas / 13 fases / 63 proyectos / 63 paquetes).
`npm run og:check` verifica que el PNG es exactamente el versionado; `generar.mjs` lo copia a
`web/og/` y declara `og:image`, `og:image:*` y `twitter:image` **con URL absoluta** en `index.html`
y `todo.html`.

`npm run audit:previas` (2 páginas): 2 previas declaradas por página, **0 SVG anunciadas**, 349 SVG
de contenido tratadas como «sin previa», tarjeta publicada = versionada. Salida real: «Previas:
ninguna SVG anunciada como og:image; 1 tarjeta PNG absoluta por página».

### 8.3 Puertas de la segunda ronda (salida real)

| Puerta | Resultado |
|---|---|
| `npm test` | **142/0** · exit 0 |
| `npm run test:tipografia` | **70/70** · local y contra la URL pública |
| `npm run test:estados` | 37/37 · verde |
| `npm run test:interfaz` | 21/21 · verde |
| `npm run test:usabilidad` | 133/133 · verde |
| `npx @enmera/ai-design-check` | **0 errores** · 322 avisos · 1 nota |
| `npm run og:check` | tarjeta 1200×630 · 52.411 B · sha256 `f54359dde2ec55b3…` |
| `npm run audit:previas` | 0 SVG como previa · 1 PNG absoluta por página |
| `unslop` medido | 0 degradados · 0 mayúsculas con tracking · 0 pastillas con caja · 0 emoji · 0 reclamos · 0 pesos ≥800 |
| Publicación | commit `bd078db` · `deploy=success` · HTTP 200 · **8/8 ficheros byte a byte** (incluye `og/tarjeta-og.png`, servido `image/png`) |


## 9. Las 19 pantallas heredadas (2026-11-13, segunda tanda)

La tanda anterior rediseñó portada, índice, P20 y las dos pantallas de lectura. Estas 19 heredan el
CSS y el JS del sistema pero no se habían medido una a una. **Ya venían heredando la tipografía**
(H1 34/43,5 px, tablas sin scroll, código con aviso, anclas y controles tapados a 0), así que lo que
faltaba de verdad eran los **objetivos táctiles**: se han medido **1.033 controles por debajo de
24 px** y se han llevado a **0**.

**Las 19:** orientación, plan, fase, ruta, sesión, repaso, pendientes (estudiar) · biblioteca,
biblioteca sin resultados, mapa, glosario, favoritos, notas, dudas (explorar) · progreso, informe,
laboratorios, experimentos, paquetes (avanzar). Son las 23 filas de esas tres familias del
`docs/ui-inventario/INVENTARIO-PANTALLAS.md` menos las 4 ya rediseñadas (inicio, proyectos, ficha de
proyecto y ficha de concepto).

**Método.** `_medir-pantallas.mjs` (medidor) + `scripts/medir-pantallas.mjs` (levantas servidor y
mide), a **390×844** y **1280×900**, con capturas en `INFORMES/capturas-heredadas/` (76 PNG: antes y
después × 19 × 2). La puerta `npm run test:pantallas` comprueba 14 cosas por pantalla y ancho:
sin errores de vista, sin desborde de página, un solo h1 y a escala (≥30/≥34), jerarquía sin saltos,
medida de lectura 66–72 cuando hay prosa larga, tablas sin scroll, código con aviso, anclas únicas,
controles tapados 0, contraste AA, sin texto recortado y objetivos táctiles ≥24 px.
**532/532 en verde.**

| Medida (38 filas: 19 pantallas × 2 anchos) | Antes | Después |
|---|---|---|
| Objetivos táctiles <24 px | **1.033** (1.033 medidos en esa pasada) | **0** (de 2.996 medidos) |
| Contraste AA | 0 | 0 |
| Texto recortado | 0 | 0 |
| Tablas con scroll a 390 | 0 | 0 |
| `pre` que desbordan sin aviso | 0 | 0 |
| Anclas sin id | 0 | 0 |
| Controles tapados | 0 | 0 |
| Errores de vista | 0 | 0 |
| H1 a 390 · 1280 | 34 · 43,5 px | 34 · 43,5 px |
| Medida de lectura 1280 (páginas con prosa larga) | 69 ch | 69 ch |

**Las 8 pantallas que sí fallaban, una a una** (objetivos <24 px, antes → después):

| Pantalla | Antes | Después | Dónde estaban |
|---|---|---|---|
| Mapa | **906** | 0 | 447 enlaces de 22 px a 390 y 459 a 1280, en `#/mapa` |
| Biblioteca | **60** | 0 | resultados de 22 px a 1280 |
| Plan | **19** | 0 | enlaces de 22 px dentro de tablas a 1280 |
| Progreso | **18** | 0 | enlaces de 22 px en `competencia-detalle`, a los dos anchos |
| Sesión | **16** | 0 | conceptos de 22 px en `plan-fila`, a los dos anchos |
| Informe | **8** | 0 | casillas de 13 px en el exportador |
| Dudas | **4** | 0 | campos de texto de 21 px |
| Experimentos | **2** | 0 | campo de texto de 21 px |

**Qué se cambió (solo CSS, `sitio/estilo.css`):** los enlaces de listas, tablas, tarjetas y migas
pasan a `inline-flex` con `min-height: 24px`; las casillas a 24×24; los campos de texto a 28 px. Los
enlaces en línea dentro de una frase se dejan como estaban: WCAG 2.2 §2.5.8 los exime y subirlos
rompería el ritmo de lectura. El alto de las páginas apenas cambia (plan 9.711 → 9.337 px a 390;
ruta 57.844 → 56.107) porque el sistema ya venía aplicado.

**Un fallo de medición, corregido:** la primera pasada marcaba fallos de contraste en las 19
pantallas; eran falsos positivos del medidor — los navegadores devuelven `color(srgb …)` cuando hay
`color-mix` y un parser de regex leía 0,98 como canal 0-255. Se cambió el parser a canvas (normaliza
cualquier sintaxis a RGBA) y las 19 pantallas dan **0 fallos de contraste**. El error queda aquí
porque la medición también se corrige, no solo el código.


## 10. Ronda de Codex sobre la portada (2026-11-14)

**Método.** Cada hallazgo se pasó por `_medir-portada.mjs` (viewport 390×844 y 1280×900; capturas de
**viewport** en `INFORMES/capturas-portada-codex/`; JSON `portada-antes.json` y `portada-despues.json`).
Lo que no aguantó la medición se documenta, no se aplica.

### 10.1 Balance de los 5 hallazgos (uno por línea)

| # | Veredicto | Medición antes → después | Por qué |
|---|---|---|---|
| 1 | **Aplicado** | 4 cifras → **0**; CTA y 512–608 → **481–578** (ventana de 844) | La frase sí encadenaba cifras; el CTA **no** estaba fuera de la pantalla, así que se corrigió la frase y no se tocó el CTA |
| 2 | **Aplicado** | 6 tarjetas · 1.292 px → **3 · 751 px** (**−41,9 %**) | Criterio «≥40 % más corta» cumplido con 3 tarjetas + enlace al catálogo completo |
| 3 | **Aplicado** | 0 → **3/3** tarjetas con objetivo | Objetivo de una línea (primera proposición del resumen) antes del botón |
| 4 | **Aplicado** | 2 enlaces <44 px (CV 18×44 y uno invisible 0×0) → **0**; solapes 0 → **0**; 21 enlaces | Pie en columna, 44 px de alto y ancho completo |
| 5 | **Descartado: falso positivo** | Al final del scroll: último enlace legal («Términos») termina en y=768 y la barra inferior empieza en y=790 → **22 px de hueco**, `tapado=false`, `scrollMaximo=true` | El «corte» solo existe en la captura de **página completa** con la barra fija pintada encima del pie; en el navegador no se produce. No se cambia CSS por un artefacto; se cambia el método: capturas de revisión de **viewport 390×844** |

**Falso positivo, con nombre y número:** el hallazgo **5**. Los hallazgos **1–4** eran ciertos y están aplicados. El sexto («la marca y el menú aparecen después de los paquetes»), que ya descartaste tú, es el mismo artefacto: en el DOM la cabecera va antes y la captura de viewport lo confirma.

**Re-medido contra la URL publicada** (`d780550`, 2026-11-14 10:53): los cinco criterios devuelven
los mismos números que la columna «después» — **0 cifras**, CTA **481–578** y en la primera
pantalla, **3 tarjetas · 751 px · 3/3 con objetivo**, **21 enlaces** en el pie con **0 pequeños y
0 solapes**, `tapado=false`. Comando: `PORTAL=https://erdeivih.github.io/data-school-site node
_medir-portada.mjs`; salida en `INFORMES/portada-publico-medido.json`. El «antes» sale de
`portada-antes.json`: 4 cifras, CTA 512–608, 6 tarjetas · 1.292 px, 0 con objetivo y 2 enlaces
pequeños (18×44 y 0×0).

| # | Hallazgo | Antes (medido) | Cambio | Después (criterio) |
|---|---|---|---|---|
| 1 | El párrafo encadena cifras y empuja el CTA | **4 cifras** en la frase; el CTA **sí** cabía en la primera pantalla (y 512–608 de 844) | Frase de propuesta sin cifras; las cifras pasan al temario (`#/plan`: «El temario completo: 459 fichas · 8 laboratorios · 63 proyectos · 63 paquetes») | **0 cifras**; CTA visible (y 481–578) |
| 2 | 6 tarjetas idénticas, ~1.500 px | 6 tarjetas; sección **1.292 px** | 3 tarjetas + «Ver los 63 paquetes y sus fichas →» | **751 px → −41,9 %** (≥40 %) |
| 3 | Nivel y peso, pero no qué se aprende | **0** tarjetas con objetivo | Objetivo de una línea (primera proposición del resumen) **antes** del botón | **3/3** tarjetas |
| 4 | Enlaces del pie en línea y pequeños | 21 enlaces; **2** con área <44 px (CV 18×44; uno invisible 0×0) | Columna vertical, 44 px y ancho completo | **0 pequeños, 0 solapes** |
| 5 | Legal bajo la barra inferior fija | **No reproducido**: al final del scroll el último enlace legal termina por encima de la barra (`tapado:false`, scroll máximo alcanzado) | Ningún cambio | El criterio ya se cumplía; el «corte» era artefacto de la captura de página completa |

**Descartado:** «la marca y el menú aparecen después de los paquetes». Es un artefacto de la captura
de página completa con cabecera fija: en el DOM la cabecera va antes y la captura de viewport lo
confirma. **Cambio de método:** las capturas de revisión son de viewport (390×844), no de página
entera.

**Puertas ajustadas al contrato nuevo (no relajadas):** T2-1 pasa de exigir 6 descargas y 6 fichas a
**3 + enlace al catálogo completo** (lo que pide el diseño nuevo), y la frase de portada se admite en
singular/plural (`ficha(s)`, `paquete(s)`); usabilidad queda en **134/134** (una comprobación más).
Al añadir el objetivo, la medida de lectura de la portada falló (69/70) y se corrigió calibrando su
`max-width` a 34 em para 13 px (→ **70/70**).

**Cierre del paso (2026-11-14, corregido).** Sí hizo falta republicar. Al volver a medir, la
comprobación daba **7/8**: `assets/paquete.js` tenía el mismo tamaño y otros bytes (`72d70fe38b46`
local frente a `27049b9818af` publicado). La causa no era la publicación sino el build:
`generar.mjs` escribía `new Date().toISOString()` en `datos/portal.js`, que `assets/paquete.js`
concatena, así que **cada compilación cambiaba los bytes** y el hash solo podía coincidir hasta
la siguiente. La marca pasa a ser determinista (fecha opcional con `SOURCE_DATE_EPOCH`).

**Publicación y comprobación real:** commit publicado **`d780550`** (antes `bd078db`),
`deploy=success` y HTTP 200; **8/8 ficheros byte a byte** con el build local, que ahora es
**reproducible** (tres compilaciones, un solo hash: `15586f987914652e…`); rutas principales con
**HTTP 200**; y los **tres tamaños tipográficos en la foto publicada**: H1 **34/43,5 px** ·
H2 **24,7 px** · H3 **19 px** en portada, índice y P20. Salida literal en
`INFORMES/cierre-publicacion-2026-11-14.md` y `INFORMES/tipografia-publica.json`.


## 11. Recursos de diseño y revisión de Codex por CLI (2026-11-14)

**Método.** Leídas `indice/GUIA-UI.md` y `indice/RECETAS-UI.md` (familia **F · Documentación o guía**).
Captura de viewport **390×844** de la ficha P20 (`INFORMES/capturas-portada-codex/ui-390.png`) pasada por
`codex exec --sandbox read-only -i capturas/ui-390.png` (codex-cli 0.165.0, modelo `gpt-6.1-sol`).
Cada hallazgo se contrastó **midiendo la URL publicada** antes de aceptarlo.

### 11.1 Familia F: lo que pide y lo que hay

| Pieza obligatoria | Estado medido | Evidencia |
|---|---|---|
| Índice navegable | **sí** | índice de 63 proyectos |
| Búsqueda | **sí** | «Buscar» en cabecera y barra inferior |
| Copiar código con un clic | **sí** | **1.478** botones `class="copiar"` en el artefacto (`todo.html`, 2.424 `<pre>`) |
| Bloques de código sin corte horizontal | **sí** | indicador «desliza →» (puerta de tipografía) |
| Navegación anterior/siguiente | **no en la ficha** | P20: **0** enlaces «anterior», **0** «siguiente», **0** `rel=prev/next` |
| Marca de qué versión documenta | **no** | **0** marcas de versión en el documento |

### 11.2 Los 3 hallazgos de Codex sobre la captura de 390

| # | Hallazgo | Medición en la URL publicada | Veredicto |
|---|---|---|---|
| 1 | La apertura retrasa el resultado consultable (proponía reducir el H1) | Tabla en **y=675** con **2 de 3** filas visibles a 844 | **Cierto lo medido, remedio rechazado**: el H1 de **34 px a 390** es contrato certificado en esta misma tanda; bajarlo por un viewport rompe la escala. Sin cambio |
| 2 | Los metadatos parten `futbol-partidos.csv` | El `<code>` ocupa **2** rectángulos (parte por el guion) | **Aplicado**: `nowrap` en `.datos-ejemplo-rotulo code` → **1** rectángulo, píldora de **332 px**, sin desborde (`scrollWidth === clientWidth`) |
| 3 | La barra inferior no marca el destino actual | `aria-current` nulo en §Plan/◈Repaso/▤Progreso/⌕Buscar **en P20**; en `#/plan` sí marca «Plan» y «§Plan» | **Descartado**: ninguna de las cuatro opciones corresponde a una ficha, así que no hay destino que marcar; el mecanismo existe y funciona |

**No evaluable desde una captura estática** (lo declara el propio Codex y se confirma): si la barra
tapa contenido al final del scroll (ya medido aparte: `tapado=false`), contraste exacto, foco y
nombres accesibles (cubiertos por otras puertas) y la estructura de la tabla completa.

**Pendientes con motivo, no aplicados en este paso:** «anterior/siguiente» en fichas y marca de
versión. Los dos piden una decisión de producto (qué secuencia y qué versión se declara), no un
parche de CSS; quedan medidos para el paso siguiente.

**Efecto del cambio:** publicado `36b75b0`, **8/8** byte a byte, **HTTP 200**, la escala
H1 34/43,5 · H2 24,7 · H3 19 px sigue verde en las tres pantallas y los 5 criterios de la portada
siguen en verde.


## 12. Ronda de Codex sobre la portada: separadores, hueco y barra (2026-11-14)

**Aviso de método, incorporado.** La captura `ui-despues-portada-390-primera.png` **no es el
arranque**: es un viewport ya desplazado (se ve el pie y la barra). Este informe no la usa como
«primera pantalla». No la he podido juzgar a ojo desde aquí —la herramienta de visión rechaza hacer
de intermediaria—, así que el arranque se garantiza **por medición**: la captura nueva
`capturas/ui-portada-390-arranque-despues.png` se toma con `window.scrollY` comprobado a **0**.

### 12.1 Hallazgo 1: separadores huérfanos — aplicado

Medido con la regla «una línea cuyo primer carácter con caja es `·`», sobre 9 rutas a 390×844:

| Ruta | Antes | Después |
|---|---|---|
| `#/` | 1 | **0** |
| `#/rutas` | **13** | **0** |
| `#/proyectos/P20` | 3 | **0** |
| `#/proyectos`, `#/aprender`, `#/glosario`, `#/ejemplo`, `#/plan`, `#/legal/aviso-legal` | 0 | 0 |
| **Total** | **17** | **0** |

El huérfano de la portada era 1, no los dos que citaba la revisión; en cambio `#/rutas` tenía 13 y
P20 otros 3, que la captura no mostraba. Cero desplazamiento horizontal en las 9 rutas
(`scrollWidth === innerWidth`). Cambios: las notas con enlaces pasan a **lista vertical sin
separadores** (`.nota-pie-lista`), y los datos con `·` (píldora del CSV, pasos de ruta, «Fuente de
datos») a **fila flexible con espacio, sin carácter separador** (`.nota-pie-fila`).

**Fallo propio, corregido:** al pasar la nota de la portada a lista, la sección subió a **777 px** y
rompió la puerta «≥40 % más corta» (umbral 775,2 px). No se tocó la puerta: se puso `margin: 0` en
la lista y la sección volvió a **751 px**, con los 5 criterios en verde.

### 12.2 Hallazgos 2 y 3: no reproducen en el build actual

Medido al final del desplazamiento, en las mismas 9 rutas:

| Criterio pedido | Medido | Veredicto |
|---|---|---|
| Separación máxima de 48 px entre el bloque y el pie | **48 px** (`#principal` → `#pie`) | **Ya se cumplía** |
| Todos los enlaces por encima de la barra al final | **0 tapados** de 21; el último termina **22 px** por encima de la barra | **Ya se cumplía** |
| Hueco de ~170 px | No aparece en ninguna ruta: el hueco real es **22 px** | **No reproducido** |

El «corte» del pie y el hueco grande salen de la captura desplazada, no del build: a mitad de scroll
la barra fija tapa lo que hay debajo, que es su comportamiento normal, y lo que se mide como hueco
es la distancia a contenido que quedó fuera de cuadro. El CSS ya reserva
`calc(52px + env(safe-area-inset-bottom, 0px))` en `body` y la propia barra suma su área segura, que
es exactamente el remedio que pedía el hallazgo 3.

**Comprobado en la URL publicada:** commit `874705f`, `deploy=success`, HTTP 200, **8/8** ficheros
byte a byte, escala H1 34/43,5 · H2 24,7 · H3 19 px en las tres pantallas y los 5 criterios de la
portada en verde tras el cambio.


## 13. Cierre: 8/8 y tres tamaños en la foto publicada (2026-11-14)

**Republicado desde el fuente.** El publicador reconstruye, sincroniza y solo hace commit si hay
diferencias. Esta vez `git` no vio ninguna (`Everything up-to-date`), lo que ya es una prueba en sí:
**el árbol publicado es byte a byte el de una compilación nueva desde el fuente**. Commit publicado
`874705f` (rama `main` del repo del sitio), `deploy=success` y HTTP 200 en el primer intento.

### 13.1 Hashes (publicado vs build local)

```text
ok    index.html · http=200 · 6561 B · 503d0025582b / 503d0025582b
ok    assets/estilo.css · http=200 · 162679 B · f32f955f5a07 / f32f955f5a07
ok    assets/paquete.js · http=200 · 1730553 B · 1d434cc19ce1 / 1d434cc19ce1
ok    manifest.webmanifest · http=200 · 474 B · 3ee5fd531b4d / 3ee5fd531b4d
ok    datos/paquetes.js · http=200 · 7935 B · 511692ef8692 / 511692ef8692
ok    assets/marca.js · http=200 · 1278 B · 6be19c5528b3 / 6be19c5528b3
ok    paquetes/P20-codigo.zip · http=200 · 17665 B · 63f6bfd076d6 / 63f6bfd076d6
ok    og/tarjeta-og.png · http=200 · 52411 B · f54359dde2ec / f54359dde2ec

8/8 ficheros publicados coinciden byte a byte con el build local.
```

### 13.2 Códigos HTTP de las rutas principales

| Ruta | HTTP | Bytes |
|---|---|---|
| `/` | 200 | 6561 |
| `/assets/estilo.css` | 200 | 162679 |
| `/assets/paquete.js` | 200 | 1730553 |
| `/manifest.webmanifest` | 200 | 474 |
| `/datos/paquetes.js` | 200 | 7935 |
| `/assets/marca.js` | 200 | 1278 |
| `/paquetes/P20-codigo.zip` | 200 | 17665 |
| `/og/tarjeta-og.png` | 200 | 52411 |

### 13.3 Los tres tamaños, medidos en la URL

```text
portada 390: H1 34 px · H2 24.7 px · H3 19 px · Georgia
portada 1280: H1 43.5 px · H2 24.7 px · H3 19 px · Georgia
indice 390: H1 34 px · H2 24.7 px · H3 19 px · Georgia
indice 1280: H1 43.5 px · H2 24.7 px · H3 19 px · Georgia
p20 390: H1 34 px · H2 24.7 px · H3 19 px · Georgia
p20 1280: H1 43.5 px · H2 24.7 px · H3 19 px · Georgia

Escala real en la URL publicada: H1 > H2 > H3 en las tres pantallas.
```

**Lectura de cierre.** Los tres tamaños que la app ya tenía están en la foto, y el 8/8 no es una
foto de un momento: como la compilación es reproducible (marca sin reloj), volver a construir no
cambia un byte y el publicador no tiene nada que subir. Eso es lo que hace comprobable la frase
«el publicado coincide con el fuente».
