# UI de las tres páginas: qué se midió y qué cambió

Revisión de Codex: `INFORMES/CODEX-UI.md`. Capturas: `INFORMES/capturas-ui/` (antes/después, 390×844
y 1280×800). Mediciones en crudo: `proyectos/ui-casos/data/mediciones-antes.json` y `-despues.json`.
Todo se midió con navegador real (Playwright + Edge), no a ojo.

## 1 · Antes y después (medido)

| Página | Vista | Titular | Desborda la página | Caracteres por línea | Letra más pequeña | Contraste nota | Alto de página |
|---|---|---|---:|---:|---:|---:|---:|
| Finanzas | 390×844 | 1 línea → 1 | no → no | 51 → **42** | 12,8 → **13,6** | 5,47 → **5,99** | 4.617 → 5.412 |
| Finanzas | 1280×800 | 1 → 1 | no → no | 80 → **69** | 12,8 → **13,8** | 5,47 → **5,99** | 3.247 → 4.299 |
| F1 | 390×844 | 2 → 2 | **sí → no** | 51 → **42** | 12,8 → **13,6** | 5,47 → **5,99** | 5.914 → 7.143 |
| F1 | 1280×800 | 1 → 1 | no → no | 80 → **69** | 12,8 → **13,6** | 5,47 → **5,99** | 4.042 → 4.559 |
| Fútbol | 390×844 | 2 → 2 | **sí → no** | 51 → **42** | 12,8 → **13,6** | 5,47 → **5,99** | 7.036 → 9.012 |
| Fútbol | 1280×800 | 1 → 1 | no → no | 80 → **69** | 12,8 → **13,6** | 5,47 → **5,99** | 4.837 → 5.295 |

Lectura de la tabla:

- **0 px de desbordamiento** a 390 en las tres (antes, F1 y fútbol empujaban la página a 392 y 514 px
  por culpa de las tablas).
- **69 caracteres por línea** en escritorio (antes 80): dentro del rango cómodo de 66–72.
- **Letra más pequeña 13,6 px** (antes 12,8): las cabeceras de tabla y el pie ya no van por debajo.
- **Contraste de las notas 5,99:1** (antes 5,47), por encima de AA.
- Las páginas son **más altas** porque ahora llevan resumen, índice y tablas apiladas en móvil: es
  el precio de que no haya desplazamiento horizontal.

## 2 · Qué se cambió

**Las tres páginas**

1. **Respuesta arriba.** Un bloque de tres o cuatro cifras (`ul.resumen`) justo debajo de la
   entradilla, con su unidad y su contexto, y un índice de cuatro anclas
   (`nav.indice`, sin JavaScript).
2. **Entradillas reescritas** para decir el resultado, no el tamaño de la muestra.
3. **Tipografía y ritmo:** titular con `clamp()`, columnas de texto a 37 rem (69 caracteres),
   notas a 0,92 rem, cabeceras de tabla a 0,85 rem, cifras con `tabular-nums`.
4. **Tablas que no desbordan:** `caption` visible, `thead`/`tbody` semánticos, celdas numéricas
   alineadas a la derecha y, a 390 px, tarjetas apiladas con el rótulo de cada columna
   (`data-label`); el `div.tabla` queda como red de seguridad con `overflow-x:auto`.
5. **Detalles técnicos plegados** en `<details>` (huellas, cliente de descarga) para que no
   interrumpan la lectura.
6. **URLs y códigos largos** con `overflow-wrap:anywhere`.

**Finanzas**

- Fuera la barra de **abril** (55,34 €/MWh), que no pertenece al periodo de 2.184 filas
  (enero–marzo); se deja una nota para que el chat de servidor aplique el mismo cambio al publicar.
- Unidades **€/MWh** en las 24 barras horarias.
- «Hora más barata» pasa a «**Hora con menor precio medio (4:00)**».
- El **26,7 %** lleva su supuesto pegado: 270 kWh/mes a las 4:00, solo energía, sin potencia ni
  impuestos.
- Corregido el doble punto tras «no se modifican los valores».

**F1**

- KPIs renombrados a **«Cambio absoluto medio · todos los que salen»** y **«· solo los que llegan»**,
  con las salidas de cada medida; el 52,3 % entra como cuarto dato.
- La tabla de circuitos se parte en **dos tablas** con `caption`: mayor y menor movimiento.
- La explicación de las dos medidas y el ejemplo ya estaban; ahora las cifras del resumen y las del
  KPI usan los mismos nombres.

**Fútbol**

- Tabla de categorías con **fila «sin categoría»** (4.010 partidos) y nota de cuadre con 321.326.
- Titular interno del hallazgo: «**La caída aparente se reduce al comparar dentro de cada grupo**».
- Metadatos (edición, grupo, fútbol sala, licencia, huellas) como lista, no como párrafo con seis
  negritas.
- El ranking empieza por la **Gª Segoviana «B»** (primera de la tabla) y el C.D. Langa queda como
  ejemplo adulto, para que el relato y la tabla no se contradigan.

## 3 · Lo que no se aplicó, y por qué

| Sugerencia de Codex | Decisión |
|---|---|
| Reordenar las secciones: resultados antes de fuente y proceso | **No.** El encargo pide los ocho apartados en el orden de finanzas (pregunta → datos → proceso → hallazgo → …). Se resuelve con el resumen de cifras arriba, que da la respuesta antes de entrar. |
| Sustituir los encabezados «La pregunta», «El proceso»… por titulares informativos | **No.** Mismo motivo: son los ocho apartados de la ficha. Los `h3` internos sí son informativos. |
| Prueba de comprensión con 4 de 5 lectores en cinco segundos | **No se puede hacer aquí.** Queda como criterio para cuando David enseñe las páginas. |
| Enlace real al repositorio en «Cómo reproducirlo» | **No.** El proyecto no tiene URL pública; un enlace roto sería peor. |
| `overflow` local en vez de apilar tablas | **Se eligió apilar** (regla de la casa: ninguna tabla obliga a desplazarse a 390) y se compensa con tarjetas compactas de dos columnas. |

## 4 · Reproducirlo

```sh
cd proyectos/ui-casos
python medir.py antes      # o despues
```

Genera `data/mediciones-<momento>.json` y las capturas `INFORMES/capturas-ui/<momento>-<pagina>-<vista>.png`.
