# Cambios que el portfolio debe recoger sobre Data School (14/12/2026)

No se ha editado el portfolio: este documento es el encargo para quien lo mantiene. Cada cifra sale de
`INFORMES/2026-12-14/CIFRAS.md` (generado con `python -I tools/cifras.py`) o de un fichero que se cita.

## 1. Tarjeta «Datos · finanzas» (hallazgo I1 de `QA-publicado.md`)

- Renombrar la tarjeta a «Datos · energía (PVPC)» / «Data · energy (PVPC)». El caso es el precio horario de la luz, no
  una cartera de acciones.
- `casoUrl` pasa a `casos/pvpc-luz.html` (el producto ya publica esa página; `finanzas.html` queda como
  redirección y `#/caso/finanzas` se sigue aceptando).
- Cifras del caso, verificadas contra los datos: **2.184 filas = 2.183 horas de enero a marzo de 2024 + la hora 0 del
  1 de abril**; media 112,14 €/MWh con las 2.184 filas y 112,17 €/MWh con las 2.183 del trimestre. Si la tarjeta
  da una sola cifra, que diga cuál es y sobre cuántas filas.

## 2. Tarjeta de Fórmula 1

Las cifras del portfolio (25.958 filas y 51,2 %) no salen de ningún dato ni script del proyecto. El caso publicado
analiza la probabilidad de podio sobre **25.997 filas** y comunica una pérdida logarítmica (log loss) de **0,2489**.
Hasta que alguien demuestre de dónde salen las cifras del portfolio, sustituirlas por las del caso publicado.

## 3. Ficha `proyectos/data-school.md` (campos `datos` y `resultados`)

Las cifras de la ficha son de antes de la ampliación. Valores actuales:

| La ficha dice | Valor medido hoy | Dónde se mide |
|---|---|---|
| 459 fichas / conceptos | **464** (462 con código ejecutado; `fuentes-y-canales` y `rutas-de-aprendizaje` son conceptuales) | `CIFRAS.md`, apartado Conceptos |
| «459 de 459 conceptos llevan al menos un bloque de código» | «462 de 464 llevan código ejecutado con evidencia; los otros dos son conceptuales y están señalados» | idem |
| 51 paquetes / 50 ZIP | **63** paquetes ZIP de proyectos | `CIFRAS.md`, apartado Paquetes |
| 13 CSV (10 del portal y 3 de proyectos) | **14 CSV** en el archivo (10 + 4); el portal sirve **23 datasets** sintéticos CC0-1.0 | `CIFRAS.md`, apartado Datasets |
| 10 datasets sintéticos propios | 23 datasets en el portal (14 en el archivo) | idem |
| 1.925 ficheros de evidencia (929 .py, 33 .sql, 962 salidas) | **1.950** ficheros (942 .py, 33 .sql, 975 salidas) en `conceptos/verificacion/` | recuento de ficheros |
| 459 conceptos en 13 fases | 464 conceptos en 13 fases | `CIFRAS.md` |

La demo en línea mostrará 464 en cuanto se despliegue la versión de hoy; hasta entonces sigue en 459.
Las cifras de puertas automáticas («68 comprobaciones de usabilidad, 21 de espaciado…») deben volver a medirse
antes de repetirlas: hoy `npm run test:usabilidad` da 119/132 y `npm run test:tipografia` 65/70 (fallos
previos conocidos, registrados en `PAQUETES/HF-1.md`).

## 4. Enlaces y cuenta

Todos los enlaces del portfolio a Data School deben ir a `https://davidperezvelasco.github.io/data-school-site/`
y `https://github.com/davidperezvelasco/...`. Los que aún apunten a la cuenta anterior dan 404.

## 5. Lo que cambiará después

La especificación v2 (aprobada el 14/12) rehace la interfaz con una sola identidad visual («papel y cuaderno») y
SQL ejecutable en el navegador. Cuando haya capturas nuevas del producto, la captura `projects/data-school.png` de la
ficha deberá renovarse.
