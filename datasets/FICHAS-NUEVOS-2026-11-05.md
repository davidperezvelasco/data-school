# Fichas de los 4 datasets nuevos (lote 2026-11-05)

Una ficha por conjunto añadido al catálogo el **2026-11-05**. **Todos los campos son los mismos y en
el mismo orden que en [`FICHAS.md`](FICHAS.md)**, para que se puedan comparar de un vistazo: `id`,
`título`, `fichero`, `licencia`, `procedencia`, `tamaño`, `columnas y tipos`, `checksum`, `dificultad`,
`preguntas que permite responder`, `proyectos que lo usan` y `limitaciones`.

**Base de los datos.** Cifras de filas, columnas, tipos y unidades: el manifiesto nuevo
[`datasets-nuevos-2026-11-05.json`](datasets-nuevos-2026-11-05.json). Comprobación de esas cifras en
los CSV reales: [`VERIFICACION-NUEVOS-2026-11-05.md`](VERIFICACION-NUEVOS-2026-11-05.md)
(4/4 perfiles con `data_profile`). Checksums: los declara el manifiesto nuevo y se recalcularon el
2026-11-05. Puerta reproducible: [`_verificar-nuevos.ps1`](_verificar-nuevos.ps1). Aquí no se inventa
ninguna cifra: lo que no está en el manifiesto o en el perfil, no está.

**Separación del manifiesto principal.** Estos cuatro conjuntos **no** están en
[`datasets.json`](datasets.json) ni en [`FICHAS.md`](FICHAS.md), que siguen declarando los **10**
conjuntos del catálogo original. El manifiesto nuevo y estas fichas son piezas aparte, con su propia
puerta, para no reescribir lo ya verificado.

**Totales del lote nuevo**: 4 conjuntos · **5550 filas** · **40 definiciones de columna** · todos
sintéticos y CC0-1.0.

**Procedencia de los bytes.** Los cuatro CSV se regeneraron desde la raíz del portal con
`node datos/generar-datasets.mjs` y las variables `URDIMBRE_DATOS_SALIDA` y
`URDIMBRE_DATOS_MANIFIESTO` apuntando a una carpeta temporal. Ese mismo script reproduce **19/19** los
CSV que el portal ya publica, byte a byte, así que los cuatro nuevos salen de la misma fuente
determinista. El portal todavía no ha volcado estos cuatro CSV en `web/datos/datasets/`; por eso la
comprobación que manda aquí es la del script, y los `sha256` constan en el manifiesto nuevo. Los
proyectos que los usan son del lote de ideas P49–P64; el catálogo local
[`../proyectos/CATALOGO.md`](../proyectos/CATALOGO.md) todavía tabula los 30 recursos anteriores
(P01–P22 y L01–L08), y las fichas de esos proyectos nuevos viven en
[`../proyectos/fichas-ideas/`](../proyectos/fichas-ideas/).

---

### 1. `precios-empresa`

- **id**: `precios-empresa`
- **título**: Precios diarios de ocho empresas
- **fichero**: [`csv/precios-empresa.csv`](csv/precios-empresa.csv)
- **licencia**: CC0-1.0
- **procedencia**: sintético; generado por [`generar-datasets.mjs`](generar-datasets.mjs), copia del generador del portal (`aprender`, `datos/generar-datasets.mjs`), con PRNG de semilla fija por conjunto; regenerado el 2026-11-05 en carpeta temporal y copiado byte a byte. No procede de personas ni de fuentes de terceros.
- **tamaño**: 4000 filas × 8 columnas
- **columnas y tipos**: `fecha` (fecha, ISO 8601) · `empresa` (texto) · `sector` (texto) · `apertura` (decimal, EUR) · `cierre` (decimal, EUR) · `maximo` (decimal, EUR) · `minimo` (decimal, EUR) · `volumen` (entero, acciones)
- **checksum**: `sha256:2b01812744dbdc70bd17d2bff85bb4f061c5560993a8fe0c9519eb8af4895e20` — SHA-256 del manifiesto nuevo, calculado sobre los bytes completos del CSV; el del fichero coincide (4/4)
- **dificultad**: **intermedio** — ocho series diarias en un mismo CSV: hay que partir por empresa y por fechas antes de medir retornos, volatilidad o medias móviles, y separar el movimiento común de mercado del propio de cada empresa.
- **preguntas que permite responder**:
  - ¿Cuál es el retorno diario medio y la volatilidad de cada empresa en sus 500 sesiones?
  - ¿Cuánto de la caída de las sesiones 180–199 (o del rebote de las 380–394) es mercado común y cuánto propia de cada empresa?
  - ¿Un cruce de medias móviles calculado solo con sesiones pasadas da un backtest distinto al de una señal con lookahead, y cuánto cambian comisión y slippage?
  - ¿Qué empresas del mismo sector se pueden comparar entre sí y cuáles están solas en su sector?
- **proyectos que lo usan**:
  - `proj:P49` — Análisis de una empresa y su sector, con ratios (intermedio, QT)
  - `proj:P56` — Backtest de media móvil con costes, Sharpe y lookahead (intermedio, QT)
- **limitaciones**: es sintético: las ocho empresas (`EMP-A`…`EMP-H`) no existen y los precios salen de un paseo con deriva y volatilidad fijadas por el script. Comparten **dos episodios de mercado** —caída larga en las sesiones 180–199, caída suave en 300–307 y rebote en 380–394—, así que no son independientes y una comparación ingenua atribuye a la empresa lo que es mercado. El calendario son días laborables del 2025-01-02 al 2026-12-02, **sin festivos de bolsa** (y con 19 sesiones, 152 filas, posteriores al 2026-11-05, que el perfil marca como no vigentes a esa fecha). **No trae ratios**: ni dividendos, ni splits, ni capitalización, ni beneficios, ni tipos, ni índice de mercado; los ratios de P49 se contrastan con la SEC o con `fundamentales-empresa`, nunca se derivan de estos precios. Tampoco hay intradía: una fila es una sesión. Dos sectores (consumo e industria) tienen una sola empresa, así que «comparar con dos del sector» solo es posible en los otros tres. Rangos del perfil: cierre 13,95–251,56 € y volumen 548 593–12 153 050 acciones.

### 2. `fundamentales-empresa`

- **id**: `fundamentales-empresa`
- **título**: Estados financieros de diez empresas
- **fichero**: [`csv/fundamentales-empresa.csv`](csv/fundamentales-empresa.csv)
- **licencia**: CC0-1.0
- **procedencia**: sintético; generado por [`generar-datasets.mjs`](generar-datasets.mjs), copia del generador del portal (`aprender`, `datos/generar-datasets.mjs`), con PRNG de semilla fija por conjunto; regenerado el 2026-11-05 en carpeta temporal y copiado byte a byte. No procede de personas ni de fuentes de terceros.
- **tamaño**: 50 filas × 16 columnas
- **columnas y tipos**: `empresa` (texto) · `sector` (texto) · `ejercicio` (entero, año) · `ingresos` (decimal, millones EUR) · `coste_ventas` (decimal, millones EUR) · `ebitda` (decimal, millones EUR) · `depreciacion` (decimal, millones EUR) · `intereses` (decimal, millones EUR) · `impuestos` (decimal, millones EUR) · `beneficio_neto` (decimal, millones EUR) · `activo_corriente` (decimal, millones EUR) · `pasivo_corriente` (decimal, millones EUR) · `deuda_total` (decimal, millones EUR) · `patrimonio_neto` (decimal, millones EUR) · `acciones` (entero, millones) · `precio_accion` (decimal, EUR)
- **checksum**: `sha256:e05cdc41668342dac3235cc7d8bd8f1871e355f8f720632ce681641c7b63f3cb` — SHA-256 del manifiesto nuevo, calculado sobre los bytes completos del CSV; el del fichero coincide (4/4)
- **dificultad**: **avanzado** — estados financieros incompletos: el balance no se comprueba con un activo total que no existe y el flujo de caja exige declarar supuestos de inversión que el CSV no trae.
- **preguntas que permite responder**:
  - ¿Cuánto crecen ingresos, ebitda y beneficio neto de cada empresa en los cinco ejercicios (2021–2025)?
  - ¿Qué margen de ebitda y qué beneficio por acción salen de cada empresa, y cómo cambian por sector?
  - ¿El balance cuadra con la identidad derivada `activo no corriente = (pasivo corriente + deuda total + patrimonio neto) − activo corriente` en las 50 filas?
  - ¿Qué valor por acción da un DCF con WACC y crecimiento terminal declarados, y cómo se mueve el rango objetivo al sensibilizar el WACC?
- **proyectos que lo usan**:
  - `proj:P50` — Modelo financiero de 3 estados con escenarios (avanzado, QT)
  - `proj:P51` — Valoración: DCF, comparables y rango objetivo (avanzado, QT)
- **limitaciones**: es sintético: las diez empresas (`EMP-A`…`EMP-J`) no existen y las cifras las fija el generador. **No trae activo total ni activo no corriente**, y tampoco **inversión (capex)**, **variación de capital circulante**, **flujo de caja**, dividendos, deuda neta, tipos de interés, beta, prima de riesgo, inflación ni múltiplos de mercado. El balance solo se comprueba con la identidad derivada, que es una comprobación de coherencia, no un balance auditado; el estado de caja y el FCF del DCF necesitan supuestos escritos. Importes en millones de euros, acciones en millones y precio en euros por acción: mezclar unidades produce múltiplos absurdos. Solo hay dos empresas por sector (cinco sectores × dos), así que los comparables no se pueden elegir fuera del sector. Rangos del perfil: ingresos 639,2–2910,8 M€, beneficio neto 88,9–294,1 M€ y precio por acción 4,52–32,55 €.

### 3. `credito-empresas`

- **id**: `credito-empresas`
- **título**: Riesgo de crédito de trescientas empresas
- **fichero**: [`csv/credito-empresas.csv`](csv/credito-empresas.csv)
- **licencia**: CC0-1.0
- **procedencia**: sintético; generado por [`generar-datasets.mjs`](generar-datasets.mjs), copia del generador del portal (`aprender`, `datos/generar-datasets.mjs`), con PRNG de semilla fija por conjunto; regenerado el 2026-11-05 en carpeta temporal y copiado byte a byte. No procede de personas ni de fuentes de terceros.
- **tamaño**: 300 filas × 8 columnas
- **columnas y tipos**: `empresa` (texto) · `anyo` (entero, año) · `deuda_equity` (decimal, tanto por uno) · `cobertura_intereses` (decimal, veces) · `liquidez` (decimal, ratio corriente) · `margen` (decimal, %) · `tamano` (decimal, millones EUR de ingresos) · `impago` (booleano, 0/1)
- **checksum**: `sha256:9a9ceb45d6d077d1916ff3f34a3db8e70cfd2be77baa62f704d52e9c8eec4926` — SHA-256 del manifiesto nuevo, calculado sobre los bytes completos del CSV; el del fichero coincide (4/4)
- **dificultad**: **avanzado** — una etiqueta binaria con solo 27 positivos: pide scoring, calibración honesta con pocos casos y un umbral elegido por coste, no una exactitud de escaparate.
- **preguntas que permite responder**:
  - ¿Qué prevalencia de impago tiene la muestra y cómo se reparte por tramos de deuda/equity, cobertura, liquidez y margen?
  - ¿El cuartil de más deuda impaga más que el de menos deuda, y con qué tamaño de muestra por celda?
  - ¿Un scoring entrenado fuera de muestra da probabilidades calibradas (Brier, tabla por tramos con `n`) o solo ordena empresas?
  - ¿Qué umbral minimiza el coste esperado con costes de falso positivo y falso negativo declarados por escrito?
- **proyectos que lo usan**:
  - `proj:P52` — Riesgo de crédito: ratios, scoring y probabilidad de impago (avanzado, QT)
- **limitaciones**: es sintético: las 300 empresas (`C001`–`C300`) no existen; el impago lo sortea un modelo logístico del generador (más deuda sube la probabilidad; cobertura, liquidez, margen y tamaño la bajan), así que hay señal real pero fabricada. La prevalencia es **27/300 (9,0 %)** —el perfil da media 0,09— y con 27 positivos cualquier métrica tiene un intervalo ancho: una tabla de calibración no puede partirse en diez bins. **`anyo` está asignado en ciclo (2021–2025), no es una serie por empresa**: no hay panel temporal y una validación por años sería inventada. **No hay** sector, país, rating, colateral, historial de impagos, importe de la deuda ni fechas. Los ratios tienen unidades distintas (tanto por uno, veces, ratio corriente, % y M€) y un ratio no es una probabilidad. El coste de cada error no está en el CSV: es un supuesto de negocio que se escribe.

### 4. `frenadas-f1`

- **id**: `frenadas-f1`
- **título**: Frenadas de dos pilotos en seis curvas
- **fichero**: [`csv/frenadas-f1.csv`](csv/frenadas-f1.csv)
- **licencia**: CC0-1.0
- **procedencia**: sintético; generado por [`generar-datasets.mjs`](generar-datasets.mjs), copia del generador del portal (`aprender`, `datos/generar-datasets.mjs`), con PRNG de semilla fija por conjunto; regenerado el 2026-11-05 en carpeta temporal y copiado byte a byte. No procede de personas ni de fuentes de terceros.
- **tamaño**: 1200 filas × 8 columnas
- **columnas y tipos**: `carrera` (texto) · `curva` (entero, 1-6) · `piloto` (texto, A o B) · `distancia_m` (entero, m al ápice) · `velocidad_kmh` (entero, km/h) · `acelerador_pct` (entero, %) · `freno_pct` (entero, %) · `marcha` (entero; el manifiesto declara 1-8 y el fichero medido trae 3-8)
- **checksum**: `sha256:ddddfeec43b9f59c2af11cb5756efef93ce4d2835a205a3869aa61c5822210e8` — SHA-256 del manifiesto nuevo, calculado sobre los bytes completos del CSV; el del fichero coincide (4/4)
- **dificultad**: **avanzado** — no es telemetría continua: hay que estimar el punto de frenada a partir de diez muestras fijas de 20 en 20 m y comparar a los dos pilotos solo dentro de la misma curva y la misma carrera.
- **preguntas que permite responder**:
  - ¿A qué distancia al ápice empieza a frenar cada piloto en la misma curva y la misma carrera, y qué resolución tiene esa estimación?
  - ¿El piloto A frena más tarde y más fuerte que el B en todas las curvas, o el orden cambia en alguna?
  - ¿Cómo cambian la velocidad de entrada y el freno máximo entre carreras en la curva de referencia (la 1) y en una curva variable?
  - ¿Qué límites tiene comparar estas diez muestras con la telemetría real de OpenF1?
- **proyectos que lo usan**:
  - `proj:P62` — Frenada de dos pilotos en la misma curva (avanzado, DE)
- **limitaciones**: es sintético: no es telemetría oficial de F1 ni corresponde a coches, pilotos ni circuitos reales. Son **10 posiciones fijas por frenada** (210, 190, 170, 150, 130, 110, 90, 70, 50 y 30 m al ápice), así que la resolución de la medida es **20 m** y no se puede inventar una muestra intermedia; el «punto de frenada» se estima con la primera muestra con `freno_pct > 0`, no se lee de una columna. La **curva 1 es de referencia** (idéntica en las diez carreras); las demás varían con la carrera. El piloto A frena **12 m más tarde** y más fuerte que el B **por construcción**, no por un hallazgo. **No hay** número de vuelta, tiempo de sesión, neumático, combustible, estado de pista, clima ni telemetría continua. Comparar curvas distintas o carreras distintas es comparar escenarios, no pilotos. El contraste con OpenF1 es cualitativo y con otra rejilla, no una validación numérica de estas muestras.

---

## Nota común a las 4 fichas

**Los cuatro conjuntos son sintéticos.** Los genera un PRNG de semilla fija y ninguno procede de
personas ni de fuentes de terceros; de ahí que se puedan alojar con licencia CC0-1.0. Sirven para
practicar el método y para comprobar que un resultado cuadra, **no para sacar conclusiones del mundo
real**: las relaciones entre variables son las que impone el generador. Lo que sí es real es la
reproducibilidad: mismo script y misma semilla, mismos bytes y mismo SHA-256. Los bytes de estos cuatro
se regeneraron desde el portal el 2026-11-05 y se compararon por hash con los CSV de
[`csv/`](csv/). Detalle del contraste en
[`VERIFICACION-NUEVOS-2026-11-05.md`](VERIFICACION-NUEVOS-2026-11-05.md).

Otras piezas: [`datasets-nuevos-2026-11-05.json`](datasets-nuevos-2026-11-05.json) (manifiesto nuevo),
[`_verificar-nuevos.ps1`](_verificar-nuevos.ps1) (puerta de esta carpeta) y, para el catálogo
principal que no se toca, [`FICHAS.md`](FICHAS.md) y [`datasets.json`](datasets.json).
