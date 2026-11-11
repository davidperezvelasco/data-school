# Fichas de la tanda de portfolio · 14 proyectos (P35–P48)

**Qué es esta carpeta.** Una ficha por proyecto de la **tanda de portfolio** del catálogo vivo: los 14
proyectos **P35–P48** que el portal añadió antes del lote de ideas, y que hasta hoy solo tenían ficha
agrupada por dataset. Son proyectos de herramienta y oficio —NumPy, pandas, scikit-learn, XGBoost,
analítica de producto, A/B, limpieza con contrato, ingesta incremental, NLP, LLM por dentro, RAG,
agentes, DAG e imágenes— y cada uno sirve para demostrar una pieza del oficio en el portfolio.

**Qué son y qué no son.** Son **enunciados verificables**, no implementaciones: fijan qué construir, con
qué datos, con qué API, en qué orden, cuántas horas y cómo se evalúa. El código y los resultados los
produce quien resuelve la ficha.

**Formato.** El mismo que las 16 fichas del lote de ideas:
[`../fichas-ideas/PLANTILLA.md`](../fichas-ideas/PLANTILLA.md). Once secciones fijas, cabecera con los
campos del catálogo, roadmap de 3 fases, hitos, criterios observables, rúbrica que suma 100 y el hueco
del RAG documentado. La puerta común es
[`tools/verificar-fichas-proyecto.mjs`](../../tools/verificar-fichas-proyecto.mjs).

**Coherencia con el portal.** Ids, títulos, rutas, niveles, roles, horas, entregable, dataset, API,
criterio de terminado, roadmap, hitos y pesos salen literales de `sitio/proyectos.js` (54 proyectos).
Si el catálogo cambia, la puerta falla y hay que actualizar la ficha.

## Índice

Roles: **CD** = científico de datos · **DE** = ingeniero de datos · **IA** = ingeniero de IA. Horas =
`tiempoHoras` del catálogo.

| Ficha | Proyecto | Ruta | Nivel | Roles | Horas | Dataset local | API real |
| --- | --- | --- | --- | --- | ---: | --- | --- |
| [P35](p35-numpy-de-verdad.md) | NumPy de verdad | datos | básico | CD, DE | 6 | `ventas-mensuales` | — |
| [P36](p36-pandas-sin-perder-filas.md) | Pandas sin perder filas | datos | básico | CD, DE | 7 | `ventas-mensuales` | — |
| [P37](p37-scikit-learn-sin-autoengano.md) | scikit-learn sin autoengaño | ciencia | intermedio | CD, IA | 10 | `clientes-churn` | — |
| [P38](p38-xgboost-desequilibrado.md) | XGBoost desequilibrado | ciencia | intermedio | CD, IA | 12 | `transacciones-fraude` | — |
| [P39](p39-embudo-y-cohortes.md) | Embudo y cohortes | datos | intermedio | DE, CD | 8 | `eventos-app` | — |
| [P40](p40-ab-test-completo.md) | A/B test completo | ciencia | intermedio | CD, DE | 8 | `eventos-app` | — |
| [P41](p41-limpieza-con-contrato.md) | Limpieza con contrato | datos | intermedio | DE | 10 | `transacciones-fraude` | — |
| [P42](p42-ingesta-incremental.md) | Ingesta incremental | datos | avanzado | DE | 12 | `f1-clasificacion` | `openf1`, `jolpica-f1` |
| [P43](p43-nlp-clasico-a-embeddings.md) | NLP clásico a embeddings | ciencia | avanzado | IA, CD | 12 | `resenas-texto` | `huggingface-hub` |
| [P44](p44-llm-por-dentro.md) | LLM por dentro | ciencia | avanzado | IA | 14 | `resenas-texto` | `arxiv`, `semantic-scholar` |
| [P45](p45-rag-sobre-el-temario.md) | RAG sobre el temario | ciencia | avanzado | IA | 14 | `documentos-corpus` | `huggingface-hub` |
| [P46](p46-agentes-con-herramientas.md) | Agentes con herramientas | ciencia | avanzado | IA | 14 | `documentos-corpus` | `openrouter`, `groq`, `google-gemini` |
| [P47](p47-dag-con-reintentos.md) | DAG con reintentos | datos | avanzado | DE, IA | 12 | `eventos-app` | — |
| [P48](p48-imagenes-8x8.md) | Imágenes 8×8 | ciencia | avanzado | CD, IA | 10 | `pixeles-digitos` | — |

**Total: 149 h.** Por ruta: 6 `datos` y 8 `ciencia`. Por nivel: 2 básicos, 5 intermedios y 7 avanzados.
Por rol: 11 de científico de datos, 7 de ingeniero de datos y 8 de ingeniero de IA.

## Datos y APIs: la regla que se comprueba

- **El dataset se declara, no se supone.** Cada ficha dice su CSV, sus filas × columnas y su licencia
  **CC0-1.0**; si el CSV aún no está copiado en `datasets/csv/`, la ficha lo dice con esas palabras y
  no enlaza un fichero que no existe. Hoy faltan **9 de los 23** CSV en la carpeta local
  (`eventos-app`, `resenas-texto`, `documentos-corpus`, `transacciones-fraude`, `pixeles-digitos`,
  `nba-partidos`, `etapas-ciclismo`, `tenis-puntos`, `precios-luz`): los que usan estos proyectos son
  los cinco primeros.
- **La API se declara o se dice que no hay.** Si el proyecto no usa API, la cabecera y la ficha lo
  dicen («Ninguna: solo el CSV local»). Las claves gratuitas (`huggingface-hub`, `semantic-scholar`,
  `openrouter`, `groq`, `google-gemini`) no se guardan en el repositorio y cada ficha explica qué se
  entrega sin clave.
- **Los de simulación no llevan CSV.** P54, P55 y P58 (dados, Kelly y ecuación de onda) generan sus
  datos con semilla fija, declaran `datosPropios` y no piden ni dataset ni API. El build offline del
  portal rompió por ese caso el **2026-11-05** (commit `52ad5a5`): la puerta de aquí comprueba el
  invariante por su lado — proyecto sin CSV no puede acabar enlazando un CSV.
- **Los datasets nuevos del lote** (`precios-empresa`, `fundamentales-empresa`, `credito-empresas`,
  `frenadas-f1`) están en `datasets/` con manifiesto, ficha y verificación propias; se usan en las
  fichas P49–P64, no en estas.

## Repositorios y RAG

Cada ficha lleva la sección **«Repositorios que te sirven para esto»** con la necesidad documentada y la
consulta al RAG local de Inforepositorios:
`python F:\Inforepositorios\consultar.py "<necesidad>" -n 5 --json` (o el atajo
`node tools/sugerir-repos.mjs <id>`). Las 30 fichas se consultaron el **2026-11-06**: 11 proyectos
tienen al menos un repositorio que sirve y 19 lo dicen («la consulta no devolvió repositorios que
sirvan»), sin rellenar con ruido. El contrato, la tabla de necesidades y el estado están en
[`../RAG-REPOSITORIOS.md`](../RAG-REPOSITORIOS.md).

## Cómo se comprueba

```powershell
node tools/verificar-fichas-proyecto.mjs --lote portfolio
```

Comprueba, contra el catálogo y los manifiestos: cabecera y tablas literales, once secciones en orden,
rúbrica que suma 100, criterio literal, regla de dataset/API, hueco del RAG, enlaces y marcadores. La
misma puerta sin `--lote` verifica también las 16 fichas del lote de ideas.

## Enlaces

- [Plantilla de ficha](../fichas-ideas/PLANTILLA.md) · [Ficha modelo P49](../fichas-ideas/p49-empresa-y-sector-con-ratios.md)
- [Fichas del lote de ideas](../fichas-ideas/README.md) · [Rutas ML Engineer](../RUTAS-ML-ENGINEER.md)
- [El hueco del RAG](../RAG-REPOSITORIOS.md) · [Fichas por dataset](../fichas/README.md)
- [Catálogo del portal (fuente de ids y campos)](../CATALOGO.md)
