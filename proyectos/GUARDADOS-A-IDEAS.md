# De guardados de Instagram, TikTok y YouTube a ideas y concepts

**Qué es este documento.** El puente entre la biblioteca de guardados de David —en
`F:\Inforepositorios\datos\guardados\`, hoy **a 0**— y esta carpeta: cómo se convierten los guardados en
**ideas de proyectos** (con su ficha) y en **concepts** (con su código ejecutado), sin inventar y sin
duplicar.

## Estado (2026-11-06, actualizado)

**Los guardados ya están capturados**: 325 elementos en `F:\Inforepositorios\datos\guardados\`
(`guardados.json` con los datos completos, `GUARDADOS-2026-11-06.md` legible y `resumen.json` con los
recuentos): Instagram 21, TikTok 294, YouTube 10; 13 con enlaces a GitHub, 6 de ellos ya en el catálogo
de Inforepositorios. El trabajo de esta fecha:

- **Clasificación completa** en [`../INFORMES/guardados-clasificacion-2026-11-06.md`](../INFORMES/guardados-clasificacion-2026-11-06.md)
  y [`guardados-clasificacion.json`](guardados-clasificacion.json): bucket (proyecto, concepto, dataset,
  API, herramienta, fuente, idea suelta, no aplica), tema y destino de cada uno.
- **5 proyectos nuevos** en [`fichas-guardados/`](fichas-guardados/README.md): P66 homelab con Docker,
  P67 lakehouse con DuckDB, P68 GitHub como fuente, P69 auditoría de seguridad y P70 modelos locales.
  Llevan la sección «Cómo se hace, paso a paso», que es la lección ejecutable.
- **3 conceptos nuevos** en `conceptos/`: evaluación de RAG, benchmark de modelos locales y rate limit
  con caché de API.
- **Datasets y APIs**: los que aparecían en los guardados no tienen licencia clara para alojar (cuotas de
  fútbol, FBref), así que se enlazan como ideas y no entran al catálogo; las APIs nuevas se contrastan
  con el catálogo del portal (`github-api` y `huggingface-hub` ya están).

Cuando lleguen más exportaciones, el proceso es el mismo y el lector resume la biblioteca:

```powershell
node tools/leer-guardados.mjs            # resumen legible
node tools/leer-guardados.mjs --json     # salida máquina
python F:\Inforepositorios\consultar.py "tema" -n 5 --json --tipo guardado
```

## De guardado a idea de proyecto

1. **Agrupar por necesidad, no por vídeo.** Un guardado suele ser una técnica suelta; una idea de
   proyecto es un entregable con criterio de terminado. Se agrupan 2–5 guardados que apunten al mismo
   resultado (por ejemplo, «valorar una empresa con datos públicos») y se descartan los que solo son
   titulares sin técnica.
2. **Comprobar si el proyecto ya existe.** Los ids P35–P64 son del catálogo vivo del portal; una idea
   nueva se propone con la ficha de [`fichas-ideas/PLANTILLA.md`](fichas-ideas/PLANTILLA.md) y un id
   **nuevo** acordado con el catálogo, no se reutiliza uno.
3. **Resolver los datos antes de escribir la ficha.** Dataset local del catálogo (23) o API real con
   licencia. Un guardado que no permite conseguir los datos se descarta y se dice por qué. La regla es
   la misma de siempre: sin datos accesibles y licencia clara no hay proyecto.
4. **Escribir la ficha completa** con el formato de la casa: nivel, roles, horas, entregable, roadmap de
   3 fases, dataset/API, rúbrica, riesgos y la consulta al RAG.
5. **Pasar la puerta:** `node tools/verificar-fichas-proyecto.mjs`.

## De guardado a concept

Un **concepto** es una pieza atómica con definición, código ejecutado y figura opcional, no un proyecto.
El temario vive en `conceptos/` (13 fases, 459 conceptos). Para convertir un guardado en concepto:

1. **Buscar antes de crear:** ¿el concepto ya existe? El índice está en `conceptos/INDICE.md`; el RAG
   también indexa el temario (consulta con `--tipo` y el nombre de la técnica).
2. **Fijar la técnica, no la anécdota.** «Cómo se calcula el drawdown sobre la riqueza» es un concepto;
   «el vídeo que vi sobre trading» no lo es.
3. **Escribir el concepto con código ejecutable** y su salida guardada, como los 459 existentes
   (`conceptos/fXX/<id>.md` + `conceptos/verificacion/`). Sin código ejecutado no entra.
4. **Declarar la fuente real del guardado** (URL, autor, fecha) como referencia enlazada, nunca copiando
   su contenido.
5. **Encajarlo en una fase** (`f00`–`f12`) y actualizar los índices (`conceptos/INDICE.md`,
   `conceptos/INDICE-LECTURA.md`).

## Reglas que no se saltan

- **Solo enlace, no copia:** del guardado se toma la idea y la referencia; el texto, el vídeo o el audio
  no se copian.
- **Sin datos, no hay ficha:** si la idea no se puede hacer con un dataset del catálogo o una API con
  licencia, se descarta con motivo.
- **No se duplica:** antes de proponer un proyecto o un concepto, se comprueba el catálogo (54
  proyectos) y el temario (459 conceptos).
- **Todo verificado:** la ficha pasa la puerta y el concepto tiene código ejecutado y salida.

## Reparto de trabajo cuando lleguen

1. Importar las exportaciones en Inforepositorios (David).
2. `node tools/leer-guardados.mjs --json` → inventario por plataforma y colección.
3. Consultar el RAG por los temas dominantes (`--tipo guardado`) y agrupar.
4. Escribir las fichas nuevas en `proyectos/fichas-ideas/` (o en un lote con nombre propio) y los
   conceptos nuevos en `conceptos/`.
5. Pasar las puertas: `verificar-fichas-proyecto`, `verificar-rutas-ml`, `npm test` y enlaces.
