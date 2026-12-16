# proyectos · los proyectos completos y el catálogo del portal

**Qué es esta carpeta.** El taller práctico de Data School: aquí viven los proyectos que se
ejecutan de principio a fin, con código, datos, verificaciones y criterio de terminado — no
enunciados para leer. Se importó el **2026-11-04** desde el portal vivo (`aprender`).

- `pf-01-pulso-poblacion/` y `pf-02-openf1/`: los **2 proyectos completos**, copiados enteros
  (código, modelos, datos y README propio).
- `CATALOGO.md`: el **catálogo de 22 proyectos (P01–P22) y 8 laboratorios (L01–L08)** del portal,
  con nivel, rutas y dataset asignado.
- `fichas/`: las **4 fichas de proyecto** de los datasets nuevos — telemetría de F1, cartera de
  acciones, clasificación de F1 y fútbol —, que agrupan los **12 proyectos P11–P22** que usan esos
  CSV. Ver [`fichas/`](fichas/).
- `fichas-ideas/`: las **16 fichas de proyecto** del lote de ideas de David (2026-11-05), **una por
  proyecto**, con los ids **P49–P64** del catálogo vivo: nivel, roles, horas, entregable, roadmap de 3
  fases, dataset o API con licencia y rúbrica. Ver [`fichas-ideas/`](fichas-ideas/README.md).
- `fichas-portfolio/`: las **14 fichas de proyecto** de la tanda de portfolio (P35–P48), con el mismo
  formato y los mismos ids del catálogo. Ver [`fichas-portfolio/`](fichas-portfolio/README.md).
- `fichas-guardados/`: las **6 fichas nuevas** nacidas de los 325 guardados de David (P66–P70 y P74), con una
  sección extra —«Cómo se hace, paso a paso»— que enseña a construirlas con comandos y salidas reales.
  Ver [`fichas-guardados/`](fichas-guardados/README.md).
- `COMO-DAR-CODIGO.md`: el **contrato del código ejecutable** — carpeta descargable, README, datos de
  ejemplo, `verificar.py` y mapa paso → lección. **Los 35 proyectos con ficha lo cumplen**, con su
  código en `proyectos/<slug>/codigo/` y su ZIP al lado. Ver [`COMO-DAR-CODIGO.md`](COMO-DAR-CODIGO.md).
- `IDEAS-GUARDADOS.md`: los **briefs** (I-01 a I-04) que salen de los guardados y aún no son proyecto:
  auditoría de coste y latencia de un flujo LLM, usuarios sintéticos para probar una app, extractos
  bancarios sintéticos y mapa de la biblioteca de guardados. Ver [`IDEAS-GUARDADOS.md`](IDEAS-GUARDADOS.md).
- `HERRAMIENTAS-GUARDADOS.md`: índice de las **61 herramientas de consulta** que aparecen en los
  guardados (LLM, IA, web, servidores, GitHub, seguridad), con el proyecto al que sirven; es un índice,
  no un catálogo verificado. Ver [`HERRAMIENTAS-GUARDADOS.md`](HERRAMIENTAS-GUARDADOS.md).
- `guardados-clasificacion.json`: la clasificación de los 325 guardados (proyecto, concepto, dataset, API,
  herramienta, fuente, idea suelta o ruido), con su informe en
  [`../INFORMES/guardados-clasificacion-2026-11-06.md`](../INFORMES/guardados-clasificacion-2026-11-06.md).
- `RUTAS-ML-ENGINEER.md`: las **4 rutas de aprendizaje** en que se convirtió el «Roadmap ML Engineer
  en 4 mundos» del mismo lote, con conceptos de esta carpeta enlazados. Ver
  [`RUTAS-ML-ENGINEER.md`](RUTAS-ML-ENGINEER.md).
- `RAG-REPOSITORIOS.md`: el **hueco del RAG de Inforepositorios** y su comando (`tools/sugerir-repos.mjs`),
  que cada ficha lleva en la sección «Repositorios que te sirven para esto». Ver
  [`RAG-REPOSITORIOS.md`](RAG-REPOSITORIOS.md).

---

## 1. Los dos proyectos completos

Los dos están terminados y verificados con **datos reales**, y cada uno trae su README con el
detalle de decisiones, límites y criterio de terminado. Aquí va el resumen; el enlace lleva al
original.

### PF-01 · El pulso de dos economías con datos públicos → [`pf-01-pulso-poblacion/README.md`](pf-01-pulso-poblacion/README.md)

La cadena entera: **ingesta → dbt → panel**. Baja población y PIB per cápita de cinco economías
europeas (ESP, FRA, DEU, ITA, PRT, 2000–2023) de la API abierta del Banco Mundial, guarda el bruto
inmutable con fecha, lo deja en tabla larga y lo modela con un proyecto dbt de verdad
(`dbt_project.yml`, `staging`, `marts` en estrella `dim_pais` + `f_poblacion`, `schema.yml` con
pruebas). El panel es un HTML con SVG que se abre con doble clic, sin servidor ni dependencias.

**Criterio de terminado** (resumido de su README): `ingerir.py` deja el bruto y las 240 filas del
CSV; `modelar.py` construye los tres modelos con sus **7 pruebas dbt en verde**; `verificar.py`
pasa sus **11 comprobaciones de la ingesta**; y `panel.py` escribe `panel.html` que se abre sin
servidor. Nada queda «a medias»: o los cuatro comandos se ejecutan sobre datos reales y las pruebas
pasan, o el proyecto no está terminado.

**15 ficheros** (incluye `data/raw/*.json` y `data/poblacion.csv`).

### PF-02 · De la API de F1 a una tabla que no se duplica → [`pf-02-openf1/README.md`](pf-02-openf1/README.md)

La cadena de **ingesta de telemetría** con el matiz que la hace difícil: idempotencia. Descarga
sesiones, pilotos, stints y vueltas de tres carreras de 2024 (Sakhir, Jeddah, Melbourne) de OpenF1
—API gratuita y sin clave—, guarda el bruto fechado y deja una tabla de vueltas cuya clave es
`(sesión, piloto, vuelta)`: reejecutar la ingesta no duplica ni pierde nada. `degradacion.py`
cruza stints y vueltas y calcula la pendiente de cada tramo, incluido el detalle incómodo: las
pendientes salen negativas porque el coche se aligera de combustible más rápido de lo que el
neumático se degrada.

**Criterio de terminado** (resumido de su README): **8 comprobaciones** en `verificar.py` en verde,
**3.029 vueltas únicas**, 59 pares sesión-piloto, **cero duplicados** al reejecutar, y el bruto
guardado. El proyecto declara además lo que le falta para portfolio (orquestación diaria, cruce con
`pit`, panel de posiciones).

Es el proyecto **P17** del catálogo del portal, hecho de verdad.

**16 ficheros** (incluye `data/raw/*.json`, `data/vueltas.csv` y `data/degradacion.csv`).

---

## 2. El catálogo: 22 proyectos y 8 laboratorios → [`CATALOGO.md`](CATALOGO.md)

`CATALOGO.md` tabula los **22 proyectos (P01–P22)** y los **8 laboratorios (L01–L08)** del portal
vivo, con id, título, resumen, nivel (básico 7 · intermedio 16 · avanzado 7), rutas de estudio
(NUC/DE/DS/QT/ALG) y el dataset asignado a cada uno, más los 10 conjuntos sintéticos con sus filas
y licencia.

**Qué es y qué no es.** Es el **catálogo del portal vivo**: el mapa de qué practicar y con qué
datos. De los 30 recursos, solo los **2 proyectos completos** de esta carpeta traen código, datos y
**criterios verificables**; los otros 28 son la referencia de qué cubre el temario, no enunciados
importados. Un laboratorio es una pieza corta sobre un dataset; un proyecto cruza varias capas y
cierra con un criterio explícito.

---

## 3. Las 16 fichas del lote de ideas (P49–P64) → [`fichas-ideas/`](fichas-ideas/README.md)

El 2026-11-05 David trajo un lote de ideas de proyectos de Instagram (data science, cuant, machine
learning, F1 y fútbol). Se revisaron una a una: **16 se convierten en proyecto**, el «Roadmap ML
Engineer en 4 mundos» se convierte en **4 rutas** (no es un proyecto: un temario no tiene entrega ni
criterio de terminado) y se descarta lo que no se puede hacer con datos accesibles y licencia clara
(`yfinance` y FastF1 como fuentes; el CSV real de fraude empaquetado; los estados financieros de
empresas españolas, que no tienen API gratuita verificable).

- **Ids P49–P64**, los del catálogo vivo del portal (`sitio/proyectos.js`, 54 proyectos): de ahí salen
  literales el título, la ruta, el nivel, los roles, las horas, el entregable, el dataset, la API, el
  criterio de terminado, el roadmap de tres fases, los hitos y los pesos de la rúbrica.
- **Formato por proyecto**, no por CSV: cabecera con los campos del catálogo y once secciones (qué
  demuestra, enunciado, datos y preparación, roadmap, hitos, criterios de terminado, entregables,
  rúbrica, riesgos típicos, repositorios que te sirven y enlaces). La plantilla está en
  [`fichas-ideas/PLANTILLA.md`](fichas-ideas/PLANTILLA.md).
- **171 horas** de trabajo efectivo: 2 básicos, 6 intermedios y 8 avanzados; los 16 son de científico
  de datos, 8 también de ingeniero de datos y 3 de ingeniero de IA.
- **4 datasets nuevos** sintéticos y CC0-1.0 (`precios-empresa`, `fundamentales-empresa`,
  `credito-empresas`, `frenadas-f1`), documentados en
  [`../datasets/FICHAS-NUEVOS-2026-11-05.md`](../datasets/FICHAS-NUEVOS-2026-11-05.md).
- **Puerta:** `node tools/verificar-fichas-proyecto.mjs` comprueba que cada ficha es literal del catálogo,
  que las secciones están, que la rúbrica suma 100, que los enlaces resuelven y que el índice cubre
  las 18 ideas.
- **Ojo con `CATALOGO.md`:** describe el catálogo **anterior** (22 proyectos y 8 laboratorios) y se
  conserva como fotografía; las fichas nuevas siguen el catálogo vivo de 54 proyectos del portal. No
  son la misma lista y no se mezclan.

## 4. Las 14 fichas de la tanda de portfolio (P35–P48) → [`fichas-portfolio/`](fichas-portfolio/README.md)

La tanda anterior del catálogo vivo: **14 proyectos** de herramienta y oficio (NumPy, pandas,
scikit-learn, XGBoost, embudo y cohortes, A/B, limpieza con contrato, ingesta incremental, NLP, LLM por
dentro, RAG, agentes, DAG e imágenes). Ahora tienen **una ficha por proyecto** con el mismo formato que
las del lote de ideas y los mismos ids del catálogo.

- **149 horas**: 6 de ruta `datos` y 8 de `ciencia`; 2 básicos, 5 intermedios y 7 avanzados.
- **La regla de datos se comprueba, no se supone:** cada ficha declara su CSV (filas × columnas,
  licencia CC0-1.0) o dice que la copia local aún no está en `datasets/csv/`; si no hay API, lo dice.
  Los proyectos de simulación (P54, P55, P58) no piden dataset: generan sus datos con semilla fija.
- **Puerta:** `node tools/verificar-fichas-proyecto.mjs --lote portfolio`, la misma que verifica el
  lote de ideas (sin `--lote`, los dos).

## 5. Las 6 fichas del lote de guardados (P66–P70 y P74) → [`fichas-guardados/`](fichas-guardados/README.md)

David capturó **325 guardados** (Instagram 21, TikTok 294, YouTube 10) el 2026-11-06. Se clasificaron
todos —proyecto, concepto, dataset, API, herramienta, fuente, idea suelta o ruido— y de lo que se repite
y se puede hacer con datos o APIs que ya tenemos salieron **5 proyectos nuevos**, con ids propuestos
P66–P70 (el catálogo vivo llega hoy a P64):

| Id | Proyecto | Horas |
| --- | --- | ---: |
| P66 | Homelab con Docker: servicios, volúmenes, proxy y copias restauradas | 10 |
| P67 | Lakehouse local: bronze, silver y gold con DuckDB | 10 |
| P68 | GitHub como fuente de datos: rate limit, caché y curaduría | 8 |
| P69 | Auditoría de seguridad de servicios autoalojados | 8 |
| P70 | Modelos locales: servir un LLM y medirlo | 10 |

**La diferencia de este lote es la lección**: además de las secciones de siempre, cada ficha lleva
**«Cómo se hace, paso a paso»**, con al menos cinco pasos, comandos y código, la salida esperada y el
fallo típico de cada uno. La puerta lo comprueba: sin pasos ejecutables, la ficha no pasa. (La captura
del 2026-11-07 añadió 18 guardados más: la biblioteca está en **343** y todos tienen destino; ver
[`../INFORMES/guardados-nuevos-2026-11-07.md`](../INFORMES/guardados-nuevos-2026-11-07.md).)

## 5 bis · Las descargas de código de los 35 proyectos → [`DESCARGAS.md`](DESCARGAS.md)

Los **35 proyectos con ficha** tienen su paquete descargable: `codigo/` con README, datos de ejemplo y
`verificar.py`, y `ZIP` al lado. El índice [`DESCARGAS.md`](DESCARGAS.md) reúne los 35 con su ficha, su
README, su ZIP y las comprobaciones que declara la salida real (849 en total). Los paquetes son
autónomos —se ejecutan al descomprimirlos— y se comprueban con
`node tools/verificar-descargas.mjs --ejecutar`.

## 6. El RAG de Inforepositorios, ya en uso → [`RAG-REPOSITORIOS.md`](RAG-REPOSITORIOS.md)

Cada una de las 30 fichas de proyecto lleva la sección **«Repositorios que te sirven para esto»**, con
la consulta real al **RAG local** que Inforepositorios tiene montado:

```powershell
python F:\Inforepositorios\consultar.py "<necesidad>" -n 5 --json
```

La necesidad de cada proyecto está en un solo sitio, [`rag-necesidades.json`](rag-necesidades.json), y
la ficha cita la misma frase; el atajo `node tools/sugerir-repos.mjs <id>` consulta y presenta los
candidatos. **Consultadas las 30 el 2026-11-06:** 11 proyectos tienen al menos un repositorio que sirve
(P41, P45, P46, P47, P49, P53, P55, P56, P59, P62, P63) y 19 lo dicen con esas palabras, porque el
catálogo pesa hoy hacia herramientas de agentes e IA local. No se rellena con ruido: el contrato, la
tabla de necesidades y lo que hay que pedir a Inforepositorios están en
[`RAG-REPOSITORIOS.md`](RAG-REPOSITORIOS.md). Los guardados (Instagram, TikTok y YouTube) son la tercera
capa: el RAG los indexa y su conversión a ideas y concepts está en
[`GUARDADOS-A-IDEAS.md`](GUARDADOS-A-IDEAS.md).

## 7. Procedencia, fecha y regla de contenido

- **Procedencia.** `F:\Proyectos\ProyectoServidor\aprender` (portal vivo), leído en **solo
  lectura** el **2026-11-04**: `proyectos/pf-01-pulso-poblacion`, `proyectos/pf-02-openf1` y el
  catálogo extraído con Node de `web/datos/portal.js` (`window.PORTAL.recursos`) y contrastado con
  el índice de búsqueda `web/datos/busqueda.js`.
- **Exclusiones de la copia.** No se copian `__pycache__`, `*.pyc`, `*.duckdb` ni `*.log`: son
  artefactos de ejecución, no material del proyecto. Los CSV y el bruto JSON sí, porque sin datos no
  se puede verificar nada.
- **Regla.** **No se copian enunciados ni textos de terceros.** Los resúmenes del catálogo y los
  READMEs son contenido propio del proyecto; las fuentes externas se enlazan y se resumen en
  palabras propias. Se puede aprender del modelo de otros catálogos; no redistribuir su contenido.
- **Sin git.** Esta importación no hace commits ni toca el historial; de eso se encarga el Lead.
