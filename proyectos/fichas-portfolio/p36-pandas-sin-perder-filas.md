# P36 · Pandas: limpiar y agregar sin perder filas

| Campo | Valor |
| --- | --- |
| ID | P36 |
| Ruta | datos |
| Nivel | básico |
| Roles | científico de datos, ingeniero de datos |
| Tiempo | 7 h |
| Dataset local | `ventas-mensuales` (180 filas × 4 columnas, CC0-1.0) |
| API real | Ninguna: solo el CSV local |
| Entregable | notebook con la limpieza documentada y la tabla agregada por tienda |

## Qué demuestra

Que declaras el grano antes de tocar la tabla, y que «limpiar» no es borrar filas. Que distingues una
vista de una copia y sabes cuándo una asignación se aplicó de verdad. Que la tabla agregada cuadra con
el origen: mismo número de filas contadas y mismos totales al céntimo. Y que tratas un CSV sin nulos sin
inventarte un problema que no tiene.

## Enunciado

Carga el CSV de ventas, declara qué representa una fila, deja las columnas con su tipo y agrupa por
tienda. El resultado es una tabla con 3 filas, una por tienda, con el número de días, las unidades y los
ingresos, y una comprobación de que la suma coincide con el origen: 180 filas, 14.295 unidades y
192.292,08 €.

El detalle que decide la dificultad es que el fichero **no tiene nulos**. Un notebook que empieza con
`dropna()` no ha limpiado nada: ha aplicado una política sin mirar. La política se documenta («cero
nulos, no se borra ninguna fila») y, si se quiere demostrar que el tratamiento funciona, se usa una
**copia declarada** con un nulo inyectado, se cuenta la fila afectada y no se toca el CSV original.

La segunda trampa está en el nombre y en la rotación. El dataset se llama «ventas mensuales», pero es
una serie **diaria** con una tienda por día: agregar por mes deja junio incompleto (29 días) y comparar
dos tiendas el mismo día es imposible. La tercera es de pandas puro: una vista no es una copia, la
asignación encadenada puede no aplicarse y el `groupby` con claves nulas se come categorías si no se le
dice lo contrario.

El dato es local, sintético y CC0-1.0. No hay API: el trabajo se hace **solo con el CSV local**.

## Datos y preparación

- **Fichero:** [`ventas-mensuales.csv`](../../datasets/csv/ventas-mensuales.csv) — **180 filas** y
  **4 columnas**; sintético, determinista y CC0-1.0. Checksum y definición en
  [`datasets.json`](../../datasets/datasets.json).
- **Columnas:** `fecha` (texto ISO 8601), `tienda` (texto), `unidades` (entero) e `ingresos` (decimal,
  EUR). La fecha se convierte a tipo fecha al cargar; no se agrupa por subcadenas de texto.
- **Grano:** una fila es un día de una tienda. Hay 180 fechas únicas, 3 tiendas y 60 filas por tienda;
  la tienda rota cada tres días (`centro`, `norte`, `sur`).
- **Calendario:** 180 días consecutivos del 2026-01-01 al 2026-06-29, sin huecos. **Junio está
  incompleto** (29 días, falta el 30): un total mensual de junio no se compara con uno completo.
- **Calidad del CSV:** 0 nulos y 0 filas duplicadas; la clave natural `fecha` es única. Los recuentos
  del origen están medidos en [`VERIFICACION.md`](../../datasets/VERIFICACION.md) (10/10 perfiles).
- **Totales de referencia:** 14.295 unidades y 192.292,08 €. Por tienda: `centro` 4.892 unidades y
  65.279,56 €, `norte` 4.651 y 62.803,88 €, `sur` 4.752 y 64.208,64 €.
- **Coherencia:** `ingresos` = `unidades` × un precio implícito entre 12,03 € y 14,98 €; no hay columna
  de precio, así que el precio se calcula y la media de precios no es el precio medio ponderado.
- **Lo que no hay:** producto, categoría, precio unitario, cliente, devoluciones, costes ni objetivo.
  Tampoco hay dos tiendas en la misma fecha: la rotación impide compararlas día a día.
- **Sin API:** el catálogo declara `api: []`; la limpieza y la agregación usan **solo el CSV local**.

## Código y lecciones por paso

El proyecto completo está en
[`p36-pandas-sin-perder-filas/codigo/`](../p36-pandas-sin-perder-filas/codigo/README.md) y se descarga
entero en
[`p36-pandas-sin-perder-filas-codigo.zip`](../p36-pandas-sin-perder-filas/p36-pandas-sin-perder-filas-codigo.zip).
`python verificar.py` deja **23 comprobaciones** en verde: 180 filas sin perder ninguna, totales
14.295 / 192.292,08 €, junio incompleto y el fixture sucio con 6 rechazos motivados. La salida real está
en `resultados/ejemplo-salida.txt`.

| Paso del código | Qué hace | Lección del temario |
| --- | --- | --- |
| 1 · Cargar como texto | Lee sin que la librería adivine los tipos | [Pandas: fundamentos](../../conceptos/f03/pandas-fundamentos.md) |
| 2 · Limpiar contando | Tipos, nulos y rechazos sin perder filas | [Calidad de datos](../../conceptos/f03/calidad-de-datos.md) |
| 3 · Grano y clave | Qué es una fila y por qué `fecha` es única | [Fechas y horas](../../conceptos/f03/fechas-y-horas.md) |
| 4 · Agregar por tienda | `groupby` y precio medio ponderado | [Pandas: agrupaciones y joins](../../conceptos/f03/pandas-agrupaciones-y-joins.md) |
| 5 · Agregar por mes | Periodos y el mes que llega incompleto | [Series temporales en pandas](../../conceptos/f03/series-temporales-en-pandas.md) |
| 6 · Vista frente a copia | Asignación encadenada que no aplica | [Vistas y copias](../../conceptos/f03/vistas-y-copias.md) |
| 7 · Fixture y cuarentena | Declarar el defecto y registrar el rechazo | [Contratos de datos](../../conceptos/f04/contratos-de-datos.md) |
| 8 · Verificador | Recuentos que cuadran como contrato | [Calidad y SLAs](../../conceptos/f04/calidad-y-slas.md) |

## Roadmap de 3 fases

| Fase | Objetivo | Entregable |
| --- | --- | --- |
| 1 · Mirar | leer la tabla y declarar el grano | grano escrito y tipos de cada columna |
| 2 · Limpiar | tratar nulos y tipos sin perder filas | tabla limpia con el recuento documentado |
| 3 · Agregar | agrupar por tienda y comprobar los totales | tabla agregada que cuadra con el origen |

## Hitos

| Hito | Título | Criterio de cierre |
| --- | --- | --- |
| H1 | Declarar el grano | dice qué representa una fila y cuál es la clave |
| H2 | Tratar nulos y tipos | documenta cada nulo y no borra filas sin decirlo |
| H3 | Agregar por tienda | agrupa y presenta unidades e ingresos por tienda |
| H4 | Comprobar el recuento y los totales | el recuento de filas cuadra con el origen |

## Criterios de terminado

> **Criterio del catálogo:** «El notebook documenta el grano, deja la tabla sin nulos en las claves y el
> recuento de filas cuadra con el CSV local.»

- [ ] Declara el grano (una fila = un día de una tienda), la clave `fecha` única y los 180 registros.
- [ ] Carga con `dtype` explícito y comprueba que `fecha` es fecha y `unidades` entero; 0 conversiones
      fallidas.
- [ ] Documenta que el CSV trae 0 nulos y que la política es no borrar filas; si demuestra el
      tratamiento, usa una copia declarada con un nulo inyectado y cuenta la fila afectada.
- [ ] El recuento antes y después de la limpieza es 180 filas y 3 tiendas × 60: no se pierde ninguna.
- [ ] La tabla agregada suma 14.295 unidades y 192.292,08 €, igual que el origen; la diferencia es 0.
- [ ] La agregación mensual se presenta con la advertencia de junio incompleto (29 días).
- [ ] Distingue vista de copia con un caso ejecutado: `.copy()` donde toca y explicación de por qué una
      asignación encadenada puede no aplicarse.
- [ ] `README.md` reproduce las comprobaciones con comandos y reejecutar da los mismos totales.

## Entregables

- `notebook.ipynb` con la carga, la política de nulos, la comprobación de tipos y la agregación.
- `limpiar.py` con `cargar()`, `validar_grano()` y `agregar_por_tienda()`.
- `data/ventas-limpio.csv` (180 filas, mismos totales) y `data/ventas-fixture-nulo.csv` con la copia
  declarada que demuestra el tratamiento del nulo.
- `resultados/por-tienda.csv` con días, unidades, ingresos y precio implícito por tienda.
- `resultados/comprobaciones.csv` con los recuentos y los totales del origen frente a los de la tabla.
- `README.md` con comandos, dtypes, política de nulos y límites del calendario.

## Rúbrica

| ID | Criterio | Peso | % | Cómo se comprueba |
| --- | --- | --- | --- | --- |
| R1 | declara el grano por fila | 3 | 22 % | autoevaluado: el notebook dice qué es una fila y cuál es la clave, antes de agregar |
| R2 | trata nulos y tipos | 3 | 22 % | autoevaluado: cada columna tiene tipo declarado y la política de nulos está escrita |
| R3 | agrupa por tienda | 3 | 21 % | autoevaluado: la tabla agregada tiene 3 filas y las columnas de unidades e ingresos |
| R4 | comprueba el recuento y el total | 3 | 21 % | automático: el recuento 180 y los totales coinciden al céntimo con el origen |
| R5 | distingue vista y copia | 2 | 14 % | autoevaluado: hay un caso ejecutado de copia o vista con su explicación |

## Riesgos típicos

- **`dropna()` sin contar:** con 0 nulos no cambia nada, pero sobre la copia con un nulo borra la fila
  sin decirlo y el recuento deja de cuadrar.
- **Asignación encadenada:** `df[df.tienda == "sur"]["ingresos"] = 0` no toca el DataFrame; crees que
  limpiaste y no. Va con `.loc` o `.copy()`.
- **`groupby` que oculta categorías:** sin `dropna=False` una clave nula desaparece del resultado.
- **Precio medio mal calculado:** la media de `ingresos/unidades` no es `suma(ingresos)/suma(unidades)`;
  son dos cifras distintas y solo una es el precio medio.
- **Fecha como texto:** agrupar por los siete primeros caracteres funciona hasta que aparece otro
  formato; se convierte a fecha y se agrupa por periodo.
- **Releer y concatenar:** ejecutar dos veces la carga y unir las tablas deja 360 filas; el recuento
  delata la duplicación.
- **Comparar tiendas el mismo día:** la rotación hace que cada tienda tenga un tercio de los días;
  comparar días sueltos mezcla tienda y fecha.
- **Junio contra enero:** agregar por mes y comparar el total de junio (29 días) con el de enero (31) es
  un error de calendario, no de pandas.

## Repositorios que te sirven para esto

Consulta documentada (RAG local de Inforepositorios, 2026-11-06):
`python F:\Inforepositorios\consultar.py "limpiar y agregar tablas con pandas sin perder filas" -n 5 --json` · o `node tools/sugerir-repos.mjs P36`.

La consulta no devolvió repositorios que sirvan para este proyecto (2026-11-06). El catálogo de Inforepositorios
pesa hoy hacia herramientas de agentes e IA local, y aquí hace falta ejemplos de limpieza y agregación de tablas. Se deja la consulta para
repetirla cuando el catálogo crezca; no se rellena con ruido. El contrato del hueco está en
[`RAG-REPOSITORIOS.md`](../RAG-REPOSITORIOS.md).
## Enlaces

- [CSV `ventas-mensuales`](../../datasets/csv/ventas-mensuales.csv)
- [Ficha del dataset](../../datasets/FICHAS.md)
- [Manifiesto del dataset](../../datasets/datasets.json)
- [Verificación de los 10 datasets](../../datasets/VERIFICACION.md)
- [Código y lecciones del proyecto](../p36-pandas-sin-perder-filas/codigo/README.md) ·
  [ZIP para descargar](../p36-pandas-sin-perder-filas/p36-pandas-sin-perder-filas-codigo.zip)
- [P35 · NumPy de verdad: vectorizar un análisis](p35-numpy-de-verdad.md) — el mismo CSV, la otra mitad
  del trabajo.
