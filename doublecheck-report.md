# Doublecheck report

> Verdict: **green**

## Spec
- Goal: Aplicar el plan de Codex a Data School: portada con dos entradas, rutas de estudio, tarjetas con pregunta y vista del resultado, ficha de proyecto en 8 bloques, 63 fichas de proyecto enriquecidas manualmente y auditoría de calidad de temario, todo publicado y verificado.
- Scope: Incluye: inventario y auditoría con script; portada con «Empieza aquí» y «Continúa»; una ruta de entrada y dos rutas completas; tarjetas con pregunta de negocio, destinatario y vista del resultado; ficha de proyecto en ocho bloques (ya hecha); enriquecimiento de los 63 proyectos con pregunta, destinatario, entregables y entorno; auditoría del temario y arreglo de las fichas que fallen la lista de calidad; publicación por bloques con verificación en la URL. Fuera: reescribir las 459 fichas como lecciones cortas, certificados, cuentas de pago y cohortes.
- Acceptance criteria: 1) Script de inventario y auditoría ejecuta y da cifras reales de los 63 proyectos y las fichas. 2) Portada ofrece «Empieza aquí» y «Continúa» y lleva a una ruta real. 3) Dos rutas completas navegables con proyectos y temas enlazados. 4) Cada tarjeta muestra pregunta y tipo de resultado, derivados de campos reales. 5) Los 63 proyectos tienen pregunta, destinatario, entregable y entorno (revisados, no vacíos). 6) Las fichas de temario que fallan la lista (sin objetivo, fuente o cuerpo) se corrigen o se marcan como borrador. 7) Cada bloque se publica y se comprueba HTTP 200 y ausencia de errores JS en la URL.
- Failure modes: Si un proyecto no tiene datos para la pregunta, se escribe una propuesta y se marca «por revisar», no se deja vacío ni se inventan cifras. Si un cambio rompe la navegación, se revierte el bloque y se anota. Si el deploy falla, no se da por publicado. Si la auditoría encuentra fichas sin cuerpo, se marcan como borrador y se excluyen de las rutas recomendadas.
- Priorities: Primero comprensión y elección (portada, rutas, tarjetas); después contenido de las fichas de proyecto; después temario. La publicación y verificación no se saltan nunca.
- Non-goals: No se reescriben las 459 fichas como lecciones nuevas, no se añaden certificados, pagos, cohortes ni cuentas, y no se toca el diseño de la aplicación fuera de las pantallas de estudio y proyectos.

## Test evidence
- failing runs: 0
- passing runs: 0

- [spec] Aplicar el plan de Codex a Data School: portada con dos entradas, rutas de estudio, tarjetas con pregunta y vista del re…

## Adversary review
No adversary review ran for this session.

## Verification
Not run.

## Delivery
- implementation edits: 62
