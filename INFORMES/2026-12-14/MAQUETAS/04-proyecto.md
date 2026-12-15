# 04-proyecto — informe de la maqueta de la ficha de proyecto guiado

Pantalla: `#/proyectos/:id`. Proyecto elegido: **P66, «La factura de la luz: dónde se va el dinero»**, con su contenido real del catálogo del producto.

Esta es la segunda pasada de la maqueta. Incorpora las mejoras de la revisión externa (Astra, 15-12-2026) que tocaban a la ficha 04: M-01, M-09 (parte de 04), M-21, M-22, M-31 (parte de 04) y el criterio editorial de 04. No se tocan M-07, M-10, M-15 ni M-16 (son la pasada común del marco).

## 0. Qué cambió en esta pasada

**M-01 · Error de cálculo corregido (P0).** Con un consumo plano de 10 kWh/día, cada una de las 24 horas consume 0,4167 kWh, así que las cuatro horas caras suman 1,6667 kWh. El código anterior retiraba `CONSUMO_DIA_KWH * DESPLAZAR` = 2 kWh (0,5 por hora), más de lo que esas horas consumen. El supuesto ahora es «trasladar el 20 % de la energía consumida en las cuatro horas más caras a las cuatro más baratas»: `a_mover = kwh_hora × 4 × 0,20 = 0,3333 kWh`. Se corrigieron `factura.py` y `verificar.py` del paquete-P66 de la maqueta, el README, el ejemplo y todas las cifras de la ficha. Se añadió la validación de 24 consumos no negativos y suma de 10 kWh antes y después del traslado. El verificador pasa de 17 a 21 comprobaciones y da VERDE. Al ejecutar el código salen: coste base **0,4372 €/día**, trasladado **0,4198 €/día**, ahorro **0,0174 €/día** y **0,52 € en 30 días**, **3,98 %**. El ZIP y su huella SHA-256 se recalcularon (ver bloque 7).

**M-09 (parte de 04) · Ver datos y ver consulta SQL.** El bloque 4 se organiza como componente reutilizable: «Ver datos» (cinco filas, diccionario y descarga). El botón «Abrir datos en SQL» pasa a **«Ver consulta SQL»** hasta disponer del editor, y se documenta que la agrupación por hora sobre `precios_luz` devuelve **24 grupos de 60** (24 × 60 = 1.440 filas).

**M-21 · Gráfico de 24 barras.** El SVG se rehace para que las 24 barras quepan en el ancho útil (ya no hay desplazamiento interno a 390 px): se marcan menos horas en el eje (0, 6, 12, 18, 23), la leyenda sale fuera del SVG (HTML con texto: «Caras (19 a 22)», «Baratas (12 a 15)», «Resto de horas»), los intervalos 12–15 y 19–22 se identifican también en el pie, y se añade **«Ver valores en tabla»** con la tabla de 24 filas (hora, media, franja). Las tablas anchas quedan en regiones enfocables con nombre (`role="region"`, `tabindex="0"`, `aria-label`).

**M-22 · Recorrido completo.** Al iniciar la ficha está en **0/8** y el botón principal es **«Empezar por el encargo»**, con accesos secundarios a la rúbrica plegada y a «Ver datos». Cada bloque termina con **«Marcar como hecho y seguir»** (el 8, con «Marcar como hecho y revisar entrega»). Al llegar a 8/8 el principal pasa a **«Revisar entrega»** y aparece un **reinicio secundario con confirmación** (`window.confirm`), que al confirmar vuelve a 0/8 y actualiza los nombres ARIA de los ocho botones. La captura muestra el inicio 0/8.

**M-31 + editorial 04.** El ejemplo sintético queda rotulado junto a la pregunta (chip «Datos: Sintéticos CC0-1.0» en la meta-ficha). La salida reformateada se llama **«Resumen del cálculo»** (con `precio_medio` y su unidad €/MWh) y el método pasa a un desplegable **«Cómo se obtuvo»** que además ofrece el archivo literal del paquete (`resultados/ejemplo-salida.txt`). En el bloque 8 se enlaza **«Comparar con el caso real del precio de la luz»** (`#/casos?id=pvpc-luz`).

## 1. Decisiones de diseño y por qué

**El esquema de ocho bloques existe y se usa tal cual.** La ficha real del producto (`aprender/sitio/app.js`) tiene ocho secciones numeradas: 1 El encargo, 2 El resultado que vas a construir, 3 Preparación, 4 Datos y materiales, 5 Plan de trabajo, 6 Comprobación, 7 Tu entrega y 8 Referencia y continuación. La maqueta usa esos nombres en ese orden; no se inventa ningún bloque. El índice lateral (escritorio) o desplegable (móvil) reproduce la misma lista.

**Proyecto elegido: P66 y no el caso PVPC.** El precio PVPC real existe como *caso* (`#/casos?id=pvpc-luz`), no como proyecto guiado. P66 trabaja con el dataset sintético `precios-luz` (1.440 horas, 60 días, CC0-1.0, sin API) y su paquete se ejecuta y verifica de verdad. La ficha lo declara: datos sintéticos CC0, no precios reales. El bloque 8 enlaza al caso real como lectura posterior.

**El encargo en 10 segundos.** Una sola pregunta de negocio («¿Cuánto cuesta un día de consumo y cuánto se ahorra trasladando el 20 % de la energía consumida en las cuatro horas más caras a las cuatro más baratas?»), nivel, salida, esfuerzo y el chip de datos sintéticos. Los conceptos se enlazan en el bloque 3 con sus títulos y niveles reales (`eda-pasos`, `frecuencia-y-agregacion-temporal`, `storytelling-con-datos`).

**Miniatura real del entregable.** El gráfico es el perfil horario que el proyecto debe producir: la media de `precio_eur_mwh` por hora sobre los 60 días. Se calcula ejecutando `construir.py` sobre el CSV real y coincide con la salida de `factura.py`. Las horas caras (19 a 22) y baratas (12 a 15) salen de ordenar las 24 medias, no de una elección a mano. La leyenda y el pie identifican los intervalos en texto (no solo por color) y hay una alternativa tabular («Ver valores en tabla»).

**Un solo recorrido con 0, 1 y 8 bloques.** El botón principal sigue al primer bloque no hecho; a 0/8 es «Empezar por el encargo», a 8/8 «Revisar entrega». El estado por bloque es interactivo (cicla sin empezar → en curso → hecho) y cada bloque tiene su «Marcar como hecho y seguir». Todo el estado va marcado «Datos de ejemplo» porque es una demostración.

**Datos sin desborde.** El bloque 4 trae las cinco primeras filas reales, el diccionario de las 7 columnas y la licencia, origen y huella SHA-256. Las tablas anchas viven en regiones enfocables con desplazamiento horizontal propio. «Descargar CSV» descarga el fichero completo embebido (byte a byte idéntico al dataset real). «Ver consulta SQL» muestra la consulta y documenta sus 24 grupos; no ejecuta porque el motor SQL es la ola 1 y no debe fingirse.

**Rúbrica visible y plegada.** Por decisión de David, la rúbrica se muestra plegada por defecto (`<details>` cerrado). Trae los 4 criterios reales de P66 con su peso y qué cuenta como logrado, más qué se comprueba solo y qué se autoevalúa.

**Paquete verificable corregido.** El bloque 7 lista el contenido real del ZIP corregido (6 ficheros con sus tamaños), su tamaño (24.533 bytes) y su huella SHA-256. El comando mostrado es el real del README: `cd P66-codigo`, `python factura.py`, `python verificar.py`. Al construir se ejecutó de verdad y `verificar.py` dio 21 comprobaciones OK y «RESULTADO: VERDE» (salida 0).

**Marco común.** Cabecera de una línea a 60 px con marca, navegación en sans, buscar e interruptor de tema. En móvil (≤640 px) queda marca, buscar y tema, y aparece la barra inferior con los cuatro destinos. Pie de una línea. Paleta única de `tokens.css`, sin redefinir colores.

## 2. Criterios medidos

Medidos con Playwright (Chromium sin interfaz) en claro y oscuro, a 1280 y a 390 px. Script: `herramientas\04-proyecto\medir.cjs`. Datos completos: `herramientas\04-proyecto\mediciones.json`.

| Criterio | Umbral | Medido (claro) | Medido (oscuro) | Veredicto |
|---|---|---|---|---|
| Contraste de texto | ≥ 4,5:1 | Mínimo 4,96:1 (etiqueta de KPI sobre fondo suave); cuerpo 15,40:1 | Mínimo 5,37:1 (etiqueta de KPI); cuerpo 13,88:1 | Cumple en 1280 y en 390 |
| Cajas blancas fijas en oscuro | 0 | No aplica (paneles blancos en claro) | 0 | Cumple |
| Cabecera | Una línea, ≤ 64 px, sin mono | 60 px, una línea | 60 px, una línea | Cumple |
| Foco | 0 contornos en `<main>`; anillo en controles | `<main>` outline none; anillo de `tokens.css` | Igual | Cumple |
| Texto de interfaz | 0 `§`, 0 eyebrows, 0 cadenas con ≥2 `·` | 0, 0 y 0 | 0, 0 y 0 | Cumple |
| Barra móvil | Mismos destinos, objetivos ≥44×44 px | Cuatro destinos de 98×60 px a 390 | Igual | Cumple |
| Desbordamiento horizontal | 0 px a 390 y a 1280 | 0 px | 0 px | Cumple |
| Tamaño y red | ≤ 250 KB, sin dependencias de red | 101.110 bytes, un solo HTML que enlaza `tokens.css` local; 0 errores de consola | Igual | Cumple |

Comprobaciones de interacción ejecutadas de verdad (1280, claro): el botón principal nace en «Empezar por el encargo» con el progreso en «0 de 8 bloques hechos»; al marcar el bloque 1 como hecho pasa a «Continuar en el bloque 2» y el progreso sube a 1 de 8; al marcar los ocho pasa a «Revisar entrega» y aparece el botón «Empezar de nuevo»; al pulsarlo pide confirmación («¿Empezar de nuevo? Se borrarán los ocho estados de este proyecto.») y, al confirmar, vuelve a 0/8 con los nombres ARIA actualizados («Estado actual: sin empezar»). La rúbrica nace cerrada. El interruptor de tema alterna a oscuro (fondo `rgb(22, 24, 28)`). La descarga entrega `precios-luz.csv` con 1.441 líneas (cabecera más 1.440 filas), 52.041 bytes y la misma huella que el dataset real. Altura de la página: 6.958 px a 1280 y 10.286 px a 390 (índice plegado en móvil).

Capturas: `capturas\04-proyecto-{1280,390}-{claro,oscuro}.png`, tomadas al inicio (scroll 0, `scroll-behavior` forzado a `auto`), de los primeros 2.000 px de alto. La toma de 390 muestra el inicio 0/8 con «Empezar por el encargo».

## 3. Decisiones resueltas

1. **El cálculo del ahorro.** Resuelto con M-01: se traslada el 20 % de la energía de las horas caras (0,3333 kWh), no el 20 % del día entero. Cifras regeneradas desde `factura.py` y verificadas por `verificar.py` (21 OK, VERDE).
2. **El ZIP y su huella.** Resuelto: el ZIP corregido está en `herramientas\04-proyecto\P66-codigo.zip` (24.533 bytes, sha256 `a8f9adc4…`). El enlace de descarga de la maqueta apunta a ese fichero. El ZIP del producto (`paquetes/P66-codigo.zip` en el repositorio servidor) sigue con el contenido antiguo y debe regenerarse con este mismo paquete: queda anotado como pendiente fuera de esta maqueta.
3. **El nombre de la acción SQL.** En maqueta se usa «Ver consulta SQL» hasta que exista el editor (ola 1). El motor no se finge.
4. **El estado inicial de la demo.** Pasa a 0/8 para que la captura muestre el inicio real del recorrido, no un estado a medias.

## 4. Preguntas abiertas

1. **Regenerar el ZIP del producto.** El paquete corregido vive en la maqueta. Para cerrar M-01 de verdad en el producto hay que reconstruir `recursos/paquetes/P66-codigo.zip` y su entrada en `paquetes.js` con el mismo contenido y huella. Fuera del alcance de esta maqueta.
2. **Editor SQL.** «Ver consulta SQL» muestra la consulta y sus 24 grupos; el editor ejecutable con motor en navegador (y su medición de arranque) llega con la ola 1. Confirmar que esa es la decisión editorial.
3. **El caso real.** Se enlaza «Comparar con el caso real del precio de la luz» en el bloque 8 con `#/casos?id=pvpc-luz`, según la tabla de navegación de la revisión. Si el detalle del caso cambia de id, habrá que ajustar ese enlace.
4. **Persistencia.** El estado por bloque es una demo en memoria (se reinicia al recargar). La persistencia real será la del perfil local (D4); no se simula guardado para no presentar la demo como progreso verdadero.

Marco común aplicado (M-07, M-15, M-16): ver MARCO-COMUN.md.
