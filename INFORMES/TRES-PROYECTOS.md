# Los tres proyectos de datos del porfolio — estado y qué falta

Actualizado el 2026-11-16 después de la tanda. Cada fila está medida contra la fuente, no contra lo
que se recuerda: URLs con `curl`, conteos con consulta a la base o al fichero.

| Proyecto | Estado | Lo que hay | Lo que falta |
|---|---|---|---|
| **1 · Finanzas** — «La factura de la luz» | **Terminado y publicado** | 2.184 precios horarios reales del PVPC (1T de 2024), media **112,14 €/MWh**, mediana **109,57**, hora más barata **4:00 (82,22)**. Ocho apartados. Página en `casos/finanzas.html` (**HTTP 200**). | Nada de fondo. Solo el enlace del porfolio al nuevo caso, que lleva el chat de servidor. |
| **2 · F1** — «¿Cuánto se gana adelantando?» | **Terminado, pendiente de publicar** | **26.313 filas** piloto-carrera, **1.169 carreras**, **77 temporadas** (1950–2026), crudo huellado (20 MB) y validado. Análisis de posiciones ganadas/perdidas por circuito y tramo. Ficha con los ocho apartados y página **`INFORMES/f1.html`** lista. | Publicar `casos/f1.html` (lo hace el chat de servidor) y decidir el id del caso en el porfolio. |
| **3 · Fútbol** — «El gol en el fútbol de Castilla y León» | **Terminado, pendiente de publicar** | **321.326 partidos** con marcador de CyL (15 temporadas, 2012-13 → 2026-27), 1.951.390 goles. Análisis de goles por jornada, local vs visitante y equipos por encima de sus goles (46.933 comparados con la clasificación oficial). Ficha con los ocho apartados y página **`INFORMES/futbol.html`** lista. | Publicar `casos/futbol.html` (lo hace el chat de servidor). |

## El dato del enunciado que no cuadra

El encargo decía que la base de fútbol tiene **567.634 partidos**. Medido en las cuatro bases canónicas
del servidor:

| Base (servidor) | Partidos de Castilla y León |
|---|---:|
| `facylf_canonico_4` (la que sirve la web) | **328.100** |
| `facylf_canonico_3` | 281.343 |
| `facylf_canonico_2` | 281.343 |
| `facylf_canonico` | 280.779 |

Ninguna da 567.634. Se trabaja con la cifra medida (328.100 partidos, 321.326 con marcador) y se dice
en la ficha. No se inventa ni se ajusta el análisis para que cuadre.

## UI de las tres páginas (revisión de Codex)

Las tres páginas llevan **resumen de cifras arriba**, **índice interno** y **tablas que no desbordan**
a 390 px; medido antes/después en `INFORMES/UI-MEDICIONES.md` y revisado por Codex en
`INFORMES/CODEX-UI.md`. Capturas: `INFORMES/capturas-ui/`.

- Desbordamiento horizontal a 390 px: **sí → no** en F1 y fútbol.
- Caracteres por línea en escritorio: **80 → 69**.
- Letra más pequeña: **12,8 → 13,6 px**; contraste de notas **5,47 → 5,99**.

**Ojo con finanzas:** la página publicada sigue con la versión antigua (incluida la barra de abril,
fuera del periodo). Aquí está la copia corregida en `INFORMES/finanzas.html`; para verla en la URL
pública hay que publicarla, y eso lo hace el chat de servidor.

## Ficheros que toca crear (y quién publica)

| Fichero aquí (Data School) | Destino en el servidor | Quién |
|---|---|---|
| `INFORMES/f1.html` | `aprender/web/casos/f1.html` | chat de servidor |
| `INFORMES/futbol.html` | `aprender/web/casos/futbol.html` | chat de servidor |
| `INFORMES/finanzas.html` (versión con UI nueva y abril fuera) | `aprender/web/casos/finanzas.html` (reemplazo) | chat de servidor |

**No se escribe en `F:\Proyectos\ProyectoServidor`**: la publicación la hace el chat de servidor.

## Lo que queda para el porfolio

1. Publicar las dos páginas nuevas y comprobar HTTP 200 en
   `https://erdeivih.github.io/data-school-site/casos/f1.html` y `.../futbol.html`.
2. Añadir los dos casos a la lista del porfolio (`#/portfolio`) y a `casos-urls.json`.
3. Decidir si el F1 nuevo sustituye o convive con la ficha «Gran Premio de España 2024» que ya está en
   el sitio: son cosas distintas (una analiza una carrera; la nueva, 77 temporadas).
