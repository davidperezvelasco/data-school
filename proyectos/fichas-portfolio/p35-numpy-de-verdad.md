# P35 · NumPy de verdad: vectorizar un análisis

| Campo | Valor |
| --- | --- |
| ID | P35 |
| Ruta | datos |
| Nivel | básico |
| Roles | científico de datos, ingeniero de datos |
| Tiempo | 6 h |
| Dataset local | `ventas-mensuales` (180 filas × 4 columnas, CC0-1.0) |
| API real | Ninguna: solo el CSV local |
| Entregable | notebook con la versión vectorizada, la del bucle y los tiempos medidos |

## Qué demuestra

Que sabes pasar de un bucle a un array sin cambiar el resultado y lo demuestras con una comprobación, no
con una impresión. Que mides en igualdad de condiciones y que no anuncias una ventaja de velocidad que
el ruido no sostiene. Y que entiendes qué hace broadcasting: cuándo dos formas encajan sin tocar los
datos y cuándo NumPy tiene que copiar para que encajen.

## Enunciado

El CSV tiene **180 filas**: una venta por día entre el 2026-01-01 y el 2026-06-29, con la tienda
rotando entre `centro`, `norte` y `sur`. Calcula con un bucle el total de unidades, el total de ingresos
y los totales por tienda. Calcula lo mismo con arrays de NumPy y broadcasting, y demuestra que las dos
versiones dan el mismo resultado.

La dificultad no está en sumar una columna, está en medir. Con 180 filas la diferencia entre un bucle y
un array puede quedar por debajo del ruido de una sola ejecución: si mides una vez, el resultado es una
anécdota. Hay que repetir la operación muchas veces, descartar el calentamiento, quedarse con la
mediana, dar la dispersión y decir si la diferencia observada es real o no. Además, sumar en distinto
orden cambia los últimos decimales del total: la comprobación se hace en céntimos, no con igualdad
exacta entre `float`.

El broadcasting de verdad aparece al agrupar: una matriz booleana de 3 tiendas × 180 filas, construida
comparando el array de tiendas con la lista de tiendas en otra forma, deja una máscara con la que sumar
ingresos por tienda sin un `for`. Eso es lo que hay que enseñar; multiplicar dos arrays de la misma
longitud no demuestra nada.

El dato es local, sintético y CC0-1.0: sirve para practicar el método, no para saber cómo vende ninguna
tienda real. No hay API: el trabajo se hace **solo con el CSV local**.

## Datos y preparación

- **Fichero:** [`ventas-mensuales.csv`](../../datasets/csv/ventas-mensuales.csv) — **180 filas** y
  **4 columnas**; sintético, determinista y CC0-1.0. Checksum y definición de columnas en
  [`datasets.json`](../../datasets/datasets.json).
- **Columnas:** `fecha` (texto ISO 8601, `YYYY-MM-DD`), `tienda` (texto), `unidades` (entero) e
  `ingresos` (decimal, EUR). Se leen con esos tipos; no hay columna de precio ni de mes.
- **Grano:** una fila es un día de una tienda, no un mes. El nombre del dataset engaña: es una serie
  **diaria**. Hay 180 fechas únicas y 3 tiendas; cada tienda aparece 60 veces, siempre en rotación de
  tres días (`centro`, `norte`, `sur` y vuelta a empezar).
- **Calendario:** 180 días consecutivos del 2026-01-01 al 2026-06-29, sin huecos. **Junio está
  incompleto**: llega al día 29 y le falta el 30, así que un total «de junio» no es comparable con un
  mes entero.
- **Totales medidos:** 14.295 unidades y 192.292,08 € en todo el fichero. Por tienda: `centro` 4.892
  unidades y 65.279,56 €, `norte` 4.651 y 62.803,88 €, `sur` 4.752 y 64.208,64 €.
- **Coherencia:** `ingresos` = `unidades` × un precio implícito entre 12,03 € y 14,98 €. No hay columna
  de precio: se calcula dividiendo; el mínimo de unidades es 49, así que no hay división por cero.
- **Lo que no hay:** producto, categoría, precio unitario, cliente, devoluciones, costes ni objetivo
  mensual. Tampoco hay dos tiendas el mismo día: la rotación impide comparar tiendas fecha a fecha.
- **Sin API:** el catálogo declara `api: []`; el análisis se hace **solo con el CSV local** y ningún
  dato de fuera.

## Código y lecciones por paso

El proyecto completo está en
[`p35-numpy-de-verdad/codigo/`](../p35-numpy-de-verdad/codigo/README.md) y se descarga entero en
[`p35-numpy-de-verdad-codigo.zip`](../p35-numpy-de-verdad/p35-numpy-de-verdad-codigo.zip). El README
trae instalación, ejecución, verificación y los fallos típicos; `python verificar.py` deja el proyecto
en verde con **23 comprobaciones** y la salida real está en `resultados/ejemplo-salida.txt`. El código
no descarga nada: el CSV de 180 filas viaja en `datos-ejemplo/` con su sha256.

| Paso del código | Qué hace | Lección del temario |
| --- | --- | --- |
| 1 · Cargar y declarar el grano | Lee columnas y comprueba recuentos antes de calcular | [NumPy: fundamentos](../../conceptos/f03/numpy-fundamentos.md) |
| 2 · Calcular con un bucle | Versión de referencia sin NumPy | [Complejidad asintótica](../../conceptos/f10/complejidad-asintotica.md) |
| 3 · Vectorizar con broadcasting | Máscara (3, 180) sin recorrer filas | [NumPy: broadcasting](../../conceptos/f03/numpy-broadcasting.md) |
| 4 · Comparar al céntimo | Igualdad con tolerancia, no `==` de floats | [Precisión y error numérico](../../conceptos/f01/precision-y-error-numerico.md) |
| 5 · Medir con repeticiones | Calentamiento, mediana, dispersión y veredicto | [Rendimiento y perfilado](../../conceptos/f11/rendimiento-y-perfilado.md) |
| 6 · Explicar broadcasting | Qué formas encajan y por qué no hay copia | [Vectorización](../../conceptos/f03/vectorizacion.md) |
| 7 · Escribir resultados | Tablas que reproducen el informe | [Pandas: fundamentos](../../conceptos/f03/pandas-fundamentos.md) |
| 8 · Verificador offline | Comprobar con tolerancias y sin red | [Testing con pytest](../../conceptos/f03/testing-con-pytest.md) |

## Roadmap de 3 fases

| Fase | Objetivo | Entregable |
| --- | --- | --- |
| 1 · Cargar | leer las columnas y declarar el grano | arrays con unidades e ingresos y el grano escrito |
| 2 · Calcular | hacer el análisis con bucle y con NumPy | dos versiones que dan el mismo total |
| 3 · Medir | comparar tiempos y explicar la diferencia | notebook con la medición y su lectura |

## Hitos

| Hito | Título | Criterio de cierre |
| --- | --- | --- |
| H1 | Declarar el grano y las columnas | dice que una fila es una venta y nombra las columnas que usa |
| H2 | Calcular con un bucle | recorre las filas y obtiene el total sin usar NumPy |
| H3 | Calcular con arrays | hace la misma cuenta con broadcasting, sin bucle |
| H4 | Comparar tiempos y totales | mide las dos versiones y comprueba que el total cuadra |

## Criterios de terminado

> **Criterio del catálogo:** «El notebook compara el cálculo vectorizado con el bucle, muestra los
> tiempos y el total cuadra en las dos versiones sobre el CSV local.»

- [ ] El notebook carga 180 filas y comprueba que hay 3 tiendas con 60 filas cada una y 180 fechas
      únicas; los recuentos salen del propio fichero.
- [ ] La versión con bucle no usa NumPy para sumar: recorre filas o listas y da los tres totales.
- [ ] La versión vectorizada no tiene ningún `for` sobre filas y obtiene los totales por tienda con una
      máscara de broadcasting de forma (3, 180).
- [ ] Los dos totales coinciden al céntimo (diferencia ≤ 0,01 €) y la comparación se hace en céntimos,
      no con `==` sobre floats.
- [ ] La medición repite cada versión al menos 1.000 veces, descarta un calentamiento, da mediana y
      dispersión y usa los mismos arrays en las dos.
- [ ] El notebook dice si la diferencia de tiempo es concluyente o cae dentro del ruido; no se limita a
      mostrar dos cifras.
- [ ] Se explica con un ejemplo propio qué es broadcasting y qué formas encajan sin copiar.
- [ ] Reejecutar el notebook da los mismos totales: el cálculo no depende de aleatoriedad.

## Entregables

- `notebook.ipynb` con la carga, las dos versiones, la medición y la comprobación.
- Código reutilizable `analisis_numpy.py` con `totales_bucle()`, `totales_vectorizado()` y
  `totales_por_tienda()`.
- `resultados/totales.csv` con los totales de las dos versiones y su diferencia en céntimos.
- `resultados/tiempos.csv` con las repeticiones, la mediana y la dispersión de cada versión.
- `README.md` con comandos, versión de NumPy y el límite de la medición (180 filas no son un benchmark).

## Rúbrica

| ID | Criterio | Peso | % | Cómo se comprueba |
| --- | --- | --- | --- | --- |
| R1 | usa arrays y broadcasting | 3 | 27 % | autoevaluado: el notebook define arrays y una máscara de broadcasting, y el total por tienda sale de ella |
| R2 | compara vectorizado frente a bucle | 3 | 27 % | autoevaluado: hay dos funciones separadas y una tabla que enfrenta sus resultados |
| R3 | mide el tiempo de las dos versiones | 2 | 18 % | autoevaluado: la medición repite, calienta y presenta mediana y dispersión, no una sola cifra |
| R4 | comprueba que el total cuadra | 3 | 28 % | automático: la diferencia entre las dos versiones es 0 al céntimo y el validador la recalcula |

## Riesgos típicos

- **Medir una sola vez:** el cronómetro de una ejecución mide el ruido de la máquina, no el código. Va
  con repeticiones, calentamiento y mediana.
- **Medir versiones con datos distintos:** cargar el bucle sobre una lista y el array sobre otra lectura
  del CSV invalida la comparación; los dos usan los mismos valores.
- **Comparar floats con `==`:** el orden de la suma cambia los últimos decimales; la igualdad se exige
  en céntimos.
- **Anunciar una ventaja que no existe:** con 180 filas la diferencia puede ser de microsegundos; decir
  «mil veces más rápido» sin decirlo es vender humo.
- **Broadcasting mal construido:** una máscara de forma (180, 3) contra (3, 180) suma otra cosa o falla;
  hay que comprobar la forma antes de usarla.
- **Leer la columna como texto:** si `unidades` e `ingresos` entran como `object`, la suma concatena o
  va lenta y los totales no cuadran.
- **Confundir vectorizar con usar pandas:** el ejercicio es con arrays; `pandas.sum()` es vectorizado,
  pero no enseña la diferencia que se pide.
- **Creerse el nombre «mensuales»:** agregar por mes y comparar junio (29 días) con enero (31) es un
  error de calendario, no de código.

## Repositorios que te sirven para esto

Consulta documentada (RAG local de Inforepositorios, 2026-11-06):
`python F:\Inforepositorios\consultar.py "vectorizar operaciones con NumPy y medir tiempos frente al bucle" -n 5 --json` · o `node tools/sugerir-repos.mjs P35`.

La consulta no devolvió repositorios que sirvan para este proyecto (2026-11-06). El catálogo de Inforepositorios
pesa hoy hacia herramientas de agentes e IA local, y aquí hace falta una librería de álgebra vectorial y medición de tiempos. Se deja la consulta para
repetirla cuando el catálogo crezca; no se rellena con ruido. El contrato del hueco está en
[`RAG-REPOSITORIOS.md`](../RAG-REPOSITORIOS.md).
## Enlaces

- [CSV `ventas-mensuales`](../../datasets/csv/ventas-mensuales.csv)
- [Ficha del dataset](../../datasets/FICHAS.md)
- [Manifiesto del dataset](../../datasets/datasets.json)
- [P36 · Pandas: limpiar y agregar sin perder filas](p36-pandas-sin-perder-filas.md) — el mismo CSV, la
  otra mitad del trabajo.
