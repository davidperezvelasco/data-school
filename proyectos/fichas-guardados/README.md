# Fichas del lote de guardados · 6 proyectos nacidos de los 325 guardados

**Qué es esta carpeta.** Las fichas de los **proyectos nuevos** que salen de los 325 guardados que David
capturó el **2026-11-06** (Instagram 21, TikTok 294, YouTube 10): homelab con Docker, lakehouse local,
GitHub como fuente de datos, auditoría de seguridad y modelos locales. La clasificación completa de los
325 —qué es proyecto, concepto, dataset, API, herramienta, idea suelta o ruido— está en
[`../../INFORMES/guardados-clasificacion-2026-11-06.md`](../../INFORMES/guardados-clasificacion-2026-11-06.md)
y en [`../guardados-clasificacion.json`](../guardados-clasificacion.json).

**Qué son.** **Enunciados verificables con lección ejecutable y con código**: además de la ficha, cada
proyecto tiene su carpeta `proyectos/<slug>/codigo/` con el proyecto entero, datos de ejemplo para que
funcione sin descargar nada, `verificar.py` y su ZIP descargable al lado. La ficha lleva dos secciones
que lo unen: **«Cómo se hace, paso a paso»** (comandos, salida esperada y fallo típico de cada paso) y
**«Código y lecciones por paso»** (enlaces al código, al ZIP y a la lección del temario de cada paso).
El contrato está en [`../COMO-DAR-CODIGO.md`](../COMO-DAR-CODIGO.md) y la puerta en
`node tools/verificar-codigo-proyectos.mjs --ejecutar`.

**Ids nuevos.** Son **P66–P70** (lote de guardados) y **P74** (brief I-04 convertido en ficha el
2026-12-16), propuestos para el catálogo vivo. El lote se escribió primero como
P65–P69, pero el 2026-11-06 el portal registró **su propio P65** («Detectar regresiones antes de publicar
un modelo», commit `ee3a198`), así que se renumeró para no pisarlo; su ficha queda pendiente en el
backlog. La puerta de este repositorio valida estos ids por su propio formato y, cuando el portal los
registre, comprobará además que los campos de la ficha son literales del catálogo. No se reutiliza ningún
id.

## Índice

Roles: **DE** = ingeniero de datos · **IA** = ingeniero de IA · **CD** = científico de datos.

| Ficha | Proyecto | Nivel | Roles | Horas | Datos | API real |
| --- | --- | --- | --- | ---: | --- | --- |
| [P66](p66-homelab-docker.md) | Homelab con Docker: tres servicios, volúmenes, proxy y copias que se restauran | intermedio | DE, IA | 10 | datos propios (compose, registros y copias) | — |
| [P67](p67-lakehouse-duckdb.md) | Lakehouse local: bronze, silver y gold con DuckDB | avanzado | DE, CD | 10 | `ventas-mensuales` y `sensores-planta` | — |
| [P68](p68-github-fuente-de-datos.md) | GitHub como fuente de datos: ingesta con rate limit, caché y curaduría | intermedio | DE, CD | 8 | datos propios (snapshot y caché) | `github-api` |
| [P69](p69-auditoria-seguridad.md) | Auditoría de seguridad de tus servicios autoalojados | intermedio | DE, IA | 8 | datos propios (configuración y cabeceras) | — |
| [P70](p70-modelos-locales.md) | Modelos locales: servir un LLM y medirlo | avanzado | IA, DE | 10 | datos propios (prompts y registro de medidas) | `huggingface-hub` |
| [P74](p74-mapa-biblioteca-guardados.md) | Mapa de la biblioteca de guardados | básico | CD, DE | 6 | datos propios (biblioteca y clasificación) | — |

**Total: 52 h.** Por nivel: 1 básico, 3 intermedios y 2 avanzados. Por rol: los 6 son de ingeniero de
datos, 3 de ingeniero de IA y 3 de científico de datos. P74 convierte el brief I-04 en ficha; el brief
queda cerrado en `IDEAS-GUARDADOS.md`.

## De dónde salen

La clasificación asigna a cada guardado un bucket y un destino; solo **3 guardados** describen por sí
mismos un proyecto (i=269 y i=275 → P66; i=204 → P69), porque un vídeo suele ser una pieza, no un
proyecto. Las fichas nacen de **lo que se repite**: se agrupan las piezas de la biblioteca que apuntan al
mismo entregable y se convierten en proyecto. La correspondencia es esta:

| Ficha | Guardados de origen (índice en `guardados-clasificacion.json`) |
| --- | --- |
| P66 | i=269 (Proxmox 28 días) y i=275 (arquitectura K8s + Raspberry + VPS + NetBird), más 17 piezas de servicios autoalojados: Immich, Nginx Proxy Manager, Homarr, Frigate, Tailscale, LazyDocker, volúmenes y Kind |
| P67 | i=65 (clase de Lakehouse), más las piezas de arquitectura de datos y el concepto `lakehouse-y-table-formats` que ya estaba en el temario |
| P68 | i=42 (repositorio de leyes españolas versionado: la fuente ideal para una ingesta con historial) y el bloque de GitHub/APIs del catálogo de repositorios (i=13, i=164, i=322) |
| P69 | i=204 (auditoría de seguridad en seis fases), más las piezas de seguridad: i=38 (SSH), i=196 (directory listing), i=261 (.git expuesto), i=263 (WAF) |
| P70 | i=33 y i=137 (agentes de código gratis con Ollama), i=154 (alternativa de 6 MB), i=198 (MiniCPM5 en 2 GB), i=200 (DeepSeek por API), i=272 (modelo propio con abliteración) y i=300 (Jan en local) |

Lo que pedía datos sin licencia clara (por ejemplo, cuotas históricas de fútbol o FBref) no se convirtió
en proyecto: queda como idea suelta en la clasificación. Los 148 descartados son, sobre todo, ejercicios
de fútbol (32), herramientas de productividad y contenido sin relación con datos, IA o infraestructura.

## Formato

El mismo que los otros lotes ([plantilla](../fichas-ideas/PLANTILLA.md)) **más** la sección «Cómo se
hace, paso a paso»: 12 secciones en total. Cabecera con ID, ruta, nivel, roles, tiempo, dataset, API y
entregable. Roadmap de 3 fases, 4–6 hitos, criterios observables, rúbrica que suma 100, riesgos y la
consulta al RAG de Inforepositorios.

## Cómo se comprueba

```powershell
node tools/verificar-fichas-proyecto.mjs --lote guardados
```

Comprueba: formato y secciones, que la lección tenga al menos 5 pasos con código, «salida esperada» y
fallo típico, roadmap de 3 fases, 4–6 hitos, rúbrica de 4–6 criterios que sume 100, la regla de
dataset/API, la consulta al RAG con su necesidad literal y los enlaces. Sin `--lote` verifica los tres
lotes (30 fichas del catálogo + estas 5).

## Enlaces

- [Clasificación de los 325 guardados](../../INFORMES/guardados-clasificacion-2026-11-06.md) ·
  [JSON de la clasificación](../guardados-clasificacion.json)
- [Plantilla de ficha](../fichas-ideas/PLANTILLA.md) · [Ficha modelo P49](../fichas-ideas/p49-empresa-y-sector-con-ratios.md)
- [El RAG y sus necesidades](../RAG-REPOSITORIOS.md) · [De guardados a ideas](../GUARDADOS-A-IDEAS.md)
- [Catálogo del portal (fuente de ids y APIs)](../CATALOGO.md)
