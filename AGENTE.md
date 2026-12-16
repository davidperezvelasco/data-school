# Ficha del agente — Data School

**Id en el panel**: `data-school`
**Ruta**: `F:\Proyectos\data-school`
**Rama de trabajo**: `main`
**Familia de interfaz**: F (documentación) + A (panel)

## Misión

**Reunir en un solo sitio todo el material de datos e IA** —conceptos, fuentes, proyectos, datasets— cogiendo lo mejor de cada origen, y dejarlo de forma que sirva para aprender y para construir.

Data School dejó de ser un producto aparte: el portal es **Muestra**. Esta carpeta es **la casa del contenido**: el catálogo que alimenta al portal y el archivo del que se tira.

## Qué hay aquí y qué se hace

| Carpeta | Qué va | Estado 2026-11-04 |
|---|---|---|
| `fuentes/` | catálogo de fuentes con licencia, coste, idioma y estado, trío principal + alternativas por tramo y plantilla de alta | **32 fuentes** (31 vivas, 1 muerta) + plantilla y 10 ejemplos |
| `conceptos/` | conceptos de datos e IA, con definición, código ejecutado, figuras, evidencia de ejecución e índices de consulta y lectura | **467 conceptos** en 13 fases (459 importados + 5 nuevos del 2026-11-06 + 3 nuevos del 2026-12-16), 2 índices |
| `proyectos/` | proyectos prácticos con enunciado, nivel y criterio de terminado; los que tienen código, con su carpeta ejecutable y su ZIP | **2 completos + 22 de catálogo + 8 labs + 4 fichas + 16 del lote de ideas + 14 de portfolio + 5 del lote de guardados; los 35 con ficha tienen código ejecutable** |
| `datasets/` | conjuntos de datos con licencia y procedencia, ficha de uso y perfil verificado; los externos, enlazados | **10 CSV CC0-1.0 de la consolidación + 4 del lote 2026-11-05**, con ficha y verificación |
| `investigacion/` | cómo lo hacen otros, APIs gratuitas, qué adoptamos y qué no | 1 estudio + 23 ficheros + registro de diseño |
| `tools/` | comprobador de enlaces, puertas de fichas, rutas, datasets y código, medidor de orígenes, verificador de conceptos, consulta del RAG, lector de guardados, empaquetador, preparador de README, verificador de descargas e índice de descargas | 15 herramientas |

## La tarea de consolidar: hecha (2026-11-04)

**Medir los cinco orígenes, comparar con números e importar aquí lo que falte.** Lo medido está en
`INVENTARIO.md`; lo que se trae, de dónde y lo que se descarta, en `CONSOLIDACION.md`.

1. `F:\Proyectos\ProyectoServidor\aprender` — el portal vivo: **459 conceptos**, 13 fases, 13 CSV (10 de portal + 3 de proyectos), 22 proyectos.
2. `...\aprender\docs\data-school-import` — lo importado de Data School: **32 fuentes**, comprobador de enlaces, sistema de diseño.
3. `E:\orca-workspaces-archivo-2026-11-03\aprender\equipo-ia` — el archivo de Orca: **438 conceptos** idénticos a 438 de la viva, 6 CSV idénticos, **0 salidas de ejecución**; solo aporta el registro del rediseño del portal.
4. `C:\Users\David\orca\preview-data` — vista previa de **otro** servicio (`opofuente`): 76 tablas y **0 filas de contenido**; no aporta nada.
5. `F:\Proyectos\data-school` — esta carpeta: estructura, catálogo de fuentes, sistema de diseño y comprobador.

Confirmado con números: **la viva va por delante** (459 vs 438 conceptos, +21; 22 vs 10 proyectos; 946 vs 0 salidas) y **los 6 CSV de Orca ya están en la viva** (6/6 con SHA-256 idéntico). No hay dos versiones de contenido entre las que elegir.

## Reglas

- **Los orígenes son de solo lectura.** No se escribe en el portal ni en el archivo de Orca: se lee y se trae aquí.
- Hay **otra sesión trabajando en el portal (Muestra)**. Si algo hay que cambiar allí, se anota en `CONSOLIDACION.md`; no se toca.
- **Se enlaza y se resume, no se copia**: **15** de las 32 fuentes solo admiten enlace (la cifra «11» de la primera sesión estaba mal medida; corregida en D-016).
- Todo concepto lleva **código ejecutado**, no código de ejemplo sin probar.
- Todo dataset lleva **licencia y procedencia**.
- Sin GitHub Actions. Commit local; push selectivo.

## Cómo trabajas

Lee y sigue `F:\EspacioCodigo\_flujo-dsh\PROTOCOLO-AUTONOMIA.md` y `DOCTRINA-CALIDAD.md`.
Nivel 1 decides solo, nivel 2 anotas en `DECISIONES.md`, nivel 3 preguntas y sigues con otra tarea.

## Estado de la sesión (2026-11-04, sesión 2)

Consolidación cerrada (`INVENTARIO.md`, `CONSOLIDACION.md`) y las 7 tareas del backlog ejecutadas:
comprobador periódico de enlaces, plantilla de fuentes, fichas y verificación de datasets, fichas
de proyecto de los CSV nuevos, cierre de descartes, orden de lectura por fase y figuras de apoyo.
Queda pendiente lo de nivel 3 (sincronización archivo ↔ portal) y las 10 fichas de proyecto P01–P10.
Mantenimiento: `tools/programar-enlaces.ps1` (semanal) y `tools/medir-origenes.ps1` al cambiar los
orígenes.

## Estado de la sesión (2026-11-07)

**La app vuelve a llamarse Data School.** David no eligió «Urdimbre»: `sitio/marca.js` (fuente única)
dice `NOMBRE: "Data School"`, `SIGLA: "DS"`, y de ahí salen título, cabecera y manifiesto PWA; el
generador ya no escribe la marca a mano. `package.json` pasa a `data-school`. El consentimiento
`muestra.v1.consentimiento` **no se toca** (es clave interna y quedaría huérfano lo ya aceptado).
Comprobado en Chromium (HTTP y `file://`), sin «Urdimbre» en el HTML generado, y con las puertas del
portal (`comprobar-entrega`, `probar-arranque`, catálogo 1.430/0 y fichas 55/55).

**Código descargable: 31 paquetes.** El piloto de P65 se extiende a 30 proyectos más (P35–P64): el
generador publica `web/datos/paquetes.js` con tamaño y sha256 de cada ZIP, y la ficha del proyecto pinta
«Código descargable» con el botón, el tamaño y las lecciones asociadas. Los 30 hashes coinciden y la
descarga por HTTP devuelve el ZIP correcto.

**Segunda captura de guardados: 343.** El 2026-11-07 llegaron 18 guardados nuevos (325 → 343). Están
clasificados en `guardados-clasificacion.json` y en `INFORMES/guardados-nuevos-2026-11-07.md`: 2 fuentes
candidatas, 3 herramientas, 1 concepto que ya existía, 8 ideas y 4 descartes; se incorporan la fuente,
las herramientas y el brief I-05. Aritmética: 152 descartados + 86 con destino + 91 cerrados + 14
incorporados = 343.

## Estado de la sesión (2026-11-06, noche)

**Los cinco proyectos del lote de guardados ya se pueden hacer, no solo leer.** Cada uno tiene su carpeta
`proyectos/<slug>/codigo/` con README, requisitos, datos de ejemplo para funcionar sin red, código
comentado paso a paso (qué, por qué, salida esperada y fallo típico), `verificar.py` propio y **ZIP
descargable** al lado. Las fichas llevan la sección **«Código y lecciones por paso»** con el código, el
ZIP y la lección del temario de cada paso. El contrato está en `proyectos/COMO-DAR-CODIGO.md` y las
puertas son `tools/verificar-codigo-proyectos.mjs` y `tools/empaquetar-codigo.ps1`. Ejecutados de verdad:
P66 con Docker (persistencia, TLS, copia y restauración), P67 14 comprobaciones, P68 19, P69 27 y P70 33.
Las cinco fichas siguen literales del catálogo y las 35 pasan la puerta.

## Estado de la sesión (2026-11-06, tarde)

**Los guardados ya están capturados y convertidos.** 325 elementos (Instagram 21, TikTok 294, YouTube 10)
clasificados uno a uno: 177 útiles y 148 descartados con motivo. De lo que se repite salen **5 proyectos
nuevos P66–P70** —homelab con Docker, lakehouse con DuckDB, GitHub como fuente, auditoría de seguridad y
modelos locales— con la sección **«Cómo se hace, paso a paso»** (7 pasos y 6–9 bloques de código por
ficha, con salida esperada y fallo típico), y **3 conceptos nuevos** en el temario (de 459 a 462) con
código ejecutado y evidencia. El lote se escribió como P65–P69 y se renumeró a P66–P70 porque el portal
registró su propio **P65** ese mismo día (`ee3a198`). Los 2 datasets y 2 APIs que aparecían en los
guardados **no entran** sin licencia verificada. Detalle en
`INFORMES/guardados-clasificacion-2026-11-06.md`, `INFORMES/guardados-a-proyectos-2026-11-06.md` y
`DECISIONES.md` (D-037 a D-040).

## Estado de la sesión (2026-11-06)

Bloque 5 cerrado. Las **30 fichas de proyecto** (P35–P64) consultan ya el **RAG local de
Inforepositorios**: cada una lleva la necesidad, el comando (`consultar.py ... -n 5 --json`) y solo los
repositorios que sirven, con licencia y límite —11 proyectos tienen alguno y 19 lo dicen—. La biblioteca
de **guardados** (Instagram, TikTok, YouTube) está preparada para convertirse en ideas y concepts en
cuanto tenga exportaciones: hoy está a 0 y el lector lo dice. La **revisión trimestral de fuentes** sigue
vigente (32 fuentes, 7 no comprobadas con motivo, próxima el 2027-02-05) y sus enlaces se re-comprobaron
sin cambios. Puertas: fichas 3.486 comprobaciones, rutas 479, datasets 147 + 85, `npm test` 8/8 y 0
enlaces caídos. Sin commit ni setup: los hace David.

## Estado de la sesión (2026-11-05, sesión 3)

Cerrado el **lote de ideas de Instagram** que trajo David: 17 ideas revisadas, **16 convertidas en
proyecto** con ficha propia (P49–P64, con nivel, roles, horas, entregable, roadmap de 3 fases,
dataset/API con licencia y rúbrica), **1 convertida en 4 rutas** de aprendizaje y **3 descartes con
motivo** (`yfinance` y FastF1 como fuentes; el dataset real de fraude empaquetado; los estados
financieros de empresas españolas, sin API gratuita verificable). Los 4 datasets nuevos del lote están
copiados, con manifiesto, ficha y verificación propios.

En la segunda mitad de la sesión: **14 fichas más** (P35–P48, tanda de portfolio), la **revisión
trimestral de fuentes**, la **auditoría de la regla dataset/API** (el caso que rompía la generación
offline del portal: proyecto sin CSV), y el **hueco del RAG de Inforepositorios** con su comando en
cada ficha. Puertas: `verificar-fichas-proyecto` sobre las 30 fichas, `verificar-rutas-ml`,
`_verificar-nuevos.ps1` y `_verificar-fichas.ps1`, `npm test` y enlaces. Sin commit ni setup: los hace
David. Lo que queda para la otra sesión: incorporar las fichas y las rutas al portal.

## Al terminar cada sesión

`ESTADO-AGENTE.md` con el formato del protocolo, incluida la línea `resumen:` en lenguaje llano.


## Consultar el catálogo de repositorios (no busques a mano)

Antes de buscar una librería, una herramienta o una referencia, pregunta al catálogo personal de David: más de 500 fichas documentales y ~1.400 repositorios dentro de recopilaciones, con licencia real, límite y recomendación.

```powershell
python F:\Inforepositorios\consultar.py "<lo que necesitas>" -n 5 --json
```

Puedes hacer **varias consultas seguidas** en la misma tarea, una por necesidad (OCR, scraping, PDF, agentes…); cada consulta es independiente y tarda 2-4 s. Devuelve los mejores candidatos con su licencia y la ruta de su ficha; abre solo esas fichas y mira la sección 9 (cuándo no elegirlo) y la 6 (licencia). Si solo quieres repositorios del catálogo, añade `--tipo ficha`. Es evidencia documental: nada se ha clonado, instalado ni ejecutado, así que da **candidatos que merecen revisión, no la garantía de que algo funcione**. Guía: `F:\Inforepositorios\RAG.md`. Para una palabra exacta: `& F:\Inforepositorios\scripts\Buscar-Todo.ps1 -Texto <término>`.
