# 08-casos — informe de la maqueta de la pantalla «Casos»

Pantalla: `#/casos`. Lista los **7 casos** con análisis sobre datos reales o simulados (el de undercuts y el de fútbol simulado usan datos simulados: pregunta abierta para David si la tarjeta debe llevar una etiqueta «simulado»), cada uno como tarjeta con
título, una cifra real leída de un fichero del repositorio y enlace a su proyecto.

## 1. Decisiones de diseño y por qué

**Los 7 casos y su fuente real.** Cada tarjeta se construye leyendo un fichero del repositorio con el
script `herramientas/08-casos/construir.py`. La cifra grande de cada tarjeta **sale de ese fichero**, no
de una constante escrita a mano; el script también escribe `datos-casos.json` con todo lo leído para poder
contrastarlo:

| Caso (slug) | Fichero leído | Cifra mostrada |
|---|---|---|
| `pvpc-luz` | `proyectos/finanzas/data/resultados.json` (control) | 112,14 €/MWh (precio medio de 2.184 horas) |
| `taxis-nyc` | `proyectos/taxis-nyc/data/resultados.json` | 40.416.525 recogidas (261 zonas, 8.616 horas) |
| `f1` | `proyectos/f1-adelantamientos/data/podio.json` | 85,14 % sin podio (AUC 0,9205) |
| `futbol` | `proyectos/futbol-cyl/data/analisis.json` | 6,69 goles por partido (46.933 equipos-temporada) |
| `airbnb-madrid` | `proyectos/airbnb-madrid/data/resultados.json` | 185,61 €/noche (mediana 150,67 €) |
| `undercuts` | `proyectos/p63-ventana-de-undercut/codigo/resultados/sintetico.json` | 22,59 s de media (ventana 3–5 vueltas) |
| `clasificacion-simulada` | `proyectos/clasificacion-simulada/data/evaluacion.json` | 59,56 % de acierto (+6,27 % sobre Elo) |

**Todo es real, nada marcado como «ejemplo».** Las 7 cifras se pudieron leer de ficheros que ya están en
el repo (ninguna salida falló), así que no hace falta el marcador «ejemplo» que el encargo pide para lo que
no se pueda leer. La nota bajo el h1 lo declara: «Cada cifra se lee de un fichero del repositorio al
construir esta maqueta».

**Una sola cifra por tarjeta, con su fuente.** Cada tarjeta tiene: un asunto corto (chip), el título, una
descripción de una línea, la cifra grande con su unidad y una línea de fuente que cita el fichero exacto
(en `code`) y el valor que se comparó (por ejemplo, el error medio del mejor modelo). Así la cifra no queda
«huérfana»: siempre se ve de dónde sale. El enlace «Ver el caso →» apunta a `#/caso/<slug>`.

**Los títulos salen de los H1 reales de los casos.** Consulté los ficheros `INFORMES/*.html` de cada caso y
adapté sus títulos a formato de tarjeta (más cortos), sin inventar ninguno:
finanzas → «La factura de la luz (PVPC)», taxis-nyc → «Taxis en Nueva York», f1 → «Podio según la parrilla»,
futbol-cyl → «El gol en el fútbol base», airbnb-madrid → «Airbnb en Madrid», undercuts → «La ventana de
undercut», clasificacion-simulada → «Predecir el resultado de un partido».

**Marco común copiado de 04-proyecto.** Cabecera de una línea a 60 px (marca, navegación Temario · Proyectos
· Rutas · Progreso en sans, buscar e interruptor de tema), pie de una línea, barra inferior móvil con los
mismos cuatro destinos y «Saltar al contenido». Paleta única de `tokens.css`, sin redefinir colores. Sin
fuentes ni recursos externos: abre desde `file://`.

**«Casos» no es una de las cuatro pestañas.** La navegación fija tiene cuatro destinos; «Casos» es una
pantalla que cuelga de la portada (`#/casos`). Por eso la maqueta **no marca ninguna pestaña como activa**
(no hay pestaña que le corresponda) y orienta con una miga «Portada / Casos» y un h1 «Casos». Esto se apunta
como pregunta abierta más abajo.

**Números en formato español.** Miles con punto (40.416.525, 46.933) y decimales con coma (112,14, 0,9205),
igual que el resto de maquetas.

**Tarjetas en rejilla adaptativa.** `repeat(auto-fill, minmax(300px, 1fr))`: tres columnas en escritorio y
una columna en móvil, sin desborde. Cada tarjeta es una columna flexible con el enlace anclado abajo, para
que queden alineadas aunque las descripciones tengan distinta longitud.

## 2. Criterios medidos

Medidos con Playwright (Chromium headless) en claro y en oscuro, a 1280 y 390 px de ancho. Script:
`herramientas/08-casos/medir.cjs`. Datos completos: `herramientas/08-casos/mediciones.json`. Los contrastes
se calculan por luminancia relativa WCAG sobre los colores computados de elementos reales (10 muestras por
configuración: cuerpo, navegación, lead, chip, título, cifra, unidad, fuente, enlace y pie).

| Criterio | Umbral | Medido (claro) | Medido (oscuro) | Veredicto |
|---|---|---|---|---|
| Contraste de texto | ≥ 4,5:1 | Mínimo 5,46:1 (pie); cuerpo 15,40:1 | Mínimo 5,85:1 (unidad/fuente); cuerpo 13,88:1 | Cumple |
| Cajas blancas fijas en oscuro | 0 | No aplica (9–10 superficies de panel correctas) | 0 | Cumple |
| Cabecera | Una línea, ≤ 64 px, sin mono | 60 px, una línea, navegación en sans | Igual | Cumple |
| Foco | 0 contornos en `<main>`; anillo en controles | `<main>` outline none; botón de tema con anillo de `tokens.css` | Igual, colores de oscuro | Cumple |
| Texto de interfaz | 0 `§`, 0 eyebrows, 0 cadenas ≥2 `·` | 0, 0 y 0 (también en toda la página) | 0, 0 y 0 | Cumple |
| Barra móvil | Mismos destinos, objetivos ≥44×44 px | Cuatro destinos, cada uno 98×60 px a 390 | Igual | Cumple |
| Desbordamiento horizontal | 0 px a 390 y 1280 | 0 px (`scrollWidth` = `innerWidth`) | 0 px | Cumple |
| Tamaño y red | ≤ 250 KB, sin red | 12.782 bytes, un HTML que enlaza `tokens.css`; 0 errores de consola | Igual | Cumple |

Interacciones ejecutadas de verdad (1280, claro): hay 7 tarjetas y 7 enlaces con las rutas
`#/caso/{pvpc-luz,taxis-nyc,f1,futbol,airbnb-madrid,undercuts,clasificacion-simulada}`; el interruptor de
tema alterna a oscuro (fondo `rgb(22, 24, 28)`) y devuelve `aria-pressed="true"`. Alturas reales de página:
1.690 px a 1280 y 3.356 px a 390.

Capturas: `capturas\08-casos-{1280,390}-{claro,oscuro}.png`. Escritorio: página completa (1.690 px).
Móvil: los primeros 2.000 px de alto (la página mide 3.356 px), tal como permite el brief para páginas
largas; la barra inferior fija queda visible al pie de la captura.

## 3. Lo que no pude resolver y dudas para David

1. **Pestaña activa para «Casos».** La navegación fija son cuatro destinos y «Casos» no está entre ellos.
   Decidí no marcar ninguna pestaña y orientar con la miga «Portada / Casos». Opciones: (a) dejarlo así,
   (b) marcar «Proyectos» como activa y presentar «Casos» como subpestaña, o (c) añadir «Casos» a la
   navegación (rompería la regla de «misma cuatro destinos» del brief). Dime cuál prefieres.
2. **Slug `pvpc-luz` frente a la carpeta `finanzas`.** El caso del precio de la luz vive en
   `proyectos/finanzas/` (el `casos-urls.json` antiguo lo llamaba `finanzas`), pero el encargo lo nombra
   `pvpc-luz`. He usado la ruta `#/caso/pvpc-luz` y leído los datos de `proyectos/finanzas/`. Confirma el
   slug canónico.
3. **«futbol» frente a «clasificacion-simulada».** En el repo hay ambigüedad: `futbol-cyl` tiene datos de
   goles por partido (el caso «El gol en el fútbol base») y `clasificacion-simulada` tiene la predicción de
   resultado. Además, `proyectos/ui-casos/fichas_tres.py` etiqueta como `futbol()` la lectura de
   `clasificacion-simulada/data/evaluacion.json`, lo que parece un cruce heredado. He mapeado por carpetas:
   `futbol` → `futbol-cyl` y `clasificacion-simulada` → `clasificacion-simulada`. Si el mapa canónico es
   otro, se corrige en una línea del script.
4. **Enlace «Cómo se verifica» del pie.** Las otras fichas lo dirigen a un ancla con la sección de
   verificación; esta pantalla no la tiene, así que apunta a `#/` (portada). Si quieres una sección
   «Cómo se verifica» en Casos, la añado.
5. **Captura móvil recortada a 2.000 px.** La página móvil mide 3.356 px; el brief permite capturar los
   primeros 2.000. Si prefieres ver las 7 tarjetas completas en la captura móvil, puedo emitir una captura
   de página completa además de la recortada.
