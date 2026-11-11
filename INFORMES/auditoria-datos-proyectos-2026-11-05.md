# Auditoría dataset/API de los 30 proyectos con ficha por proyecto (2026-11-05)

**Qué revisa.** La regla de la casa: **un proyecto declara su dataset o su API cuando corresponde; los
de simulación no necesitan ni uno ni otro** porque generan sus datos con semilla fija. La revisión
cubre los **30 proyectos** con ficha por proyecto —la tanda de portfolio (P35–P48) y el lote de ideas
(P49–P64)— contra el catálogo vivo del portal (`sitio/proyectos.js`), el generador de datasets
(`datos/generar-datasets.mjs`) y los manifiestos locales (`datasets/datasets.json` y
`datasets/datasets-nuevos-2026-11-05.json`).

**Por qué ahora.** El build offline del portal rompió el 2026-11-05 porque un proyecto de simulación
(`datos: null`) acabó pidiendo un CSV `null.csv`; el arreglo es el commit `52ad5a5` del portal. Esta
auditoría comprueba el otro lado: que **el contenido** no declare datos que no existen y que los
proyectos sin CSV lo digan. La puerta `tools/verificar-fichas-proyecto.mjs` deja la regla comprobada de
forma permanente, no solo en esta pasada.

## La regla, en tres casos

1. **Con `datos`:** la ficha cita el id del dataset, sus filas × columnas y su licencia **CC0-1.0**; si el
   CSV está en un manifiesto local se enlaza, y si no, la ficha dice que **la copia local está
   pendiente** y no enlaza un fichero inexistente.
2. **Con `datos: null` (simulación):** la ficha declara los `datosPropios` y su semilla, y **no enlaza
   ningún CSV**. Ni dataset ni API: los datos los genera el proyecto.
3. **Sin API:** la cabecera lo dice (`Ninguna: solo el CSV local`, o `Ninguna: los datos los genera el
   propio proyecto` cuando tampoco hay CSV). Cada API citada tiene que estar en el catálogo verificado.

## Matriz de los 30 proyectos

| ID | Proyecto | Dataset | API | Ficha | Resultado |
| --- | --- | --- | --- | --- | --- |
| P35 | NumPy de verdad: vectorizar un análisis | `ventas-mensuales` local 180×4 | — | ficha | OK |
| P36 | Pandas: limpiar y agregar sin perder filas | `ventas-mensuales` local 180×4 | — | ficha | OK |
| P37 | scikit-learn: un pipeline que no se autoengaña | `clientes-churn` local 200×5 | — | ficha | OK |
| P38 | XGBoost con clases desequilibradas | `transacciones-fraude` pendiente de copia | — | ficha | OK |
| P39 | Analítica de producto: embudo y cohortes | `eventos-app` pendiente de copia | — | ficha | OK |
| P40 | A/B test de principio a fin | `eventos-app` pendiente de copia | — | ficha | OK |
| P41 | Limpieza a escala con contrato de calidad | `transacciones-fraude` pendiente de copia | — | ficha | OK |
| P42 | Ingesta incremental idempotente | `f1-clasificacion` local 400×12 | `openf1`, `jolpica-f1` | ficha | OK |
| P43 | NLP clásico: de bolsa de palabras a embeddings | `resenas-texto` pendiente de copia | `huggingface-hub` | ficha | OK |
| P44 | LLM por dentro: tokenizador BPE, atención y generación | `resenas-texto` pendiente de copia | `arxiv`, `semantic-scholar` | ficha | OK |
| P45 | RAG sobre el propio temario | `documentos-corpus` pendiente de copia | `huggingface-hub` | ficha | OK |
| P46 | Orquestación de agentes con herramientas | `documentos-corpus` pendiente de copia | `openrouter`, `groq`, `google-gemini` | ficha | OK |
| P47 | Orquestación de flujos: un DAG con reintentos y auditoría | `eventos-app` pendiente de copia | — | ficha | OK |
| P48 | Análisis de imágenes: dígitos 8×8 con scikit-learn | `pixeles-digitos` pendiente de copia | — | ficha | OK |
| P49 | Análisis de una empresa y su sector, con ratios | `precios-empresa` local 4000×8 | `alpha-vantage`, `sec-edgar` | ficha | OK |
| P50 | Modelo financiero de 3 estados con escenarios | `fundamentales-empresa` local 50×16 | `sec-edgar` | ficha | OK |
| P51 | Valoración: DCF, comparables y rango objetivo | `fundamentales-empresa` local 50×16 | `sec-edgar`, `fred` | ficha | OK |
| P52 | Riesgo de crédito: ratios, scoring y probabilidad de impago | `credito-empresas` local 300×8 | `sec-edgar` | ficha | OK |
| P53 | Dashboard de cartera: asignación, riesgo y benchmark | `cartera-acciones` local 360×3 | `alpha-vantage`, `fred` | ficha | OK |
| P54 | Simulador de dados: 100.000 tiradas contra el valor esperado | datos propios (sin CSV) | — | ficha | OK |
| P55 | Kelly: qué pasa apostando 5 %, 20 % y 60 % de la banca | datos propios (sin CSV) | — | ficha | OK |
| P56 | Backtest de media móvil con costes, Sharpe y lookahead | `precios-empresa` local 4000×8 | `alpha-vantage` | ficha | OK |
| P57 | Opciones: Black-Scholes y un millón de caminos | `precios-accion` local 250×6 | — | ficha | OK |
| P58 | Ecuación de onda: la membrana de un tambor | datos propios (sin CSV) | — | ficha | OK |
| P59 | Red neuronal desde cero en NumPy, y su paisaje de pérdida | `pixeles-digitos` pendiente de copia | — | ficha | OK |
| P60 | Regresión por kernel: ancho de banda y compromiso sesgo-varianza | `ventas-mensuales` local 180×4 | — | ficha | OK |
| P61 | Datos desbalanceados: el umbral es una decisión de negocio | `transacciones-fraude` pendiente de copia | — | ficha | OK |
| P62 | Frenada de dos pilotos en la misma curva | `frenadas-f1` local 1200×8 | `openf1` | ficha | OK |
| P63 | Ventana de undercut: pérdida en boxes y degradación | `telemetria-f1` local 180×10 | `openf1`, `jolpica-f1` | ficha | OK |
| P64 | Fútbol: probabilidad de victoria y Monte Carlo del torneo | `futbol-partidos` local 380×12 | `statsbomb-open-data` | ficha | OK |

## Recuento

- **30 proyectos**: 27 con dataset y **3 sin CSV** (P54, P55, P58: dados, Kelly y ecuación de onda), que
  son exactamente los que no necesitan dataset ni API.

  | Grupo | Cuántos | Cuáles |
  | --- | ---: | --- |
  | CSV en manifiesto local | 15 | P35–P37, P42, P49–P53, P56, P57, P60, P62–P64 |
  | CSV pendiente de copia local (declarado) | 12 | P38–P41, P43–P48, P59, P61 |
  | Sin CSV: datos propios con semilla | 3 | P54, P55, P58 |
  | Con API real | 14 | P42–P46, P49–P53, P56, P62–P64 |
  | Sin API (se declara) | 16 | el resto |

- **16 datasets distintos** citados; los 27 con dataset apuntan a un id que existe en el generador del
  portal. Ningún proyecto pide un CSV que no exista.
- **14 proyectos con API**: las 22 citas de API resuelven al catálogo verificado del portal, con su
  licencia y su URL. Las claves gratuitas no se guardan en el repositorio y las fichas explican qué se
  entrega sin ellas (P43–P46).
- **0 incumplimientos de la regla** en las 30 fichas. Los 12 casos de CSV pendiente son un hueco de
  copia, no de declaración: la ficha lo dice con esas palabras y no enlaza el fichero.

## Lo que deja comprobado la puerta (y lo que no)

- **Sí comprueba, en cada pasada:** dataset declarado con filas × columnas del manifiesto; copia
  pendiente declarada cuando no hay manifiesto; `datosPropios` y semilla cuando no hay CSV; que un
  proyecto sin CSV no enlace un CSV; que un proyecto sin API lo diga; que cada API esté en el catálogo
  con su URL y su nombre; y, del lado del catálogo, que todo `datos` exista en el generador y todo
  proyecto sin CSV tenga `datosPropios`.
- **No comprueba:** que el CSV real tenga las columnas que la ficha describe (eso lo cubren
  `datasets/_verificar-fichas.ps1` y `datasets/_verificar-nuevos.ps1`), ni la licencia de cada API en
  vivo (eso es la revisión trimestral de `fuentes/REVISION-2026-11-05.md`).
- **El hueco de los 12 CSV pendientes** se cierra con la tarea 1 del backlog: integrar los 9 CSV que
  faltan y los 4 del lote en un manifiesto único de 23. Mientras tanto, las fichas son honestas: dicen
  que la copia no está.

## Cómo reproducirlo

```powershell
node tools/verificar-fichas-proyecto.mjs            # los dos lotes, 30 fichas
node tools/verificar-fichas-proyecto.mjs --lote portfolio
node tools/verificar-fichas-proyecto.mjs --sin-catalogo   # sin el portal montado
```

La matriz de esta auditoría se generó del catálogo del portal (`sitio/proyectos.js`), del generador
(`datos/generar-datasets.mjs`) y de los dos manifiestos locales; no hay ninguna fila escrita a mano.
