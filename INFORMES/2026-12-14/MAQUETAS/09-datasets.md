# 09-datasets — informe de la maqueta del catálogo «Datos para practicar»

Pantalla: `#/datasets`. Lista los **23 conjuntos** sintéticos del portal con nombre, filas, tamaño (KiB), y las acciones «Ver datos», «Consultar en SQL» y «Verificar archivo». Esta es la **segunda pasada**, tras la revisión de Astra (15‑dic‑2026).

## 1. Qué cambió y por qué (M-28, M-32, M-09)

**M-28 · Se quita la repetición y se prioriza lo útil.** La frase «23 conjuntos sintéticos para practicar, licencia CC0‑1.0» aparece **una sola vez**, en la introducción (antes «Licencia» y «Procedencia» repetían dos constantes 23 veces). El **buscador sube** justo tras la introducción. La tabla da prioridad a **nombre, filas, tamaño y acciones**; desaparecen las columnas Licencia/Procedencia y la huella deja de dominar el ancho. La **huella y los bytes exactos quedan plegados bajo «Verificar archivo»**. En vacío se ofrece **«Limpiar búsqueda»** (botón junto al campo y botón en el aviso de cero coincidencias). Cada conjunto tiene las acciones **«Ver datos»** (estado representado: tabla de cinco filas + diccionario) y **«Consultar en SQL»** (enlace a `#/datasets?id=…&vista=sql`).

**M-32 · Tamaño binario en KiB y bytes exactos.** El divisor es 1.024 y la etiqueta es **KiB** (no «KB»). El total muestra **998 KiB (1.022.240 bytes)**; cada conjunto muestra su KiB redondeado en la columna y, en «Verificar archivo», los **bytes exactos** y la huella SHA‑256. Se añadió **«Copiar huella»** con confirmación breve («Copiada») y **selección manual** del texto si no hay portapapeles disponible (abre desde `file://`, donde el portapapeles puede fallar).

**M-09 (parte de 09) · Los reales no se mezclan con los 23.** Una nota bajo la introducción aclara que los datos reales (precio de la luz, F1, fútbol…) se enlazan desde sus **casos** y no entran en este catálogo de práctica. El manifiesto sigue siendo la única fuente de los 23.

## 2. Fuentes

El manifiesto real es `aprender\web\datos\datasets.json` (23 conjuntos), y los CSV los sirve el propio portal en `web\datos\datasets\<id>.csv`. `construir.py` recalcula tamaño y SHA‑256 de cada CSV, compara con el manifiesto (prefijo `sha256:`), extrae las **5 primeras filas** de cada CSV (para «Ver datos») y el **diccionario** de columnas del manifiesto (nombre, tipo y unidad). Resultado: **23/23 huellas coinciden**, 0 ficheros faltantes, 17.700 filas y 1.022.240 bytes (998 KiB).

## 3. Criterios medidos

Medidos con Playwright (`herramientas/09-datasets/capturar-y-medir.cjs`, datos en `mediciones.json`). Contrastes por luminancia WCAG sobre colores computados de elementos reales (11 muestras por configuración).

| Criterio | Umbral | Medido (claro) | Medido (oscuro) | Veredicto |
|---|---|---|---|---|
| Contraste de texto | ≥ 4,5:1 | Mínimo 5,46:1 (pie) | Mínimo 6,36:1 | Cumple |
| Bordes de control | ≥ 3:1 | Borde del campo de búsqueda medido (≥ 3) | Igual | Cumple |
| Cajas blancas fijas en oscuro | 0 | No aplica | 0 | Cumple |
| Cabecera | Una línea ≤ 64 px, sin mono | 60 px, una línea, sans | Igual | Cumple |
| Foco | 0 contorno en `<main>`; anillo en controles | `<main>` none; botón de tema con anillo | Igual | Cumple |
| Texto de interfaz | 0 `§`, 0 eyebrows, 0 ≥2 `·` | 0, 0, 0 | 0, 0, 0 | Cumple |
| Barra móvil | Destinos ≥ 44×44 px | Cuatro, 98×60 px a 390 | Igual | Cumple |
| Desbordamiento | 0 px a 390 y 1280 | 0 px | 0 px | Cumple |
| Tamaño y red | ≤ 250 KB, sin red | 127.454 bytes; 0 errores de consola | Igual | Cumple |

Interacciones verificadas (1280, claro): el contador empieza en «23 conjuntos»; hay 23 «Ver datos», 23 «Consultar en SQL», 23 «Verificar archivo» y 23 «Copiar huella» (una por conjunto; el conteo de 46 en el JSON corresponde a fila de tabla + tarjeta móvil, ambas presentes en el DOM). La página muestra «998 KiB» y «1.022.240 bytes». El botón «Limpiar búsqueda» está oculto al inicio y aparece al escribir. «fraude» deja «1 conjunto»; «Limpiar búsqueda» restaura «23 conjuntos» y vacía el campo; con «zzzzzz» aparece el aviso de vacío con su botón «Limpiar búsqueda». A 390 px la tabla se oculta y se muestran 23 tarjetas, cada una con sus acciones.

Capturas: `capturas\09-datasets-{1280,390}-{claro,oscuro}.png` (primeros 2.000 px de alto, como permite el brief para páginas largas).

## 4. Decisiones y preguntas abiertas para David

1. **La vista previa enseña solo las 8 primeras columnas.** Para conjuntos anchos (p. ej. `pixeles-digitos`, 66 columnas) la tabla de cinco filas muestra las 8 primeras y remite al diccionario, que sí lista todas. Si prefieres la vista previa completa de todas las columnas, es un ajuste de `MAX_COLS_PREVIEW` (sube el tamaño del HTML).
2. **«Consultar en SQL» es un estado representado.** Apunta a `#/datasets?id=…&vista=sql`; el editor SQL común (M‑09) es de la segunda pasada común y no se maqueta aquí.
3. **«Ver datos» también es un estado representado.** Usa `<details>` nativo con las cinco filas y el diccionario; en el producto iría en una ficha o modal. El detalle se pliega/despliega sin red.
4. **Pestaña activa.** «Datos» no es uno de los cuatro destinos fijos; la página no marca pestaña y se orienta por la miga «Inicio › Datos». El pie enlaza a «Casos» (los reales) en lugar del ancla de verificación local, que esta pantalla no tiene.

Marco común aplicado (M-07, M-15, M-16): ver MARCO-COMUN.md.
