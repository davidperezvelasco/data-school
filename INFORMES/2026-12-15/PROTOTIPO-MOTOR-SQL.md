# Prototipo del motor SQL en el navegador (D-051): DuckDB-WASM

Fecha: 15/12/2026 · Carpeta de trabajo (aislada, sin git): `F:\Proyectos\ProyectoServidor\prototipo-sql\`
Alcance: solo se ha leído de `aprender\web\datos\` (los 23 CSV y `datasets.json`). No se ha tocado ningún repositorio.

## 1. Veredicto

**Viable, con un matiz que conviene decidir.**

- Funciona: `SELECT … GROUP BY` sobre un dataset del portal da el resultado **exacto** (la consulta de la portada coincide cifra a cifra con DuckDB nativo) y la consulta en sí tarda **~28 ms** (primera) y **~3 ms** (siguientes).
- Lo que gasta el presupuesto de 1,5 s no es la consulta sino el **arranque del motor** (descargar, compilar e instanciar 34 MB de WASM): 0,6–0,9 s en el lote principal, 1,3–1,8 s con la máquina cargada.
- El criterio «< 1,5 s» se cumple con holgura en la ventana tranquila (mediana 1,04 s en frío, 0,83 s con caché) y **no se cumple** con la máquina muy cargada (2,07 s en frío, 1,64 s con caché) ni en la primera visita con una conexión normal (4,6 s a 16 Mbit/s, 16,1 s a 4 Mbit/s, por la descarga única de ~7,9 MB comprimidos).
- Funciona **sin red** una vez precacheado con un service worker que verifica sha256 (y rechaza un `.wasm` alterado).

Recomendación de producto (no es una decisión mía): descarga solo al pulsar «Ejecutar», pero con aviso visible de «primera vez, ~8 MB» y, cuando el motor ya está en el service worker, empezar a instanciarlo al enfocar el editor SQL para que la pulsación encuentre el motor listo. Formular el criterio como «consulta < 1,5 s con el motor ya arrancado» (se cumple con ×50 de margen) y «arranque del motor con caché < 2 s».

## 2. Paquete y ficheros

- Paquete: `@duckdb/duckdb-wasm` **1.32.0** exacta (última versión estable publicada; motor interno DuckDB **v1.4.3**, comprobado con `SELECT version()`). El intento anterior había instalado `1.33.1-dev57.0`, que es una compilación de desarrollo (npm la etiqueta como `latest`): se ha descartado.
- `apache-arrow` 17.0.0 (dependencia obligatoria del paquete). Como el módulo `.mjs` del paquete hace `import 'apache-arrow'` y el producto usa scripts clásicos, se ha empaquetado con esbuild 0.28.2 en **un único script clásico** (`duckdb-api.js`, IIFE que expone `globalThis.duckdb`). Reproducible: `src\entrada.mjs` + `construir.cjs`.
- Licencias: DuckDB-WASM MIT, Apache Arrow y flatbuffers Apache-2.0, tslib 0BSD (aviso en `vendor\duckdb\AVISOS-LICENCIAS.txt`; falta copiar los textos completos al aviso legal del portal).

### Ficheros que se sirven (`vendor\duckdb\`, ver `MANIFIESTO.json`)

| Fichero | Bytes | sha256 |
|---|---:|---|
| `duckdb-eh.wasm` | 34 242 586 | `4c221bfa59c11f24dbd750e70c90b9252eca6eec5633936e6a2ec766e55fd879` |
| `duckdb-browser-eh.worker.js` | 772 759 | `f8ab72b6b90b3ad83077d47426d4a99d5d9a4c7e07cba1a2be37d655adc7c1ab` |
| `duckdb-api.js` (módulo + arrow, IIFE) | 227 492 | `b6a6913fee6e9fcd2a0aa23da74e50c8da6f02424c29b69bc340d2ecc173bed2` |
| `AVISOS-LICENCIAS.txt` | 683 | `ffd24962d406f7dc955b5669dde12d7d9ee9681acba68d289298ca0d58035876` |
| **Total vendor** | **35 243 520** (≈ 33,6 MiB) | |
| `motor-sql.js` (fuera de vendor, 16 209 B) | 16 209 | `9d0b1ecafc711744cac59fcd0bcb6cc2d85d86f2e3b85a12d1af4a5df00c61b3` |

Tamaños comprimidos medidos con gzip -9 / brotli -9: wasm 7 677 553 / 5 917 553 B; worker 188 678 / 170 096 B; api 53 234 / 48 762 B.

### Ficheros del paquete que NO se sirven (referencia)

| Fichero | Bytes | sha256 |
|---|---:|---|
| `duckdb-mvp.wasm` | 39 362 651 | `45d72a81fba8e57693d890da837c7041310e385e75619a8559839b15388dfe97` |
| `duckdb-browser-mvp.worker.js` | 844 644 | `b0387027f174e2b60c2d5cfa31cecca9b89d8a9762346b6449a784cd1c4dde3c` |
| `duckdb-coi.wasm` (hilos) | 33 968 067 | `dfddea58f142a4f61d3e63620cdc659358b5e77a63c1d5df0ec55b00eda03546` |
| `duckdb-browser.mjs` / `.cjs` (módulos sin arrow) | 31 977 / 32 151 | `4f8c0bb3…` / `bf86743b…` |

## 3. Bundle elegido: `eh` (un hilo, sin cross-origin isolation)

- **`coi` descartado**: usa hilos (`SharedArrayBuffer`), que exigen cabeceras COOP/COEP, y GitHub Pages no permite enviar cabeceras propias.
- **`eh` frente a `mvp`**: ambos son de un solo hilo y funcionan en Pages. `eh` usa excepciones WASM nativas (según la documentación de compatibilidad de WASM: Chrome 95+, Firefox 100+, Safari 15.2+; no verificado aquí). Medido en el mismo ciclo, intercalado, con caché HTTP: instanciación `eh` mediana **1 157 ms** (1 034–1 207) frente a `mvp` **1 521 ms** (1 483–1 692), y `eh` pesa 5,1 MB menos. Se sirve solo `eh`; un navegador sin excepciones WASM (anterior a 2022) recibiría el error recuperable «No se pudo iniciar el motor SQL» y el producto debe caer a la vista de solo lectura. Añadir `mvp` costaría +39,4 MB en el repo y en el precacheo para un público residual.

## 4. `motor-sql.js` (API entregada)

Script clásico sin dependencias, sin `import`/`export`/`require` y sin URL externas (comprobado por el propio test). Expone `window.MotorSQL` (o `self.MotorSQL` en un worker, comprobado).

- `await MotorSQL.iniciar({base:'./vendor/duckdb/'})` → `{ms, detalle:{script, instanciar, conectar}}`. Carga perezosa (no pide nada hasta llamarla; comprobado: antes del clic solo se sirven `/` y `motor-sql.js`). Idempotente; si falla, deja estado `error` y se puede reintentar. Sin `base` la deduce de la ubicación del propio script (`vendor/duckdb/` a su lado).
- `await MotorSQL.registrarCSV(nombre, urlOTexto)` → `{tabla, filas, columnas:[{nombre,tipo}], ms}`. Acepta URL, texto CSV (si contiene saltos de línea) o bytes; quita BOM; autodetecta delimitador, comillas y tipos; nombres de tabla saneados (`precios-luz` → `precios_luz`).
- `await MotorSQL.ejecutar(sql, {limite, timeoutMs})` → `{columnas, tipos, filas, total, truncado, ms, msConsulta, error?}`. Errores de SQL devueltos en `error` (nunca excepción) y el motor sigue vivo. Conversión de tipos: BIGINT → Number si es seguro, si no texto exacto; DECIMAL → Number si ≤15 cifras, si no texto exacto; HUGEINT → texto; DATE → `YYYY-MM-DD` sin desplazamiento de zona; TIMESTAMP → `YYYY-MM-DD HH:MM:SS[.mmm]`; TIME e INTERVAL a texto (el INTERVAL se decodifica del búfer crudo porque Arrow JS 17 lo lee mal); LIST/STRUCT a texto; NULL → `null`. Límite de 10 000 filas materializadas (con `truncado:true`). Límite de tiempo por defecto 30 s (ver riesgos: la única forma de cortar es reiniciar el motor, y las tablas se reponen solas).
- `await MotorSQL.cerrar()` · `MotorSQL.estado()`.

## 5. Mediciones (todas de ejecuciones reales)

Entorno: Windows 11, Ryzen 5 3600 (6 núcleos/12 hilos), Chromium (headless shell) de Playwright 1.64.1, servidor estático propio en 127.0.0.1 (sin latencia de red; la limitación de ancho de banda se hace en el servidor). Consulta: la de la portada sobre `precios-luz-2024.csv` (2 184 filas). «Frío» = perfil de navegador nuevo (caché vacía); «caché» = mismo perfil, caché HTTP con `max-age=600` (como Pages). 5 repeticiones cada una; se da la mediana (y el máximo de la «pulsación completa»). «Pulsación completa» = arranque del motor + registrar el CSV + primera consulta. Los 5/5 resultados fueron exactos en todas las variantes.

### 5.1 Lote principal (máquina sin la carga posterior de 5.2)

| Variante | Arranque motor | de ello, instanciar wasm | Registrar CSV | 1.ª consulta | Siguientes | **Pulsación completa** (máx.) | Bytes servidos |
|---|---:|---:|---:|---:|---:|---:|---:|
| Frío, sin compresión, local | 903 ms | 810 | 113 | 27,7 | 2,9 | **1 039 ms** (1 301) | 35 302 648 |
| Caché, sin compresión | 677 ms | 589 | 123 | 28,4 | 3,0 | **834 ms** (938) | 0 |
| Frío, gzip, local | 830 ms | 744 | 122 | 29,1 | 3,0 | **991 ms** (2 153) | 7 937 285 |
| Caché, gzip | 662 ms | 584 | 115 | 30,2 | 3,5 | **809 ms** (1 017) | 0 |
| Frío, gzip, **16 Mbit/s** | 4 457 ms | 4 343 | 127 | 28,1 | 3,1 | **4 615 ms** (5 843) | 7 937 285 |
| Caché (tras 16 Mbit/s) | 646 ms | 570 | 109 | 35,8 | 2,9 | **789 ms** (1 006) | 0 |
| Frío, gzip, **4 Mbit/s** | 15 944 ms | 15 838 | 120 | 27,1 | 2,8 | **16 091 ms** (17 215) | 7 937 285 |
| Caché (tras 4 Mbit/s) | 647 ms | 559 | 120 | 28,2 | 2,7 | **788 ms** (984) | 0 |

En las 5 repeticiones en caché el servidor registró 0 bytes y 0 peticiones al `.wasm`. La primera consulta tarda más que las siguientes (28 ms frente a 3 ms) por la planificación inicial; son dos órdenes de magnitud por debajo del presupuesto.

### 5.2 Efecto de la carga de la máquina (ventana posterior)

Durante las pruebas finales la máquina quedó compartida con otros procesos (`LoadPercentage` = 93 %: otros hilos de trabajo, navegadores, etc.). Misma prueba (frío/caché, sin compresión, local) repetida en ese estado: arranque **1 813 ms** frío / **1 417 ms** caché; pulsación completa **2 073 ms** frío (máx. 2 202) y **1 642 ms** caché (máx. 1 880). La consulta pasó de 28 a 56 ms. Es decir, **el arranque se duplica con la carga**; las cifras de 5.1 corresponden a una máquina menos cargada (no registré su carga en ese momento) y son sensibles a esto. La calibración de CPU de un bucle JS fijo (60 ms) no cambió, así que el efecto está en la compilación/instanciación del WASM (que usa varios hilos de fondo).

### 5.3 «CPU lenta a 390 px» — medición limitada

Con emulación de CDP (`setCPUThrottlingRate` ×4 y ×6, viewport 390 px, sin compresión, lote principal): pulsación completa en frío **1 231 ms** (×4) y **1 365 ms** (×6); caché **978 ms** y **962 ms**; registrar el CSV pasa de 113 a 185–192 ms y la 1.ª consulta de 28 a 42–47 ms. **Esta cifra subestima un móvil real**: la limitación de CDP solo frena el hilo principal; la instanciación del WASM ocurre en el worker y casi no cambió (810 → 845–876 ms). Con gzip y ×4 en frío: 1 352 ms (máx. 2 252). No se ha probado en un móvil ni con Firefox/WebKit (los navegadores instalados no coinciden con la versión de Playwright).

### 5.4 Memoria (Chromium, árbol de procesos, 3 repeticiones)

Página sin motor: 271–313 MB de memoria residente (168 MB privada, es el navegador). Con el motor arrancado: 447–478 MB (+176 MB residente, +184 MB privada). Tras cargar el CSV y una consulta: 453–495 MB (+180–185 MB residente; privada 410–418 MB, es decir **≈ +245 MB privada** sobre la página sin motor). Heap JS de la página: ~10 MB (el resto es el worker y la memoria del WASM).

## 6. Comprobaciones funcionales (`pruebas.cjs`: 50/50 OK; `offline.cjs`: 11/11 OK)

- **Interfaz real**: al pulsar «Ejecutar» sale la tabla `2024-01 | 744 | 139,51`, `2024-02 | 696 | 106,64`, `2024-03 | 743 | 89,97`, total `2183 | 112,17` (el total llega con `mes = NULL` por `GROUPING SETS`; el producto debe rotularlo «Total»).
- **3 datasets con `GROUP BY` frente a DuckDB nativo 1.5.6 (venv aislado de Python)**: `ventas-mensuales` (por tienda), `transacciones-fraude` (por canal, con `SUM` de enteros, que DuckDB devuelve como HUGEINT) y `nba-partidos` (por equipo, `ROUND`, cociente de sumas): **idénticos bit a bit**. Un cuarto caso sin `ROUND` (`AVG` y `STDDEV_SAMP` crudos) también idéntico bit a bit. Tiempos de consulta en WASM: 53 ms (la primera), 7,5 y 6,6 ms.
- **Los 23 CSV**: número de filas igual al de `datasets.json` y al nativo (23/23); tipos inferidos por `read_csv` **idénticos** a los del nativo (23/23). `registrarCSV` tarda entre 9 y 201 ms por dataset (mediana ≈ 27 ms; los más lentos, 130–201 ms, son el primero —calentamiento del motor— y los de 52–240 KB).
- **Aviso**: el motor WASM es DuckDB v1.4.3 y la referencia nativa es 1.5.6. Coinciden en todo lo probado, pero no hay garantía entre versiones (p. ej. inferencia de tipos); conviene fijar la versión nativa de verificación del contenido a la misma 1.4.x.
- **Error de sintaxis** (`SELEC 1 …`): `error` con el mensaje de DuckDB (línea y marca de columna) y la consulta siguiente funciona. También tabla inexistente y error de conversión. Consulta vacía y dos sentencias seguidas no revientan (se devuelve el resultado de la última).
- **0 filas**: `filas = []` con las columnas presentes.
- **CSV con acentos y comas**: texto con BOM, CRLF, comas dentro de campos entrecomillados, comillas dobles escapadas, salto de línea dentro de un campo, `ñ`, `Á`, `ë`, `ª`, un campo vacío: los 4 registros se recuperan exactos; `length('Niño, Ángel') = 11`; `upper` y `GROUP BY` sobre letras acentuadas correctos. Delimitador `;` autodetectado.
- **Tipos**: BIGINT > 2⁵³ (`9007199254740993`) sin pérdida; DECIMAL(18,3), DECIMAL(38,9) y HUGEINT exactos como texto; fechas sin desplazamiento (incluida `1900-01-01`); TIMESTAMP, TIME, INTERVAL (`1 year 2 months 3 days 04:00:00`), LIST y STRUCT legibles.
- **Hilo principal**: mientras corre una consulta de 8 s la página sigue respondiendo (30 ticks de 10 ms en 300 ms).
- **Dentro de un Worker clásico** (`importScripts('motor-sql.js')`, worker anidado): resultado exacto, 1,02 s en total.
- **Ciclo de vida**: `cerrar()` + `ejecutar` da un error claro, `iniciar()` posterior funciona (0,86 s con caché), `iniciar()` sin `base` funciona, doble `iniciar()` es idempotente, una `base` equivocada da error claro y permite reintentar.

### Viabilidad offline (service worker simulado, `sw.js`)

1. Instalación: descarga los 6 ficheros, comprueba **bytes y sha256** de cada uno contra `precache.json` (generado del `MANIFIESTO.json`) y los guarda en Cache Storage. Instalación completa en 990 ms en local; el `.wasm`: 647 ms de descarga + **214 ms de sha256**. Si un solo fichero no coincide, la instalación falla y se borra la caché parcial.
2. **Negativo**: con el `.wasm` alterado en el servidor (un byte distinto), el SW **rechaza** la instalación («verificación sha256 fallida»), no queda SW activo ni caché.
3. **Sin red de verdad** (se apaga el servidor y un `fetch` a un recurso no precacheado falla): la página carga desde el SW; pulsar «Ejecutar» arranca el motor, carga el CSV y devuelve el resultado exacto (1 847 ms desde el clic, estado `4 filas en 65 ms`); 5 repeticiones sin red, todas exactas: arranque mediana 1 332 ms (instanciar 1 196), CSV 182, consulta 58, total 1 596 ms.
4. Esas cifras offline (1,6 s) se midieron en la ventana con la máquina cargada. Para aislar el efecto del SW se hizo un A/B intercalado en la misma ventana: **caché HTTP 1 640 ms** frente a **service worker 1 730 ms** de mediana (5+5 repeticiones, todas exactas): el SW cuesta ≈ 5 % y no cambia la conclusión. Leer 34 MB de Cache Storage desde el SW toma ≈ 70 ms y compilar el módulo 100–200 ms.

## 7. Riesgos y puntos a decidir

1. **Peso en Pages**: 33,6 MiB en el sitio y ≈ 7,9 MB en la red por primera visita **solo si Pages comprime el `.wasm`**; no he podido verificarlo (la comprobación con un sitio de terceros pasó por Cloudflare y no vale). Sin compresión serían 35,3 MB en la primera visita (medido: 35 302 648 B). Hay que comprobarlo tras el primer despliegue (`curl -I -H "Accept-Encoding: gzip"` sobre el `.wasm`). Además, cada actualización del `.wasm` añade ≈ 8 MB comprimidos al historial de git.
2. **Límite de 100 MB por fichero**: el mayor es 34,2 MB (34 % del límite). El `mvp` (39,4 MB) y cualquier futura versión siguen por debajo, pero no hay margen para tener varias versiones del `.wasm` en el mismo árbol de ficheros sin mirar el límite total del sitio (1 GB).
3. **Memoria en móvil**: +176 MB residente y ≈ +245 MB privada al arrancar y consultar, sobre el navegador. En un móvil de gama baja con muchas pestañas es el riesgo real de cierre de pestaña. Mitigación: `cerrar()` al salir de la lección SQL y no precargar en la portada. No se ha medido en móvil.
4. **CPU lenta**: la emulación a ×4/×6 solo frena el hilo principal (no el WASM del worker), así que no vale como medida de un móvil real; el único dato sólido es que el arranque se duplicó con la máquina de escritorio cargada. En un móvil de gama baja el arranque puede superar los 2–4 s sin que sea un error. Hace falta una medición en un dispositivo real.
5. **Primera visita**: 4,6 s a 16 Mbit/s y 16,1 s a 4 Mbit/s (gzip, medidos con limitación en el servidor). Es un coste único, pero la interfaz debe mostrarlo («Cargando el motor SQL, ≈ 8 MB, solo la primera vez») y funcionar si se pierde la conexión a mitad (no se ha probado qué pasa si la conexión se corta durante la instalación del SW).
6. **Consultas largas**: un motor de un hilo no se puede interrumpir (`cancelSent` no corta una consulta en curso: una de 8,5 s siguió hasta el final). `ejecutar` implementa un límite (30 s por defecto): mata el worker, vuelve a arrancar el motor y repone las tablas (700 ms de límite de prueba → corta a los 0,7 s y deja el motor listo con las tablas en 2,0 s en total). Las tablas se reponen desde copias en memoria de los CSV.
7. **SQL del alumno con acceso externo**: por defecto una consulta puede hacer `read_csv('https://…')` y el motor lo ejecutó (con CORS permisivo, para un sitio local). Para el portal conviene ejecutar `SET enable_external_access=false` **después** de registrar los CSV (comprobado: bloquea `read_csv` de URL con «Permission Error», las tablas ya creadas siguen funcionando; pero también impide registrar más CSV a continuación; habría que registrar todos antes, o reiniciar el motor para añadir uno). Pendiente decidir el orden en la integración.
8. **Compatibilidad**: solo `eh`; un navegador sin excepciones WASM no arranca (error claro). Solo probado en Chromium.
9. **Versión del motor** (v1.4.3) distinta de la del nativo con el que se verifica el contenido (1.5.6): fijar la misma, o aceptar y vigilar diferencias.
10. **Contenido**: el total de `GROUPING SETS` llega como `NULL`; el rótulo «Total» lo pone el producto. Zona horaria del motor = la del equipo (`Etc/GMT-1` aquí); las fechas se formatean en UTC sin desplazamiento, pero `current_date`/`now()` dependen de ella.

## 8. Qué hay en la carpeta

- Entrega: `vendor\duckdb\` (solo lo necesario + `MANIFIESTO.json`), `motor-sql.js`.
- Pruebas reproducibles: `index.html` (página de prueba), `servidor.cjs` (servidor estático de puerto efímero con compresión, ancho de banda y registro de bytes), `medir.cjs` (frío/caché ×5), `pruebas.cjs`, `offline.cjs` + `sw.js` + `precache.json`, `ab.cjs`, `memoria.cjs`, `worker-prueba.js`, `nativo.py` (referencia con DuckDB nativo; venv en `.venv`), `construir.cjs`, `src\entrada.mjs`.
- Resultados en `resultados\` (JSON y logs de cada ejecución), incluido `eh-vs-mvp.json`.
- Limpieza pendiente por quien integre: `node_modules`, `.venv` y `build` no forman parte de la entrega.
