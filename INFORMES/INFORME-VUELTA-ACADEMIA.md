# Vuelta de academia (2026-11-14)

Encargo de David, revisado por los dos CLI (`INFORMES/REVISION-CLI-2026-11-14.md`), especificado
antes de tocar código (`ESPECIFICACION.md`, mapa nuevo) y medido contra la URL publicada.

## Estado de los ocho puntos

| # | Lo que pidió David | Estado | Medición |
|---|---|---|---|
| 1 | Buscador en la navbar, no suelto | **Hecho** | campo en `#barra-superior` a 390 (**358 px**) y a 1280 (**454 px**); **0** buscadores en el lateral; el del héroe, retirado |
| 2 | Entrada con usuario | **Parcial, por diseño** | perfil local ya existente; **no** se finge una cuenta: sin backend no hay identidad ni recuperación. Declarado en la especificación |
| 3 | Portada con básico, medio y avanzado | **Hecho** | tres tarjetas con los temas contados del catálogo: **81 · 183 · 155**; `#/temario` con las tres secciones y **0** desbordamiento |
| 4 | Menos anglicismos | **Parcial** | navegación y portada en español (**Temario · Proyectos · Rutas · Mi progreso · Glosario**); los títulos de las 351 lecciones quedan para lotes con revisión |
| 5 | «Disponible sin conexión» rompe la lectura | **Hecho** | el panel pasa del índice **3** al **23 de 24**; **0** avisos entre el titular y el primer párrafo en P20 |
| 6 | Proyectos y temarios, un batiburrillo | **Pendiente, con motivo** | exige relación tema ↔ proyecto en los 63 proyectos; inferirla sería inventar |
| 7 | Mejorar el pie | **Hecho** | **4 grupos** con **4 · 4 · 5 · 5** enlaces (Academia, Tu progreso, Ayuda, Legal y privacidad); las páginas de muestra salen de la portada del pie |
| 8 | Que parezca una academia | **En curso** | portada con niveles y «por dónde entrar»; el resto depende de 2 y 6 |

## Qué se tocó

- `generar.mjs`: cabecera (menú de cinco, buscador dentro) y pie en cuatro grupos.
- `sitio/app.js`: ruta `#/temario` (alias del índice), tres tarjetas de nivel en la portada con
  conteo real, retirada del formulario de búsqueda del héroe y retirada del caso especial que subía
  el panel offline detrás de «Pregunta de negocio» en P20.
- `sitio/offline.js`: el panel se añade al final del contenido, no tras el titular.
- `sitio/estilo.css`: buscador de cabecera (segunda fila a 390, en la fila a 1280) y tarjetas de nivel.

## Puertas tras el cambio

```text
8/8 ficheros publicados coinciden byte a byte con el build local.
Escala real en la URL publicada: H1 > H2 > H3 en las tres pantallas.
Portada: los 5 criterios de la ronda de Codex en verde.
```

Publicado en `https://erdeivih.github.io/data-school-site/` (deploy verde, HTTP 200).

## Lo que queda dicho y no hecho

1. **Cuentas reales**: necesitan backend. Lo honesto es un perfil local que lo diga en pantalla.
2. **Relación tema ↔ proyecto**: trabajo editorial en 63 fichas; sin datos no se inventa.
3. **Traducción del contenido**: 351 títulos, por lotes y con revisión, para no romper la búsqueda
   por el término inglés.

Cada uno tiene su criterio de aceptación en `ESPECIFICACION.md`; no se han marcado como hechos.


## Paso 2 · Buscador con estados, portada sin lateral y etiquetas (2026-11-14)

**Buscador en la cabecera con sus cuatro estados**, probados en la URL publicada forzando la red:

| Estado | Texto que se ve | Cómo se provocó |
|---|---|---|
| Vacío (campo con foco) | «Escribe un concepto, una etiqueta o una fórmula.» | foco sin escribir |
| Cargando | «Cargando el índice completo… Mientras tanto, se busca por título.» | índice retrasado 2,5 s |
| Sin resultados | «Nada para «zzzqqqxxx».» + glosario y plan | consulta inventada |
| Error | «No se ha podido cargar el índice completo…» + **Reintentar** | petición de `datos/busqueda.js` abortada |

Medidas a **390×844**: cabecera **101 px** (≤112), campo **44 px** de alto y **358 px** de ancho,
**0** desbordamiento horizontal. A **1280×900**: cabecera **56 px**, desplegable **476 px** (≥28rem),
25 resultados. Además: `aria-live` en la caja, `role="combobox"` y `aria-expanded` en el campo, y un
contador de petición para que **una respuesta vieja no se pinte** como si fuera la consulta actual.

**La portada manda y el árbol se calla.** Medido a 1280: lateral **oculto** en `#/`, `#/temario` y
`#/proyectos`; **visible** dentro de la lección (`#/proyectos/P20`), donde sí sitúa. El contenido se
centra a 60rem para conservar la medida de lectura al ganar los 320 px del lateral: la puerta de
tipografía sigue en **70/70**.

**Anglicismos de etiquetas: 0.** Auditadas **51** etiquetas de interfaz (cabecera, pie, títulos de
sección y botones) en tres vistas: ninguna con término inglés. Los dos que aparecían eran títulos de
proyecto, y se han traducido: «scikit-learn: un proceso que no se autoengaña» y «Cuadro de mando de
cartera: asignación, riesgo y referencia».

**Puertas:** 8/8 byte a byte, HTTP 200, tipografía 70/70 y los 5 criterios de portada en verde.
