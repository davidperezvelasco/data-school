# Marco común de las maquetas (M-07, M-15, M-16)

Las doce maquetas comparten cabecera, navegación, migas, barra móvil y pie. Se aplican con
`herramientas/marco/aplicar-marco.cjs` (idempotente: se puede ejecutar varias veces) y se miden y
capturan con `herramientas/marco/capturar-todas.cjs`.

Las vistas de continuidad (01, 02, 05 y 06) comparten además una **secuencia única por id y un perfil
de revisión coherente** (M-10): ver [PERFIL-COMUN.md](PERFIL-COMUN.md).

## Marco

- Cabecera de 60 px; la marca «Data School» está en la misma posición (x = 104 a 1280 px) en las doce.
- Navegación: **Temario · Proyectos · Rutas · Progreso**, con la activa subrayada y `aria-current="page"`.
  Casos, Datos para practicar y Buscar no son pestañas: en esas pantallas las cuatro quedan sin selección
  y la lupa marca Buscar. Temario está activa en 03, 06 y 07; Proyectos, en 04 y 11.
- Migas «Inicio ›». Barra móvil con los mismos cuatro destinos, de al menos 44 × 44 px.
- Pie con enlaces secundarios: Casos, Datos para practicar y Cómo se verifica.

## Tema (M-16)

Un único script inline resuelve el tema **efectivo**: preferencia guardada en la clave `ds-tema` (con
`try/catch` por si el almacenamiento está bloqueado) y, si no hay, `prefers-color-scheme`. El icono y el
nombre accesible del botón reflejan el tema efectivo; al pulsar se invierte y se guarda; `color-scheme`
se aplica a los controles nativos. Comprobado en las doce: con sistema oscuro y sin clave, la primera
pulsación pasa a claro, también con almacenamiento bloqueado.

## Destinos (M-07)

Cada enlace del marco apunta a la maqueta que representa el destino y conserva el destino de producto
en `data-ruta`. Tabla generada de los enlaces reales:

| Destino de producto (`data-ruta`) | Maqueta que lo representa | Aparece en |
|---|---|---|
| `#/` | `01-portada.html` | 01, 02, 03, 04, 05, 06, 07, 08, 09, 10, 11, 12 |
| `#/?seccion=como-se-verifica` | `01-portada.html` | 01, 02, 03, 04, 05, 06, 07, 08, 09, 10, 11, 12 |
| `#/buscar` | `10-buscar.html` | 01, 02, 03, 04, 05, 06, 07, 08, 09, 10, 11, 12 |
| `#/c/como-estudiar` | `03-leccion.html` | 01, 02 |
| `#/c/eda-pasos` | `03-leccion.html` | 04 |
| `#/c/ficheros-y-encoding` | `03-leccion.html` | 03 |
| `#/c/frecuencia-y-agregacion-temporal` | `03-leccion.html` | 04 |
| `#/c/sql-agregaciones-y-group-by` | `03-leccion.html` | 01, 03 |
| `#/c/sql-joins` | `03-leccion.html` | 03 |
| `#/c/sql-ventanas` | `03-leccion.html` | 03 |
| `#/c/storytelling-con-datos` | `03-leccion.html` | 04 |
| `#/c/train-val-test` | `03-leccion.html` | 05 |
| `#/casos` | `08-casos.html` | 01, 02, 03, 04, 05, 06, 07, 08, 09, 10, 11, 12 |
| `#/casos?id=airbnb-madrid` | `08-casos.html` | 08 |
| `#/casos?id=clasificacion-simulada` | `08-casos.html` | 08 |
| `#/casos?id=f1-podio` | `08-casos.html` | 08 |
| `#/casos?id=futbol` | `08-casos.html` | 08 |
| `#/casos?id=pvpc-luz` | `08-casos.html` | 04, 08 |
| `#/casos?id=taxis-nyc` | `08-casos.html` | 08 |
| `#/casos?id=undercuts` | `08-casos.html` | 08 |
| `#/datasets` | `09-datasets.html` | 01, 02, 03, 04, 05, 06, 07, 08, 09, 10, 11, 12 |
| `#/datasets/precios-luz` | `09-datasets.html` | 04 |
| `#/datasets?id=algoritmos-tiempos&amp;vista=sql` | `09-datasets.html` | 09 |
| `#/datasets?id=cartera-acciones&amp;vista=sql` | `09-datasets.html` | 09 |
| `#/datasets?id=clientes-churn&amp;vista=sql` | `09-datasets.html` | 09 |
| `#/datasets?id=credito-empresas&amp;vista=sql` | `09-datasets.html` | 09 |
| `#/datasets?id=documentos-corpus&amp;vista=sql` | `09-datasets.html` | 09 |
| `#/datasets?id=encuestas-satisfaccion&amp;vista=sql` | `09-datasets.html` | 09 |
| `#/datasets?id=etapas-ciclismo&amp;vista=sql` | `09-datasets.html` | 09 |
| `#/datasets?id=eventos-app&amp;vista=sql` | `09-datasets.html` | 09 |
| `#/datasets?id=f1-clasificacion&amp;vista=sql` | `09-datasets.html` | 09 |
| `#/datasets?id=frenadas-f1&amp;vista=sql` | `09-datasets.html` | 09 |
| `#/datasets?id=fundamentales-empresa&amp;vista=sql` | `09-datasets.html` | 09 |
| `#/datasets?id=futbol-partidos&amp;vista=sql` | `09-datasets.html` | 09 |
| `#/datasets?id=nba-partidos&amp;vista=sql` | `09-datasets.html` | 09 |
| `#/datasets?id=pixeles-digitos&amp;vista=sql` | `09-datasets.html` | 09 |
| `#/datasets?id=precios-accion&amp;vista=sql` | `09-datasets.html` | 09 |
| `#/datasets?id=precios-empresa&amp;vista=sql` | `09-datasets.html` | 09 |
| `#/datasets?id=precios-luz&amp;vista=sql` | `09-datasets.html` | 09 |
| `#/datasets?id=resenas-texto&amp;vista=sql` | `09-datasets.html` | 09 |
| `#/datasets?id=sensores-planta&amp;vista=sql` | `09-datasets.html` | 09 |
| `#/datasets?id=telemetria-f1&amp;vista=sql` | `09-datasets.html` | 09 |
| `#/datasets?id=tenis-puntos&amp;vista=sql` | `09-datasets.html` | 09 |
| `#/datasets?id=transacciones-fraude&amp;vista=sql` | `09-datasets.html` | 09 |
| `#/datasets?id=ventas-mensuales&amp;vista=sql` | `09-datasets.html` | 09 |
| `#/progreso` | `05-progreso.html` | 01, 02, 03, 04, 05, 06, 07, 08, 09, 10, 11, 12 |
| `#/proyectos` | `11-proyectos.html` | 01, 02, 03, 04, 05, 06, 07, 08, 09, 10, 11, 12 |
| `#/proyectos/P66` | `04-proyecto.html` | 02 |
| `#/rutas` | `02-ruta.html` | 01, 02, 03, 04, 05, 06, 07, 08, 09, 10, 11, 12 |
| `#/rutas?salida=analista-de-datos` | `02-ruta.html` | 01 |
| `#/rutas?salida=ciencia-de-datos` | `02-ruta.html` | 01 |
| `#/rutas?salida=ingenieria-de-datos` | `02-ruta.html` | 01 |
| `#/rutas?salida=ingenieria-de-ia` | `02-ruta.html` | 01 |
| `#/temario` | `06-temario.html` | 01, 02, 03, 04, 05, 06, 07, 08, 09, 10, 11, 12 |

Destinos del producto sin maqueta propia: la ficha de un concepto sin código (representada como variante
en 03), el laboratorio SQL (`#/datasets?id=…&vista=sql`, representado como estado en 09 y 04) y la ficha
común de cada caso (descrita en 08). Los parámetros (`?salida=`, `?fase=`, `?q=`, `?id=`, `?seccion=`)
los debe leer cada vista del producto; en las maquetas solo se documentan.

## Mediciones

`herramientas/marco/mediciones-marco.json`: por maqueta y por tamaño, desborde, altura de cabecera, x de la
marca, contraste mínimo de texto y de bordes de control, barra móvil, errores de consola y peticiones de red.
