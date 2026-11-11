# Verificación de los 4 datasets nuevos (lote 2026-11-05)

**Qué es.** El perfil real de los cuatro CSV añadidos el **2026-11-05**, hecho con la herramienta
`data_profile` sobre los ficheros ya copiados en [`csv/`](csv/), y su contraste con el manifiesto nuevo
[`datasets-nuevos-2026-11-05.json`](datasets-nuevos-2026-11-05.json). No hay cifras escritas a mano:
todas salen del perfil o del manifiesto.

**Resultado global: 4/4.** Los cuatro CSV tienen las filas y columnas que declara el manifiesto y el
`sha256` coincide; el perfil no encuentra nulos ni filas duplicadas. Sobre la frescura: solo
`precios-empresa` tiene fechas y su `timeliness` es 96,2 % (3848/4000), porque 19 sesiones (152 filas)
son posteriores al 2026-11-05; los otros tres no tienen columna de fecha y la frescura queda
indeterminada. No es un defecto del dato.

**Tipos.** El perfilador distingue `date` y `string`, y todo lo demás lo clasifica como `number`: no
separa entero de decimal ni lee `0/1` como booleano. El manifiesto sí declara el tipo fino (`entero`,
`decimal`, `booleano`) y es el que manda; lo que se comprueba aquí es que el contenido encaja con ese
tipo (por ejemplo, `impago` solo tiene los valores 0 y 1 y `marcha` solo enteros).

## Resumen (perfil frente al manifiesto)

| # | Conjunto | Filas del perfil | Filas del manifiesto | Columnas | Nulos | Duplicados | IQR outliers | Coincide |
|---|---|---|---|---|---|---|---|---|
| 1 | `precios-empresa` | 4000 | 4000 | 8 | 0 | 0 | `volumen`: 126 | **sí** |
| 2 | `fundamentales-empresa` | 50 | 50 | 16 | 0 | 0 | `depreciacion`: 3; `intereses`: 5; `deuda_total`: 5; `acciones`: 5; `precio_accion`: 1 | **sí** |
| 3 | `credito-empresas` | 300 | 300 | 8 | 0 | 0 | `tamano`: 21 | **sí** |
| 4 | `frenadas-f1` | 1200 | 1200 | 8 | 0 | 0 | `acelerador_pct`: 280 | **sí** |

**Totales del lote: 5550 filas y 40 definiciones de columna.** La suma cuadra con el manifiesto:
4000 + 50 + 300 + 1200 = 5550 y 8 + 16 + 8 + 8 = 40.

---

### 1. `precios-empresa`

- **Perfil:** 4000 filas × 8 columnas; codificación UTF-8; `completeness` 100 % (32 000/32 000 celdas),
  `uniqueness` 100 % (sin filas duplicadas), `validity` 100 % y `consistency` 100 %.
- **Tipos observados:** `fecha` como fecha; `empresa` y `sector` como texto; `apertura`, `cierre`,
  `maximo`, `minimo` y `volumen` como número.
- **Cardinalidades:** 500 fechas distintas; 8 empresas con 500 filas cada una (`EMP-A`…`EMP-H`); 5
  sectores con 1000 filas en energía, salud y tecnología, y 500 en consumo e industria.
- **Distribuciones:** `apertura` 13,97–251,13 (media 88,43) · `cierre` 13,95–251,56 (media 88,47,
  mediana 66,61) · `maximo` 14,26–252,65 · `minimo` 13,85–249,69 · `volumen` 548 593–12 153 050
  (media 3 198 443).
- **Outliers IQR:** 126 en `volumen`; ninguna en las cuatro columnas de precio. Con series de precio
  largas y volúmenes muy dispares, el recuento es esperable y no indica error.
- **Contraste con el manifiesto:** filas 4000/4000, columnas 8/8, cabecera
  `fecha,empresa,sector,apertura,cierre,maximo,minimo,volumen` en el mismo orden. `sha256` del fichero
  `sha256:2b01812744dbdc70bd17d2bff85bb4f061c5560993a8fe0c9519eb8af4895e20`, igual al del manifiesto.
- **Matiz de frescura:** `timeliness` 96,2 % (3848/4000): 152 filas (19 sesiones × 8 empresas) tienen
  fecha posterior al 2026-11-05, porque el calendario sintético llega al 2026-12-02. No es un fallo; se
  declara.
- **Contraste con la ficha del portal:** la ficha de `precios-empresa` del portal documenta un volumen
  máximo de 12 153 050 acciones y el fichero da exactamente eso; no hay discrepancia. (Corregido el
  2026-11-05: una lectura previa de este documento decía 12 153 100 y lo atribuía a un desfase de la
  ficha del portal; las dos lecturas independientes sobre el CSV dan 12 153 050.)

### 2. `fundamentales-empresa`

- **Perfil:** 50 filas × 16 columnas; UTF-8; `completeness` 100 % (800/800), `uniqueness` 100 %,
  `validity` 100 % y `consistency` 100 %.
- **Tipos observados:** `empresa` y `sector` como texto; el resto como número (el manifiesto precisa
  cuáles son enteros y cuáles decimales).
- **Cardinalidades:** 10 empresas × 5 ejercicios; 5 sectores con 10 filas cada uno; `ejercicio`
  2021–2025 (5 valores).
- **Distribuciones:** `ingresos` 639,2–2910,8 · `coste_ventas` 242,9–2095,8 · `ebitda` 195,3–553 ·
  `depreciacion` 32–203,8 · `intereses` 3,4–50,3 · `impuestos` 29,7–98 · `beneficio_neto` 88,9–294,1 ·
  `activo_corriente` 128,1–606,2 · `pasivo_corriente` 63,5–643,3 · `deuda_total` 97,2–1437,8 ·
  `patrimonio_neto` 496,6–2437,6 · `acciones` 110–380 · `precio_accion` 4,52–32,55.
- **Outliers IQR:** `depreciacion` 3, `intereses` 5, `deuda_total` 5, `acciones` 5 y `precio_accion` 1.
  Son colas de empresas grandes y pequeñas conviviendo en la misma tabla; no hay celdas imposibles
  (los importes son positivos y coherentes con su unidad).
- **Contraste con el manifiesto:** filas 50/50, columnas 16/16, cabecera en el orden del manifiesto.
  `sha256` del fichero `sha256:e05cdc41668342dac3235cc7d8bd8f1871e355f8f720632ce681641c7b63f3cb`,
  igual al del manifiesto.
- **Lo que el perfil no puede verificar:** el balance no trae activo total ni activo no corriente; la
  coherencia contable se comprueba en el proyecto con la identidad derivada, no en este perfil.

### 3. `credito-empresas`

- **Perfil:** 300 filas × 8 columnas; UTF-8; `completeness` 100 % (2400/2400), `uniqueness` 100 %,
  `validity` 100 % y `consistency` 100 %.
- **Tipos observados:** `empresa` como texto; el resto como número (incluido `impago`, que el
  manifiesto declara booleano y el perfil lee como 0/1).
- **Cardinalidades:** 300 empresas distintas (`C001`–`C300`), una fila por empresa; `anyo` con 5
  valores (2021–2025) repartidos en ciclo; `impago` con 2 valores.
- **Prevalencia de impago:** media 0,09, es decir **27 de 300 (9,0 %)**. La etiqueta está desbalanceada
  y ese es el límite de todo el ejercicio.
- **Distribuciones:** `deuda_equity` 0,15–3,73 (mediana 1,25) · `cobertura_intereses` 0,8–11,78
  (mediana 4,98) · `liquidez` 0,5–2,5 (mediana 1,48) · `margen` 2,2–27,9 % (mediana 14,6) ·
  `tamano` 20,5–2891,8 M€ (mediana 213,7).
- **Outliers IQR:** 21 en `tamano`; ninguna en los ratios ni en la etiqueta. La cola de tamaño es la
  que se espera en una muestra de empresas de escalas muy distintas.
- **Contraste con el manifiesto:** filas 300/300, columnas 8/8 y cabecera en el orden del manifiesto.
  `sha256` del fichero `sha256:9a9ceb45d6d077d1916ff3f34a3db8e70cfd2be77baa62f704d52e9c8eec4926`,
  igual al del manifiesto.
- **Matiz de interpretación:** `anyo` no es una serie temporal por empresa; el perfil confirma que
  cada empresa aparece una sola vez. No hay panel.

### 4. `frenadas-f1`

- **Perfil:** 1200 filas × 8 columnas; UTF-8; `completeness` 100 % (9600/9600), `uniqueness` 100 %,
  `validity` 100 % y `consistency` 100 %.
- **Tipos observados:** `carrera` y `piloto` como texto; el resto como número (el manifiesto precisa
  `curva`, `distancia_m`, `velocidad_kmh`, `acelerador_pct`, `freno_pct` y `marcha` como enteros).
- **Cardinalidades:** 10 carreras × 6 curvas × 2 pilotos × 10 muestras; 120 filas por carrera; 600 por
  piloto (A y B); 10 distancias distintas, de 30 a 210 m en pasos de 20.
- **Distribuciones:** `velocidad_kmh` 83–275 (media 173,94) · `acelerador_pct` 0–100 · `freno_pct`
  0–99 · `marcha` 3–8 (mínimo real 3; la unidad del manifiesto, `1-8`, describe la caja, no el mínimo
  observado).
- **Outliers IQR:** 280 en `acelerador_pct`; ninguna en el resto. No son errores: la columna es
  bimodal (0 % o 100 % en la mayoría de las muestras), y ese reparto produce muchos valores «extremos»
  para un criterio de IQR.
- **Contraste con el manifiesto:** filas 1200/1200, columnas 8/8 y cabecera en el orden del manifiesto.
  `sha256` del fichero `sha256:ddddfeec43b9f59c2af11cb5756efef93ce4d2835a205a3869aa61c5822210e8`,
  igual al del manifiesto.
- **Matiz de interpretación:** la clave natural `(carrera, curva, piloto, distancia_m)` es única por
  construcción (10 muestras por grupo); el perfil lo confirma al no encontrar filas duplicadas.

---

## Comprobación de checksums y de la procedencia

1. **Contra el manifiesto nuevo:** los cuatro `sha256` calculados sobre los bytes completos del CSV
   coinciden con los declarados en [`datasets-nuevos-2026-11-05.json`](datasets-nuevos-2026-11-05.json)
   — **4/4**.
2. **Contra la regeneración del portal:** desde la raíz de `aprender`, con `URDIMBRE_DATOS_SALIDA` y
   `URDIMBRE_DATOS_MANIFIESTO` apuntando a una carpeta temporal, `node datos/generar-datasets.mjs`
   reproduce **19/19** los CSV que el portal ya publica, byte a byte, y de esa misma ejecución salen
   los cuatro CSV nuevos. Es decir: los hashes de los cuatro no son «de un fichero copiado», son los
   que produce el script determinista del portal.
3. **Por qué no hay comparación directa con `web/datos/datasets/`:** el portal todavía no ha volcado
   estos cuatro CSV a esa carpeta (las fichas del portal lo dicen: «la compilación del portal todavía
   no lo vuelca»). Cuando lo haga, los hashes deben ser estos mismos, porque la semilla y el script no
   cambian.

## Cómo se repite

```powershell
# Puerta de esta carpeta (manifiesto, CSV, fichas, enlaces y ficheros protegidos)
powershell -NoProfile -ExecutionPolicy Bypass -File datasets\_verificar-nuevos.ps1

# Perfil (una llamada por CSV, con la herramienta data_profile)
# data_profile path=datasets/csv/precios-empresa.csv
# data_profile path=datasets/csv/fundamentales-empresa.csv
# data_profile path=datasets/csv/credito-empresas.csv
# data_profile path=datasets/csv/frenadas-f1.csv
```

Los cuatro perfiles se ejecutaron el **2026-11-05** sobre los ficheros de [`csv/`](csv/) ya copiados;
repetirlos debe dar las mismas filas, columnas, rangos y recuentos de outliers, porque los CSV no
cambian.
