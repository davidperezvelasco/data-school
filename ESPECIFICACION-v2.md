# Especificación v2 — Data School

Estado: **aprobada por David** (2026-12-14, incluidas las decisiones del apartado 8). Sustituye a
`ESPECIFICACION.md`. Se apoya en
`INFORMES/2026-12-14/REVISION-neon.md` (interfaz, pedagogía, 22 paquetes),
`INFORMES/2026-12-14/REVISION-deepseek.md` (contenido y código) y `INFORMES/2026-12-14/CIFRAS.md`.

## 1. Objetivo

Que Data School se lea como lo que es: un producto con rigor medible, no como una wiki. El listón es
OpoFuente: producto real, interfaz limpia de aplicación, cifras reproducibles y límites contados con
honestidad. La sustancia ya está (conceptos con código ejecutado, 63 paquetes verificables, casos con
análisis honesto); lo que falta es la capa que la enseña, y que el alumno pueda ejecutar código sin instalar nada.

## 2. Decisiones

| # | Decisión | Fecha | Sustituye a |
|---|---|---|---|
| D1 | **Un tronco común y cuatro salidas**: analista, ingeniero de datos, científico de datos, ingeniero de IA | 14/12 | «tronco y tres salidas» del 4/11 |
| D2 | **Ejecución en el navegador, SQL primero**: motor SQL en la primera ola sobre los 23 datasets; Python (Pyodide) en la segunda, cargado solo al pulsar «Ejecutar» | 14/12 | lectura de código sin ejecutar |
| D3 | **Partir el monolito por vistas** (tokens → router → una vista por paquete); no se reescribe desde cero | 14/12 | — |
| D4 | Sin backend: el perfil es local, exportable e importable, y la interfaz lo dice | 14/11 | se mantiene |
| D5 | Las cifras publicadas salen de `tools/cifras.py`; si no salen de ahí, no se publican | 14/12 | — |
| D6 | Se enlaza y se resume, no se copia: 15 de 32 fuentes solo admiten enlace | 4/11 | se mantiene |

## 3. Cifras que se pueden publicar hoy

Cada una sale de `tools/cifras.py` (ejecutado el 14/12).

| Cifra | Valor | Nota |
|---|---|---|
| Conceptos en el archivo | 464 | `conceptos/f00..f12` |
| Conceptos en el producto (demo) | 464 | paridad total con el archivo; desplegado el 14/12 (`data-school-site@e339b45`) |
| Conceptos con código ejecutado | 462 en el archivo y en el producto | `fuentes-y-canales` y `rutas-de-aprendizaje` son conceptuales: no llevan bloques verificables y las métricas los cuentan como sin evidencia (el generador no tiene un campo «conceptual» y no hace falta crearlo) |
| Datasets que sirve el portal | 23 | sintéticos, CC0-1.0 |
| CSV en el archivo | 14 | 10 + 4; el archivo va por detrás del portal |
| Proyectos con paquete verificable | 63 | |
| Casos reales | 7 | |

Una cifra pendiente de criterio, ya verificada contra los datos: el caso de la luz (PVPC) trabaja con
**2.184 filas = 2.183 horas de enero a marzo + la hora 0 del 1 de abril** (el 31 de marzo tiene 23 horas).
La media es 112,14 €/MWh con las 2.184 filas y 112,17 con las 2.183 del trimestre. Se publican las dos,
diciendo cuál es cuál.

## 4. Mapa de pantallas

| Ruta | Qué tiene que lograr | Cambio principal |
|---|---|---|
| `#/` | En 5 segundos: qué es, por dónde empezar, y prueba real | Hero con código o gráfico real; un solo bloque de rutas; botón «Continuar» si hay progreso |
| `#/temario` | Entrar por nivel | Tres columnas (básico, intermedio, avanzado); el árbol de fases, secundario |
| `#/c/:id` | Leer, probar y comprobar | Botón «Ejecutar en navegador» en los bloques SQL y Python; navegación anterior/siguiente sin `h2` |
| `#/proyectos` | Elegir qué construir | Miniatura real del entregable, filtros visibles, filtros conservados al volver |
| `#/proyectos/:id` | Un encargo claro | Una sola pregunta, índice de los 8 bloques, «Abrir datos en SQL» |
| `#/rutas` | Elegir camino | Tronco más cuatro salidas con secuencia pedagógica revisada a mano |
| `#/casos` | Ver análisis reales | Índice nuevo (hoy da 404) y plantilla común con modo oscuro, leyendas y ejes |
| `#/datasets` | Usar los datos | Vista previa de 5 filas, diccionario de columnas, «Consultar en SQL» |
| `#/progreso` | Saber qué llevas | Avance por tronco y salida, exportar e importar; sin restos de otros proyectos |
| `#/buscar` | Encontrar | Resultados agrupados; índice cargado al enfocar el buscador |

## 5. Criterios medibles (1280×900 y 390×844, claro y oscuro)

| Criterio | Umbral |
|---|---|
| Contraste de texto | ≥ 4,5:1; elementos de interfaz ≥ 3:1; 0 cajas de fondo blanco fijo en oscuro |
| Cabecera | una sola línea, ≤ 64 px, sin tipografía monoespaciada en la navegación |
| Foco | 0 contornos sobre `<main>`; anillo visible en todos los controles |
| Texto de interfaz | 0 `§` decorativos, 0 «eyebrows», 0 cadenas con dos o más `·` |
| Barra móvil | los mismos cuatro destinos que escritorio, objetivos ≥ 44×44 px |
| Carga inicial de la portada | sin descargar el motor SQL, Pyodide ni el índice de búsqueda; presupuesto objetivo a validar (hoy 509,6 KB por red y 4,4 s) |
| Ejecución SQL | `SELECT … GROUP BY` sobre un dataset del portal, resultado exacto, < 1,5 s |
| Progreso | exportar, borrar el almacenamiento local e importar restaura lo mismo |
| Cifras | cada cifra visible coincide con `tools/cifras.py` |

## 6. Orden de trabajo

1. **Cimientos** (un agente): tokens, router, hojas por vista; congelan los contratos.
2. **Ola 1**: portada, motor SQL, casos, catálogo de proyectos, ficha de proyecto y rutas.
3. **Ola 2**: lección, temario, búsqueda, progreso, datasets, rendimiento, legal y accesibilidad. Motor Python.
4. **Contenido** en paralelo desde el principio (carpetas distintas de la interfaz): auditoría de fórmulas y erratas, sincronización de los 5 conceptos, los 2 conceptos conceptuales sin código (`fuentes-y-canales` y `rutas-de-aprendizaje`).
5. **Cierre**: integración, pruebas, dossier de evidencia con cifras medidas, y después la ficha del portfolio.

Reglas: propiedad de carpetas sin solapes; revisor de otra familia de modelos por entrega; maquetas
aprobadas por David antes de construir; ningún despliegue ni empuje sin su visto bueno.

## 7. Fuera de alcance

Cuentas reales y sincronización (exigen servicio externo), copiar temarios o vídeos de terceros, y
cualquier métrica de uso sin consentimiento.

## 8. Decisiones de David sobre las preguntas abiertas (14/12/2026)

David aprobó la especificación y respondió «lo recomendado» a las siete preguntas. Quedan así:

1. **Identidad visual: una sola paleta, la del producto** («papel y cuaderno»: fondo `#fbfaf7`, acento verde `#1f6f54`, azul `#2b5f9e`, serif para titulares, contrastes ya medidos). El archivo y el portfolio se alinean después con ella. Los tokens viven en `INFORMES/2026-12-14/MAQUETAS/tokens.css`.
2. **Idioma: solo español** por ahora. Las cadenas de interfaz se mantienen separables para poder traducir más adelante.
3. **Portada: para quien quiere aprender**, con una prueba real visible (código o gráfico ejecutado) en la primera pantalla para que quien evalúa el proyecto también la vea en 5 segundos.
4. **Repaso espaciado: sí, en la ola 2**, sencillo y local (preguntas ya hechas que reaparecen), sin cuentas.
5. **Rúbrica visible en todos los proyectos guiados**, plegada por defecto.
6. **Datos legales:** `titular.json` sigue vacío y no bloquea mientras el proyecto no sea de pago.
7. **Maquetas:** las cinco pantallas indicadas (portada, ruta de aprendizaje, lección con ejercicio, proyecto guiado y progreso).
