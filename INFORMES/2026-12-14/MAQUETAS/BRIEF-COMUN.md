# Maquetas de Data School — reglas comunes (14/12/2026)

Lee este fichero entero antes de empezar. Cada agente hace **una sola pantalla**. Cinco agentes trabajan en
paralelo en la misma carpeta, así que **no toques los ficheros de las otras pantallas ni `tokens.css`**.

## Qué se pide

Una maqueta HTML interactiva, viva y navegable, de una pantalla de Data School, con el nivel de acabado de un
producto serio de aprendizaje (referencia de calidad: OpoFuente, el proyecto hermano de David). No es un
boceto gris: es lo que David va a ver y a aprobar antes de que se construya. Idioma de la interfaz: **español**.

Carpeta de trabajo (todo va aquí): `F:\Proyectos\data-school\INFORMES\2026-12-14\MAQUETAS\`

- Tu HTML: `NN-nombre.html` (el nombre te lo da tu encargo). Un solo fichero, con su CSS y JS dentro, que
  enlaza `tokens.css` con `<link rel="stylesheet" href="tokens.css">` y NO redefine colores ni tamaños base.
- Tus capturas, en `capturas\`: `NN-nombre-1280-claro.png`, `NN-nombre-1280-oscuro.png`,
  `NN-nombre-390-claro.png`, `NN-nombre-390-oscuro.png` (1280×900 y 390×844, página completa o, si es larga,
  los primeros 2 000 px de alto).
- Tu informe breve: `NN-nombre.md` con (1) qué decisiones de diseño tomaste y por qué, (2) la tabla de
  criterios de abajo con el valor **medido** de cada uno, (3) lo que NO pudiste resolver o dudas para David.

## Identidad visual (decidida por David, no se discute)

Una sola paleta: la del producto, «papel y cuaderno». Está en `tokens.css` (copia de
`aprender\sitio\estilo.css`). Usa **solo** variables (`var(--fondo)`, `var(--acento)`, …). Claro por defecto;
oscuro con `<html data-tema="oscuro">` (y también respeta `prefers-color-scheme`). Pon un interruptor de tema
funcional en la cabecera (alterna `data-tema` claro/oscuro). Titulares en serif (`--serif`), interfaz en
sans (`--sans`), código en mono (`--mono`) **solo para código y datos**, nunca en la navegación ni en etiquetas.
Sin fuentes ni librerías externas, sin CDN, sin imágenes remotas: todo local, abre con doble clic desde `file://`.
Gráficos: SVG en línea, con los colores `--fig-*` o `--acento`, con ejes, unidades y leyenda legibles en claro y
oscuro.

## Marco común de la aplicación (idéntico en las cinco maquetas)

- Cabecera de **una sola línea, ≤ 64 px**: marca «Data School» (a la izquierda), navegación **Temario ·
  Proyectos · Rutas · Progreso** (sans, sin mono), a la derecha buscar (un botón con icono SVG y etiqueta
  accesible) e interruptor de tema. Sin eyebrows, sin `§`, sin cadenas con dos o más `·` en el texto de interfaz.
  La pestaña activa se ve (subrayado o fondo suave) y lleva `aria-current="page"`.
- Barra inferior en móvil (≤ 640 px) con **los mismos cuatro destinos**, objetivos táctiles ≥ 44×44 px, icono
  SVG + etiqueta. En móvil la cabecera superior se queda con marca, buscar y tema.
- Pie discreto: una línea (proyecto personal, datos sintéticos CC0 o reales con licencia indicada, enlace a «Cómo
  se verifica»).
- Un enlace «Saltar al contenido» al principio; `<main id="principal" tabindex="-1">` **sin contorno** al
  recibir el foco; en todos los controles, anillo de foco visible (`var(--foco-anillo)`).
- Semántica real: `header`, `nav`, `main`, `footer`, un único `h1`, encabezados en orden, `button` para
  acciones y `a` para navegar, etiquetas en los campos, `alt`/`aria-label` donde haga falta.

## Criterios medibles (se miden y se anotan en tu informe; sin medir no cuenta)

| Criterio | Umbral |
|---|---|
| Contraste de texto | ≥ 4,5:1; elementos de interfaz (bordes de control, iconos) ≥ 3:1; 0 cajas de fondo blanco fijo en oscuro |
| Cabecera | una línea, ≤ 64 px, sin mono en la navegación |
| Foco | 0 contornos sobre `<main>`; anillo visible en los controles |
| Texto de interfaz | 0 `§`, 0 eyebrows en mayúsculas pequeñas, 0 cadenas con ≥ 2 `·` |
| Barra móvil | mismos cuatro destinos que escritorio, objetivos ≥ 44×44 px |
| Desbordamiento horizontal | 0 px a 390 y a 1280 (`document.documentElement.scrollWidth <= innerWidth`) |
| Tamaño | un solo HTML ≤ 250 KB, sin dependencias de red |

Mide con Playwright: está instalado en `F:\Proyectos\ProyectoServidor\aprender\node_modules` (usa
`require('F:/Proyectos/ProyectoServidor/aprender/node_modules/playwright')`; el navegador es Chromium
headless, ya instalado en `%LOCALAPPDATA%\ms-playwright`; si falta una revisión, **no descargues nada**: enlaza
otra ya instalada o avisa en tu informe). Calcula los contrastes con un script (luminancia relativa WCAG) sobre
los colores calculados de los elementos reales, no a ojo. Pon tus scripts de medición y captura en
`MAQUETAS\herramientas\NN-nombre\` (no en el sistema de archivos temporal).

## Datos reales, nada inventado

Todo número, nombre o salida que aparezca tiene que ser **real y comprobable**; si no existe, se escribe sin
cifra. Fuentes reales:

- Cifras publicables (de `F:\Proyectos\data-school\INFORMES\2026-12-14\CIFRAS.md`): 464 conceptos; 462 con
  código ejecutado; 23 datasets sintéticos CC0 en el portal; 63 proyectos con paquete verificable; 7 casos reales;
  13 fases f00 a f12.
- Conceptos: `F:\Proyectos\ProyectoServidor\aprender\contenido\f00 … f12\*.md` (título, resumen, nivel, bloques
  de código). Salidas ejecutadas reales: `F:\Proyectos\ProyectoServidor\aprender\.verificacion\salidas\`.
- Proyectos guiados y rutas: `F:\Proyectos\ProyectoServidor\aprender\contenido\` y `…\web\datos\` (índices
  generados); aspecto actual del producto como referencia de contenido (no de diseño):
  `F:\Proyectos\ProyectoServidor\aprender\web\index.html` y `sitio\app.js`.
- Datasets: `F:\Proyectos\data-school\datasets\` y `F:\Proyectos\ProyectoServidor\aprender\web\datos\datasets\`.
- Caso del precio de la luz (PVPC): 2.184 filas = 2.183 horas del primer trimestre de 2024 + la hora 0 del
  1 de abril; media 112,14 €/MWh con las 2.184 filas y 112,17 con las 2.183.

El progreso del usuario en la maqueta es una **demostración con estado ficticio claramente marcado como
ejemplo** («Datos de ejemplo»), nunca presentado como estadística real.

## Lo que ya sabemos que está mal hoy (no lo repitas)

Cabecera de dos líneas con navegación en mono; marcas `§` y eyebrows decorativos; tres paletas distintas; cajas
blancas fijas en modo oscuro; tarjetas con tres o cuatro bloques de la misma importancia (la portada no dice qué
hacer); etiquetas de nivel ilegibles en oscuro (azul oscuro sobre negro); métricas «huérfanas» sueltas; filtros
que se pierden al volver; exceso de texto en mono; tablas sin versión móvil.

## Qué NO tocar

No edites nada fuera de `MAQUETAS\`. No toques ni `tokens.css` ni las maquetas de otros agentes ni el código del
producto (`aprender\sitio`). No hagas `git add`, `git commit`, `git push` ni publiques nada: de eso se encarga
quien te coordina. No instales paquetes ni descargues nada de la red.

## Cómo informar

Cuando termines, tu último mensaje debe decir: rutas de tu HTML, capturas e informe; el resultado de cada criterio
medido (valor y veredicto); y lo que dejaste sin resolver. Sé honesto: si un criterio no se cumple, dilo.
