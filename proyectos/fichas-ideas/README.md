# Fichas del lote de ideas · 16 proyectos, 1 ruta y lo que se descarta

**Qué es esta carpeta.** Las fichas de los **16 proyectos** que salieron del lote de ideas que David
trajo de Instagram (data science, cuant, machine learning, F1 y fútbol), revisadas una a una el
**2026-11-05**. Cada ficha fija qué construir, con qué datos, con qué API real, en qué orden, cuánto
cuesta en horas, qué se entrega y cómo se evalúa. La idea que **no** era un proyecto —el «Roadmap ML
Engineer en 4 mundos»— se convirtió en rutas de aprendizaje: [`../RUTAS-ML-ENGINEER.md`](../RUTAS-ML-ENGINEER.md).

**Qué son y qué no son.** Son **enunciados verificables**, no implementaciones: aquí no hay código de
los proyectos. El código, los datos derivados y los resultados los produce quien resuelve la ficha. Un
enunciado que no se puede comprobar no entra: por eso cada una declara un criterio de terminado
observable y una rúbrica con pesos.

**Coherencia con el portal.** Las fichas usan los **ids del catálogo vivo** del portal `aprender`
(`sitio/proyectos.js`, 54 proyectos): **P49–P64**. De ahí salen, literales, el título, la ruta, el
nivel, los roles, las horas, el entregable, el dataset, la API, el criterio de terminado, el roadmap de
tres fases, los hitos y los pesos de la rúbrica. Lo que se escribe aquí no puede desviarse del
catálogo: lo comprueba la puerta.

## Índice de las 16 fichas

Roles: **CD** = científico de datos · **DE** = ingeniero de datos · **IA** = ingeniero de IA. Las horas
son el `tiempoHoras` del catálogo, no una promesa.

| Ficha | Proyecto | Nivel | Roles | Horas | Dataset local | API real |
| --- | --- | --- | --- | ---: | --- | --- |
| [P49](p49-empresa-y-sector-con-ratios.md) | Análisis de una empresa y su sector, con ratios | intermedio | CD, DE | 10 | `precios-empresa` | `alpha-vantage`, `sec-edgar` |
| [P50](p50-modelo-financiero-tres-estados.md) | Modelo financiero de 3 estados con escenarios | avanzado | CD, DE | 14 | `fundamentales-empresa` | `sec-edgar` |
| [P51](p51-valoracion-dcf-y-comparables.md) | Valoración: DCF, comparables y rango objetivo | avanzado | CD | 14 | `fundamentales-empresa` | `sec-edgar`, `fred` |
| [P52](p52-riesgo-de-credito.md) | Riesgo de crédito: ratios, scoring y probabilidad de impago | avanzado | CD, DE | 12 | `credito-empresas` | `sec-edgar` |
| [P53](p53-dashboard-de-cartera.md) | Dashboard de cartera: asignación, riesgo y benchmark | intermedio | DE, CD | 10 | `cartera-acciones` | `alpha-vantage`, `fred` |
| [P54](p54-simulador-de-dados.md) | Simulador de dados: 100.000 tiradas contra el valor esperado | básico | CD | 5 | datos propios | — |
| [P55](p55-simulador-de-kelly.md) | Kelly: qué pasa apostando 5 %, 20 % y 60 % de la banca | básico | CD | 6 | datos propios | — |
| [P56](p56-backtest-de-media-movil.md) | Backtest de media móvil con costes, Sharpe y lookahead | intermedio | CD, DE | 12 | `precios-empresa` | `alpha-vantage` |
| [P57](p57-opciones-black-scholes-y-monte-carlo.md) | Opciones: Black-Scholes y un millón de caminos | avanzado | CD | 12 | `precios-accion` | — |
| [P58](p58-ecuacion-de-onda.md) | Ecuación de onda: la membrana de un tambor | avanzado | CD, IA | 10 | datos propios | — |
| [P59](p59-red-neuronal-desde-cero.md) | Red neuronal desde cero en NumPy, y su paisaje de pérdida | avanzado | IA, CD | 14 | `pixeles-digitos` | — |
| [P60](p60-regresion-por-kernel.md) | Regresión por kernel: ancho de banda y sesgo-varianza | intermedio | CD | 8 | `ventas-mensuales` | — |
| [P61](p61-metricas-en-datos-desbalanceados.md) | Datos desbalanceados: el umbral es una decisión de negocio | intermedio | CD, IA | 10 | `transacciones-fraude` | — |
| [P62](p62-frenada-de-dos-pilotos.md) | Frenada de dos pilotos en la misma curva | avanzado | DE, CD | 12 | `frenadas-f1` | `openf1` |
| [P63](p63-ventana-de-undercut.md) | Ventana de undercut: pérdida en boxes y degradación | avanzado | CD, DE | 12 | `telemetria-f1` | `openf1`, `jolpica-f1` |
| [P64](p64-futbol-probabilidad-y-monte-carlo.md) | Fútbol: probabilidad de victoria y Monte Carlo del torneo | intermedio | CD, DE | 10 | `futbol-partidos` | `statsbomb-open-data` |

**Total: 171 h.** Por nivel: 2 básicos, 6 intermedios y 8 avanzados. Por ruta del portal: 7 `quant`,
8 `ciencia` y 1 `datos`. Por rol: los 16 son de científico de datos, 8 también de ingeniero de datos y
3 de ingeniero de IA.

## El veredicto del lote: las 18 ideas

Diecisiete ideas y cinco decisiones sobre fuentes. Ninguna se cae por pereza: se cae lo que **no se
puede hacer de principio a fin con datos accesibles y licencia clara**, o lo que no es un proyecto.

| Idea del lote | Veredicto | Dónde |
| --- | --- | --- |
| Análisis de una empresa o grupo de acciones (precios, retornos, volatilidad, medias, ratios) | **Proyecto** | P49 |
| Modelo financiero de empresa cotizada: 3 estados, proyecciones, caja y escenarios | **Proyecto** | P50 |
| Valoración: DCF, comparables, EBITDA, WACC y rango objetivo | **Proyecto** | P51 |
| Riesgo de crédito: deuda/equity, cobertura, liquidez, scoring y probabilidad de impago | **Proyecto** | P52 |
| Dashboard de cartera: asignación, retornos, volatilidad, benchmark | **Proyecto** | P53 |
| Simulador de dados: 100.000 iteraciones frente al valor esperado | **Proyecto** | P54 |
| Simulador de Kelly: apostar 5 %, 20 % y 60 % de la banca | **Proyecto** | P55 |
| Backtest de media móvil con costes, Sharpe y lookahead | **Proyecto** | P56 |
| Opciones: Black-Scholes y Monte Carlo de un millón de caminos | **Proyecto** | P57 |
| Ecuación de onda: membrana de tambor, diferencias finitas y animación | **Proyecto** | P58 |
| Red neuronal desde cero en NumPy, paisaje de pérdida y descenso de gradiente | **Proyecto** | P59 |
| Regresión por kernel: Nadaraya-Watson, ancho de banda y sesgo-varianza | **Proyecto** | P60 |
| Métricas en datos desbalanceados: precisión, recall, PR-AUC y umbral como decisión | **Proyecto** | P61 |
| FastF1: comparar la frenada de dos pilotos en la misma curva | **Proyecto, con la fuente adaptada** | P62 |
| Calculadora de ventana de undercut (pérdida en boxes y degradación) | **Proyecto** | P63 |
| Fútbol: modelo de victoria y Monte Carlo de un torneo | **Proyecto** | P64 |
| «Roadmap ML Engineer en 4 mundos» | **Rutas, no proyecto** | [4 rutas](../RUTAS-ML-ENGINEER.md) |
| «Usar yfinance para los precios» | **No entra como API** | `yfinance` es una librería, no una API, y los precios de Yahoo no tienen licencia clara: los precios van por `alpha-vantage` (clave gratuita) y los estados por `sec-edgar` |
| «FastF1 como fuente de datos» | **No entra como API** | La librería es MIT, pero los datos de F1 no tienen licencia clara: P62 usa `openf1` (uso no comercial, atribución) y FastF1 queda como herramienta local opcional |
| «Dataset real desbalanceado de fraude» | **Proyecto sí, dataset empaquetado no** | El conjunto de fraude de tarjetas de referencia (Kaggle, grupo ULB) ronda los 144 MB y no cabe en el repositorio: P61 practica con el CSV sintético y exige una pasada final por un conjunto real, con su licencia y su enlace. El conjunto de UCI que sí tiene CC BY 4.0 es *Default of Credit Card Clients* (30 000 × 23), que mide morosidad, no fraude: la ficha declara la diferencia y recalcula el umbral |
| «Modelo 3 estados / DCF / crédito con empresas españolas» | **Con límite declarado** | El dato abierto y gratuito de estados financieros es el de la SEC (empresas de EE. UU.); para empresas españolas no hay API gratuita verificable. P50, P51 y P52 lo dicen y usan empresas de EE. UU. |

Lo único que se descarta del todo como proyecto es el «roadmap»: convertirlo en proyecto habría sido
fingir que un temario es una entrega. Las cuatro rutas están en
[`RUTAS-ML-ENGINEER.md`](../RUTAS-ML-ENGINEER.md), con conceptos que existen de verdad en esta carpeta.

## Los datos del lote

- **4 datasets nuevos**, todos **sintéticos, deterministas y CC0-1.0**, generados con semilla fija por
  `aprender/datos/generar-datasets.mjs` (el generador del portal) y copiados a `datasets/csv/`:

  | Dataset | Filas × columnas | Proyectos | Qué es |
  | --- | ---: | --- | --- |
  | `precios-empresa` | 4000 × 8 | P49, P56 | Ocho empresas ficticias de cinco sectores, 500 sesiones cada una, con dos episodios de mercado comunes. |
  | `fundamentales-empresa` | 50 × 16 | P50, P51 | Diez empresas y cinco ejercicios: cuenta de resultados, deuda, patrimonio y precio. El balance cuadra. |
  | `credito-empresas` | 300 × 8 | P52 | Trescientas empresas con ratios y un impago del ~9 % ligado a esos ratios. |
  | `frenadas-f1` | 1200 × 8 | P62 | Dos pilotos, seis curvas y diez muestras por frenada, con distancia al ápice, velocidad, freno y marcha. |

- **El detalle y la licencia de cada uno**: [`../../datasets/FICHAS-NUEVOS-2026-11-05.md`](../../datasets/FICHAS-NUEVOS-2026-11-05.md),
  con checksum, procedencia y limitaciones. El manifiesto con tipos y unidades es
  [`../../datasets/datasets-nuevos-2026-11-05.json`](../../datasets/datasets-nuevos-2026-11-05.json).
- **Los datasets de los demás proyectos** (cartera, precios, ventas, píxeles, fraude, telemetría,
  fútbol) ya estaban en el catálogo local: [`../../datasets/FICHAS.md`](../../datasets/FICHAS.md).
  Dos de ellos —`pixeles-digitos` y `transacciones-fraude`— **aún no están copiados** en
  `datasets/csv/` (son parte de los 9 que el portal añadió después de la consolidación): sus fichas lo
  dicen y enlazan la ficha del dataset, no un CSV que no existe.
- **Las APIs reales** son las del catálogo verificado del portal: `alpha-vantage` (clave gratuita, uso
  personal y no comercial), `sec-edgar` (sin clave, datos públicos de EE. UU.), `fred` (clave
  gratuita; cada serie puede ser de terceros), `openf1` (uso educativo y no comercial), `jolpica-f1`
  (CC BY-NC-SA 4.0), `statsbomb-open-data` (uso de investigación con atribución, sin redistribuir el
  crudo). Ninguna se consume al correr el proyecto: el dato real es para el portfolio.

## Cómo se leen las fichas

Todas comparten el mismo orden, y la puerta lo comprueba:

**Qué demuestra · Enunciado · Datos y preparación · Roadmap de 3 fases · Hitos · Criterios de
terminado · Entregables · Rúbrica · Riesgos típicos · Enlaces.**

- La **cabecera** fija los campos del catálogo: id, ruta, nivel, roles, tiempo, dataset y API.
- El **roadmap de 3 fases** dice qué se entrega en cada una; los **hitos** son las 4–6 paradas con su
  criterio de cierre.
- Los **criterios de terminado** abren con la frase literal del catálogo y siguen con comprobaciones
  observables: un recuento que sale 0, una tabla que cuadra, un fichero que existe.
- La **rúbrica** reparte 100 puntos con los pesos del catálogo; el porcentaje se calcula, no se estima.
- Los **riesgos típicos** son los errores que de verdad se cometen en ese proyecto, no una lista
  genérica.

La plantilla que manda para escribir o revisar una ficha es [`PLANTILLA.md`](PLANTILLA.md).

## Notas de encaje (leer antes de empezar)

Puntos donde el enunciado y el dato no coinciden al pie de la letra. Se declaran en la ficha en lugar
de inventar columnas:

1. **P49 pide ratios y `precios-empresa` no los trae.** Los ratios salen de `fundamentales-empresa` o
   se contrastan con la SEC; jamás se deducen del precio.
2. **P50, P51 y P52 hablan de empresas y el dato real es de EE. UU.** No hay API gratuita verificable
   de estados financieros españoles; el contraste se hace con la SEC y se dice.
3. **`fundamentales-empresa` no trae activo total ni capex.** El balance se comprueba con una
   identidad derivada (activo = pasivo + patrimonio) y la caja se reconstruye con beneficio +
   depreciación − inversión; lo que no se puede cuadrar se declara.
4. **`credito-empresas` tiene 27 impagos sobre 300 (9 %) y un `anyo` que no es una serie.** El scoring
   se valida por partición, no por año.
5. **P53 solo tiene retornos mensuales de seis activos.** Los pesos de la cartera son un supuesto
   declarado; no hay precios, dividendos ni capital inicial en el CSV.
6. **P56 necesita costes, y el CSV no los trae.** Comisión, slippage y tasa libre de riesgo se
   declaran como supuestos; sin ellos el backtest no vale.
7. **P57 no tiene datos de opciones.** Se valora Black-Scholes con la volatilidad del CSV local frente
   a Monte Carlo; el criterio es el error estándar de la simulación, no un precio «verdadero».
8. **P60 usa `ventas-mensuales`, que ni es mensual ni es un panel tienda × día.** La serie es diaria y
   la tienda rota un día por fila; la regresión por kernel trabaja con esa serie tal como es.
9. **P61 practica con un CSV sintético y exige la pasada real sobre UCI.** El dataset real es una
   descarga externa CC BY 4.0 que no entra al repositorio.
10. **P62 tiene 10 muestras por frenada y una curva de referencia.** No hay telemetría continua: se
    compara el punto de frenada y la agresividad, no la trazada completa.
11. **P63 necesita la parada y la edad del neumático**, y `telemetria-f1` las trae; el undercut se
    mide en vueltas, no en segundos de reloj.
12. **P64 usa partidos, no alineaciones.** La probabilidad de victoria se apoya en goles y xG por
    partido; el torneo se simula con semilla fija.

## La puerta

```powershell
node tools/verificar-fichas-proyecto.mjs
```

Comprueba, contra el catálogo del portal y los manifiestos locales: que las 16 fichas existen; que la
cabecera y las tablas (roadmap, hitos, rúbrica) son **literales del catálogo**; que las once secciones
están y en orden; que la rúbrica suma 100; que el criterio de terminado aparece literal; que filas y
columnas del CSV coinciden con el manifiesto; que el proyecto declara dataset o API donde corresponde;
que el hueco del RAG está documentado con su comando; que cada API citada está en el catálogo con su
URL; que los enlaces relativos resuelven; y que este índice cubre las 18 ideas. Exit 0 solo si no hay
fallos. Sin el portal montado se puede ejecutar con `--sin-catalogo` (formato y datos locales), y con
`--lote ideas` / `--lote portfolio` para comprobar solo un lote.

## Para la otra sesión (portal Muestra)

Las 16 fichas están escritas con los ids y los campos del catálogo vivo, así que no hay que renumerar
ni decidir nada: se copian tal cual.

1. **Copiar** la carpeta `proyectos/fichas-ideas/` (16 fichas, `README.md` y `PLANTILLA.md`) al
   destino que el portal use para fichas de proyecto, y `proyectos/RUTAS-ML-ENGINEER.md` junto a los
   itinerarios.
2. **Los ids ya existen** en `sitio/proyectos.js` (P49–P64): las fichas no crean proyectos, los
   documentan. Si el catálogo cambia un título, un nivel, una hora o un peso de rúbrica, la puerta de
   aquí falla: hay que actualizar la ficha, no el catálogo a la carta.
3. **Los 4 datasets** (`precios-empresa`, `fundamentales-empresa`, `credito-empresas`, `frenadas-f1`)
   están copiados aquí con su manifiesto y su ficha; en el portal siguen generándose con
   `datos/generar-datasets.mjs` y su manifiesto va por detrás (19 de 23). Los checksums de las fichas
   coinciden con la compilación verificada.
4. **Antes de copiar**, ejecutar las tres puertas de este repositorio y dejar la salida en la entrega:
   `node tools/verificar-fichas-proyecto.mjs`, `node tools/verificar-rutas-ml.mjs` y
   `datasets/_verificar-nuevos.ps1`. Si el portal monta `data-school` para verificarlas, la puerta de
   fichas puede leer su catálogo con `DATA_SCHOOL_PORTAL`.
5. **Lo que el portal no debe heredar de aquí**: los enlaces relativos `../../datasets/...` y
   `../conceptos/...` apuntan a este repositorio; al copiar, hay que reapuntarlos a las rutas del
   portal (igual que se hizo con las 4 fichas anteriores).

## Enlaces

- [Plantilla de ficha](PLANTILLA.md) · [Ficha modelo P49](p49-empresa-y-sector-con-ratios.md)
- [Rutas ML Engineer en 4 mundos](../RUTAS-ML-ENGINEER.md)
- [Fichas de los datasets nuevos](../../datasets/FICHAS-NUEVOS-2026-11-05.md) ·
  [Catálogo de datasets](../../datasets/CATALOGO.md)
- [Fichas por dataset de las tandas anteriores](../fichas/README.md) ·
  [Proyectos completos](../README.md)
- [Catálogo del portal (fuente de ids y campos)](../CATALOGO.md)
