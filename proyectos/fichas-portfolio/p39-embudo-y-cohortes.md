# P39 · Analítica de producto: embudo y cohortes

| Campo | Valor |
| --- | --- |
| ID | P39 |
| Ruta | datos |
| Nivel | intermedio |
| Roles | ingeniero de datos, científico de datos |
| Tiempo | 8 h |
| Dataset local | `eventos-app` (2000 filas × 6 columnas, CC0-1.0; la copia local no está en `datasets/csv/`) |
| API real | Ninguna: solo el CSV local |
| Entregable | panel con el embudo, las cohortes y la lectura de la caída |

## Qué demuestra

Que construyes un embudo con usuarios únicos y denominadores declarados, no con filas. Que las cohortes
salen de una fecha declarada y que dices cuántas semanas hay y de qué tamaño. Que señalas el paso donde
se pierde más gente y lo interpretas sin confundir una etiqueta de evento con una baja.

## Enunciado

El CSV trae **2000 eventos** de una app sintética: **500 usuarios × 4 eventos** con fecha, tipo de
evento, canal, minutos de sesión y plan. Construye el embudo de visita a compra, las cohortes por semana
de primera actividad y una lectura de dónde se cae la gente. La conversión final tiene que cuadrar con
el recuento del CSV.

El detalle que decide el trabajo: el fichero tiene **cuatro filas por usuario, no un flujo completo**.
El embudo se cuenta con usuarios únicos —500 o el tamaño de la cohorte—, nunca con eventos: `visita`
aparece 851 veces y contar filas infla todos los pasos. Los denominadores se declaran antes de calcular:
500 usuarios en total; 238 orgánicos, 197 de pago y 65 referidos.

La segunda trampa es la cohorte. El canal lo asigna el generador al crear al usuario, no es una
intervención de producto, y la fecha de primera actividad cae entre el 2 y el 11 de enero: como mucho
dos semanas de cohorte y tamaños pequeños. La retención por semana es una foto, no una tendencia. Y
`abandono` es una etiqueta de evento, no una baja con fecha: el usuario sigue teniendo sus cuatro filas.

El dato es local, sintético y CC0-1.0; no hay usuarios reales ni producto detrás. No hay API: el trabajo
se hace **solo con el CSV local**.

## Datos y preparación

- **Fichero:** `eventos-app` — **2000 filas** y **6 columnas**; sintético, semilla fija y CC0-1.0. **La
  copia local no está en `datasets/csv/`**: no aparece en los manifiestos del workspace y esta ficha no
  enlaza el CSV. La referencia es la ficha del portal
  (`aprender/docs/fichas-proyecto/eventos-app.md`, solo lectura). Checksum declarado:
  `sha256:f926f5f961c5a338c4479bfbab9398de8986f57d77fd8becada41bee4c054460`.
- **Columnas:** `usuario_id` (texto `U0001`–`U0500`), `fecha` (ISO 8601), `evento` (texto), `canal`
  (texto), `minutos_sesion` (decimal, min) y `plan` (texto).
- **Grano:** una fila es un evento. Hay 500 usuarios y 4 filas por usuario; la clave natural
  `(usuario_id, fecha)` no se repite (0 pares duplicados) y cada usuario tiene sus cuatro eventos en
  días distintos.
- **Calendario:** fechas del 2026-01-02 al 2026-02-02 (32 días distintos). El primer evento de cada
  usuario cae entre el 2 y el 11 de enero: las cohortes por primera actividad caben en dos semanas.
- **Eventos:** `visita` 851, `registro` 462, `abandono` 322, `activacion` 291 y `compra` 74. Cada
  usuario tiene como máximo un `registro`, una `activacion` y una `compra`; `visita` y `abandono` pueden
  repetirse.
- **Cohortes (canal):** 238 orgánicos, 197 de pago y 65 referidos. El generador fija la probabilidad de
  cada paso: orgánico convierte mucho más que pago.
- **Embudo por cohorte medido:** orgánico 238 → 220 registro → 156 activación → 53 compra (**22,3 %**);
  pago 197 → 179 → 90 → 9 (**4,6 %**); referido 65 → 63 → 45 → 12 (**18,5 %**). El paso que más gente
  pierde es activación en las tres cohortes.
- **Plan:** atributo del usuario, `gratis` o `pro`; en el fichero hay 148 `pro` de 500 usuarios
  (29,6 %). No
  es una variante de test: se asigna al crear el usuario, no al azar entre eventos.
- **Lo que no hay:** identificador de sesión, campaña, dispositivo, importe de compra, fecha de baja
  real ni asignación aleatoria de una intervención. No es un log completo: son cuatro filas por usuario.
- **Sin API:** el catálogo declara `api: []`; el embudo, las cohortes y el panel usan **solo el CSV
  local**.

## Código y lecciones por paso

Código ejecutable: [`codigo/README.md`](../p39-embudo-y-cohortes/codigo/README.md) y
[`p39-embudo-y-cohortes-codigo.zip`](../p39-embudo-y-cohortes/p39-embudo-y-cohortes-codigo.zip).
`python codigo/verificar.py` termina en `RESULTADO: VERDE` con 26 comprobaciones, sin red.

| Paso del código | Qué se aprende | Lección del temario |
| --- | --- | --- |
| 1 · Declarar el grano | Qué es una fila y qué identifica al usuario | [`Calidad de datos`](../../conceptos/f03/calidad-de-datos.md) |
| 2 · Tabla de usuarios | Una fila por usuario, sin duplicar al unir | [`Agrupaciones y joins`](../../conceptos/f03/pandas-agrupaciones-y-joins.md) |
| 3 · Embudo con denominador | Métrica con usuarios únicos y tasa declarada | [`Métricas de producto`](../../conceptos/f12/metricas-de-producto.md) |
| 4 · Cohortes de semana | Agrupar por fecha de primera actividad con su n | [`Métricas de producto`](../../conceptos/f12/metricas-de-producto.md) |
| 5 · Lectura y panel | Decir dónde se cae sin confundir etiqueta con baja | [`Visualización honesta`](../../conceptos/f12/visualizacion-honesta.md) |

## Roadmap de 3 fases

| Fase | Objetivo | Entregable |
| --- | --- | --- |
| 1 · Eventos | declarar el grano del evento y ordenarlo | tabla de eventos limpia y ordenada |
| 2 · Embudo | contar usuarios por paso sin dobles cuentas | embudo por pasos con su tasa |
| 3 · Cohortes | agrupar por semana de registro y leer la retención | tabla de cohortes y lectura de la caída |

## Hitos

| Hito | Título | Criterio de cierre |
| --- | --- | --- |
| H1 | Declarar el grano del evento | dice qué es una fila y qué identifica al usuario |
| H2 | Construir el embudo | cuenta usuarios únicos por paso y su tasa |
| H3 | Construir las cohortes | agrupa por semana de registro y muestra la retención |
| H4 | Leer la caída | señala el paso donde se pierde más gente y lo interpreta |

## Criterios de terminado

> **Criterio del catálogo:** «El panel muestra el embudo por pasos y las cohortes por semana, y la tasa
> de conversión cuadra con el recuento del CSV local.»

- [ ] `verificar.py` comprueba 2000 filas, 6 columnas, 500 usuarios, 4 eventos por usuario, clave
      `(usuario_id, fecha)` única y las categorías de evento y canal; devuelve 0 solo si todo cuadra.
- [ ] La tabla de usuarios tiene 500 filas, una por usuario, con canal, plan, fecha de primera actividad
      y los pasos que completó.
- [ ] El embudo se calcula con usuarios únicos y denominador declarado; los totales por cohorte
      (238, 197 y 65) y la conversión (53, 9 y 12) coinciden con la tabla de usuarios.
- [ ] Las cohortes se agrupan por semana de una fecha declarada, con el número de cohortes y su n; se
      dice que son dos semanas como mucho y que la foto no es tendencia.
- [ ] El panel distingue eventos de usuarios: `visita` 851 no se presenta como 851 usuarios.
- [ ] La lectura de la caída señala activación como el paso que más pierde en las tres cohortes y lo
      interpreta sin llamarlo «baja».
- [ ] `README.md` reproduce el embudo y las cohortes con comandos y reejecutar da los mismos números.

## Entregables

- `cargar.py` y `embudo.py` con la validación, la tabla de usuarios y el cálculo por pasos.
- `panel/` o `notebook.ipynb` con el embudo, las cohortes y la lectura de la caída.
- `data/usuarios.csv` (500 filas con sus pasos) y `data/eventos-limpio.csv`.
- `resultados/embudo.csv` (paso, usuarios, tasa) y `resultados/cohortes.csv` (semana, n, retención).
- `README.md` con comandos, denominadores, calendario y límites de la cohorte.

## Rúbrica

| ID | Criterio | Peso | % | Cómo se comprueba |
| --- | --- | --- | --- | --- |
| R1 | construye el embudo paso a paso | 3 | 25 % | autoevaluado: hay una tabla de pasos con usuarios únicos y la tasa de cada salto |
| R2 | agrupa por cohorte de semana | 3 | 25 % | autoevaluado: las cohortes salen de la fecha de primera actividad declarada, con su n |
| R3 | calcula la tasa de conversión | 3 | 25 % | autoevaluado: la conversión final aparece por cohorte y con el denominador escrito |
| R4 | cuadra los totales con el origen | 3 | 25 % | automático: 2000 filas, 500 usuarios y las conversiones coinciden con el validador |

## Riesgos típicos

- **Contar eventos como usuarios:** `visita` aparece 851 veces; el embudo se mide con usuarios únicos
  (500 o la cohorte), no con filas.
- **Denominadores a la carta:** elegir 500 o el n de la cohorte según lo que salga mejor; se declara
  antes de calcular.
- **`abandono` como baja:** es una etiqueta de evento; el usuario conserva sus cuatro filas y no hay
  fecha de baja real.
- **Cohortes de 32 días:** pocas semanas y tamaños pequeños; presentar la retención como tendencia es
  leer de más.
- **Confundir cohorte con intervención:** el canal lo asigna el generador; el embudo orgánico–pago
  practica el método, no mide un experimento.
- **Orden inventado:** la clave es `(usuario_id, fecha)` y hay un evento por día como máximo; no se
  puede construir un orden dentro del mismo día porque no hay hora.
- **Duplicar usuarios al unir:** si se cruza la tabla de usuarios con la de eventos sin agregar antes,
  cada usuario aparece cuatro veces y el embudo se infla.
- **Panel sin lectura:** cuatro números y ninguna frase sobre dónde se cae la gente no es el entregable
  que pide el proyecto.

## Repositorios que te sirven para esto

Consulta documentada (RAG local de Inforepositorios, 2026-11-06):
`python F:\Inforepositorios\consultar.py "embudo de conversión y cohortes de producto" -n 5 --json` · o `node tools/sugerir-repos.mjs P39`.

La consulta no devolvió repositorios que sirvan para este proyecto (2026-11-06). El catálogo de Inforepositorios
pesa hoy hacia herramientas de agentes e IA local, y aquí hace falta analítica de producto con embudo y cohortes. Se deja la consulta para
repetirla cuando el catálogo crezca; no se rellena con ruido. El contrato del hueco está en
[`RAG-REPOSITORIOS.md`](../RAG-REPOSITORIOS.md).
## Enlaces

- Ficha del dataset en el portal (solo lectura): `aprender/docs/fichas-proyecto/eventos-app.md`.
- [Manifiesto de los 10 datasets](../../datasets/datasets.json) y
  [manifiesto del lote nuevo](../../datasets/datasets-nuevos-2026-11-05.json) — comprobados: ninguno
  incluye `eventos-app`, por eso el CSV no está en `datasets/csv/`.
- [P40 · A/B test de principio a fin](p40-ab-test-completo.md) — los mismos usuarios, la comparación
  entre cohortes.
- [Código ejecutable de P39](../p39-embudo-y-cohortes/codigo/README.md) y
  [ZIP descargable](../p39-embudo-y-cohortes/p39-embudo-y-cohortes-codigo.zip) — el embudo, las cohortes
  y la puerta del proyecto.
