# Plantilla de las fichas del lote de ideas

Esta plantilla manda para las 16 fichas de `proyectos/fichas-ideas/`. La puerta
[`tools/verificar-fichas-proyecto.mjs`](../../tools/verificar-fichas-proyecto.mjs) comprueba lo que aquí se
dice: si una ficha se sale del formato, la puerta falla. La ficha modelo es
[`p49-empresa-y-sector-con-ratios.md`](p49-empresa-y-sector-con-ratios.md): cópiala y cambia el
contenido.

## De dónde sale cada dato

Las fichas **no inventan** ningún campo. La verdad está en el catálogo del portal:

- **Id, título, ruta, nivel, roles, horas, entregable, dataset, API, criterio de terminado, roadmap
  (3 fases), hitos (4–6) y rúbrica (pesos)**: de `sitio/proyectos.js` del portal
  (`F:\Proyectos\ProyectoServidor\aprender`, solo lectura). El volcado de los 16 está en
  `.tmp/proyectos-49-64.json` del workspace mientras dure la sesión.
- **Filas, columnas, tipos y checksum del CSV**: del manifiesto del dataset. Usa
  `datasets/datasets.json` (los 10 de la consolidación) o `datasets/datasets-nuevos-2026-11-05.json`
  (los 4 del lote). Si el manifiesto aún no está, usa el del portal
  (`web/datos/datasets.json` o la compilación del generador) y no improvises cifras.
- **Licencia y URL de la API**: del catálogo de APIs del portal (`docs/apis-gratuitas.json` v2). El
  volcado de las que usan estas fichas está en el mismo `.tmp/proyectos-49-64.json`, campo `apis`.
- **Qué permite y qué no el CSV** (calendario, coherencia, episodios comunes, columnas que faltan):
  de la ficha del dataset del portal, `aprender/docs/fichas-proyecto/<id>.md`, y de
  `datasets/FICHAS.md` para los 10 antiguos. Son datos ya medidos: se citan, no se reinventan.
  Si algo no está comprobado, **no se afirma**.

## Estructura exacta (la comprueba la puerta)

1. Título: `# P49 · Análisis de una empresa y su sector, con ratios` — el id del catálogo, un punto
   medio `·` con espacios y el título **literal** del catálogo.
2. Tabla de cabecera, justo debajo del título, con estas filas en este orden:

   | Campo | Valor |
   | --- | --- |
   | ID | P49 |
   | Ruta | quant |
   | Nivel | intermedio |
   | Roles | científico de datos, ingeniero de datos |
   | Tiempo | 10 h |
   | Dataset local | `precios-empresa` (4000 filas × 8 columnas, CC0-1.0) |
   | API real | `alpha-vantage` (clave gratuita; uso personal y no comercial), `sec-edgar` (sin clave; datos públicos de EE. UU.) |
   | Entregable | informe con la comparación de la empresa y su sector, ratios y gráficos |

   Reglas de la cabecera:
   - `Ruta`: `datos`, `ciencia` o `quant`, tal cual.
   - `Roles`: los del catálogo en castellano y separados por coma: `científico de datos`,
     `ingeniero de datos`, `ingeniero de IA`.
   - `Tiempo`: número del catálogo + ` h` (`10 h`).
   - `Dataset local`: si el catálogo trae `datos`, pon el id entre comillas invertidas, las filas y
     columnas reales y `CC0-1.0`. Si trae `datos: null`, escribe `Datos propios: …` con el texto de
     `datosPropios` (semilla fija incluida) y di que no hay CSV.
   - `API real`: cada id entre comillas invertidas con una nota corta de clave y licencia. Si el
     catálogo trae `api: []`, escribe `Ninguna: solo el CSV local` y el criterio lo dirá.
   - `Entregable`: el texto del catálogo, literal.

3. Secciones `##`, en este orden y con estos nombres exactos:

   ```
   ## Qué demuestra
   ## Enunciado
   ## Datos y preparación
   ## Cómo se hace, paso a paso        ← obligatoria en el lote de guardados
   ## Roadmap de 3 fases
   ## Hitos
   ## Criterios de terminado
   ## Entregables
   ## Rúbrica
   ## Riesgos típicos
   ## Repositorios que te sirven para esto
   ## Enlaces
   ```

### Qué va en cada sección

- **Qué demuestra** (2–4 frases o 3 viñetas): la destreza concreta y por qué el proyecto vale como
  pieza de portfolio. Sin adjetivos de folleto.
- **Enunciado**: el trabajo pedido, en 2–3 párrafos, con el detalle que decide la dificultad. Di qué
  es local (sintético, de práctica) y qué es dato real por API.
- **Datos y preparación**: viñetas con lo medido: estructura del CSV (filas × columnas, clave natural,
  calendario, coherencia entre columnas), lo que **no** trae, y para cada API la URL y la licencia.
  Aquí van las cifras en negrita con el formato `**4000 filas**` y `**8 columnas**` (la puerta las
  compara con el manifiesto).
- **Cómo se hace, paso a paso** (lote de guardados): la lección ejecutable. Al menos **5 pasos**
  numerados (`**Paso 1 · …**` o `1.`), cada uno con **qué se hace y por qué**, el **comando o el código**
  que se ejecuta, la **salida esperada** y el **fallo típico** si lo hay. No vale describir el proyecto:
  aquí se enseña a hacerlo. Al menos dos bloques de código y comandos reales (`docker`, `python`,
  `curl`, `git`, `sql`…). La puerta exige los 5 pasos, dos bloques, «salida esperada» y un fallo típico.
- **Roadmap de 3 fases**: tabla `| Fase | Objetivo | Entregable |` con las **tres fases del catálogo**
  (misma fase, mismo objetivo y mismo entregable, literal).
- **Hitos**: tabla `| Hito | Título | Criterio de cierre |` con los 4–6 del catálogo, literales.
- **Criterios de terminado**: primero, el criterio del catálogo entre comillas, tal cual:
  `> **Criterio del catálogo:** «…»`. Después, una lista de comprobación (`- [ ]`) con 4–8 criterios
  **observables** (una comprobación, un recuento o un artefacto). Nada de «que funcione».
- **Entregables**: lista de código, datos derivados, resultados y README.
- **Rúbrica**: tabla de cinco columnas

  | ID | Criterio | Peso | % | Cómo se comprueba |
  | --- | --- | --- | --- | --- |
  | R1 | calcula retorno y volatilidad | 3 | 27 % | automático: la tabla de salida trae retorno y volatilidad por empresa |

  - Los `ID`, `Criterio` y `Peso` son los del catálogo, literales (el peso es 1–3).
  - El `%` se **calcula**: `peso / suma de pesos × 100`, redondeado, y se ajusta el mayor para que la
    columna sume exactamente 100 %. Nada de inventar repartos.
  - `Cómo se comprueba` empieza por `automático:` o `autoevaluado:` según el campo `automatico` del
    catálogo, y dice qué se mira.
- **Riesgos típicos**: 5–8 viñetas de errores reales de este proyecto (fuga de datos, métrica mal
  elegida, costes a cero, denominador que falta…), con la consecuencia.
- **Repositorios que te sirven para esto**: la consulta al RAG local de Inforepositorios. La sección
  lleva la necesidad **literal** de [`../rag-necesidades.json`](../rag-necesidades.json), la orden
  (`python F:\Inforepositorios\consultar.py "<necesidad>" -n 5 --json`, o el atajo
  `node tools/sugerir-repos.mjs <id>`), la fecha y **o** los 1–3 repositorios que sirven de verdad (con
  licencia y límite) **o** la frase «la consulta no devolvió repositorios que sirvan», explicando qué
  hace falta. Nunca se rellena con ruido. El contrato está en
  [`../RAG-REPOSITORIOS.md`](../RAG-REPOSITORIOS.md).
- **Enlaces**: viñetas con los enlaces que resuelven: el CSV en `../../datasets/csv/<id>.csv`, la ficha
  del dataset, el manifiesto y la ficha hermana. Los enlaces a ficheros del workspace son relativos a
  esta carpeta; a la documentación del portal se citan como texto (es de solo lectura y no viaja al
  repositorio).

## Reglas de escritura

- Español, frase corta, sin relleno. Nada de «en el mundo actual» ni «es importante destacar».
- Cada número que aparezca se ha medido o se ha copiado del catálogo/manifiesto. Si es un supuesto
  (coste de operación, tasa libre de riesgo, ancho de banda), se declara como supuesto.
- No hay marcadores pendientes: ni `TODO`, ni `PENDIENTE`, ni `XXX`. Si algo no se puede saber, se
  escribe qué falta y cómo se conseguiría.
- No se copia texto de terceros: ni de Instagram, ni de documentación ajena. Todo, con palabras
  propias.
- Los enlaces relativos se escriben con ruta desde `proyectos/fichas-ideas/`.
- La ficha es un **enunciado verificable**, no una implementación: no prometas resultados ni
  rentabilidades.
