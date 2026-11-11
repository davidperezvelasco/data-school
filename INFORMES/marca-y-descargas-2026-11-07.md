# Marca Data School y descargas de proyectos (2026-11-07)

Corrección de marca y continuación del código descargable. Todo ejecutado en el portal, que es donde
vive la app; los proyectos siguen en data-school.

## 1 · La app vuelve a llamarse Data School

`sitio/marca.js` es la fuente única: `NOMBRE: "Data School"` y `SIGLA: "DS"`. A partir de ahí:

| Sitio | Antes | Ahora |
| --- | --- | --- |
| Título de la pestaña | Urdimbre | **Data School** |
| Cabecera | U + Urdimbre | **DS + Data School** |
| Manifiesto PWA (`name`, `short_name`) | Urdimbre | **Data School** |
| `package.json` | `name: urdimbre` | **`name: data-school`** (también `package-lock.json`) |
| `sitio/config.js` (nombre del producto) | Urdimbre | **Data School** |
| Correos y asuntos de la plataforma | «… en Urdimbre» | **«… en Data School»** |
| `.devcontainer` | Urdimbre | **Data School** |

El generador ya no escribe la marca a mano: `generar.mjs` importa `sitio/marca.js` y de ahí salen
`<title>`, la cabecera, el título de la versión imprimible y el manifiesto. Así la comprobación del
pipeline (`comprobar-nube`, `comprobar-entrega`, `probar-arranque`) sigue midiendo la misma fuente.

**El consentimiento NO se toca:** `muestra.v1.consentimiento` es una clave interna. Cambiarla dejaría
huérfano lo que la gente ya aceptó; sigue igual en `sitio/marca.js` (`CLAVE_CONSENTIMIENTO`) y en toda la
app.

**Comprobado:** `node generar.mjs` sale 0; en `web/index.html` el título es «Data School — datos que se
ejecutan» y la cabecera «DS Data School»; el manifiesto dice Data School; **0 apariciones de Urdimbre** en
el HTML/manifiesto generados. Con Chromium (Playwright), en HTTP y en `file://`, `document.title` es
«Data School», la cabecera «DS Data School» y el cuerpo no contiene «Urdimbre». Puertas del portal:
`comprobar-entrega` correcta y `probar-arranque` correcto (40 scripts, 44 rutas, ninguna vista vacía).

## 2 · Código descargable: de 1 a 31 paquetes

El recorrido de P65 se ha extendido al resto de proyectos del catálogo que tienen código en data-school:

- `recursos/paquetes/` guarda ahora **30 ZIP** (`P35-codigo.zip` … `P64-codigo.zip`) más el piloto
  `Data-School-P65-codigo.zip`.
- `generar.mjs` los copia a `web/paquetes/` y escribe `web/datos/paquetes.js` con **tamaño y sha256 de
  cada uno** (nada escrito a mano); la ficha del proyecto usa `window.PAQUETES` cuando no hay un
  `paquete` declarado.
- La sección «Código descargable» de la ficha muestra el botón, el tamaño y las **lecciones asociadas**
  (`rutaAprendizaje`); P65 conserva además su tabla fase → lección.

Comprobado: los **30 hashes del manifiesto coinciden con los ficheros** (script de verificación: 30
paquetes, 0 mal); `GET /paquetes/P37-codigo.zip` devuelve 15.295 bytes con el mismo sha256 que el ZIP de
data-school; la ficha de P37 y la de P65 pintan la sección en Chromium (P65 con tabla, P37 con 4 enlaces
de lecciones).

## 3 · Lo que no se ha tocado

- **GitHub Actions:** no se ha modificado `.github/`; siguen desactivadas.
- **Consentimiento:** `muestra.v1.consentimiento` intacta.
- **Datos legales:** los 9 campos del titular siguen vacíos y marcados; el comprobador legal sigue en
  81/0.
- **Sin commit ni push ni `npm run setup`:** los hace David.

Puertas del portal tras el cambio: catálogo **1.430 comprobaciones, 0 fallos**, fichas **55/55**,
`comprobar-entrega` correcta y `probar-arranque` correcto.

## 4 · Re-verificación (2026-11-07, 14:55)

Se volvió a regenerar el sitio y a pasar las puertas: título «Data School», cabecera «DS Data School»,
manifiesto Data School y 0 «Urdimbre»; catálogo 1.430/0, fichas 55/55, `comprobar-entrega` y
`probar-arranque` correctos; **30/30 hashes** de `web/datos/paquetes.js` coinciden con sus ficheros y
las descargas por HTTP devuelven P65 (4.786 bytes, sha256 `5745061a…`) y P37 (15.295 bytes,
sha256 `379eff7e…`) correctos. Sin cambios de contenido: todo seguía en su sitio.

## 17 · P14 y P28: 43 paquetes en el portal (2026-11-09, 00:55)

| Proyecto | Qué enseña | Comprobaciones | ZIP |
| --- | --- | ---: | --- |
| P14 · riesgo de cartera | beta, volatilidad, caída máxima, VaR95 y Sharpe | 17 | 7.536 B |
| P28 · precios de la luz | perfil horario, laborable/fin, renovable y previsión | 19 | 23.624 B |

- Paquetes en `recursos/paquetes/`, declarados en `sitio/proyectos.js`; `web/datos/paquetes.js` con
  **42 entradas** (P65 aparte) y tabla de `#/proyectos` con **43 filas y 43 enlaces**.
- P14 y P28 pintan su descarga y sus lecciones (4 y 3); ficha de `precios-luz.md` con la sección de P28.
- Puerta de descargas sobre el portal: **43/43 y 476 comprobaciones, verde** (P14 y P28 ejecutan su
  `verificar.py` desde el ZIP; P65 conserva 0/2/3).
- Puertas del portal: catálogo 1.430/0, fichas 55/55, `comprobar-entrega`, `probar-arranque` y legal 81/0.

## 16 · P27 y P30: 41 paquetes en el portal (2026-11-08, 00:30)

| Proyecto | Qué enseña | Comprobaciones | ZIP |
| --- | --- | ---: | --- |
| P27 · deriva del sensor | baseline robusto, umbral, 0 falsos positivos y turnos | 21 | 7.742 B |
| P30 · churn | regresión logística desde cero, umbral por coste y calibración | 24 | 8.390 B |

- Paquetes en `recursos/paquetes/`, declarados en `sitio/proyectos.js`; `web/datos/paquetes.js` con
  **40 entradas** (P65 aparte) y tabla de `#/proyectos` con **41 filas y 41 enlaces**.
- P27 y P30 pintan su descarga y sus 3 lecciones asociadas; fichas de `sensores-planta.md` y
  `clientes-churn.md` con su sección de descarga.
- Puerta de descargas sobre el portal: **41/41 y 454 comprobaciones, verde** (P27 y P30 ejecutan su
  `verificar.py` desde el ZIP; P65 conserva 0/2/3).
- Puertas del portal: catálogo 1.430/0, fichas 55/55, `comprobar-entrega`, `probar-arranque` y legal 81/0.

## 15 · P32 y P33: 39 paquetes en el portal (2026-11-08, 23:45)

| Proyecto | Qué enseña | Comprobaciones | ZIP |
| --- | --- | ---: | --- |
| P32 · NBA por posesión | emparejar los dos lados, puntos por posesión, triples y ventaja de casa | 19 | 8.355 B |
| P33 · Ciclismo | etapas, muestra por perfil, s/km y d de Cohen montaña-llano | 23 | 9.232 B |

- Paquetes en `recursos/paquetes/`, declarados en `sitio/proyectos.js`; `web/datos/paquetes.js` con
  **38 entradas** (P65 aparte) y tabla de `#/proyectos` con **39 filas y 39 enlaces**.
- P32 y P33 pintan su descarga y sus 3 lecciones asociadas; fichas de `nba-partidos.md` y
  `etapas-ciclismo.md` con su sección de descarga.
- Puerta de descargas sobre el portal: **39/39 y 432 comprobaciones, verde** (P32 y P33 ejecutan su
  `verificar.py` desde el ZIP; P65 conserva 0/2/3).
- Puertas del portal: catálogo 1.430/0, fichas 55/55, `comprobar-entrega`, `probar-arranque` y legal 81/0.

## 14 · P24 y P34: 37 paquetes en el portal (2026-11-08, 23:00)

| Proyecto | Qué enseña | Comprobaciones | ZIP |
| --- | --- | ---: | --- |
| P24 · Elo de fútbol | rating partido a partido, ventaja de campo, Brier y log-loss frente a la base | 23 | 11.578 B |
| P34 · Saque de tenis | tasa de saque global y por sacador/superficie, tipos y duración | 27 | 9.201 B |

- Paquetes en `recursos/paquetes/`, declarados en `sitio/proyectos.js`; `web/datos/paquetes.js` con
  **36 entradas** (P65 aparte) y tabla de `#/proyectos` con **37 filas y 37 enlaces**.
- P24 y P34 pintan descarga y sus 3 lecciones asociadas; ficha de `tenis-puntos.md` con la sección de
  P34 (la de fútbol está en data-school).
- Puerta de descargas sobre el portal: **37/37 y 410 comprobaciones, verde** (P24 y P34 ejecutan su
  `verificar.py` desde el ZIP; P65 conserva 0/2/3).
- Puertas del portal: catálogo 1.430/0, fichas 55/55, `comprobar-entrega`, `probar-arranque` y legal 81/0.

## 13 · P22 y P26: dos más en el portal (2026-11-08, 22:10)

El portal pasa de **33 a 35 paquetes**:

| Proyecto | Qué enseña | Comprobaciones | ZIP |
| --- | --- | ---: | --- |
| P22 · Finanzas desde cero | retorno acumulado y anualizado, volatilidad, retorno real con inflación y caída máxima | 18 | 7.860 B |
| P26 · Precios diarios | retornos logarítmicos, volatilidad anualizada, caída máxima y saltos > 3σ | 18 | 9.716 B |

- Paquetes en `recursos/paquetes/`, declarados en `sitio/proyectos.js`; `web/datos/paquetes.js` ya tiene
  **34 entradas** (P65 va aparte) y la tabla de `#/proyectos` sube a **35 filas y 35 enlaces**.
- P22 y P26 pintan su descarga y sus 3 lecciones asociadas; la ficha de `precios-accion.md` añade la
  sección de descarga de P26.
- Puerta de descargas sobre el portal: **35/35 y 388 comprobaciones, verde** (P22 y P26 ejecutan su
  `verificar.py` desde el ZIP; P65 conserva 0/2/3).
- Puertas del portal: catálogo 1.430/0, fichas 55/55, `comprobar-entrega`, `probar-arranque` y legal 81/0.

## 12 · Dos proyectos más en el portal: P11 y P31 (2026-11-08, 21:35)

El portal pasa de **31 a 33 paquetes**. Se añadieron dos proyectos de la parte antigua del catálogo,
con paquete autónomo y verificado:

| Proyecto | Qué enseña | Comprobaciones | ZIP |
| --- | --- | ---: | --- |
| P11 · Limpiar y unir la telemetría | grano por vuelta, 30 vueltas por piloto, separación de paradas y ritmo por piloto/compuesto | 25 | 9.048 B |
| P31 · Datos abiertos | contrato de 4 columnas, frescura en horas, linaje e idempotencia | 24 | 8.075 B |

- `recursos/paquetes/P11-codigo.zip` y `P31-codigo.zip`, declarados en `sitio/proyectos.js` con tamaño y
  sha256. `generar.mjs` los publica en `web/datos/paquetes.js` (ya 32 entradas; P65 va aparte) y la tabla
  de `#/proyectos` sube a **33 filas**.
- P11 y P31 muestran su descarga y las lecciones asociadas (`rutaAprendizaje`: 4 y 3); la ficha de
  `ventas-mensuales.md` añade la sección de descarga de P31.
- La puerta de descargas sobre las copias del portal: **33/33 paquetes y 366 comprobaciones, verde**
  (P11 y P31 ejecutan su `verificar.py` desde el ZIP; P65 conserva sus controles 0/2/3).
- Puertas del portal tras el cambio: catálogo 1.430/0, fichas 55/55, `comprobar-entrega`,
  `probar-arranque` y legal 81/0.

## 11 · Las copias servidas por el portal también se ejecutan (2026-11-08, 18:15)

`tools/verificar-descargas.mjs` acepta ahora una carpeta plana de ZIP (`--carpeta`) y reconoce el paquete
especial de P65 (LEEME, CSV en la raíz y controles `--caso` en vez de `verificar.py`). Pasado sobre
`F:\Proyectos\ProyectoServidor\aprender\recursos\paquetes`, que es lo que el portal sirve:

- **31/31 paquetes** abiertos y validados; **344 comprobaciones, verde**.
- Las **30 copias P35–P64** ejecutan su `verificar.py` **desde el ZIP servido** (no solo desde data-school).
- **P65** pasa sus tres controles: idéntico → 0, invertido → 2, sin-id → 3, y su LEEME no tiene enlaces
  relativos al repositorio.
- En data-school, la misma puerta sigue verde: **35/35 y 385 comprobaciones**.

## 10 · Índice único de descargas (2026-11-08, 18:00)

Nuevo [`proyectos/DESCARGAS.md`](../proyectos/DESCARGAS.md), generado por
[`tools/indice-descargas.mjs`](../tools/indice-descargas.mjs): las **35** filas con enlace a la ficha, al
README del código, al ZIP y a las comprobaciones declaradas en la salida real (**849** en total). Lee las
salidas aunque estén en UTF-16LE (algunas se capturaron con redirección de PowerShell) y cuenta las
líneas `OK` cuando el verificador no repite el total.

Enlazado desde [`proyectos/README.md`](../proyectos/README.md) (sección 5 bis). Comprobados los **130
enlaces** del índice y del README: 0 rotos.

## 9 · Puerta de descargas: los 35 ZIP se ejecutan fuera del repositorio (2026-11-08, 17:30)

Nuevo [`tools/verificar-descargas.mjs`](../tools/verificar-descargas.mjs): abre cada ZIP en una carpeta
temporal, comprueba que trae README, `requirements.txt`, `datos-ejemplo/` y verificador, que no lleva
`.env`, que el README no conserva enlaces relativos al repositorio y —con `--ejecutar`— que su
`verificar.py` termina en «RESULTADO: VERDE» **desde el ZIP extraído**, sin el repositorio alrededor.

Resultado: **35/35 ZIP, 385 comprobaciones, verde**. Es la prueba de que el código descargable no solo
existe: se puede ejecutar tal cual llega.

## 8 · Índice de descargas en el catálogo (2026-11-08, 17:15)

La página `#/proyectos` incluye un desplegable **«31 proyectos con código descargable»** con una tabla de
proyecto, paquete y tamaño, y un enlace de descarga por fila. Comprobado en Chromium: **31 filas, 31
enlaces**, el primero `paquetes/P35-codigo.zip`, título «Data School» y cabecera «DS Data School», sin
«Urdimbre». Las puertas del portal siguen correctas (catálogo 1.430/0, fichas 55/55, `comprobar-entrega`,
`probar-arranque` y legal 81/0) y los **30/30 hashes** de los paquetes coinciden.

## 7 · Los ZIP ya son autónomos (2026-11-08, 16:50)

Un ZIP descargado no tiene el repositorio alrededor: los enlaces del README a la ficha, a los conceptos
y a los datasets del catálogo quedaban muertos al descomprimirlo. Se añadió
[`tools/preparar-readme-zip.mjs`](../tools/preparar-readme-zip.mjs), que en la copia temporal del
paquete convierte esos enlaces externos en su texto (los internos del paquete y las URLs se conservan), y
`tools/empaquetar-codigo.ps1` lo ejecuta antes de comprimir.

- **35 ZIP** regenerados en data-school; **30 copiados** a `recursos/paquetes/` del portal y sitio
  regenerado. Los 30 hashes del manifiesto se actualizaron solos y coinciden (30/30).
- Comprobado sobre P37 descargado por HTTP: 15.163 bytes, sha256 `1c89a204…` (el del manifiesto) y
  **0 enlaces externos** en su README; la frase «Acompaña a la ficha» queda como texto, sin enlace roto.
- Puertas del portal tras el cambio: catálogo 1.430/0, fichas 55/55, `comprobar-entrega` y
  `probar-arranque` correctos. Data-school: código 35/35 y fichas 35/35.

## 6 · Descargas visibles en el listado (2026-11-08, 16:15)

Se añadió el enlace **«Descargar código»** a la fila de cada proyecto en la lista de `#/proyectos`,
además de la sección de la ficha. Comprobado en Chromium: **31 enlaces** de descarga en el listado (30
del manifiesto `PAQUETES` + P65, que declara su paquete en los metadatos), P65 presente, título y
cabecera Data School y 0 «Urdimbre». `probar-arranque` y `comprobar-entrega` siguen correctos.

## 5 · Segunda re-verificación (2026-11-08, 15:12)

Regenerado otra vez (`node generar.mjs` → 0) y verificadas las cuatro cosas: marca (título, cabecera,
manifiesto y 0 «Urdimbre»; Chromium correcto), paquetes (**31 ZIP**, **30/30 hashes** y P65 enlazado en
su ficha), guardados (**343**, 0 sin destino) y legal (páginas con 6/8/3 huecos marcados y sin datos
inventados). Puertas del portal: catálogo 1.430/0, fichas 55/55, `comprobar-entrega`, `probar-arranque` y
legal 81/0. Sin cambios de fondo.
