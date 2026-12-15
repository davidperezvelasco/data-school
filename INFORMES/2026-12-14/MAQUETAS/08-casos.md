# 08-casos — informe de la maqueta de la pantalla «Casos»

Pantalla: `#/casos`. Lista los **7 casos**, cada uno como tarjeta con título enlazado, una cifra real leída de un fichero del repositorio, su población/unidad/periodo y un enlace «Ver el caso de …» con nombre accesible único. Esta es la **segunda pasada**, tras la revisión externa de Astra (15‑dic‑2026).

## 1. Qué cambió y por qué (M-02, M-03, M-27, editorial)

**M-02 · La ventana de undercut ya no muestra el ejemplo sintético.** La tarjeta de undercuts leía `sintetico.json` (22,59 s de media, un dato simulado). Ahora lee el **resultado real** de P63, `proyectos/p63-ventana-de-undercut/codigo/resultados/undercut-real.json`, clave `sensibilidad_horizonte["5"]`:
- Cifra grande: **7,4 % de éxito** (407 duelos, ventana de 5 vueltas, temporadas 2024–2025).
- La simulación del tiempo ganado/perdido en pista se **etiqueta aparte** con un chip «Simulación aparte» y una nota, sin mezclarse con la cifra real.
- Robustez: si falta la fuente, la tarjeta oculta la cifra y avisa «Resultado no disponible»; **nunca** se sustituye por el dato simulado. El `construir.py` envuelve cada lectura en `try/except` y marca `fallo`.

**M-03 · Cada cifra rotula población, unidad y periodo.** Verificado contra las fuentes:
- Fútbol base → «Media de 6,69 goles por partido al inicio de temporada, sobre **84.427 partidos**» (antes decía 46.933 equipos‑temporada). Clave `tramos_temporada[base/inicio]` de `analisis.json`.
- Predicción → «Acierto ML **59,56 %** frente al **56,56 %** de Elo: **+3,00 puntos porcentuales**. Reduce la pérdida logarítmica un **6,27 %** frente a Elo». El 6,27 % ya no se presenta como mejora de acierto: es la reducción relativa de *log‑loss* (`mejora_vs_base_pct`, línea 296 de `evaluar.py`).
- Podio → «85,14 % sin podio en las **5.491 observaciones de prueba desde 2014**» (antes citaba 3.528 podios/1.169 carreras del conjunto completo). Claves `filas_prueba`, `corte` y `tasa_no_podio` de `podio.json`.
- Taxis y Airbnb → el MAE se llama ahora **«error absoluto medio»** con su unidad (3,11 recogidas; 57,91 €).

**M-27 · Ficha y enlaces accesibles.** Título enlazado (`<h2><a href="#/caso/…">`) y enlace con nombre accesible único «Ver el caso de …» (antes siete «Ver el caso» idénticos). La **ficha común** se describe en la sección «Cómo se verifica»: pregunta, conclusión, gráfico o tabla, método, cobertura, límites, licencia y fuente accesible. Las **rutas de fichero salen del cuerpo de la tarjeta** y viven en la sección global «Cómo se verifica», una por caso.

**Editorial 08.** Ids: `pvpc-luz` (presentación), `finanzas` (clave de procedencia, carpeta de la que se lee), `futbol`, `clasificacion-simulada` y **`f1-podio`** para el podio (antes `f1`, que era el id heredado del GP de España). Migas **«Inicio › Casos»**. El titular ya **no dice «datos reales»** de forma absoluta: el lead aclara que cada cifra indica población/unidad/periodo y que la simulación se etiqueta aparte. Se añadió la **sección de verificación global** y una **captura móvil completa** (full‑page) para revisar las siete tarjetas.

## 2. Fuentes (leídas por `construir.py`, volcadas a `datos-casos.json`)

| Caso (slug) | Fichero leído | Cifra mostrada |
|---|---|---|
| `pvpc-luz` | `proyectos/finanzas/data/resultados.json` (control) | 112,14 €/MWh · 2.184 horas de 2024 |
| `taxis-nyc` | `proyectos/taxis-nyc/data/resultados.json` | 40.416.525 recogidas · error absoluto medio 3,11 |
| `f1-podio` | `proyectos/f1-adelantamientos/data/podio.json` | 85,14 % sin podio · 5.491 de prueba desde 2014 · AUC 0,9205 |
| `futbol` | `proyectos/futbol-cyl/data/analisis.json` | 6,69 goles/partido · 84.427 partidos (inicio) |
| `airbnb-madrid` | `proyectos/airbnb-madrid/data/resultados.json` | 185,61 €/noche · error absoluto medio 57,91 € |
| `undercuts` | `proyectos/p63-ventana-de-undercut/…/undercut-real.json` | 7,4 % de éxito · 407 duelos · ventana 5 vueltas · 2024–2025 |
| `clasificacion-simulada` | `proyectos/clasificacion-simulada/data/evaluacion.json` | 59,56 % acierto · +3,00 pp sobre Elo · −6,27 % log‑loss |

## 3. Criterios medidos

Medidos con Playwright (`herramientas/08-casos/medir.cjs`, datos en `mediciones.json`). Contrastes por luminancia WCAG sobre colores computados de elementos reales (10 muestras por configuración).

| Criterio | Umbral | Medido (claro) | Medido (oscuro) | Veredicto |
|---|---|---|---|---|
| Contraste de texto | ≥ 4,5:1 | Mínimo 5,46:1 (pie) | Mínimo 5,85:1 | Cumple |
| Cajas blancas fijas en oscuro | 0 | No aplica | 0 | Cumple |
| Cabecera | Una línea ≤ 64 px, sin mono | 60 px, una línea, sans | Igual | Cumple |
| Foco | 0 contorno en `<main>`; anillo en controles | `<main>` none; botón de tema con anillo | Igual | Cumple |
| Texto de interfaz | 0 `§`, 0 eyebrows, 0 ≥2 `·` | 0, 0, 0 | 0, 0, 0 | Cumple |
| Barra móvil | Destinos ≥ 44×44 px | Cuatro, 98×60 px a 390 | Igual | Cumple |
| Desbordamiento | 0 px a 390 y 1280 | 0 px | 0 px | Cumple |
| Tamaño y red | ≤ 250 KB, sin red | 15.364 bytes; 0 errores de consola | Igual | Cumple |

Interacciones verificadas (1280, claro): 7 tarjetas y 7 enlaces con las rutas
`#/caso/{pvpc-luz,taxis-nyc,f1-podio,futbol,airbnb-madrid,undercuts,clasificacion-simulada}`; los 7 enlaces llevan `aria-label="Ver el caso de …"` único y los 7 títulos están enlazados; la sección «Cómo se verifica» existe con 7 rutas de fichero; la tarjeta de undercut muestra «7,4» (no «22,59») y no hay ninguna tarjeta en estado «Resultado no disponible». Tema alterna a oscuro (`rgb(22, 24, 28)`, `aria-pressed="true"`). Alturas: 2.085 px a 1280 y 4.061 px a 390.

Capturas: `capturas\08-casos-{1280,390}-{claro,oscuro}.png`. La de **móvil es ahora de página completa** (full‑page), para ver las siete tarjetas y la sección de verificación, tal como pide la revisión.

## 4. Decisiones y preguntas abiertas para David

1. **«Simulado» como chip, no como cifra.** El único caso con componente simulado es undercut, y su cifra grande es real; el chip «Simulación aparte» marca la parte simulada (tiempo en pista). `clasificacion-simulada` usa partidos reales (predicción sobre resultados históricos), así que **no** lleva chip de simulado. Si prefieres marcar también `clasificacion-simulada` como «simulado» por su nombre, es un cambio de una línea.
2. **La ficha `#/caso/<slug>` no está maquetada.** En 08 describo su estructura común (pregunta, conclusión, gráfico/tabla, método, cobertura, límites, licencia, fuente), pero el detalle concreto de cada caso no forma parte de esta maqueta. Si lo quieres, habría que maquetar `#/caso/pvpc-luz` como ejemplo.
3. **Pestaña activa.** «Casos» no es uno de los cuatro destinos fijos; la página no marca ninguna pestaña y se orienta por la miga «Inicio › Casos». Se mantiene la duda previa de si conviene apoyarla en «Proyectos».
4. **`finanzas` como clave de procedencia.** La tarjeta PVPC muestra `pvpc-luz` como slug de presentación; la carpeta `finanzas` se conserva como origen del fichero en «Cómo se verifica». Si el slug canónico de presentación es otro, se corrige en una línea.

Marco común aplicado (M-07, M-15, M-16): ver MARCO-COMUN.md.

Resuelto 15/12 (D-053): la etiqueta «simulado» solo acompaña a cifras sintéticas; el caso `clasificacion-simulada` usa partidos reales y su nombre se refiere al método Monte Carlo.
