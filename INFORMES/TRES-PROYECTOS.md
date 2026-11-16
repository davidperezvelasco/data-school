# Los tres proyectos de datos del porfolio — estado y qué falta

Comprobado el 2026-11-16. Cada fila está medida contra la fuente, no contra lo que se recuerda:
las URLs con `curl` (código HTTP real) y los conteos con consulta a la base o al fichero.

| Proyecto | Estado | Lo que ya hay | Lo que falta |
|---|---|---|---|
| **1 · Finanzas** — «La factura de la luz» | **Terminado y publicado** | 2.184 precios horarios reales del PVPC (1T de 2024, API de REE), media **112,14 €/MWh**, mediana **109,57**, hora más barata **4:00 (82,22)**. Los ocho apartados escritos. Página propia en `casos/finanzas.html` (**HTTP 200** verificado hoy). | Nada de fondo. Solo el enlace del porfolio al nuevo caso, que lleva el chat de servidor. |
| **2 · F1** — «¿Cuánto se gana adelantando?» | **Arrancado, sin datos ni página** | `INFORMES/FICHA-F1.md` con los apartados 1 (pregunta) y 2 (datos y fuente) escritos. | Descargar todos los resultados (jolpica), análisis de posiciones ganadas/perdidas por circuito y tramo, apartados 3–8 y la página `casos/f1.html`. |
| **3 · Fútbol** — «El gol en el fútbol de Castilla y León» | **Con datos, sin análisis ni página** | Base canónica en el servidor (`facylf_canonico_4`): **328.100 partidos** de Castilla y León, **321.326 jugados**, 867 ediciones y 312.897 actas. Acceso verificado por SSH. | Documentar qué competiciones entran (fuente y periodo), análisis (goles por jornada, local vs visitante, equipo por encima de lo esperado), apartados 3–8 y la página `casos/futbol.html`. |

## El dato del enunciado que no cuadra

El encargo decía que la base de fútbol tiene **567.634 partidos**. Medido hoy en el servidor:

| Base (servidor) | Partidos de Castilla y León |
|---|---|
| `facylf_canonico_4` (la que sirve la web) | **328.100** |
| `facylf_canonico_3` | 281.343 |
| `facylf_canonico_2` | 281.343 |
| `facylf_canonico` | 280.779 |

En total, `facylf_canonico_4` tiene **2.400.009 partidos** de toda España (Andalucía 801.542,
Cataluña 366.428, Castilla y León 328.100…). Ninguna de las cinco bases da 567.634 para CyL.

**Decisión:** se trabaja con la cifra medida (**328.100 partidos de CyL**, 321.326 con resultado) y se
dice en la ficha que el número del encargo no se ha podido reproducir. No se inventa ni se ajusta el
análisis para que cuadre.

## Orden de trabajo

1. F1 primero: es el que puede cerrarse hoy (fuente abierta y rápida).
2. Fútbol después: la base ya está cargada, solo hay que consultarla.
3. Al final, revisión de las tres páginas antes de pasar el relevo de publicación.

## Archivos que toca crear (y quién publica)

| Fichero aquí (Data School) | Destino en el servidor | Quién |
|---|---|---|
| `INFORMES/f1.html` | `aprender/web/casos/f1.html` | chat de servidor |
| `INFORMES/futbol.html` | `aprender/web/casos/futbol.html` | chat de servidor |
| `INFORMES/finanzas.html` (copia de contraste) | ya publicado | — |

**No se escribe en `F:\Proyectos\ProyectoServidor`**: la publicación la hace el chat de servidor.
