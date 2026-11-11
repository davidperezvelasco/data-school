# P41 · Limpieza a escala con contrato de calidad

| Campo | Valor |
| --- | --- |
| ID | P41 |
| Ruta | datos |
| Nivel | intermedio |
| Roles | ingeniero de datos |
| Tiempo | 10 h |
| Dataset local | `transacciones-fraude` (3000 filas × 9 columnas, CC0-1.0; la copia local no está en `datasets/csv/`) |
| API real | Ninguna: solo el CSV local |
| Entregable | repo con el contrato de calidad, la cuarentena y el informe de recuentos |

## Qué demuestra

Que escribes un contrato de calidad columna a columna, con tipo, rango o enumeración y motivo, antes de
tocar los datos. Que rechazas lo que no cumple en vez de corregirlo a ciegas. Que cada rechazo va a
cuarentena con su regla y su valor. Y que los recuentos cuadran: válidas más rechazadas suman el total
de entrada, también en la segunda ejecución.

## Enunciado

El CSV tiene **3000 transacciones** con id, importe, hora, canal, país, dispositivo, intentos en 24 h,
antigüedad de la cuenta y etiqueta de fraude. Escribe el contrato de esquema, aplícalo, manda lo que no
cumple a una tabla de cuarentena y demuestra que no se ha perdido ninguna fila: válidas más rechazadas
igual al total de entrada.

El detalle que decide la dificultad es que **el CSV está limpio por construcción**. Un contrato que se
aplica a un fichero sin defectos no rechaza nada y no demuestra nada. Para probar que rechaza hace falta
un **fixture sucio declarado**: una copia aparte con un importe negativo, una hora fuera de rango, un
canal que no existe y un id repetido. El CSV original no se ensucia; el fixture se versiona y se usa en
la prueba.

La segunda trampa es inferir el contrato de los datos. Si el rango aceptado se calcula con el mínimo y el
máximo observados, cualquier valor futuro pasa y la regla no protege de nada. Los rangos y las
enumeraciones se declaran como reglas de negocio con su motivo, y se contrastan con lo medido: importe
5–899,95 €, hora 0–23, intentos 1–8, antigüedad 1–1180 días.

El dato es local, sintético y CC0-1.0; no hay transacciones reales. No hay API: la limpieza se hace
**solo con el CSV local**.

## Datos y preparación

- **Fichero:** `transacciones-fraude` — **3000 filas** y **9 columnas**; sintético, semilla fija y
  CC0-1.0. **La copia local no está en `datasets/csv/`**: no aparece en los manifiestos del workspace y
  esta ficha no enlaza el CSV. La referencia es la ficha del portal
  (`aprender/docs/fichas-proyecto/transacciones-fraude.md`, solo lectura). Checksum declarado:
  `sha256:830cd8b8e2abf8479702530665490dbe2821dc674403471c3b35c25ee838b2a7`.
- **Columnas:** `id` (texto `T00001`–`T03000`, única), `importe_eur` (decimal, EUR), `hora` (entero,
  0–23), `canal` (texto), `pais` (texto), `dispositivo` (texto), `intentos_24h` (entero, 1–8),
  `antiguedad_dias` (entero, 1–1180) y `fraude` (booleano 0/1).
- **Calidad del crudo:** 0 nulos, `id` única, sin filas duplicadas. Es un CSV limpio: por eso el
  contrato no puede demostrarse solo con él.
- **Rangos medidos:** importe 5–899,95 € (distribución muy sesgada a la izquierda), `hora` 0–23,
  `intentos_24h` 1–8, `antiguedad_dias` 1–1180.
- **Categorías medidas:** canal `web` 1027, `app` 1010, `tienda` 963; país `ES` 756, `FR` 807, `PT` 722,
  `MA` 715; dispositivo `movil` 1682 y `escritorio` 1318.
- **Clases:** 69 fraudes de 3000 (2,3 %). El contrato valida que `fraude` sea 0 o 1; la prevalencia no
  es una regla de rechazo, es una medida que se reporta.
- **Fixture sucio:** copia declarada de la tabla con cuatro filas inválidas (importe negativo, `hora`
  25, canal inexistente e id repetido). Se cuenta cuántas filas trae y cuántas rechaza el contrato.
- **Lo que no hay:** fecha, cliente, comercio, IP ni coste del error. Tampoco hay una fuente de verdad
  externa con la que contrastar: el contrato se apoya en reglas declaradas, no en otro fichero.
- **Sin API:** el catálogo declara `api: []`; la validación y la cuarentena usan **solo el CSV local**.

## Código y lecciones por paso

El proyecto completo está en
[`proyectos/p41-limpieza-con-contrato/codigo/`](../p41-limpieza-con-contrato/codigo/README.md):
contrato declarado, `limpiar.py`, fixture sucio, `verificar.py` offline y la salida real de la
verificación en `resultados/ejemplo-salida.txt`. Descarga directa:
[`p41-limpieza-con-contrato-codigo.zip`](../p41-limpieza-con-contrato/p41-limpieza-con-contrato-codigo.zip).
Se comprueba con `python codigo/verificar.py` (termina en `RESULTADO: VERDE`) o con
`node tools/verificar-codigo-proyectos.mjs --ejecutar`.

El código usa una **muestra de 300 filas** de las 3000 del catálogo y un fixture de 12 filas con
cuatro defectos declarados (importe −25,00, hora 25, canal `fax` e id `T00003` repetido). Sobre la
muestra limpia deja 300 válidas y 0 rechazadas; sobre el fixture, 8 válidas y 4 rechazadas
(8 + 4 = 12). El contrato y los recuentos son los mismos que se aplican al fichero completo.

| Paso del código | Qué hace | Lección del temario |
| --- | --- | --- |
| 1 · Cargar | comprueba la cabecera antes de leer filas | [Ficheros y encoding](../../conceptos/f03/ficheros-y-encoding.md) |
| 2 · Contrato | tipo, rango o enumeración y motivo por columna | [Contratos de datos](../../conceptos/f04/contratos-de-datos.md) |
| 3 · Rechazar | manda a cuarentena, no corrige a ciegas | [Registros rechazados y cuarentena](../../conceptos/f04/registros-rechazados-y-cuarentena.md) |
| 4 · Cuarentena | guarda regla, columna, valor e id | [Calidad de datos](../../conceptos/f03/calidad-de-datos.md) |
| 5 · Cuadrar | válidas más rechazadas igual al total | [Reconciliación y pruebas](../../conceptos/f04/reconciliacion-y-pruebas.md) |
| 6 · Idempotencia | reejecutar no duplica y el código de salida informa | [Scripts ejecutables y argumentos](../../conceptos/f03/scripts-ejecutables-y-argumentos.md) |

El límite se declara en el README: la muestra de 300 filas es de práctica; los rangos son reglas
de negocio escritas, no el mínimo y el máximo observados.

## Roadmap de 3 fases

| Fase | Objetivo | Entregable |
| --- | --- | --- |
| 1 · Contrato | escribir columnas, tipos, rangos y obligatorios | contrato con cada regla y su motivo |
| 2 · Limpiar | aplicar el contrato y llevar lo rechazado a cuarentena | tabla válida y tabla de cuarentena |
| 3 · Cuadrar | comprobar los recuentos y documentar | informe con válidas más rechazadas igual al total |

## Hitos

| Hito | Título | Criterio de cierre |
| --- | --- | --- |
| H1 | Escribir el contrato | cada columna tiene tipo, rango o condición y motivo |
| H2 | Aplicar el contrato | las filas que no cumplen se rechazan, no se corrigen a ciegas |
| H3 | Registrar la cuarentena | cada rechazo lleva su regla y su valor |
| H4 | Cuadrar los recuentos | válidas más rechazadas suman el total de entrada |

## Criterios de terminado

> **Criterio del catálogo:** «El contrato rechaza las filas que no cumplen, la cuarentena las cuenta y
> el recuento de válidas más rechazadas cuadra con el CSV local.»

- [ ] El contrato enumera las 9 columnas con tipo, obligatoriedad y rango o enumeración, y cada regla
      lleva su motivo escrito.
- [ ] Sobre el CSV limpio, `verificar.py` comprueba 3000 filas, 9 columnas, `id` única, rangos y
      categorías; devuelve 0 solo si todo cuadra y no rechaza ninguna fila.
- [ ] Sobre el fixture sucio declarado, el contrato rechaza las cuatro filas inválidas y ninguna más;
      el recuento del fixture está escrito.
- [ ] Cada fila rechazada aparece en cuarentena con su regla, la columna, el valor y el id; no se
      corrige ningún valor a ciegas.
- [ ] Válidas más rechazadas suman el total de entrada en los dos ficheros (3000 + 0 = 3000 en el CSV
      limpio y 3000 + 4 = 3004 en el fixture), y el recuento se lee del fichero, no de una constante.
- [ ] La segunda ejecución deja la misma tabla válida y la misma cuarentena: no se duplican filas.
- [ ] El contrato no se infiere del propio CSV: los límites de importe y hora son reglas declaradas, no
      el mínimo y el máximo observados.
- [ ] `README.md` reproduce la limpieza con comandos y explica cada regla y su motivo.

## Entregables

- `contrato.json` o `contrato.py` con las 9 columnas, sus tipos, rangos, enumeraciones y motivos.
- `limpiar.py` con `cargar()`, `aplicar_contrato()`, `separar_quarentena()` y `cuadrar()`.
- `data/transacciones-validas.csv` y `data/cuarentena.csv` con regla, columna, valor e id.
- `data/fixture-sucio.csv` con las cuatro filas inválidas declaradas y su procedencia.
- `resultados/recuentos.csv` con entrada, válidas, rechazadas y comprobación de la suma.
- `README.md` con comandos, reglas, motivos, recuentos e idempotencia.

## Rúbrica

| ID | Criterio | Peso | % | Cómo se comprueba |
| --- | --- | --- | --- | --- |
| R1 | define un contrato de esquema | 3 | 25 % | autoevaluado: las 9 columnas tienen tipo, rango o enumeración y motivo |
| R2 | rechaza y pone en cuarentena | 3 | 25 % | autoevaluado: el fixture sucio acaba en cuarentena con su regla y su valor |
| R3 | controla nulos y rangos | 3 | 25 % | autoevaluado: hay reglas de obligatoriedad y de rango, y se cuentan las violaciones |
| R4 | cuadra el recuento total | 3 | 25 % | automático: válidas más rechazadas suman la entrada en las dos ejecuciones |

## Riesgos típicos

- **Contrato inferido de los datos:** poner como límites el mínimo y el máximo observados hace que
  cualquier valor futuro pase; las reglas son de negocio y se declaran.
- **Contrato decorativo:** sin fixture sucio no se demuestra que rechaza; sobre un CSV limpio, todas las
  reglas pasan y el ejercicio no prueba nada.
- **Corregir en vez de rechazar:** recortar un importe negativo a cero o mapear un canal raro a `web`
  borra la evidencia; la fila va a cuarentena.
- **Perder filas con `dropna`:** filtrar sin contar deja un total que ya no cuadra y no se sabe qué se
  perdió.
- **Cuarentena sin motivo:** una tabla de rechazadas sin regla, columna y valor no sirve para arreglar
  la fuente.
- **Contar mal:** contar ids distintos en vez de filas, o contar la cuarentena dos veces al reejecutar,
  rompe la igualdad.
- **Reejecutar sin idempotencia:** si `limpiar.py` escribe con `append`, la segunda ejecución duplica
  las filas y el recuento se desborda.
- **Rango mal copiado:** si el contrato acepta importes de 0 a 1000 y el máximo medido es 899,95, un
  950 pasa sin ser válido; los límites van con su motivo, no con un número redondo.

## Repositorios que te sirven para esto

Consulta documentada (RAG local de Inforepositorios, 2026-11-06):
`python F:\Inforepositorios\consultar.py "contrato de calidad de datos y registros rechazados" -n 5 --json` · o `node tools/sugerir-repos.mjs P41`.

- **gap-trap** (<https://github.com/pliablepixels/gap-trap>) — convierte las reglas de un repositorio en puertas que fallan, con contratos por parte y trinquetes que solo bajan: es el patrón que pide el contrato de calidad del proyecto. Licencia MIT; límite: está pensado para código, no para tablas: no perfila columnas ni pone reglas sobre un DataFrame; el patrón se traslada a mano.

Solo se pega lo que sirve; el resto de resultados de la consulta se descartó. El contrato del hueco y cómo se rellena están en
[`RAG-REPOSITORIOS.md`](../RAG-REPOSITORIOS.md).

## Enlaces

- Ficha del dataset en el portal (solo lectura): `aprender/docs/fichas-proyecto/transacciones-fraude.md`.
- [Manifiesto de los 10 datasets](../../datasets/datasets.json) y
  [manifiesto del lote nuevo](../../datasets/datasets-nuevos-2026-11-05.json) — comprobados: ninguno
  incluye `transacciones-fraude`, por eso el CSV no está en `datasets/csv/`.
- [P38 · XGBoost con clases desequilibradas](p38-xgboost-desequilibrado.md) — el mismo CSV, la mitad de
  modelado.
- [Código del proyecto](../p41-limpieza-con-contrato/codigo/README.md) ·
  [ZIP de descarga](../p41-limpieza-con-contrato/p41-limpieza-con-contrato-codigo.zip)
