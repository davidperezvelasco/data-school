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
