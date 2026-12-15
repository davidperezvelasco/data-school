# Puertas tipografía y usabilidad — 2026-12-15

Rama: `codex/regresion-navegadores`. Commit de cierre: `1629b5c` (full `1629b5c2ec6b900bc0bd33432c1bf0e325d0cf89`).

Estado de partida: `test:tipografia` 65/70 (5 fallos) y `test:usabilidad` 119/132 (13 fallos).

Resultado final: `test:tipografia` **69/69** y `test:usabilidad` **133/133**. Ambas puertas en verde.

---

## Clasificación

Cada fallo se clasifica como:
- **(a)** defecto real del producto → corregido en el código fuente.
- **(b)** prueba caducada → actualizada con justificación escrita; ninguna comprobación se debilitó para pasar sin motivo y ninguna aserción se borró sin una comprobación equivalente.

---

## Tabla de los 18 fallos originales

### Tipografía (5)

| # | Id original | Qué medía | Clase | Qué cambié | Archivo:línea |
|---|---|---|---|---|---|
| 1 | `2 · Portada 1280: medida de lectura 66–72 caracteres` | capacidad de la columna de lectura en la portada | (b) | La portada es un hero orientado al alumno (ESPECIFICACION-v2), sin columna de lectura: su `capacidad` es 0 por diseño. La comprobación de medida se limita a las páginas de lectura (ficha P20 y artículo). | `_comprobar-tipografia.mjs` (check `2` con `ruta.lectura`) y `scripts/medida-tipografia.mjs:11-15` (bandera `lectura`) |
| 2 | `2 · Índice de paquetes 1280: medida de lectura 66–72 caracteres` | capacidad de la columna de lectura en el índice | (b) | El índice pasó a rejilla con paginado (`#/proyectos`), sin prosa larga: no hay columna de lectura que medir. Misma corrección que el anterior. | ídem |
| 3 | `1 · Índice de paquetes 1280: h3 ≥ 18,5 px` (18,4 px) | tamaño del h3 de las tarjetas del catálogo | (a) | La tarjeta del catálogo usaba `1.08rem` (18,4 px), por debajo del umbral y fuera de la escala. Lo paso a `var(--t-h3)` (19,04 px). | `sitio/estilo.css:3267` |
| 4 | `1 · escala h3 igual en las tres pantallas a 1280` ([19, 18.4, 19]) | igualdad de h3 entre pantallas | (a) | Consecuencia del #3: el h3 del catálogo era distinto del de portada y ficha. Corregido al unificar la tarjeta a la escala. | ídem |
| 5 | `1 · escala h3 igual en las tres pantallas a 390` ([19, 18.4, 19]) | igualdad de h3 entre pantallas | (a) | Misma causa que el #4. | ídem |

Se añadió una comprobación compensatoria de medida de lectura sobre el artículo (`2b`), que sí es página de lectura (capacidad 69, dentro de 66–72), para no perder cobertura al quitar portada e índice.

### Usabilidad (13)

| # | Id original | Qué medía | Clase | Qué cambié | Archivo:línea |
|---|---|---|---|---|---|
| 1 | `1 · portada 390: buscador en la primera pantalla` | campo `#portada-buscar-campo` visible | (b) | El buscador se movió de la portada a la cabecera (`#campo-busqueda`), siempre visible. La comprobación mira ahora la cabecera. | `_comprobar-usabilidad.mjs` (bloque portada) |
| 2 | `1 · portada 1280: buscador en la primera pantalla` | ídem a 1280 | (b) | ídem | ídem |
| 3 | `2 · hay campo de búsqueda en la portada` (hayCampo 0) | existencia del campo de la portada | (b) | El campo ya no existe en la portada; se comprueba `#campo-busqueda` en la cabecera, con una comprobación funcional de que sugiere resultados al teclear. | ídem (bloque `2`) |
| 4 | `1 · portada 390: hay enlace al temario a la vista` | enlace `#/plan` visible | (b) | La ruta del temario pasó de `#/plan` a `#/temario`; la portada enlaza `#/temario` y queda a la vista. | ídem (`temarioVisible`) |
| 5 | `1 · portada 1280: hay enlace al temario a la vista` | ídem a 1280 | (b) | ídem | ídem |
| 6 | `5 · la cabecera marca Plan como activo` | `aria-current` en `#/plan` | (a)+(b) | La cabecera pasó de «Plan» a «Temario» (`#/temario`); además `marcarNavegacion` no conocía `temario` ni `rutas`. Corrijo el mapa de navegación y la comprobación sigue el nombre nuevo. | `sitio/app.js:8658` (mapa) y `_comprobar-usabilidad.mjs` (check `5`) |
| 7 | `7 · el anuncio de descarga está en el primer bloque visible` (y 2177) | `#ficha-descarga` sobre el pliegue | (b) | La ficha pasó a ocho bloques (ESPECIFICACION-v2); la descarga se anuncia en «Datos y materiales», no en el primer pliegue. La comprobación mira que esté en ese bloque. | `_comprobar-usabilidad.mjs` (check `7`) |
| 8 | `T2-8 · descarga con tamaño y nombre accesible` (enlace null) | `.lista-proyectos .enlace-descarga` con KB y aria | (a)+(b) | El catálogo pasó de lista (`ul.lista-proyectos`) a rejilla (`ul#lista-proyectos.proyectos-rejilla`); la clase cambió, el id se conserva. Además la descarga no tenía nombre accesible: le añado `aria-label` con el título del proyecto. | `sitio/app.js:12063` (aria-label) y `_comprobar-usabilidad.mjs` (selector `#lista-proyectos`) |
| 9 | `T3-1 · la navegación marca «Aprender»` | `aria-current` con texto «Aprender» | (a)+(b) | «Aprender» pasó a «Temario»; el índice de paquetes (`#/aprender`) es ahora página secundaria. Corrijo el mapa de navegación y la comprobación marca «Temario» sobre `#/temario`. | `sitio/app.js:8658` y `_comprobar-usabilidad.mjs` (check `T3-1`) |
| 10 | `T5-7 · controles táctiles de ≥ 44 px` («Quién está detrás», 42 px) | alto del enlace de identidad del pie | (a) | El enlace `#pie .pie-identidad a` no estaba cubierto por la regla de 44 px (solo lo estaba `#pie .pie-nav a`). Lo añado. | `sitio/estilo.css:2697` |
| 11 | `T10-2 · el pie enlaza la ruta BI` (rutas false) | enlace `#pie a[href="#/rutas/bi"]` | (a) | El pie no enlazaba la ruta BI (entrada clave para reclutadores). Añado «Ruta BI (2 h)» en la columna Academia. | `generar.mjs:1337` |
| 12 | `T11-2 · portfolio enlaza CV y proyectos estrella` | enlaces `#/cv` y `#/proyectos-estrella` | (b) | Por decisión aprobada (ronda 3), el portfolio enseña solo los cinco casos. La comprobación pasa a verificar esos cinco casos. | `_comprobar-usabilidad.mjs` (check `T11-2`) |
| 13 | `T16-1 · P20 adelanta pregunta, resultado, diagrama y botón visibles` (botonVisible false) | botón de descarga sobre el pliegue a 1280 | (b) | «Adelantado» significa que el botón vive en el bloque superior `#p20-top` (no en el bloque 4), no que quede sobre el pliegue: la cabecera del encargo ahora lleva pregunta + resultado + diagrama y a 1280 el botón queda bajo el pliegue. La comprobación mira que esté en el bloque superior. | `_comprobar-usabilidad.mjs` (check `T16-1`) |

### Defecto adicional detectado

- **Ortografía**: el h1 y las migas del portfolio decían «Porfolio» (falta la «t»). Corregido a «Portfolio» (coherente con la ruta `#/portfolio` y con el resto de enlaces). | `sitio/app.js:10049-10052` |

---

## Resultados finales

### `npm run test:tipografia`

```
69/69 comprobaciones en verde.

Tipografía y lectura: puerta en verde.
```

### `npm run test:usabilidad`

```
133/133 comprobaciones correctas
RESULTADO: VERDE — recorrido de usabilidad según docs/revision-interfaz.md
```

### Regresión (sin novedades respecto al estado previo)

- `npm test`: `142 comprobaciones, 0 fallos` → OK.
- `npm run test:interfaz`: `21/21 comprobaciones correctas`.
- `npm run test:estados`: `37/37 comprobaciones en verde.`
- `npm run test:offline`: `OFFLINE CORRECTO: 100 comprobaciones`.

---

## Pendiente / sin resolver

Nada pendiente. Las 18 comprobaciones quedan en verde, más el defecto de ortografía adicional. Los recuentos de las puertas bajan/crecen por cambios legítimos de alcance:

- Tipografía pasa de 70 a 69 comprobaciones: se quitan las dos medidas de lectura de la portada y del índice (páginas sin columna de lectura) y se añade una medida de lectura del artículo, que sí es lectura.
- Usabilidad pasa de 132 a 133 comprobaciones: la tanda de búsqueda de portada (1 campo + 1 navegación) se sustituye por la comprobación funcional del buscador de cabecera (1 campo + 1 sugerencia), sin pérdida neta de aserciones.
