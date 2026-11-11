# Segunda pasada de los guardados: qué queda y por qué — 2026-11-06

**Qué es.** El cierre de la biblioteca de guardados de David: qué ha pasado con los **177 guardados
útiles** que salieron de la clasificación de los 325 (el resto, 148, es ruido descartado con motivo),
cuántos han encontrado destino, cuántos no, y qué falta. No se reclasifica nada: la máquina de verdad
sigue siendo [`proyectos/guardados-clasificacion.json`](../proyectos/guardados-clasificacion.json) y su
informe, [`guardados-clasificacion-2026-11-06.md`](guardados-clasificacion-2026-11-06.md).

**Punto de partida.** Primera pasada: 325 guardados clasificados en 8 buckets y 12 temas; 177 útiles y
148 descartados. Conversión (misma fecha, otra sesión): **5 proyectos nuevos P66–P70**, con ficha y
lección ejecutable en [`../proyectos/fichas-guardados/`](../proyectos/fichas-guardados/README.md), y
**3 conceptos nuevos** en el temario. Esta segunda pasada exprime **lo que aún no tenía destino**: las
fuentes de aprendizaje, las ideas sueltas, las herramientas y los candidatos de datos/API.

**Reglas que se respetan.** `guardados.json` es solo lectura; no se inventa ninguna licencia (lo no
comprobado se marca **no verificado**); no se toca el portal, ni `conceptos/`, ni `proyectos/fichas-*`,
ni `tools/`, ni git. Nada se copia de los guardados: se enlaza y se resume con palabras propias.

---

## 1. Cuenta de los 177 útiles

| Bucket | Nº | Destino que ha encontrado | Absorbidos | Sin absorber |
|---|---:|---|---:|---:|
| `proyecto` | 3 | P66 (i=269, 275) y P69 (i=204), con ficha escrita por la conversión | 3 | 0 |
| `concepto` | 36 | 31 a conceptos existentes; 2 a los nuevos `deteccion-de-texto-ia` y `protocolos-iot`; 3 siguen candidatos | 33 | 3 |
| `fuente` | 28 | 1 ya estaba en `FUENTES.md`; 20 en 17 fichas de [`DESDE-GUARDADOS`](../fuentes/DESDE-GUARDADOS-2026-11-06.md); 7 descartadas con motivo | 21 | 7 |
| `herramienta` | 85 | 18 son piezas de P66/P69/P70; 6 ya están en Inforepositorios; 61 solo de consulta | 24 | 61 |
| `idea-suelta` | 21 | 5 alimentan los 4 briefs de [`IDEAS-GUARDADOS`](../proyectos/IDEAS-GUARDADOS.md); 16 sin forma | 5 | 16 |
| `dataset` + `api` | 4 | 0: licencia y condiciones sin verificar (i=42, 200, 283, 312) | 0 | 4 |
| **Total** | **177** | | **86** | **91** |

**Cómo se lee.** El 48,6 % de lo útil (86) ya tiene destino: 36 dentro del catálogo (3 proyectos y 33
conceptos), 21 documentadas como fuentes, 24 herramientas vinculadas a un proyecto o al catálogo de
repositorios y 5 convertidas en brief. **Quedan 91 (51,4 %)** con un motivo escrito cada uno; se
desglosan en el apartado 4.

> Nota de ids: en el JSON de la primera pasada los destinos siguen diciendo **P65** (i=269, 275) y
> **P68** (i=204), los ids de aquel momento. El portal registró su propio P65 el 2026-11-06 y el lote se
> renumeró a **P66–P70** para no pisarlo (D-039). No se reescribe el JSON (no se reclasifica); la
> correspondencia es P65→P66 (homelab) y P68→P69 (auditoría de seguridad).

## 2. Qué se ha hecho con cada bloque

### 2.1 Proyectos: los 5 del lote P66–P70

La conversión ya escribió las fichas con lección ejecutable (46 h en total). Esta pasada comprueba que
los 3 guardados clasificados como proyecto caen en ellas y documenta el resto de piezas:

| Id | Proyecto | Guardados que lo sostienen | Piezas del bucket herramienta |
|---|---|---|---|
| P66 | Homelab con Docker: servicios, volúmenes, proxy y copias | i=269 (Proxmox 28 días), i=275 (arquitectura) | 11 |
| P67 | Lakehouse local: bronze, silver y gold con DuckDB | i=65, 190, 285 (conceptos de lakehouse y medallón) + CSV `ventas-mensuales` y `sensores-planta` | 0 |
| P68 | GitHub como fuente de datos | i=42 (repositorio de leyes como caso), i=57 y 85 (Spec Kit) | 0 |
| P69 | Auditoría de seguridad de servicios autoalojados | i=204 (auditoría en 6 fases) | 1 (i=38, SSH) |
| P70 | Modelos locales: servir un LLM y medirlo | i=33, 92, 187, 198, 260, 300 (piezas) | 6 |

**P66 no se duplica con el P65 del portal**: el P65 de Codex es «Detectar regresiones antes de publicar
un modelo» (`clientes-churn`); el homelab es P66. Son proyectos distintos y comparten cero datos.

### 2.2 Conceptos: de 462 a 464, sin tocar `conceptos/`

Al cerrar la primera pasada el temario tenía **462** fichas (459 + `evaluacion-de-rag`,
`benchmark-de-modelos-locales` y `rate-limit-y-cache-de-api`). En paralelo a esta segunda pasada han
entrado las **dos** que faltaban para llegar a **464**, y salen de los candidatos que dejó la primera:

| Nuevo | Fase | Lo justifican | Estado |
|---|---|---|---|
| `deteccion-de-texto-ia` | f08 | i=43 (cómo detectar texto generado) | escrito en paralelo (18:17) |
| `protocolos-iot` | f04 | i=316 (protocolos de IoT) | escrito en paralelo (18:17) |

No los he creado yo: `conceptos/` es de otra sesión y esta tarea lo tiene prohibido. Lo que hace esta
pasada es **el mapa**: qué guardado justifica cada uno, para que la ficha del concepto no se escriba de
memoria. **Quedan 3 candidatos** que no entran en las 464 y pasan al backlog de conceptos:
`exponer-un-homelab` (i=102), `dorking-y-exposicion-de-ficheros` (i=196) y `redes-privadas-y-vpn`
(i=309); los tres son del bloque homelab/seguridad, que ya tiene sitio en P66 y P69, así que no urgen.

### 2.3 Fuentes: 20 guardados → 17 candidatas

Las 28 fuentes de la clasificación se han pasado por el filtro de `FUENTES.md`: 1 ya está representada
(Coursera), 7 no identifican un recurso y se descartan con motivo, y los 20 restantes se agrupan en
**17 fichas cortas** en [`fuentes/DESDE-GUARDADOS-2026-11-06.md`](../fuentes/DESDE-GUARDADOS-2026-11-06.md).
Ninguna se da de alta: todas llevan **licencia y condiciones no verificadas** y la sección final dice
qué falta.

### 2.4 Ideas: 4 briefs

De las 21 ideas sueltas, 5 alimentan **4 briefs** en
[`proyectos/IDEAS-GUARDADOS.md`](../proyectos/IDEAS-GUARDADOS.md): auditoría de coste y latencia de un
flujo LLM, simulador de usuarios sintéticos, extractos bancarios sintéticos y mapa de la biblioteca de
guardados. Las otras 16 no dan para brief porque no describen ni un entregable ni una técnica.

### 2.5 Herramientas: 24 con destino, 61 de consulta

Las 85 herramientas se reparten así: **18 son piezas** de P66 (11), P69 (1) y P70 (6); **6 ya están en
Inforepositorios** (i=21, 44, 119, 182, 212, 252), así que solo hay que enlazarlas; y **61 quedan de
consulta**, sin alta, porque son utilidades que se usan cuando hacen falta y no piden proyecto. Por tema,
esas 61 son sobre todo `llm` (23) e `ia` (18), con `web` (9), `servidores` (4), `github` (4),
`seguridad` (2) y `otros` (1). No es un fracaso: el bucket `herramienta` no era una cola de proyectos.

### 2.6 Datos y APIs: los 4 siguen fuera

i=42 (repositorio de leyes), i=283 (FBref), i=200 (DeepSeek API) y i=312 (NVIDIA NIM) **no entran**:
una captura no es una licencia. Quedan en el backlog con lo que falta —abrir la fuente, leer sus
términos y ver si permite uso educativo— y no se usan en ningún brief.

## 3. Qué queda sin absorber y por qué (91)

| Motivo | Nº | Qué es | Por qué se queda |
|---|---:|---|---|
| Herramienta de consulta | 61 | Utilidades de IA, web, git y servidores que no son un proyecto | Se consultan cuando hagan falta; no hay entregable ni dato detrás |
| Idea suelta sin forma | 16 | Ideas de proyecto o de negocio sin pasos, sin datos y sin criterio | No se puede escribir un entregable sin inventarlo |
| Fuente descartada | 7 | Roadmaps genéricos, listas de vídeos, consejos, anécdotas | No identifican recurso con URL y licencia |
| Dato/API sin licencia | 4 | Leyes en GitHub, FBref, DeepSeek, NVIDIA NIM | Sin licencia leída no se dan de alta (regla de la casa) |
| Concepto candidato | 3 | Homelab, dorking y VPN | `conceptos/` no se toca; van al backlog de conceptos |

**Por tema**, lo que queda sin absorber es sobre todo `llm` e `ia` (herramientas y agentes de código),
`web` (frontend y diseño) y `seguridad`; y del lado de las ideas, `ia`/`llm` (5 cada uno), `quant` (2) y
`datos`/`de`/`seguridad`/`fútbol` (1 cada uno). **No queda nada de `docker`, `servidores` o `de` sin
destino**: ese material lo absorbieron P66 y P67.

## 4. Tabla de fuentes nuevas (candidatas)

Resumen; la ficha completa de cada una, con el guardado y lo que falta, está en
[`DESDE-GUARDADOS`](../fuentes/DESDE-GUARDADOS-2026-11-06.md).

| # | Fuente | Tipo | Qué aporta (breve) | Guardados | Idioma | Coste (según la captura) | Licencia |
|---|---|---|---|---|---|---|---|
| C01 | Curso de Stanford para crear modelos | curso | Entrenar modelos propios con PyTorch: tokenización, datos, inferencia | i=314 | español | gratis | **no verificado** |
| C02 | Curso en vídeo de ISL (ISLP) | curso | Curso de estadística y ML basado en ISL, con Python | i=16 | inglés | gratis | **no verificado** |
| C03 | Hugging Face Learn | curso | Cursos abiertos del Hub: LLM y agentes | i=103 | inglés | gratis | **no verificado** |
| C04 | AWS microcredenciales y ruta | certificación | Práctica de cloud con entorno real y credencial verificable | i=156, 168, 206 | español / inglés | gratis | **no verificado** |
| C05 | Certificaciones Databricks y Snowflake | certificación | Las certificaciones de datos más pedidas en ofertas | i=170 | n/c | no consta | **no verificado** |
| C06 | Claude Certification Guide | guía | Preparación de la certificación de Claude con módulos y examen | i=193 | n/c | gratis | **no verificado** |
| C07 | Siete certificaciones de IA | guía de decisión | Qué certificación de IA es gratis de verdad y qué cuesta el certificado | i=131 | n/c | mixto (5 gratis) | **no verificado** |
| C08 | Mapa de certificaciones Linux/K8s/DevOps | guía | Orden recomendado de certificaciones y su temario | i=110 | español | gratis | **no verificado** |
| C09 | Repo «Todo lo que un programador debería saber» | repo | Colección de conocimiento técnico por temas | i=58 | español | gratis | **no verificado** |
| C10 | System Design 101 | repo | Arquitectura de sistemas grandes explicada visualmente | i=100 | inglés | gratis | **no verificado** |
| C11 | 5 repos para aprender Kubernetes | repo | Proyectos reales para aprender Kubernetes en producción | i=104 | español | gratis | **no verificado** |
| C12 | Guía de entrevistas técnicas | guía | Patrones, arquitectura, clean code y preguntas típicas | i=135 | español | gratis | **no verificado** |
| C13 | Repos que «te contratan» | lista | Repositorios de 2026 para aprender y para portafolio | i=322, 13 | inglés | gratis | **no verificado** |
| C14 | *Designing Machine Learning Systems* | libro | Manual de MLOps: ciclo de vida, despliegue y monitorización | i=292 | inglés | de pago | **no verificado** |
| C15 | Vídeo DevOps y SRE | vídeo | Automatización de operaciones y fiabilidad | i=161 | español | gratis | **no verificado** |
| C16 | 14 apps Docker para tu servidor | tutorial | Catálogo de servicios autoalojados para el homelab (P66) | i=323 | español | gratis | **no verificado** |
| C17 | Curso completo de Python | curso | Fundamentos de Python en vídeo | i=324 | inglés | gratis | **no verificado** |

## 5. Tabla de proyectos candidatos (briefs)

| Id | Título | Nivel | Roles | Horas | Datos/API | Por qué vale | Guardados |
|---|---|---|---:|---:|---|---|---|
| I-01 | Auditoría de coste y latencia de un flujo LLM | intermedio | IA, DE | 10 | APIs `groq`, `openrouter`, `google-gemini` del catálogo (ToS no re-verificados) | El coste decide casi todo proyecto LLM y se mide, no se intuye; el catálogo no lo cubre | 4, 92, 137, 200, 215 |
| I-02 | Simulador de usuarios sintéticos | avanzado | IA, CD | 10 | CSV del catálogo + `groq` y `google-gemini` | Probar con personas es caro; esto lo hace reproducible y mide la varianza | 152, 279, 278 |
| I-03 | Extractos bancarios sintéticos: categorización y presupuesto | intermedio | DE, CD | 10 | datos sintéticos propios + `precios-accion` (+ `alpha-vantage` opcional) | La vía legal a finanzas personales sin Open Banking; enseña categorización y evaluación | 305, 5 |
| I-04 | Mapa de la biblioteca de guardados | básico | CD, DE | 6 | `guardados.json` (propio) + `guardados-clasificacion.json` | Primer dataset propio sucio (325 filas) para EDA, storytelling y control de calidad | 278, 288, 199 |

Ninguno duplica P66–P70, ni P11–P65 del portal, ni P35–P64; los cuatro usan datos propio o APIs con
términos declarados en el catálogo del portal y **no** tocan las fuentes sin licencia.

## 6. Validación de esta pasada

| Comprobación | Resultado |
|---|---|
| Cuentas de los 177 | 86 con destino + 91 sin absorber = **177**; 39 en catálogo + 28 fuentes + 85 herramientas + 21 ideas + 4 datos = 177 |
| Guardados citados | los 3 proyectos, 20 fuentes, 5 ideas, 18 piezas y 6 repos existen en el JSON y con el bucket correcto |
| Fuentes nuevas | 17 fichas, 20 guardados distintos, 7 descartes con motivo, 1 ya en `FUENTES.md` → 28 |
| Briefs | 4, con guardados de origen verificados y sin ids `P` inventados |
| Conceptos | 464 fichas contadas en `conceptos/` (las 2 últimas, escritas en paralelo) |
| Sin tocar | portal, `conceptos/`, `proyectos/fichas-*`, `tools/`, git: intactos |

## 7. Para la siguiente pasada (no se hace aquí)

1. **Dar de alta las fuentes C01–C17** cuando se lean sus condiciones y su licencia: son 17 altas, no
   una; prioridad C04 (AWS), C03 (Hugging Face Learn) y C14 (libro de MLOps), que cubren huecos.
2. **Convertir en ficha I-01 e I-02** si el backlog quiere más proyectos de LLM aplicado; I-03 e I-04
   son más baratos y se pueden hacer sin claves de API.
3. **Llevar los 3 conceptos candidatos** al backlog de conceptos: homelab, dorking y VPN.
4. **No tocar los 61 herramientas de consulta**: ya están documentadas en la clasificación y se
   consultan por índice cuando haga falta.
