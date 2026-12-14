# REVISION-deepseek.md — Data School (contenido y código)

**Revisor:** DeepSeek V4 Pro · **Fecha:** 2026-12-14 · **Alcance:** contenido y código (la UI/UX, los layouts y la pedagogía de pantalla los revisa `REVISION-neon.md`). Nada editado: todo lo que sigue es lectura, ejecución y medición.

---

## 1. Veredicto honesto

El **contenido es de calidad excepcional y está verificado de verdad**, no de boquilla: al muestrear 26 conceptos (2 por cada una de las 13 fases) y reejecutar su código, 24 de 26 devolvieron una salida **idéntica byte a byte** a la evidencia guardada en `conceptos/verificacion/salidas/`. No he visto "código de ejemplo"; es código que se ejecuta y reproduce.

Pero **no está listo para ser el listón del portfolio mañana (15/12)** por tres motivos, todos reparables en horas, no en días:

1. **Las cifras publicadas no cuadran con la realidad** (459/464 conceptos, 10/14 CSV, "3 redirigen" que hoy es "2 redirigen + 1 error").
2. **Los manifiestos de datasets tienen corrupción de encoding** (U+FFFD en títulos y descripciones).
3. **Las URLs de la ficha del portfolio apuntan a la cuenta antigua** `ErDeivih`, muerta desde que la cuenta se renombró a `davidperezvelasco`.

La regla estrella del proyecto —"todo concepto lleva código ejecutado"— **no se cumple al 100 %**: 5 de los 464 conceptos no tienen ni una línea de código ejecutable, y la promesa publicada ("459 fichas con código ejecutado") los incluye.

---

## 2. Qué comprobé (comando + salida)

| # | Comprobación | Resultado |
|---|---|---|
| 1 | `npm test` (data-school) | **8/8 pass** (node --test tools/check-links.test.mjs) |
| 2 | `npm run check:links` | **82 enlaces: 79 vivos · 2 redirigen · 0 caídos · 1 error** (antes 3 redirigen, 0 errores) |
| 3 | Muestreo de código (script propio, ver §2.1) | **26 conceptos: 24 OK-IGUAL · 1 lento · 1 sin código** |
| 4 | SHA-256 de los 14 CSV vs manifiestos | **14/14 coinciden** (10 en `datasets.json`, 4 en `datasets-nuevos-2026-11-05.json`) |
| 5 | Recuento de conceptos por fase | **464** en `conceptos/f00..f12`; evidencia para **459** |
| 6 | `pytest` del proyecto IA (para la Parte B) | **477 tests recopilados; 38/38 en test_rag + test_consulta_resultados + test_resumenes_rag** |

### 2.1 Muestreo de código (detalle)

Script en `C:\Users\David\AppData\Local\Temp\opencode\ds_sample.py` (no versionado, solo lectura de `conceptos/`). Toma el primer y el central `.md` de cada fase, extrae los bloques ` ```python verificable ` y los ejecuta con `C:\Python312\python.exe` (MPLBACKEND=Agg), comparando la salida con `conceptos/verificacion/salidas/<id>--NN.txt`.

Resultado por fase (abreviado):

| Fase | Conceptos muestreados | Veredicto |
|---|---|---|
| f00 | como-estudiar, medir-tu-progreso | OK-IGUAL |
| f01 | asimetria-y-curtosis, ley-de-los-grandes-numeros | OK-IGUAL |
| f02 | ab-testing, intervalos-de-confianza | OK-IGUAL |
| f03 | apis-y-peticiones-http, rate-limit-y-cache-de-api | OK-IGUAL |
| f04 | airflow-dagster-prefect, hechos-y-dimensiones | OK-IGUAL |
| f05 | analisis-de-supervivencia, garch-volatilidad | OK-IGUAL |
| f06 | aprendizaje-activo, **metricas-de-clustering** | OK-IGUAL / **lento (74 s)** |
| f07 | aprendizaje-por-refuerzo, grafos-computacionales-y-autograd | OK-IGUAL |
| f08 | agentes-y-herramientas, instruccion-y-alineamiento | OK-IGUAL |
| f09 | algoritmos-de-ejecucion, paper-trading | OK-IGUAL |
| f10 | aleatoriedad-y-muestreo, concurrencia-algoritmica | OK-IGUAL |
| f11 | accesibilidad, graphql-y-grpc | OK-IGUAL |
| f12 | **certificaciones-de-datos**, freelance-y-consultoria | **SIN CÓDIGO** / OK-IGUAL |

`OK-IGUAL` = el bloque se ejecuta con exit 0 y su stdout es idéntico al guardado. Eso es **reproducibilidad real**, no "parece que funciona".

---

## 3. Hallazgos con evidencia

### H3-1 · El archivo tiene 464 conceptos; la demo y el portfolio dicen 459

- `conceptos/f00..f12` suman **464** `.md` (conteo por fase: f00=14, f01=41, f02=26, f03=43, f04=62, f05=29, f06=49, f07=33, f08=25, f09=61, f10=32, f11=34, f12=15).
- Los **5 que no están en la demo** (añadidos tras la última publicación): `evaluacion-de-rag`, `benchmark-de-modelos-locales`, `rate-limit-y-cache-de-api`, `deteccion-de-texto-ia`, `protocolos-iot`. Los cinco **sí tienen** código y evidencia.
- `README.md:3` y `README.md:16` dicen "459 conceptos"; la ficha del portfolio (`index.mdx:16,67`) dice "459 fichas". Ambos están desactualizados.

### H3-2 · 5 conceptos publicados NO tienen código ejecutable

Los 5 sin evidencia de ejecución son los conceptos "meta" (solo `text`, algún `json`):

| id | fase | bloques de código |
|---|---|---|
| `fuentes-y-canales` | f00 | 0 (`text`) |
| `rutas-de-aprendizaje` | f00 | 0 (`text`) |
| `terminal-y-shell` | f03 | 0 (`text`) |
| `iam-y-permisos-cloud` | f04 | 0 (`json`) |
| `certificaciones-de-datos` | f12 | 0 (`text`) |

Esto contradice la regla publicada en `README.md:37` ("Todo concepto lleva código ejecutado") y la frase del portfolio "459 fichas con código ejecutado". Hay dos salidas honestas: darles un bloque verificable, o declararlos "fichas de orientación, no conceptos" y sacarlos del recuento que alimenta esa promesa.

### H3-3 · Hay 14 CSV, no 10

`datasets/csv/` contiene **14** `.csv`. Los 10 originales están en `datasets.json`; los 4 nuevos (`precios-empresa`, `fundamentales-empresa`, `credito-empresas`, `frenadas-f1`) en `datasets-nuevos-2026-11-05.json`, con **checksum SHA-256 correcto cada uno** (verificado con `Get-FileHash`). El portfolio (`index.mdx:71,89`) y `README.md:18,62` dicen "10". Es exactamente la tarea 1 pendiente del `BACKLOG.md` ("Integrar los 4 datasets nuevos en el manifiesto principal"), que sigue `lista`.

### H3-4 · Corrupción de encoding (U+FFFD) en los manifiestos

`datasets.json` y `datasets-nuevos-2026-11-05.json` contienen el carácter de sustitución `U+FFFD` en títulos, descripciones y unidades (leídos con Python, `encoding='utf-8'`):

```
'Clientes sint�ticos con antig�edad'          # debería ser "sintéticos / antigüedad"
'Precios diarios de una acci�n'               # "acción"
'Riesgo de cr�dito de trescientas empresas'   # "crédito"
```

Los **CSV están limpios** (0 U+FFFD en los 14). El daño está en los metadatos que el portal muestra al usuario, y casi seguro sale del generador `datasets/generar-datasets.mjs` escribiendo por una consola con codepage Windows. `datasets/_verificar-fichas.ps1:126` comprueba el hash de `datasets.json` contra un valor fijo, así que la puerta **no detecta** esta corrupción (valida el hash, no el contenido legible).

### H3-5 · Un bloque correcto pero lento: excede el timeout del verificador

El bloque del estadístico de gap de `conceptos/f06/metricas-de-clustering.md` (bloque 2) tarda **~74 s** en esta máquina (salida correcta, coincidente con la esperada), por encima del `-TimeoutSegundos 60` de `tools/verificar-conceptos.ps1:25`. Consecuencia: una ejecución limpia del verificador **marcaría este concepto como fallo** aunque su código es correcto. Es un problema de presupuesto de tiempo, no de contenido.

### H3-6 · Un enlace pasó de "redirige" a "error"

`npm run check:links` de hoy: 82 enlaces → 79 vivos, **2 redirigen, 1 error**. El error es `https://datos.gob.es/es/` ("sin respuesta: fetch failed"), que en la medición del 04/11 era "redirige". La ficha (`index.mdx:90`) y `README.md` dicen "3 redirigen, 0 caídos". No es caído, es fallo de red de hoy, pero la cifra publicada ya no es exacta.

### H3-7 · Las URLs de la ficha apuntan a la cuenta muerta `ErDeivih`

Verificado por navegador headless y `webfetch`: `https://erdeivih.github.io/` → **404 "There isn't a GitHub Pages site here"**, igual que `https://erdeivih.github.io/data-school-site/`. La cuenta se renombró a `davidperezvelasco`: el portfolio vivo está en `https://davidperezvelasco.github.io/` y la demo en `https://davidperezvelasco.github.io/data-school-site/` (carga bien, "Data School — datos que se ejecutan"). La ficha (`index.mdx:8-9`) declara `demo: erdeivih.github.io/data-school-site/` y `repo: github.com/ErDeivih/data-school`, ambos muertos. El repo correcto es `davidperezvelasco/data-school` (público).

### H3-8 · "Datos → finanzas" es en realidad el precio de la luz (PVPC)

Recogido del contexto de coordinación (`INFORMES/2026-12-14/CONTEXTO-PARA-HILO-NUEVO.md`): la tarjeta "Datos → finanzas" del portfolio y el caso `casos/finanzas.html` de la demo muestran el análisis del **precio horario de la luz (PVPC)**, no finanzas. **[No lo he re-verificado yo; es un fallo marcado en el traspaso y conviene comprobarlo antes de cerrar.]** Es contenido mal etiquetado: entra en el alcance de esta revisión.

---

## 4. Conciliación de cifras (lo que dice vs lo que hay)

| Cifra | Portfolio | README | Real (medido hoy) | Veredicto |
|---|---|---|---|---|
| Conceptos | 459 | 459 | **464** en `conceptos/`; **459** en la demo | Desactualizado: faltan 5 por publicar |
| Conceptos con código ejecutado | 459 | 459 | **459** con evidencia; **5 sin código** | La promesa no se cumple al 100 % |
| Datasets CSV | 10 | 10 | **14** (10 + 4 nuevos) | Desactualizado |
| Fases | 13 | 13 | 13 (f00–f12) | ✅ Correcto |
| Fuentes | 32 | 32 | 32 (31 vivas, 1 muerta) | ✅ Correcto |
| Fuentes "solo enlace" | 15 | 15 | 15 (corregido de 11, D-016) | ✅ Correcto |
| Scripts de figura → SVG | 350 → 370 | 350 → 370 | no re-medido en esta pasada | ⚠️ Pendiente de re-verificar |
| Enlaces | 79 vivos, 3 redirigen, 0 caídos | idem | 79 vivos, **2 redirigen, 1 error**, 0 caídos | Leve deriva (datos.gob.es) |
| CSV cargan / columnas / nulos / duplicados | 10/10, 63/63, 0/0 | idem | 10/10 (solo el lote original está en la puerta) | El lote de 4 no entra en la puerta |

---

## 5. Contenido relleno, duplicado o flojo

- **No he encontrado contenido relleno ni duplicado** entre conceptos: cada ficha tiene entidad propia, y la estructura es uniforme (frase → idea → definición formal → parámetros → figura → ejemplo → código → errores típicos → práctica con solución → quiz con explicación). Es el formato más completo que he visto en un proyecto de este tipo.
- Lo flojo no es la redacción sino **la capa de datos**: los 5 conceptos sin código (H3-2), el mojibake de los manifiestos (H3-4) y la descoordinación de recuentos (H3-1, H3-3). Son fallos de "tubería", no de prosa.
- Duplicación de manifiestos: conviven dos `*.json` de datasets (10 + 4) con esquema idéntico pero sin unificar; es deuda de integración pendiente (BACKLOG tarea 1), no duplicación de contenido.

---

## 6. Cómo enseñar mejor (propuestas con fuentes reales)

El contenido ya tiene autoevaluación (cada concepto lleva `:::practica` con solución y 2-3 `:::quiz` con respuesta + explicación). Lo que falta no es más texto sino **el bucle de retención y las rutas**. Ideas concretas, con plataformas que ya lo hacen (todas están en el catálogo de fuentes o son de referencia universal):

1. **Práctica de recuperación espaciada (repaso programado).** Los quizzes existen pero se responden una vez y se olvidan. Convertir el perfil local en un mazo tipo Anki con repetición espaciada (SM-2) reactivaría el contenido. Referencias: **Khan Academy** (mastery learning + práctica espaciada), **Duolingo** (repaso espaciado como núcleo del producto), **Anki** (algoritmo SM-2). Modelo de negocio: gratis, sin backend, todo en `localStorage` — coherente con la decisión "perfil local sin contraseña" de la especificación.
2. **Ejercicios con autoevaluación inmediata.** Ya está el quiz; falta que el **código del alumno** se valide. Referencias: **Kaggle Learn** (`kaggle.com/learn`, micro-cursos con código que se ejecuta y corrige en el acto), **DataCamp** (ejercicios con autograder), **Mode SQL Tutorial** (`mode.com/sql-tutorial`, ahora en thoughtspot: tutorial SQL con ejecución en línea). El verificador de conceptos (`tools/verificar-conceptos.ps1`) es la pieza que ya existe y se podría reutilizar para corregir ejercicios.
3. **Proyectos guiados con datos reales y rúbrica.** Ya hay 35 proyectos con código y verificador; falta publicarlos como "rutas" con rúbrica de terminado visible. Referencias: **DataTalksClub DE Zoomcamp** (proyecto final + tareas semanales), **freeCodeCamp** (certificación por proyectos), **Dataquest** (`dataquest.io/path/data-analyst/`, rutas por proyectos). La rúbrica de 100 ya está en `proyectos/fichas-ideas/`; solo hay que exponerla en la demo.
4. **Rutas por perfil.** La decisión "un tronco + tres salidas" ya está tomada (ESPECIFICACION.md). Materializar las salidas (data engineer / data scientist / AI engineer) sobre los 13 fases. Referencias: **roadmap.sh** (mapas por rol), **Dataquest paths**, **freeCodeCamp**.
5. **Currículo code-first de arriba abajo.** Referencias: **fast.ai** (enseñar haciendo, teoría después), **Dive into Deep Learning** (`d2l.ai`, código ejecutable en cada sección) — este último es literalmente el modelo de "todo concepto lleva código ejecutado" que el proyecto ya sigue.

---

## 7. Plan en paquetes de trabajo (contenido/código/datos)

Ordenados **por impacto para un reclutador técnico**. Los paquetes de UI/UX/layout los lleva `REVISION-neon.md`; aquí solo contenido, código, datos y cifras. `min` = minutos estimados de agente. Sin solapes: cada paquete declara sus ficheros.

> **Nota de coordinación:** un hilo paralelo ya dejó `tools/cifras.py` y `INFORMES/2026-12-14/CIFRAS.md` (commit `5f7bcb7`, "cifras reconciliadas: 464/459 conceptos, 14/23 datasets"). DS-C02 reutiliza ese script en vez de re-contar; lo que aún falta es **aplicar** esas cifras al `README.md` y a la ficha del portfolio, que siguen diciendo "459" y "10 CSV".

| id | Objetivo | Ficheros que posee | Criterio de aceptación | Verificación | min | Depende |
|---|---|---|---|---|---|---|
| DS-C01 | Corregir URLs de la ficha (repo + demo) a la cuenta nueva | `portfolio/web/src/content/projects/data-school/index.mdx`, `index.en.mdx` (lo edita el hilo del portfolio; aquí se entrega el dato) | 0 cadenas `ErDeivih`; demo y repo resuelven 200 | `grep -R ErDeivih` = 0; `webfetch` repo+demo | 10 | — |
| DS-C02 | Reconciliar las cifras publicadas (README + ficha): 464 conceptos, 14 CSV, enlaces al día | `README.md`, `index.mdx` | Ninguna cifra contradice a `Comprobar-Directorio`/conteo de hoy | re-ejecutar los conteos de §2 | 30 | — |
| DS-C03 | Reparar el mojibake (U+FFFD) de los manifiestos y su generador | `datasets/datasets.json`, `datasets/datasets-nuevos-2026-11-05.json`, `datasets/generar-datasets.mjs` | 0 U+FFFD al leer los dos JSON en UTF-8 | script Python `'\ufffd' not in text` | 40 | — |
| DS-C04 | Integrar los 4 CSV nuevos en el manifiesto principal (14, un solo generador, una sola puerta) | `datasets/generar-datasets.mjs`, `datasets/datasets.json`, `datasets/_verificar-fichas.ps1`, `datasets/FICHAS.md`, `datasets/VERIFICACION.md` | Un único manifiesto de 14; la puerta valida 14; 14/14 checksum | `_verificar-fichas.ps1` verde | 90 | DS-C03 |
| DS-C05 | Publicar los 5 conceptos nuevos en la demo (464 = archivo = demo) o bajar la cifra a 459 con criterio | conceptos nuevos + pipeline del portal Muestra (`davidperezvelasco/muestra`) | La demo muestra 464 y los 5 nuevos, o 459 y la ficha lo dice igual | navegar la demo; comparar conteo | 120 | DS-C02 |
| DS-C06 | Resolver los 5 conceptos sin código: añadir bloque verificable o reclasificarlos como "orientación" | `conceptos/f00/fuentes-y-canales.md`, `f00/rutas-de-aprendizaje.md`, `f03/terminal-y-shell.md`, `f04/iam-y-permisos-cloud.md`, `f12/certificaciones-de-datos.md` | 0 conceptos publicados sin código, o recuento honesto que los excluye | `verificar-conceptos.ps1` cubre los 5 o la promesa cambia | 120 | DS-C05 |
| DS-C07 | Renombrar "Datos → finanzas" a PVPC (contenido mal etiquetado) | ficha del portfolio + `casos/finanzas.html` de la demo | El caso se llama "precio de la luz (PVPC)" y enlaza su dataset | revisión visual + enlace correcto | 30 | — |
| DS-C08 | Ajustar el timeout del verificador o marcar bloques lentos (gap = 74 s) | `tools/verificar-conceptos.ps1` | El bloque de gap no se marca como fallo en una pasada limpia | `verificar-conceptos.ps1` sin falsos fallos | 15 | — |
| DS-C09 | Distinguir "fetch failed" de "redirige" y corregir el encoding del informe de enlaces | `tools/check-links.mjs`, `tools/check-links.test.mjs` | El informe no mezcla "error" con "redirige"; texto sin U+FFFD | `npm test` + abrir `INFORMES/enlaces-*.md` | 30 | — |
| DS-C10 | Reconciliar el catálogo de proyectos (22 local vs 54 portal vs 35 con ficha) | `proyectos/CATALOGO.md` | Una única fuente o un catálogo generado sin listas en paralelo | contar fichas = contar portal | 60 | — |
| DS-C11 | Fichas por proyecto de P11–P34 (hoy solo 4 por dataset) | `proyectos/fichas/` | Cada proyecto del catálogo tiene ficha propia | puerta `verificar-fichas-proyecto.mjs` verde | 120 | DS-C10 |
| DS-C12 | Meter los documentos nuevos en el comprobador de enlaces | `tools/comprobar-enlaces.ps1` | `fichas-ideas/`, `fichas-portfolio/`, `RUTAS-ML-ENGINEER.md`, `RAG-REPOSITORIOS.md` pasan por la puerta | `npm run check:links` los incluye | 20 | — |
| DS-C13 | Práctica de recuperación espaciada sobre el perfil local | `proyectos/` (nueva carpeta de repaso) + demo | El perfil local propone repaso programado de quizzes ya hechos | demo: un quiz reaparece según SM-2 | 180 | — (UI con neon) |
| DS-C14 | Materializar las 3 salidas de perfil sobre las 13 fases | `proyectos/RUTAS-ML-ENGINEER.md` + rutas DE/DS/AI | Cada fase mapea a la salida que le corresponde, sin inventar horas | `tools/verificar-rutas-ml.mjs` extendido | 120 | — |
| DS-C15 | Exponer la rúbrica de terminado en los proyectos guiados | `proyectos/fichas-*/`, `proyectos/fichas-portfolio/` | Cada proyecto muestra enunciado + rúbrica + cómo verificarlo | ficha de proyecto en la demo | 90 | DS-C11 |
| DS-C16 | Revisión trimestral de fuentes (licencias, precios, redirecciones) | `fuentes/REVISION-*.md`, `fuentes/FUENTES.md` | 32 fuentes re-comprobadas con fecha | `npm run check:links` + lectura de licencias | 60 | — |
| DS-C17 | Escribir los 3 conceptos pendientes (homelab, dorking, VPN) con código limpio | `conceptos/f04`, `f11` | 3 conceptos nuevos con bloque verificable y evidencia | `verificar-conceptos.ps1` los ejecuta | 180 | — |
| DS-C18 | Validar los 4 candidatos dataset/API de los guardados | `fuentes/DESDE-GUARDADOS-2026-11-06.md`, `datasets/FUENTES-EXTERNAS.md` | Cada uno con licencia verificada: alta o descarte documentado | lectura de licencia + decisión D-040 | 60 | — |
| DS-C19 | Corregir o marcar el enlace `datos.gob.es` (error de red / 404) | `fuentes/FUENTES.md` | El enlace está vivo, marcado caído o sustituido por uno estable | `npm run check:links` | 15 | — |
| DS-C20 | Regenerar capturas del portfolio con cifras correctas | capturas del portfolio | Las capturas muestran las cifras reconciliadas | revisión visual a 390 y 1280 | 40 | DS-C02 |

Total: **20 paquetes** (rango pedido 15–30). Los de mayor impacto para el reclutador son DS-C01, DS-C02, DS-C03 y DS-C07: arreglan lo que el reclutador ve en los primeros 30 segundos (URL muerta, cifras que no cuadran, texto corrupto, contenido mal etiquetado).

---

## 8. Parte B — Diagnóstico del proyecto IA (`F:\Inforepositorios`)

### 8.1 ¿Basta como proyecto de portfolio para "agentes de IA" y "búsqueda semántica local"?

**Sí, con condiciones.** Es el más "de IA" de los tres y está **medido y testeado de verdad**:

- **Búsqueda semántica local sin red**: `rag/` (8 módulos) con embeddings `multilingual-e5-small` en ONNX (384 dims), respaldo TF-IDF+SVD, SQLite + `sqlite-vec` + FTS5 fusionados por RRF, y cita literal ("Coincide por…"). `python F:\Inforepositorios\consultar.py "…" -n 5 --json`.
- **Evaluación de recuperación con dos bancos de 30 consultas**: `datos/rag/benchmark/consultas-base-2026-11-11.json` (hit@1 22/30, MRR 0,822, P@5 0,633) y `consultas-set2-2026-11-11.json` (hit@1 16/30, MRR 0,657, P@5 0,400). El patrón de fallo está diagnosticado (vocabulario ES/EN y sinónimos), no oculto. Medido con `scripts/benchmark_busqueda.py`, publicado en `datos/rag/benchmark/metricas.json` + `historial.jsonl`.
- **Radar horario**: `scripts/inteligencia/` (recolector + resumen con prompt + tarea programada).
- **Fábrica multi-modelo**: `fabrica/` (agentes, estudios, infra, laboratorio, `METODO-AGENTES-PROYECTOS-COMPLEJOS.md`).
- **Pruebas**: **477 recopiladas**; 38/38 en `test_rag.py` + `test_consulta_resultados.py` + `test_resumenes_rag.py` (ejecutadas hoy, verdes).

Es una historia honesta y técnica: "construí un catálogo local de 1.162 fichas de GitHub + repos internos, con búsqueda por significado sin red, y medí su calidad con dos bancos de consultas de referencia (MRR 0,82/0,66)".

### 8.2 Qué falta

1. **README público saneado.** El `README.md` actual (10 KB) mezcla uso, mantenimiento y contexto interno. Falta un README de "esto es lo que hace y cómo se mide" orientado a reclutador, con el benchmark en la portada.
2. **Un caso público citable.** `docs/CASO-CATALOGO.md` ya es casi un caso de portfolio, pero no está publicado ni enlazado desde el README.
3. **Demo o ejecución reproducible mínima.** El benchmark y `consultar.py` lo son; falta empaquetarlo (un comando de ejemplo en el README con una consulta de muestra y su salida guardada, como ya existe en `datos/rag/muestras/`).
4. **Las cifras "oficiales" no son estables.** El `consultar.py:9` dice "468 fichas"; `docs/CASO-CATALOGO.md:16` dice 1.162; AGENTS.md habla de "~8.000 repos". Hay que fijar **una** cifra medida (`indice/estado.json`) y citarla sola.

### 8.3 Qué NO se puede publicar

- **`.env`** (435 B): contiene `PRODUCTHUNT_API_KEY`, `PRODUCTHUNT_API_SECRET` y `PRODUCTHUNT_DEVELOPER_TOKEN`. Ya está en `.gitignore` y no se versiona; **nunca** debe copiarse a un repo público.
- **`datos/readmes/`** (README de terceros) y **`datos/internos.json`**: contenido y metadatos de repositorios ajenos, con licencias variadas. No se puede republicar sin revisar licencia uno a uno.
- **`guardados` / `oposicion-soporte-2026/` / `tmp-convocatoria/`**: datos personales de David y material de oposiciones.
- **`llm-wrapped-2026.json`, `RESUMEN-*.md`, `_tmp_*`, `capturas/`, `cookies/`**: ruido interno de sesiones.
- Lo publicable es el **código propio** (`rag/`, `scripts/`, `fabrica/`, `consultar.py`, tests) y los **artefactos propios** (benchmark, métricas, CASO), no los datos recolectados.

### 8.4 Plan del proyecto IA (3–6 paquetes)

| id | Objetivo | Ficheros que posee | Criterio de aceptación | Verificación | min | Depende |
|---|---|---|---|---|---|---|
| IA-01 | Fijar una cifra oficial y sanear el README público | `README.md`, `docs/CASO-CATALOGO.md` | Una sola cifra de fichas (la de `indice/estado.json`); README orientado a reclutador | leer README + CASO; 0 contradicciones | 60 | — |
| IA-02 | Exponer la evaluación de recuperación como artefacto citable | `datos/rag/benchmark/`, `scripts/benchmark_busqueda.py` | El README enlaza las métricas y cómo reproducirlas | `python scripts/benchmark_busqueda.py` → mismas métricas | 40 | IA-01 |
| IA-03 | Auditoría de exclusión y lista de "no publicar" | `.gitignore`, nuevo `PUBLICACION.md` | Los secretos y datos de terceros están excluidos y documentados | `git ls-files` no contiene `.env`/`datos/readmes`; checklist verde | 45 | — |
| IA-04 | Extraer el RAG a un repo público limpio con licencia | `rag/`, `consultar.py`, tests RAG, benchmark | Repo mínimo reproducible (pip install + consulta) con licencia MIT/Apache | clonar en limpio y ejecutar `consultar.py` | 150 | IA-03 |
| IA-05 | Demo de una consulta con salida guardada | `datos/rag/muestras/`, README | Una consulta de ejemplo con salida real reproducida en el README | copiar/pegar el comando y comparar salida | 30 | IA-04 |
| IA-06 | Documentar la fábrica multi-modelo como evidencia de "agentes para programar" | `fabrica/METODO-AGENTES-PROYECTOS-COMPLEJOS.md`, `fabrica/LEEME.md` | Un texto que explique el flujo multi-modelo con un caso real | leer el método y el LEEME | 45 | IA-01 |

---

*Revisor: DeepSeek V4 Pro. Todo lo anterior es evidencia documental y ejecución local; no se ha publicado ni modificado nada.*
