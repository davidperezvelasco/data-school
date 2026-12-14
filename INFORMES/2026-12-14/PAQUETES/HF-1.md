# HF-1 · Arreglos quirúrgicos publicables de «Muestra» (Data School)

Agente de ingeniería frontend. Fecha: 2026-12-14. Ámbito: solo `sitio\`, `scripts\`,
`casos-urls.json` y la `web\` generada de `F:\Proyectos\ProyectoServidor\aprender`.
Sin commits, sin despliegue, sin tocar `contenido\` ni el portfolio.
Todas las cifras de este informe salen de comandos ejecutados en esta sesión
(salidas guardadas en `PAQUETES\HF-1\antes\` y `PAQUETES\HF-1\despues\`).

## Resumen

Los fallos verificados del encargo están corregidos o reconciliados:
renombrado PVPC con redirección (B-01), cifras PVPC recalculadas (B-02),
contraste en oscuro (B-04), foco en `<main>` (B-07), textos (B-10, B-17, B-18, B-19),
cabecera en una línea (B-15), bloque de examen ocultado (B-09), cuenta antigua
sustituida en todos los ficheros propios y reconciliación de F1 solo lectura (B-03).
Ninguna prueba que pasaba antes falla después (detalle en «Medición»).

## Tabla de arreglos (Before | After | Why)

| Arreglo | Before | After | Why |
|---|---|---|---|
| B-01 Caso PVPC | `sitio\casos\finanzas.html` era el análisis PVPC; ruta SPA `#/caso/finanzas` con migas «Finanzas» | `sitio\casos\pvpc-luz.html` (canónico, mismo contenido) y `sitio\casos\finanzas.html` como redirección limpia (meta refresh + canonical + enlace manual); ruta nueva `#/caso/pvpc-luz` y `#/caso/finanzas` sigue funcionando como alias; migas «Precio de la luz (PVPC)» | El nombre «finanzas» es engañoso para un análisis de la factura de la luz; no se rompen enlaces externos. No se tocó nada de lo que «finanzas» que no es PVPC: ruta de temario «Finanzas y mercados», panel sintético `PANELES.finanzas`, textos de finanzas cuantitativas ni el nombre del script de proceso `proyecto-finanzas.mjs` (solo se actualizó su comentario de cabecera) |
| B-01 Generador y URLs | `exportar-caso-html.mjs` escribía `web\casos\finanzas.html`; `casos-urls.json` y `comprobar-urls-casos.mjs` apuntaban a `finanzas`; `capturar-proyecto.mjs` documentaba `finanzas` | Generador escribe `web\casos\pvpc-luz.html` (y la copia posterior desde `sitio\casos` deja la versión escrita a mano y la redirección); `casos-urls.json` con id `pvpc-luz`; comprobador y capturador actualizados | Un solo nombre canónico en todo el pipeline de publicación |
| B-02 Cifras PVPC | «2.184 filas de 91 días de enero a marzo más la hora 0 del 1 de abril»: 91 × 24 = 2.184, más una hora de más | «2.183 horas de enero a marzo, más la hora 0 del 1 de abril, 2.184 filas en total», con las dos medias (112,14 €/MWh sobre 2.184 filas; 112,17 €/MWh sobre 2.183 horas) y el análisis completo sobre las 2.184 filas | La frase anterior sumaba una hora inexistente porque el 31 de marzo tiene 23 horas (cambio de horario). Misma corrección aplicada en las dos frases equivalentes del generador |
| B-04 Oscuro: tarjetas «Cómo funciona» | `background: #fff` fijo con texto claro del tema: 1,28:1 en oscuro | `background: var(--fondo-panel)`; número de paso con texto `var(--fondo)` sobre el acento: 12,75:1 y 8,20:1 en oscuro | Token del tema en claro y oscuro; contraste ≥ 4,5:1 en ambos |
| B-04 Oscuro: diagrama P20 | `.bi-nodo` con fondo `#fff`: 1,28:1; `.bi-kpi` blanco sobre verde menta: 2,17:1 | `.bi-nodo` y `.bi-pasos-secuencia li` con `var(--fondo-panel)`; `.bi-kpi` con texto `var(--fondo)`: 12,75:1 y 8,20:1 en oscuro | Mismo defecto y misma corrección por token |
| B-04 Oscuro: píldora «Todos (63)» | `button.boton.activo` ganaba por especificidad con blanco sobre verde menta: 2,17:1 en oscuro (6,07:1 en claro) | Texto `var(--fondo)` sobre el acento: 8,20:1 en oscuro y 5,81:1 en claro | La regla posterior con tokens de rol perdía por especificidad; se corrige en la regla que manda |
| B-07 Foco en `<main>` | Al cambiar de ruta, `principal.focus()` + `:focus-visible` pintaba un marco sólido de 3 px alrededor de todo `<main>` | `#principal:focus { outline: none; }`; el foco programático se mantiene en `<main>` y el anillo de foco de los controles interactivos no cambia | El contorno gigante es ruido visual en cada navegación; el foco sigue yendo al contenido para teclado y lector de pantalla |
| B-15 Cabecera | «DS Data School» en 2 líneas a 1280 px (alto medido 66,4 px) | `white-space: nowrap` en `#barra-superior .marca-titulo`: 1 línea a 1280 y a 390 | Sin tocar el resto del diseño ni la barra móvil |
| B-10 «sintetico» | La etiqueta de origen de las tarjetas de datasets mostraba «sintetico · CC0-1.0» (23 conjuntos) | Se muestra «sintético» en tarjeta, detalle y procedencia; la clave de datos `origen: "sintetico"` no cambia (vive en `datos\generar-datasets.mjs`, fuera de mi propiedad, y otros ficheros la consumen). También corregido el texto visible «(corpus sintetico)» de `salidas-paquetes.js` | Errata ortográfica visible; corrección solo en presentación |
| B-17 Laboratorios | «L01 · Unidades y ingresos» | «Unidades e ingresos» (en `lab01` y en la meta editorial) | «Y» ante sonido /i/ pasa a «e» |
| B-18 Buscar | «Nivel: todas» | «Nivel: todos» (la faceta de ruta sigue diciendo «todas») | Concordancia con «nivel» |
| B-19 Temario | «Antes hace falta: ninguno: se empieza aquí.» (doble dos puntos) | «Antes hace falta: ninguno, se empieza aquí.» | La plantilla ya pone el primer dos puntos |
| B-09 Progreso | Primer bloque: «Fecha del examen (opcional)» con un `input type="date"`, resto de otro proyecto | Bloque eliminado de la vista `#/progreso`; se conserva la lógica (`diasHastaExamen`, `intervaloDe`, guardián del campo) | Data School no tiene examen. Dependencias comprobadas: `diasHastaExamen()` se usa en la programación de repasos (`app.js:2793` y `:3138` en la numeración anterior) y el guardián del campo ya tolera su ausencia (`if (campoExamen)`); ninguna prueba referencia el campo. Ojo: una preferencia `pref.examen` guardada antes seguiría aplicando el tope de programación sin UI para cambiarla (ver «Pendientes») |
| Cuenta antigua | 45 apariciones de la cadena de la cuenta antigua en 16 ficheros propios (URLs `github.io`, `github.com`, comentarios, script de publicación y sus credenciales git) | Sustituidas por `davidperezvelasco` en `sitio\`, `scripts\` y `casos-urls.json`; comprobado con petición HEAD: raíz, `/casos/finanzas.html` y `/casos/f1.html` en la cuenta nueva responden 200 | La cuenta antigua devuelve 404; sin el cambio, todo enlace publicado apunta a ninguna parte |

## B-02 · Recálculo PVPC (comando ejecutado)

Script `PAQUETES\HF-1\pvpc.py` sobre `datos\reales\precios-luz-2024.csv`; salida en
`antes\pvpc.txt`:

```text
n_total=2184 n_trim=2183 extra=[{'fecha': '2024-04-01', 'hora': '0', 'precio_eur_mwh': '55.34'}]
media_total=112.143297
media_trim=112.169317
mediana_total=109.5650 min=33.82 max=318.42
dias_total 92 2024-03-31 23 2024-04-01 1
trim_days 91
```

Es decir: 2.184 filas; 2.183 del trimestre (91 días, con 23 horas el 31 de marzo)
más la hora 0 del 1 de abril (55,34 €/MWh). Media 112,143 → 112,14 €/MWh sobre
2.184 filas; 112,169 → 112,17 €/MWh sobre 2.183 horas. El resto de cifras del caso
no cambia porque el análisis se sigue calculando sobre las 2.184 filas: mediana
109,56 (el KPI «112,1 €» es la media total redondeada a un decimal y sigue siendo
correcto), mínimo 33,82 y máximo 318,42 verificados en el mismo comando. El
generador imprime «casos/pvpc-luz.html · 10022 B · 2184 filas · 24 barras de hora».

## B-03 · Reconciliación F1 (solo lectura, sin editar)

Hay **tres** análisis distintos con nombre F1; conviene no confundirlos:

| Análisis | Datos | Qué calcula | Dónde vive |
|---|---|---|---|
| Portfolio (fuera de mi propiedad) | 25.958 salidas históricas | Movimiento parrilla → meta y 51,2 % de abandonos | Texto del portfolio (`data-school-02`), citado en la revisión `REVISION-neon.md` B-03 |
| Caso publicado `casos/f1.html` | 26.313 filas piloto-carrera de Jolpica 1950–2026; 25.997 con parrilla y meta válidas; se excluyen parrilla 0 o > 30 | Probabilidad de podio (puesto 1–3, 3.528 casos): mejor método HistGradientBoosting solo parrilla, log loss 0,2489 frente a 0,2540 de la frecuencia por bloque; entrenamiento hasta 2013 y prueba desde 2014 | `sitio\casos\f1.html:89,113-116,132` |
| Ficha SPA `#/caso/f1` | Una sola carrera: Gran Premio de España 2024 (`datos\reales\f1-espana-2024-*.csv`: resultados, paradas y 1.309 tiempos de vuelta) | Posiciones ganadas (parrilla − posición, excluyendo parrilla 0), paradas y coste de parar | `scripts\paneles.mjs:290-394` (`f1Real`), `scripts\proyecto-f1.mjs`, `fichaF1` en `app.js` |

Comprobaciones hechas: en `datos\reales\` solo hay tres CSV de F1, todos del Gran
Premio de España 2024 (listado completo en la sesión: 15 ficheros, ninguno con
25.958 o 25.997 filas); `proyecto-f1.mjs` y `paneles.mjs` trabajan solo sobre esa
carrera; la única aparición de «25.997» y «0,2489» en el proyecto es el propio
`casos/f1.html`. **Conclusión: el caso publicado que enlaza el portfolio describe
el análisis de podio (log loss 0,2489 sobre 25.997 filas), no el de movimiento y
abandonos.** Las cifras 25.958 y 51,2 % no son reproducibles desde este proyecto:
no hay ningún fichero de datos ni script en `aprender` del que salgan. La
reconciliación pendiente es del portfolio (apunta su `casoUrl` a un estudio
distinto del que narra), y queda fuera de mi propiedad.

## Medición antes / después

### Pruebas (`npm run build`, `npm test`, `npm run test:tipografia`, `npm run test:usabilidad`, `npm run test:estados`)

Las tres pruebas de navegador necesitan el binario headless de Playwright 1.64.1,
que no estaba instalado (solo había revisiones 1193–1259). Enlazé la revisión
1259 en la ruta esperada de `%LOCALAPPDATA%\ms-playwright` (unión de directorios,
sin descargar nada) y las tres pruebas pudieron correr **antes y después** en
igualdad de condiciones. Node usado: v24.19.0 (el proyecto pide ≥ 24; el encargo
decía 20+, sin conflicto).

| Prueba | Antes | Después | Veredicto |
|---|---|---|---|
| `npm run build` | Pasa. `web\`: 52.622.161 bytes, 546 ficheros | Pasa. `web\`: 52.788.544 bytes, 547 ficheros (+1: `casos/pvpc-luz.html`; la diferencia de bytes incluye también cambios de contenido de otros agentes durante la sesión) | Sin regresión |
| `npm test` | Pasa (142 comprobaciones del servidor, 0 fallos; humo de nube correcto) | Pasa (idéntico) | Sin regresión |
| `test:tipografia` | 65/70, 5 fallos previos (medida de lectura en portada e índice de paquetes y escala h3) | 65/70, los mismos 5 fallos | Sin regresión; previos |
| `test:usabilidad` | 118/132 (14 fallos) | 119/132 (13 fallos): el conjunto «después» es un subconjunto estricto del «antes» (desaparece «T16-1 · un único botón antes de la ayuda offline») | Sin regresión; mejora neta no atribuible con certeza a este paquete (coincide con cambios concurrentes de contenido) |
| `test:estados` | Falla por timeout previo: el botón `[data-proyecto-filtro="area"][data-valor="datos"]` «no es visible» al hacer clic (48 reintentos) | Mismo `TimeoutError`, mismo selector (57 reintentos) | Fallo previo idéntico, no causado por estos arreglos |

Nota de proceso: a mitad de la sesión, dos agentes que editan `contenido\`
añadieron tres fichas nuevas en `f08\` que rompían la validación de
`generar.mjs` (tags, resumen y quiz fuera de contrato) y el build completo se
quedó bloqueado durante un tiempo. No toqué `contenido\`; reconstruí
temporalmente los pasos posteriores del build (datasets → paneles → caso →
paquete) para poder medir, y cuando los autores corrigieron sus fichas el build
oficial completo volvió a pasar y repetí sobre él la medición de contraste, las
capturas y las pruebas. Salidas en `despues\build.txt` (fallo ajeno) y
`despues\build2.txt` (build oficial correcto).

### Contrastes y comportamiento medidos con Chromium (getComputedStyle)

Sonda en `PAQUETES\HF-1\medir.mjs`; datos completos en `antes\contrastes.json` y
`despues\contrastes.json`. Tema claro y oscuro, a 1280 y a 390 px (los valores
son idénticos en ambos anchos):

| Elemento | Antes (claro / oscuro) | Después (claro / oscuro) | Exigencia |
|---|---|---|---|
| Tarjetas «Cómo funciona» (texto de la tarjeta) | 16,07:1 / **1,28:1** | 16,07:1 / 12,75:1 | ≥ 4,5:1 texto |
| Tarjetas «Cómo funciona» (párrafo) | 5,70:1 / **2,79:1** | 5,70:1 / 5,85:1 | ≥ 4,5:1 texto |
| Número de paso (`li::before`) | 6,07:1 / **2,17:1** | 5,81:1 / 8,20:1 | ≥ 4,5:1 texto |
| Nodos `.bi-nodo` de P20 | 16,07:1 / **1,28:1** | 16,07:1 / 12,75:1 | ≥ 4,5:1 texto |
| KPI `.bi-kpi` de P20 | 6,07:1 / **2,17:1** | 5,81:1 / 8,20:1 | ≥ 4,5:1 texto |
| Píldora activa «Todos (63)» | 6,07:1 / **2,17:1** | 5,81:1 / 8,20:1 | ≥ 4,5:1 texto (y ≥ 3:1 como interfaz) |
| Logotipo a 1280 px | 2 líneas (alto 66,4 px, `white-space: normal`) | 1 línea (`nowrap`) | Sin salto |
| Foco tras cambio de ruta | `activeElement = principal`, `outline: solid 3px` | `activeElement = principal`, `outline: none` | Sin recuadro en `<main>`; foco conservado |

En claro ningún contraste baja de 5,70:1 (la píldora, el número de paso y el KPI
bajan de 6,07 a 5,81 porque el texto pasa a ser el color papel del tema en vez de
blanco puro; siguen por encima de 4,5:1).

### Verificaciones puntuales después

- Redirección: abrir `sitio/casos/finanzas.html` termina en `pvpc-luz.html`
  (`despues\redir.txt`); título del caso: «¿Cuánto ahorra mover el consumo de la
  luz? · proyecto de datos (Data School)».
- Rutas SPA: `#/caso/pvpc-luz` y `#/caso/finanzas` enseñan ambas la ficha
  («La factura de la luz») y las migas dicen «Precio de la luz (PVPC)».
- Textos (sonda HTTP en `despues\textos.txt`): «Nivel: todos» presente y
  «Nivel: todas» ausente en `#/buscar`; «Antes hace falta: ninguno, se empieza
  aquí.» sin doble dos puntos en `#/temario`; «Unidades e ingresos» sin la forma
  vieja en `#/laboratorios`; sin «Fecha del examen» en `#/progreso`; «sintético»
  y ningún «sintetico · CC0» en `#/datasets`.
- Cuenta nueva: raíz, `/casos/finanzas.html` (aún sin redesplegar: sirve el
  contenido anterior) y `/casos/f1.html` responden **200**. Cuando se redespliegue,
  `finanzas.html` servirá la redirección y `pvpc-luz.html` el caso.
- Sintaxis: `node --check` correcto en `app.js`, `laboratorios.js`,
  `exportar-caso-html.mjs` y `comprobar-urls-casos.mjs` (además del build y las
  pruebas, que los ejercitan).

### Capturas

16 antes + 16 después en `PAQUETES\HF-1\antes\` y `PAQUETES\HF-1\despues\`
(portada, `#/proyectos`, ficha P20 y caso PVPC —antes `finanzas.html`— a
1280×900 y 390×844, en claro y oscuro; en portada y P20 la captura se hace con
el bloque corregido centrado en pantalla).

## Ficheros tocados

21 ficheros modificados y 1 nuevo (`git diff --stat` sobre lo propio: 21 files
changed, 84 insertions(+), 342 deletions(-); el grueso de las delecciones es la
sustitución del caso PVPC por la redirección). Nada confirmado en git.

- `sitio\app.js`: enlaces y slug del caso PVPC, alias de ruta, migas, guardia de
  la ficha, «Nivel: todos», «ninguno, se empieza…», origen «sintético» visible,
  eliminación del bloque de examen.
- `sitio\estilo.css`: foco de `#principal`, `.boton.activo`/`.primario`,
  `.portada-pasos`, `.bi-nodo`, `.bi-pasos-secuencia li`, `.bi-kpi`, logo nowrap.
- `sitio\laboratorios.js`: «Unidades e ingresos» (x2).
- `sitio\salidas-paquetes.js`: «(corpus sintético)».
- `sitio\marca.js`: URL de la cuenta nueva.
- `sitio\casos\pvpc-luz.html` (**nuevo**, es el antiguo `finanzas.html` movido):
  frase de recuento y medias corregidas; pie con la URL canónica nueva.
- `sitio\casos\finanzas.html`: sustituido por la redirección a `pvpc-luz.html`.
- `sitio\casos\airbnb-madrid.html`, `clasificacion-simulada.html`, `f1.html`,
  `futbol.html`, `taxis-nyc.html`, `undercuts.html`: solo la URL de «Versión
  publicada» a la cuenta nueva.
- `scripts\exportar-caso-html.mjs`: salida `pvpc-luz.html`, pie con rutas
  nuevas, frases de recuento corregidas, comentarios.
- `scripts\comprobar-urls-casos.mjs`, `scripts\capturar-proyecto.mjs`: id y URL
  `pvpc-luz` (+ cuenta nueva).
- `scripts\proyecto-finanzas.mjs`: solo el comentario de cabecera (la ruta pasa
  a `#/caso/pvpc-luz`); el nombre del script se conserva a propósito.
- `scripts\generar-tarjeta-og.mjs`, `scripts\probar-buscador.mjs`,
  `scripts\probar-portada.mjs`, `scripts\publicar-github-pages.ps1`: cuenta nueva.
- `casos-urls.json`: cuenta nueva en las 15 URLs y entrada del caso PVPC
  renombrada (id, ruta SPA y HTML).
- `web\`: regenerada con `npm run build` (incluye `web\casos\pvpc-luz.html` y la
  redirección `web\casos\finanzas.html`).

## Pendientes y bloqueos

1. **Despliegue**: hasta que el coordinador publique, el sitio en la cuenta nueva
   sigue sirviendo la versión anterior (la raíz y los casos responden 200, pero
   `pvpc-luz.html` y la redirección aún no existen allí). Nada que hacer desde
   este paquete: prohibido publicar.
2. **`pref.examen` invisible (B-09)**: se oculta la interfaz, pero si alguien
   guardó antes una fecha de examen, `diasHastaExamen()` sigue aplicando el tope
   de programación en `intervaloDe` sin pantalla para cambiarla. Limpieza
   completa sugerida para el paquete de rediseño: retirar la preferencia y las
   dos llamadas, o restaurar un bloque con sentido propio de Data School.
3. **`.panel` con fondo `#fff` fijo** (`estilo.css:3205`): mismo patrón que B-04
   en los paneles de proyectos, pero no estaba en la lista de elementos del
   encargo; no lo he tocado. Es el primer candidato a corregir con el mismo
   criterio de tokens.
4. **B-14 no ejecutado**: la fila estaba en la lectura obligada, pero ninguna de
   las 10 tareas lo incluye (navegación de vuelta en casos, leyendas, eje Y,
   huérfanos…): queda para el rediseño, tal como pide el encargo.
5. **Fallos previos que siguen**: tipografía 65/70 (5 fallos de medida de
   lectura/escala) y `test:estados` (timeout al pulsar el filtro de área
   «Datos» en `#/proyectos`). Eran previos al paquete, están fuera de la lista
   de arreglos y no han empeorado.
6. **PVPC en el portfolio**: el texto del portfolio (fuera de mi propiedad)
   afirma 2.183 horas y media 112,17 €/MWh, que es la media del trimestre sin
   la hora del 1 de abril; el caso publicado da ahora ambas medias y explicita
   sobre qué filas se calcula el análisis, así que la discrepancia queda
   explicada en el propio caso, pero el texto del portfolio no se ha tocado.
7. **`proyecto-finanzas.mjs` conserva su nombre**: es el script de proceso del
   caso PVPC y su URL de descarga (`descargas/proyecto-finanzas.mjs`) dejaría
   de funcionar si se renombrara sin redirección; el encargo no pedía
   renombrarlo. La ruta SPA y el HTML sí tienen nombre nuevo.
8. **Bloqueo transitorio ajeno (resuelto)**: durante la sesión el build
   completo estuvo bloqueado por errores de validación en tres fichas nuevas
   de `contenido\f08\` de otros agentes. No toqué `contenido\`; el build final
   pasa con sus correcciones ya aplicadas.
