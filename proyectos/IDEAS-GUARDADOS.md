# Ideas de proyecto que salen de los guardados

**Qué es.** Cuatro **briefs** de proyecto que nacen de la biblioteca de 325 guardados de David y que
**no existen todavía** en el catálogo: ni en los 55 proyectos del portal (P11–P65), ni en los cinco del
lote de guardados (P66–P70), ni en las fichas de ideas (P49–P64) ni de portfolio (P35–P48). No son
fichas completas: tienen lo justo para decidir si merece la pena escribirlas con
[`PLANTILLA.md`](fichas-ideas/PLANTILLA.md) cuando toque.

**Fuente.** `proyectos/guardados-clasificacion.json` (325 registros) y
[`../INFORMES/guardados-clasificacion-2026-11-06.md`](../INFORMES/guardados-clasificacion-2026-11-06.md).
Los guardados se enlazan por índice (`i`); no se copia contenido de nadie. Los datos y APIs que se
proponen son del catálogo propio o de las APIs del catálogo del portal (leídas en solo lectura); las
licencias se citan como las declara el catálogo y **no se han vuelto a verificar aquí**.

**Ids.** Los briefs usan ids de trabajo **I-01 a I-04**, no ids `P`: un id del catálogo no se inventa ni
se reutiliza (regla de la casa). Cuando se aprueben, se les asigna el siguiente libre del portal.

---

## I-01 — Auditoría de coste y latencia de un flujo LLM

**Qué se construye.** Un banco de pruebas que lanza el mismo conjunto de prompts contra dos o tres
modelos gratuitos distintos, mide tokens de entrada y salida, tiempo hasta el primer token y latencia
total, y prueba dos mitigaciones —caché de respuestas y compresión del contexto—. Termina en un informe
con una decisión: qué combinación de modelo y mitigación sale mejor por unidad de trabajo, con los
números delante.

**Con qué datos.** No necesita dataset: usa **prompts propios** de un dominio pequeño (por ejemplo,
resumir fichas de proyecto) y las APIs del catálogo del portal: `groq`, `openrouter` (modelos `:free`) y
`google-gemini`. Licencia: los términos del servicio que recoge el catálogo del portal; **no
re-verificados aquí**. Nada de datos personales en los prompts.

**Nivel:** intermedio · **Roles:** IA, DE · **Horas orientativas:** 10.

**Por qué vale.** El coste y la latencia son el freno práctico de casi todo proyecto con LLM y se suelen
decidir por intuición. Medirlo con un experimento reproducible enseña evaluación, caché y lectura de
facturación. No está en el catálogo: P44 explica el interior del LLM, P45 es RAG, P46 orquesta agentes y
P65 vigila regresiones de modelos; ninguno audita coste.

**Guardados de origen:** i=4 (coste automático de LLM en una lista de ideas), i=92 (filtrar lo que no
debe llegar al modelo), i=137 (agente de código gratis con anuncios), i=200 (precios por millón de
tokens, citado como referencia y no usado como API), i=215 (coste y latencia como concepto).

---

## I-02 — Simulador de usuarios sintéticos para probar una app

**Qué se construye.** Un arnés que genera N «personas» sintéticas con objetivos, manías y nivel técnico
distintos, las lanza contra una aplicación pequeña de línea de comandos (por ejemplo, un buscador sobre
los CSV del catálogo), registra dónde se atascan y en qué paso abandonan, y produce un informe de
fricción. Incluye semilla y repetición para medir cuánto de lo observado es estable y cuánto es azar del
modelo.

**Con qué datos.** **Datos propios**: los CSV del catálogo (`ventas-mensuales`, `clientes-churn`) como
material de la app objetivo, y las APIs del catálogo `groq` y `google-gemini` para las personas
sintéticas (términos del servicio según el catálogo del portal, **no re-verificados aquí**). Nada de
usuarios reales.

**Nivel:** avanzado · **Roles:** IA, CD · **Horas orientativas:** 10.

**Por qué vale.** Probar con personas cuesta dinero y tiempo; convertirlo en un experimento reproducible
enseña a medir varianza de un LLM, a diseñar personas y a distinguir un fallo de la app de un fallo del
simulador. No está en el catálogo: P46 orquesta agentes con herramientas y P65 compara versiones de un
modelo, pero ninguno simula usuarios para probar un producto.

**Guardados de origen:** i=152 (probar una app con «millones» de personalidades digitales), i=279
(MiroFish y los usuarios falsos), i=278 (dejar que la IA revise los guardados uno a uno como idea de
automatización).

---

## I-03 — Extractos bancarios sintéticos: categorización y presupuesto

**Qué se construye.** Un generador con semilla de extractos bancarios (**sintéticos**: comercios,
importes, fechas, recibos recurrentes, nóminas y devoluciones), un pipeline que categoriza los
movimientos —primero con reglas, luego con embeddings— y un panel de presupuesto mensual que detecta
suscripciones y proyecta el ahorro. Se mide la calidad de la categorización contra la etiqueta que el
propio generador conoce.

**Con qué datos.** **Datos propios** (sintéticos, generados con semilla y licencia propia, como los CSV
del catálogo): no hay extractos reales ni se piden. Complemento: `precios-accion` para valorar el ahorro
invertido y, si se quiere una cotización, la API `alpha-vantage` del catálogo (EULA personal y no
comercial, según el catálogo del portal; **no re-verificada aquí**).

**Nivel:** intermedio · **Roles:** DE, CD · **Horas orientativas:** 10.

**Por qué vale.** Es el tema que más repite David —dinero— y la vía legal de hacerlo sin Open Banking,
cuya licencia no está verificada. Enseña generación de datos sintéticos, categorización, recurrencia y
evaluación con etiqueta conocida. No está en el catálogo: P22 y P49–P53 son cartera, empresa y riesgo;
ninguno trabaja movimientos personales ni presupuesto.

**Guardados de origen:** i=305 (conectar el banco con Open Banking; se queda en idea porque la licencia
del intermediario no está comprobada), i=5 (análisis bursátil como semilla del panel de ahorro).

---

## I-04 — Mapa de la biblioteca de guardados

**Estado (2026-12-16): convertido en ficha [P74](fichas-guardados/p74-mapa-biblioteca-guardados.md).**
El enunciado original se conserva debajo como referencia histórica; el alcance y los criterios de cierre
vigentes están en la ficha P74.

**Qué se construye.** Un análisis reproducible de los **325 guardados**: proporción de útil frente a
ruido, temas y plataformas, autores que más aportan, duplicados, y un panel estático con las conclusiones.
Incluye un control de calidad que compara el análisis con el JSON de clasificación y explica cada
discrepancia. El entregable es el informe y el panel, no una app.

**Con qué datos.** **Datos propios**: `F:\Inforepositorios\datos\guardados\guardados.json` (solo lectura)
y `proyectos/guardados-clasificacion.json`. No hay datos de terceros ni licencia que leer: el ruido y los
duplicados son parte del ejercicio.

**Nivel:** básico · **Roles:** CD, DE · **Horas orientativas:** 6.

**Por qué vale.** Es el primer conjunto **propio** del catálogo con pinta de dato real: 325 filas
sucias, con duplicados, campos vacíos y categorías discutibles. Sirve para practicar EDA, limpieza,
storytelling y control de calidad sin depender de licencias. No está en el catálogo: P39 hace embudo y
cohortes con datos de producto y P12/P53 son paneles de dominio; ninguno analiza esta biblioteca.

**Guardados de origen:** i=278 (triar la biblioteca con una IA), i=288 (un proyecto de data science
contado como si durase un día), i=199 (un caso de ciencia de datos en una cervecería: la idea de contar
el análisis como una historia).

---

## I-05 — Auditoría de explicabilidad de un modelo

**Qué se construye.** Un banco de pruebas que entrena el mismo modelo con varias semillas, calcula la
importancia por permutación de cada variable y mide **cuánto se mueve el ranking**: qué variables
importan siempre, cuáles dependen de la semilla y cuáles son ruido. Termina en un informe con el ranking
estable, el que no lo es y una decisión de qué se puede contar a negocio.

**Con qué datos.** `clientes-churn` (200 × 5, CC0-1.0) del catálogo. Sin APIs ni claves: todo local.

**Nivel:** intermedio · **Roles:** CD, IA · **Horas orientativas:** 8.

**Por qué vale.** La explicabilidad es lo que separa un modelo que se publica de uno que se queda en el
cuaderno: en banca el filtro es explicar por qué se eligió el modelo y qué supuestos se rompen
(guardado i=326), y la serie «Abriendo la caja negra» explica la importancia por permutación (i=334).
P37 entrena un pipeline sin fuga, pero no explica el modelo; P65 compara versiones, no variables. El
temario ya tiene las lecciones `importancia-de-variables` y `remuestreo-y-permutacion`: el proyecto las
convierte en algo que se entrega.

**Guardados de origen:** i=326 (explicar el modelo a un director financiero) e i=334 (importancia por
permutación, primera pieza de la serie).

---

## Qué NO son estos briefs

- No son fichas: no llevan rúbrica, riesgos, roadmap de 3 fases ni criterio de terminado. Eso se escribe
  con [`fichas-ideas/PLANTILLA.md`](fichas-ideas/PLANTILLA.md) y pasa por
  `node tools/verificar-fichas-proyecto.mjs`.
- No duplican P66–P70 (homelab, lakehouse, GitHub como dato, auditoría de seguridad y modelos locales),
  ni los 55 del portal (P11–P65), ni P35–P64.
- No traen datos nuevos de terceros: usan el catálogo, APIs con términos declarados en el catálogo, o
  datos sintéticos propios. Donde la fuente real no tiene licencia comprobada (Open Banking, FBref,
  repositorio de leyes, DeepSeek, NVIDIA NIM) se dice y no se usa.
