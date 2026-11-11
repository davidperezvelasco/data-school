# De 325 guardados a proyectos y concepts (2026-11-06)

**Qué es.** La conversión completa de la biblioteca de guardados de David —Instagram, TikTok y YouTube—
en material del catálogo: clasificación de los 325, selección de lo que se repite, **5 proyectos nuevos**
con lección ejecutable, **3 conceptos nuevos** y la decisión razonada sobre datasets y APIs.

**Fuente (solo lectura).** `F:\Inforepositorios\datos\guardados\guardados.json` (325 registros),
`GUARDADOS-2026-11-06.md` y `resumen.json`. Nada se copia de los guardados: se enlazan y se resumen con
palabras propias.

## 1. Los 325, clasificados

[`guardados-clasificacion.json`](../proyectos/guardados-clasificacion.json) tiene un registro por
guardado con `i` (0–324), plataforma, título, URL, **bucket**, **tema** y **destino**; el informe con el
detalle es [`guardados-clasificacion-2026-11-06.md`](guardados-clasificacion-2026-11-06.md).

| Bucket | Nº | Qué es |
| --- | ---: | --- |
| `no-aplica` | 148 | Ejercicios de fútbol (32), dropshipping, apps, música, coches, series, turismo: no es material de datos |
| `herramienta` | 85 | Software que se instala (Docker, agentes de código, utilidades, servicios autoalojados) |
| `concepto` | 36 | Técnica explicada; la mayoría ya estaba cubierta por el temario (459 conceptos) |
| `fuente` | 28 | Cursos, certificaciones, guías y roadmaps |
| `idea-suelta` | 21 | Inspiración sin forma de proyecto ni técnica concreta |
| `proyecto` | 3 | i=204 (auditoría de seguridad), i=269 y i=275 (homelab) |
| `api` | 2 | DeepSeek API (i=200), NVIDIA NIM (i=312) |
| `dataset` | 2 | Repositorio de leyes españolas (i=42), FBref (i=283) |

**Temas más repetidos:** `llm` 47 · `ia` 39 · `servidores` 22 · `web` 22 · `de` 19 · `datos` 15 ·
`seguridad` 9 · `docker` 8 · `github` 8 · `quant` 5 · `futbol` 34 (casi todo entrenamiento). Ese orden es
el que manda en la prioridad: la biblioteca habla sobre todo de LLMs, IA y servidores autoalojados.

Comprobado con script: 325 registros, `i` 0–324 sin huecos, buckets y temas en las listas permitidas,
destinos de concepto existentes y recuentos del informe iguales a los del JSON.

## 2. Cinco proyectos nuevos (P66–P70)

Salen de **lo que se repite** y se puede hacer con datos o APIs que ya tenemos. No son ecos de un vídeo:
cada uno cruza varias piezas de la biblioteca.

| Id | Proyecto | Ruta | Nivel | Roles | Horas | Datos / API | Lección |
| --- | --- | --- | --- | --- | ---: | --- | --- |
| P66 | Homelab con Docker: servicios, volúmenes, proxy y copias restauradas | datos | intermedio | DE, IA | 10 | propios | 7 pasos, 7 bloques |
| P67 | Lakehouse local: bronze, silver y gold con DuckDB | datos | avanzado | DE, CD | 10 | `ventas-mensuales`, `sensores-planta` | 7 pasos, 9 bloques |
| P68 | GitHub como fuente de datos: rate limit, caché y curaduría | datos | intermedio | DE, CD | 8 | propios + `github-api` | 8 pasos, 9 bloques |
| P69 | Auditoría de seguridad de servicios autoalojados | datos | intermedio | DE, IA | 8 | propios | 7 pasos, 7 bloques |
| P70 | Modelos locales: servir un LLM y medirlo | ciencia | avanzado | IA, DE | 10 | propios + `huggingface-hub` | 7 pasos, 6 bloques |

**46 horas**, 3 intermedios y 2 avanzados. Índice del lote:
[`proyectos/fichas-guardados/`](../proyectos/fichas-guardados/README.md).

**La lección es el producto.** Cada ficha lleva la sección «Cómo se hace, paso a paso»: entre 6 y 9
bloques de código, cada paso con su comando, su **salida esperada** y su **fallo típico**. No es una
descripción del proyecto: es el procedimiento. Ejemplos medidos por los propios autores al escribirla:

- **P67**: el SQL de las tres capas se ejecutó con DuckDB 1.5.6 sobre los dos CSV —bronze 180/240 filas,
  silver 180/240, gold 3/6/3, sumas 14.295 unidades y 192.292,08 €, `EXPLAIN ANALYZE` 0,0285 s—.
- **P68**: contra la API real de GitHub —`X-RateLimit-Limit: 60`, `Link` hasta la página 32 en `apache`,
  y un `304` con `If-None-Match` que baja la cuota de 57 a 56 (se explica: el 304 ahorra cuerpo, no
  cuota)—.

Los ids **P66–P70 son propuestos**: el catálogo vivo llegó a P64 y el portal registró su **P65**
(«Detectar regresiones antes de publicar un modelo», commit `ee3a198`) el mismo 2026-11-06. Por eso este
lote se escribió como P65–P69 y se **renumeró a P66–P70** para no pisar el id del portal; su ficha queda
en el backlog. La puerta de aquí valida los ids propuestos por su propio formato y, cuando se registren
en el catálogo, exigirá además la literalidad (D-039).

## 3. Tres conceptos nuevos en el temario

Se buscaron primero en los 459 existentes: `docker-para-datos`, `contenedores`, `bases-de-datos-vectoriales`,
`chunking-y-embeddings`, `rag-arquitectura`, `calibracion`, `lakehouse-y-table-formats`,
`secretos-y-configuracion`, `seguridad-owasp`, `idempotencia-en-apis`, `motores-de-inferencia-para-llms`,
`evaluacion-de-llms`… La mayoría de los 36 guardados-conepto ya estaban cubiertos: no se duplican.

| Concepto | Fase | Qué añade | Código |
| --- | --- | --- | --- |
| `evaluacion-de-rag` | f08 | Cómo se evalúa un RAG: acierto de recuperación (precision@k, recall@k, MRR) y de generación (fidelidad a la fuente), con límites | Juguete de documentos y ranking con numpy |
| `benchmark-de-modelos-locales` | f08 | Medir un modelo servido en local: TTFT, tokens/s, memoria, percentiles y bootstrap; comparar sin mezclar hardware | Muestras sintéticas de latencia con numpy |
| `rate-limit-y-cache-de-api` | f03 | Respetar un límite y cachear: token bucket, backoff con jitter, ETag/If-None-Match y TTL | Simulación de peticiones evitadas y esperas |

Cada uno con su frontmatter y su bloque `python verificable` ejecutado; la evidencia queda en
`conceptos/verificacion/` (script y salida). Índices de lectura actualizados (459 → 462).

## 4. Datasets y APIs: no entra lo que no tiene licencia

Los cuatro candidatos que aparecen en los guardados **no se dan de alta** (D-040). Una captura no es una
fuente de licencia:

| Candidato | Qué es | Por qué no entra |
| --- | --- | --- |
| i=42 · repositorio de leyes españolas en GitHub | Cada ley en Markdown, cada reforma un commit; ideal para una ingesta con historial | La captura no da el repositorio ni su licencia; hay que abrirlo y leerla |
| i=283 · FBref | Datos de fútbol exportables a Excel | No se ha leído su licencia; el uso de datos deportivos suele tener condiciones |
| i=200 · DeepSeek API | API de pago con precios publicados | Falta leer los términos del servicio; mientras tanto no se cita en proyectos |
| i=312 · NVIDIA NIM | Claves de API gratuitas para modelos | Falta comprobar términos y límites |

Las fichas nuevas usan solo APIs que ya estaban en el catálogo del portal (`github-api` y
`huggingface-hub`) o datos propios. Los cuatro candidatos quedan en el backlog con su índice y qué falta
por comprobar.

## 5. Lo que se descarta y por qué

148 guardados no entran (45,5 %). El grueso son **ejercicios de fútbol** (32: rondos, passing drills,
pliometría), **dropshipping y ecommerce**, aplicaciones y utilidades sin técnica de datos, música, coches,
series, turismo y un par de cuentas de contenido sin relación. Se descartan con motivo en la tabla del
informe de clasificación; descartar el ruido es parte del trabajo, no un fracaso. Otros 85 son
**herramientas** que no piden proyecto (se consultan cuando hagan falta) y 28 son **fuentes** de
aprendizaje que ya tienen su sitio en el catálogo de fuentes.

## 6. Puertas

| Puerta | Resultado |
| --- | --- |
| Fichas de los tres lotes | `node tools/verificar-fichas-proyecto.mjs` → **verde**, 35/35 fichas (30 del catálogo + 5 nuevas) |
| Lote de guardados | `--lote guardados` → **485 comprobaciones**, 5/5, incluye la lección ejecutable |
| Conceptos | `tools/verificar-conceptos.ps1` → 3 ejecutados, 0 fallos; evidencia guardada |
| Pruebas | `npm test` → 8/8 |
| Enlaces | `npm run check:links` → 82, 0 caídos |

Sin commit ni setup: los hace David. El portal y el catálogo de Inforepositorios se han leído en solo
lectura.
