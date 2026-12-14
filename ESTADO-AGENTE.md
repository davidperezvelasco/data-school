titulo: Data School — la casa del contenido de datos e IA
resumen: El portal ya cumple el contrato tipográfico y las tres pantallas de la tanda: H1 de 34 px a 390 (29,8 antes), jerarquía real en el índice (63 H3 y un H2 de sección, antes ninguna), lectura de 69 caracteres a 1280 en las tres (el índice estaba en 58), los 27 encabezados sin ancla del sistema a 0, los 5 bloques de código que desbordaban con aviso «desliza →» y foco de teclado, la tabla de 9 columnas apilada a 390 y P20 sin repetir pregunta ni datos; **ningún control tapado** (0 de 26 en portada, 145 en el índice y 16 en P20) y auditoría `unslop` medida sin degradados, brillos, emoji, reclamos, puntos finales ni pesos ≥800. Puertas: build 0; npm test 142/0; tipografía 70/70; usabilidad 133/133; espaciado 21/21; estados 37/37 (nueva); diseño 0 errores. En la segunda ronda se cierran los tres signos que quedaban abiertos, con medición: degradados 1→0 (fuera la retícula de papel), mayúsculas con tracking 4/8/12→0 y pastillas de P20 con caja 5→0 (el dato pasa a texto con su color semántico). El portal estrena previa social: tarjeta PNG 1200×630 versionada en recursos/og/ (generador scripts/generar-tarjeta-og.mjs), 0 SVG anunciadas como previa y 349 SVG de contenido tratadas como «sin previa». Ronda de Codex cerrada sobre la portada con medición (4 aplicados y 1 descartado: el del aviso legal bajo la barra, no reproducido): la frase ya no encadena cifras, «Últimos paquetes» baja de 6 a 3 tarjetas con objetivo de una línea y enlace al catálogo (sección 1.292 → 751 px, −41,9 %), el pie pasa a 21 objetivos de 44 px en columna (0 pequeños, 0 solapes) y el aviso legal se comprueba no tapado (no reproducido). Publicado en https://davidperezvelasco.github.io/data-school-site/ (HTTP 200, deploy=success, 8/8 ficheros byte a byte con build reproducible, `d780550`), tipografía 70/70 contra la URL y los tres tamaños H1 34/43,5 · H2 24,7 · H3 19 px verificados en la foto publicada.
estado: en-curso
tarea: sistema tipográfico y tres pantallas medidas (portada, índice de 63 proyectos y P20), medición antes/después, puertas y UI-REPORT
nivel: 1
siguiente: las objeciones de la revisión de ojos frescos que quedan fuera de esta tanda (ids internos, índice sin paginar, andamiaje, modelo de producto, dos buscadores) y medir el tema oscuro
bloqueado: nada; la publicación está hecha y verificada
fecha: 2026-11-13

## Interfaz: tipografía y tres pantallas (2026-11-13)

Entrega completa en esta misma carpeta: [`INFORMES/UI-REPORT.md`](INFORMES/UI-REPORT.md),
[`INFORMES/medicion.json`](INFORMES/medicion.json) (dos pasadas, 10 filas comparadas) y
`INFORMES/capturas/` (40 PNG: 10 pantallas × 2 anchos × antes/después). El código vive en
`ProyectoServidor\aprender` (commit `25ff188`, build publicado `d780550`, build reproducible).

**Números antes → después:** H1 a 390 29,8 → **34 px** (1280: 43,5 igual); índice con **H2 24,7 y 63 H3
19** (antes no había ninguno); caracteres por línea a 1280: índice **58 → 69**, portada 72 → 69, P20
72 → 69, artículo 72 → 69 (banda 66–72); `pre` que desbordan a 390 y llevan indicador: artículo 2/0 →
**2/2**, ficha ancha 3/0 → **3/3**; encabezados sin `id`: 3+13+4+7 = 27 → **0**; P20 5.544 → **5.142 px**
(5544 px medidos antes) al no repetir la pregunta; portada 2.282 → 2.149; índice 17.153 → 16.635.

**Ronda de Codex sobre la portada (2026-11-14).** Medida con `_medir-portada.mjs` (viewport 390×844 y 1280×900). Aplicados los 4 hallazgos que aguantaron la medición: (1) frase de portada sin cifras y cifras movidas al temario, CTA visible a 390; (2) «Últimos paquetes» 6 → 3 tarjetas + enlace al catálogo, sección **1.292 → 751 px (−41,9 %)**; (3) objetivo de una línea por paquete (3/3); (4) pie en columna de **21 objetivos de 44 px**, 0 pequeños y 0 solapes; y (5) legal bajo la barra inferior **se descarta: no reproducido** (al final del scroll queda por encima; era artefacto de la captura de página completa). **Descartado** el hallazgo de «marca y menú después de los paquetes» por el mismo motivo, y se cambia el método: capturas de revisión de viewport (390×844), no de página entera. **Recursos de diseño y Codex por CLI (2026-11-14):** leídas `indice/GUIA-UI.md` y `indice/RECETAS-UI.md` (familia F). De los 3 hallazgos de `codex exec` sobre una captura 390×844, **1 aplicado** (el nombre del CSV ya no parte por el guion: 2 rectángulos → **1**), **1 rechazado por contrato** (pedía bajar el H1 de 34 px) y **1 descartado** (la barra inferior no tiene destino que marcar en una ficha; `aria-current` sí funciona en `#/plan`). Quedan medidos y sin aplicar «anterior/siguiente» en fichas (0 enlaces) y la marca de versión (0). Publicado `36b75b0` con 8/8. **Separadores y pie (2026-11-14, segunda ronda):** los separadores huérfanos bajan de **17 a 0** en 9 rutas a 390×844 (portada 1, `#/rutas` 13, P20 3); los hallazgos de «hueco de 170 px» y «barra que tapa el pie» **no reproducen** en el build actual (48 px de separación, 0 de 21 enlaces tapados, hueco 22 px): venían de una captura desplazada. Publicado `874705f` con 8/8, tipos y portada verdes. **Cierre de la tarea (2026-11-14): republicado y demostrado.** El publicador reconstruyó y `git` no vio diferencias (`Everything up-to-date`): el árbol publicado es byte a byte una compilación nueva del fuente. **8/8** hashes idénticos, **HTTP 200** en las ocho rutas principales y los tres tamaños en la URL (H1 **34** a 390 y **43,5** a 1280 · H2 **24,7** · H3 **19** px en portada, índice y P20). Evidencia: `INFORMES/capturas-portada-codex/`, `portada-antes.json`, `portada-despues.json` y `portada-publico.json`.

**Segunda ronda: signos cerrados y previa social (2026-11-13, noche).** Los tres signos que la primera ronda dejó documentados se cierran, no se justifican, con medición antes/después sobre el mismo medidor (`_auditar-slop.mjs`, 3 pantallas × 2 anchos, «antes» reconstruido del commit `d605f87`): **degradados** 1 elemento con 2 `linear-gradient` → **0** (fuera la retícula de papel de `#app`); **mayúsculas con tracking** 4 / 8 / 12 → **0 / 0 / 0** (caja de frase y tracking normal en todo el armazón); **pastillas de P20** 6 componentes, 5 con caja → 6 componentes, **0 con caja** (se conserva clase y color; borde, fondo, radio y relleno a 0, con separador «·»). Evidencia en `unslop-antes-2026-11-13.json` y `unslop-despues-2026-11-13.json`.

**Previa social.** El artefacto no declaraba ninguna `og:image`; las únicas SVG son las 349 figuras del temario (349 referencias en `todo.html`), que un crawler social no renderiza y cuentan como «sin previa» (el encargo citaba 47: no se reproduce, la auditoría da 349 y 0 previas). Se añade una tarjeta **PNG 1200×630** (52.411 B, sha256 `f54359dde2ec55b3…`) con generador versionado `scripts/generar-tarjeta-og.mjs`, salida versionada `recursos/og/tarjeta-og.png` + `tarjeta-og.json`, `npm run og:check` y `npm run audit:previas`: 0 SVG anunciadas, 1 tarjeta absoluta por página. Publicado en `d780550` con **8/8 ficheros byte a byte** (incluida `og/tarjeta-og.png`, servida `image/png`).

**Medición con «controles tapados» y puerta unslop (2026-11-13, tarde).** Ambas pasadas se rehicieron con el medidor que cuenta controles tapados (el «antes» se reconstruyó desde el commit `03a92cc` con las figuras actuales, que `git diff` confirma idénticas): **0 tapados de 26 / 145 / 16** en portada, índice y P20, a 390 y 1280. La puerta de tipografía pasa de 64 a **70/70**. La puerta `unslop` deja de ser criterio a ojo: checklist de `heydamir/unslop` medido sobre la página (`_auditar-slop.mjs`) + instantánea guardada (`docs/revision-ui/unslop-original.html`, `unslop-live-390|1280.png`), con **0** degradados, brillos, emoji, exclamaciones, reclamos, puntos finales, pesos ≥800 y datos falsos; quedan documentados los hallazgos preexistentes (mayúsculas con tracking, pastillas, retícula de papel).

**Puertas con salida real:** `npm run build` 0; `npm test` 142 comprobaciones/0 fallos; `test:tipografia`
**70/70** (con «ningún control tapado»); `test:usabilidad` **133/133**; `test:interfaz` **21/21**; `test:estados` **37/37** (nueva);
`npx @enmera/ai-design-check` **0 errores**; slop sin hallazgos nuevos. Publicación: HTTP 200,
`deploy=success`, 7/7 ficheros publicados coinciden byte a byte con el build local y la puerta de
tipografía contra la URL da 70/70.

**Ojos frescos:** fase 1 en `INFORMES/revision-ojos-frescos-2026-11-13.md` §1–§5 (revisor externo, con
las capturas del antes); fase 2 en §7 de ese mismo informe (esta sesión, sin subagentes ni lector de
imágenes: página servida, texto visible, geometría, foco y contraste; limitación declarada). Quedan
abiertas, fuera del encargo: ids internos en la ficha, índice sin paginar, andamiaje `Hoy:`/`(plantilla)`,
doble modelo de producto y dos buscadores.

## Lo añadido en esta sesión

**1 · Marca: Data School.** `sitio/marca.js` (`NOMBRE: "Data School"`, `SIGLA: "DS"`) es la fuente
única; el generador lee de ahí el título, la cabecera y el manifiesto PWA, así que no quedan literales
con el nombre viejo. `package.json` pasa a `"name": "data-school"` (y el lock alineado); también
`sitio/config.js`, los correos de plataforma y `.devcontainer`. **El consentimiento no se toca**:
`muestra.v1.consentimiento` sigue igual. Comprobado con `node generar.mjs`, en Chromium por HTTP y
`file://`, y con las puertas `comprobar-entrega` y `probar-arranque` del portal.

**2 · Código descargable: 33 paquetes.** El piloto de P65 se extendió a 30 proyectos (P35–P64) y, en la
última tanda, a **P11** (telemetría: grano, paradas y ritmo por compuesto) y **P31** (datos abiertos:
contrato, frescura y linaje), los dos con código comentado, CSV de ejemplo y verificador.
`generar.mjs` publica `web/datos/paquetes.js` con **tamaño y sha256** de cada ZIP (32 en el manifiesto;
P65 lo declara en sus metadatos) y la ficha del proyecto pinta «Código descargable» con botón, tamaño y
lecciones asociadas. Los hashes del manifiesto coinciden con los ficheros y la descarga por HTTP devuelve
el ZIP correcto.

**3 · Segunda captura de guardados: 343.** El importador capturó el 2026-11-07 a las 11:56 UTC:
**325 → 343** (+18: Instagram 10, TikTok 4, YouTube 4). Clasificados en
`proyectos/guardados-clasificacion.json` (`i` 325–342) y en
`INFORMES/guardados-nuevos-2026-11-07.md`: **2 fuentes** candidatas (roadmaps de 12 semanas y 45 días),
**1 concepto** que ya existía (`f06/importancia-de-variables`), **3 herramientas** (Databricks Data
Feed, ECC y 5 repos), **8 ideas** y **4 descartes** de promoción/empleo. Incorporado: la nueva fuente en
`fuentes/DESDE-GUARDADOS-2026-11-07.md`, las herramientas en `proyectos/HERRAMIENTAS-GUARDADOS.md`, el
brief **I-05 · Auditoría de explicabilidad** en `proyectos/IDEAS-GUARDADOS.md` y la aritmética nueva:
**152 descartados + 86 con destino + 91 cerrados + 14 incorporados = 343**.

**4 · Estado del resto.** Los **35/35** proyectos de data-school siguen con código ejecutable y la
puerta en verde (1.346 comprobaciones con `--ejecutar`); no queda ningún guardado sin decisión.

**Puertas (2026-11-07):** portal — catálogo 1.430/0, fichas 55/55, `comprobar-entrega` y
`probar-arranque` correctos, 30 paquetes con hash verificado; data-school — código **35/35 · 1.346**,
fichas **35/35 · 4.264**, rutas 479, datasets 147+85, conceptos 464 (459 con evidencia, 0 fallos),
`npm test` 8/8 y enlaces 82 sin caídos.

**Re-verificación del 2026-11-07 (14:55):** se regeneró el sitio (`node generar.mjs`, salida 0). Siguen
Data School en título, cabecera y manifiesto, 0 apariciones de «Urdimbre»; `comprobar-entrega` y
`probar-arranque` correctos; catálogo 1.430/0 y fichas 55/55; **30/30 hashes de paquetes** coinciden y
las descargas de P65 (4.786 bytes) y P37 (15.295 bytes) devuelven el ZIP correcto. Los 343 guardados
siguen clasificados (0 sin destino) y la biblioteca no ha cambiado.

**Verificación del 2026-11-08 (15:12):** se volvió a regenerar el sitio y a pasar todas las puertas.
Marca: título «Data School», cabecera «DS Data School», manifiesto Data School, 0 «Urdimbre»; Chromium
da título y cabecera correctos y P65 sigue enlazado. Legal: las páginas se regeneran con **6/8/3
«pendiente de rellenar»** en aviso, privacidad y términos, con su aviso de incompleto y **sin ningún dato
inventado** (los 9 campos del titular siguen vacíos; comprobador legal 81/0). Código: 35/35 y 1.346; 31
paquetes y 30/30 hashes; guardados 343 (0 sin destino). Sin cambios de fondo: todo estaba donde debía.

**Mejora del 2026-11-08 (16:15):** la lista de `#/proyectos` muestra ahora **«Descargar código»** en la
fila de cada proyecto con paquete: **31 enlaces** comprobados en Chromium (30 del manifiesto + P65), sin
«Urdimbre» y con las puertas `probar-arranque` y `comprobar-entrega` correctas. No ha llegado captura
nueva de guardados: siguen **343** con 0 sin destino.

**Mejora del 2026-11-08 (16:50):** los ZIP descargados ya son autónomos. `tools/preparar-readme-zip.mjs`
convierte en texto, al empaquetar, los enlaces del README a la ficha, los conceptos y los datasets del
repositorio (los internos y las URLs se conservan). Regenerados los **35 ZIP**, copiados los **30** al
portal y actualizados los hashes del manifiesto (30/30); P37 descargado por HTTP da 15.163 bytes con
sha256 `1c89a204…` y **0 enlaces externos** en su README. Puertas del portal y data-school, verdes.

**Índice de descargas del 2026-11-08 (17:15):** `#/proyectos` muestra el desplegable **«31 proyectos con
código descargable»** con tabla de proyecto, paquete y tamaño, y un enlace por fila; verificado en
Chromium (31 filas y 31 enlaces), con marca Data School y sin «Urdimbre». Las puertas del portal y los
30/30 hashes siguen correctos.

**Puerta de descargas del 2026-11-08 (17:30):** nuevo `tools/verificar-descargas.mjs --ejecutar`: abre
los **35 ZIP**, comprueba que cada uno trae README, requisitos, datos de ejemplo y verificador, que su
README no conserva enlaces al repositorio y que su `verificar.py` pasa **desde el ZIP extraído**.
Resultado: **35/35 y 385 comprobaciones, verde**. Los guardados siguen en 343 (0 sin destino).

**Índice de descargas del 2026-11-08 (18:00):** nuevo `proyectos/DESCARGAS.md`, generado por
`tools/indice-descargas.mjs`: **35 paquetes** con enlace a su ficha, su README, su ZIP y las
comprobaciones que declara su salida real (**849 en total**). Enlazado desde `proyectos/README.md`
(sección 5 bis). 130 enlaces del índice y el README resuelven.

**Verificación de las copias del portal (2026-11-08, 18:15):** `tools/verificar-descargas.mjs` acepta una
carpeta plana de ZIP (`--carpeta`) y entiende el paquete especial de P65 (LEEME, CSV en la raíz y
controles `--caso`). Pasado sobre `recursos/paquetes` del portal: **31/31 paquetes, 344 comprobaciones,
verde**, incluidos los controles de P65 (idéntico 0 · invertido 2 · sin-id 3). Las 30 copias P35–P64
ejecutan su `verificar.py` desde el ZIP servido, no solo desde data-school.

**Dos paquetes nuevos del portal (2026-11-08, 21:35):** **P11** (limpieza de telemetría: grano, paradas
y ritmo por compuesto; 25 comprobaciones) y **P31** (datos abiertos: contrato, frescura y linaje; 24
comprobaciones), con README, CSV CC0-1.0 y verificador. El portal pasa a **33 paquetes** (32 en el
manifiesto + P65): la tabla de `#/proyectos` muestra **33 filas y 33 enlaces**, P11 y P31 enseñan sus
lecciones asociadas (4 y 3) y su descarga funciona. La puerta de descargas sobre `recursos/paquetes` da
**33/33 y 366 comprobaciones**, y las puertas del portal siguen verdes (catálogo 1.430/0, fichas 55/55,
`comprobar-entrega`, `probar-arranque` y legal 81/0).

**Dos paquetes más: P22 y P26 (2026-11-08, 22:10):** **P22** (interés, inflación y riesgo; 18
comprobaciones) y **P26** (volatilidad, saltos y caída máxima; 18), con README, CSV CC0-1.0 y
verificador. El portal pasa a **35 paquetes** (34 en el manifiesto + P65): tabla de `#/proyectos` con
**35 filas y 35 enlaces**, P22 y P26 con sus lecciones asociadas (3 cada uno) y descarga operativa. La
puerta de descargas sobre el portal da **35/35 y 388 comprobaciones**; las puertas del portal siguen
verdes.

**P24 y P34: 37 paquetes en el portal (2026-11-08, 23:00):** **P24** (Elo validado con la jornada
siguiente; 23 comprobaciones) y **P34** (saque y puntos de tenis; 27), con README, CSV CC0-1.0 y
verificador. El portal pasa a **37 paquetes** (36 en el manifiesto + P65): tabla de `#/proyectos` con
**37 filas y 37 enlaces**, P24 y P34 con sus 3 lecciones asociadas y su ficha (P34) o descarga en la app
(P24). La puerta de descargas sobre el portal da **37/37 y 410 comprobaciones**; las puertas del portal
siguen verdes.

**P32 y P33: 39 paquetes en el portal (2026-11-08, 23:45):** **P32** (eficiencia NBA por posesión; 19
comprobaciones) y **P33** (ciclismo: etapas, perfil y tiempo; 23), con README, CSV CC0-1.0 y verificador.
El portal pasa a **39 paquetes** (38 en el manifiesto + P65): tabla de `#/proyectos` con **39 filas y 39
enlaces**, P32 y P33 con sus 3 lecciones asociadas y su ficha. La puerta de descargas sobre el portal da
**39/39 y 432 comprobaciones**; las puertas del portal siguen verdes.

**P27 y P30: 41 paquetes en el portal (2026-11-09, 00:30):** **P27** (alerta de deriva del sensor; 21
comprobaciones) y **P30** (churn: umbral por coste y calibración; 24), con README, CSV CC0-1.0 y
verificador. El portal pasa a **41 paquetes** (40 en el manifiesto + P65): tabla de `#/proyectos` con
**41 filas y 41 enlaces**, P27 y P30 con sus 3 lecciones asociadas y su ficha. La puerta de descargas
sobre el portal da **41/41 y 454 comprobaciones**; las puertas del portal siguen verdes.

**P14 y P28: 43 paquetes en el portal (2026-11-09, 00:55):** **P14** (riesgo de cartera: beta,
volatilidad, caída, VaR95 y Sharpe; 17 comprobaciones) y **P28** (precios de la luz: perfil horario,
laborable/fin, renovable y previsión; 19), con README, CSV CC0-1.0 y verificador. El portal pasa a **43
paquetes** (42 en el manifiesto + P65): tabla de `#/proyectos` con **43 filas y 43 enlaces**, P14 y P28
con sus lecciones asociadas (4 y 3) y su ficha (P28). La puerta de descargas sobre el portal da **43/43 y
476 comprobaciones**; las puertas del portal siguen verdes.

**Pendiente:** mantener el proceso con la próxima exportación de guardados, cerrar BACKLOG 14–16
(licencias de los 4 datos/API, 3 conceptos, un brief a ficha), alta de P66–P70 en el portal y los datos
legales cuando se publique. Sin commit, sin push, sin setup y sin reactivar GitHub Actions.

## Estado de la sesión (2026-11-09)

**El portal sirve 45 paquetes descargables.** De los **12 proyectos del catálogo sin paquete**
(P12, P13, P15–P21, P23, P25, P29), se ordenaron por valor con cuatro criterios (impacto de
aprendizaje, hueco competencial frente a los 43 paquetes servidos, datos locales y nivel) y cuatro
escenarios de pesos. El podio es estable: **P20 primero en los cuatro** (modelo dimensional: grano,
hecho y dimensiones, cuadre origen→hecho; nivel intermedio y sin solape) y **P18 segundo en tres de
cuatro** (fuga de datos, partición por carrera y métrica de orden; resultado honesto: el modelo no
bate a la parrilla).

| Paquete | Dataset | Comprobaciones | Verificador |
| --- | --- | --- | --- |
| **P20** · Fútbol: ingesta y modelo en estrella | `futbol-partidos` 380×12, CC0-1.0 | **49** | `verificar.py` sin red, verde desde el ZIP |
| **P18** · Predecir la clasificación sin mirar la carrera | `f1-clasificacion` 400×12, CC0-1.0 | **42** | `verificar.py` sin red, verde desde el ZIP |

Los dos llevan README autónomo, código comentado paso a paso, datos de ejemplo, salida real y
verificador propio; la fuente reproducible está en `recursos/paquetes-fuente/` del portal y los
regenera `_paquete-nuevos-paquetes.mjs` (dos ejecuciones dan ZIP idénticos byte a byte). La puerta
`tools/verificar-descargas.mjs --carpeta … --ejecutar` recorre **45/45 ZIP y 498 comprobaciones**,
verde. El portal se regeneró (`node generar.mjs`, 0): manifiesto con 44 entradas + P65 y tabla de
`#/proyectos` con 45 filas y 45 enlaces. Informe completo en
[`INFORMES/paquetes-2026-11-09.md`](INFORMES/paquetes-2026-11-09.md).

**Salvedad de la ficha agrupada:** `proyectos/fichas/f1-clasificacion.md` sigue citando P19 y P20 con
datasets que el catálogo asigna a otros proyectos (avisos previos de la puerta de fichas, no de este
lote). Es la ficha antigua agrupada por CSV; se corregirá al cerrar las fichas por proyecto
(BACKLOG 2).

**Siguiente par propuesto:** P29 (streaming: ventanas, marca de agua y eventos tardíos) y P13
(hipótesis y control del compuesto), según el ranking: P29 es el hueco competencial más alto y P13
aporta el método de contraste que ningún paquete enseña. Con ellos el portal pasaría a 47 paquetes.
