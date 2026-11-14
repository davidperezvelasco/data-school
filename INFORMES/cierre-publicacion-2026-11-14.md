# Cierre: build reproducible, publicación y tres tamaños (2026-11-14)

**Estado: publicado y demostrado.** El 8/8 que decía la versión anterior de este informe **no se
sostenía**: al volver a medirlo daba **7/8**. Aquí está la causa, el arreglo y la comprobación nueva.

## 1 · Lo que se midió al retomar (antes)

`node _verificar-publicacion-2026-11-13.mjs` (compara `web/` con la URL):

```text
ok    index.html · 503d0025582b / 503d0025582b
ok    assets/estilo.css · aef110aa246e / aef110aa246e
FALLA assets/paquete.js · 1730566 B · 72d70fe38b46 / 27049b9818af
ok    manifest.webmanifest · 3ee5fd531b4d / 3ee5fd531b4d
...
7/8 ficheros publicados coinciden byte a byte con el build local.
```

Mismo tamaño, bytes distintos: no era corrupción, era un build **no reproducible**.

## 2 · Causa raíz (encontrada, no supuesta)

`generar.mjs:1131` escribía en `web/datos/portal.js`:

```js
const cabecera = `// Generado por generar.mjs el ${new Date().toISOString()} — no editar a mano.\n`;
```

`assets/paquete.js` concatena ese fichero. Por tanto **cada compilación cambiaba los bytes** y el
hash publicado solo podía coincidir hasta la siguiente compilación. Tres compilaciones seguidas,
tres hashes distintos del mismo tamaño: `27049b9818af` (publicado), `72d70fe38b46`, `7eb1c46f06fe`.

## 3 · Arreglo (una línea + comentario)

La marca pasa a ser determinista; si hace falta fecha, se fija con `SOURCE_DATE_EPOCH`:

```js
const sello = process.env.SOURCE_DATE_EPOCH
  ? ` el ${new Date(Number(process.env.SOURCE_DATE_EPOCH) * 1000).toISOString()}`
  : "";
const cabecera = `// Generado por generar.mjs${sello} — no editar a mano.\n`;
```

**Prueba de reproducibilidad:** dos `node generar.mjs` seguidos dan `paquete.js`
`15586f987914652e…`, y el build que hizo el publicador (`npm run setup`) da **el mismo** hash.
Tres compilaciones, un solo hash.

## 4 · Publicación

- Repo publicado: `ErDeivih/data-school-site`, rama `main`, commit **`d780550`** (antes `bd078db`).
- `deploy=success` en el check-run de ese commit y **HTTP 200**.
- Comandos: `powershell -File scripts\publicar-github-pages.ps1`, `node _verificar-publicacion-2026-11-13.mjs`, `curl`, `node _tipografia-publica.mjs`.

```text
ok    index.html · http=200 · 6561 B · 503d0025582b / 503d0025582b
ok    assets/estilo.css · http=200 · 161950 B · aef110aa246e / aef110aa246e
ok    assets/paquete.js · http=200 · 1730370 B · 15586f987914 / 15586f987914
ok    manifest.webmanifest · http=200 · 474 B · 3ee5fd531b4d / 3ee5fd531b4d
ok    datos/paquetes.js · http=200 · 7935 B · 511692ef8692 / 511692ef8692
ok    assets/marca.js · http=200 · 1278 B · 6be19c5528b3 / 6be19c5528b3
ok    paquetes/P20-codigo.zip · http=200 · 17665 B · 63f6bfd076d6 / 63f6bfd076d6
ok    og/tarjeta-og.png · http=200 · 52411 B · f54359dde2ec / f54359dde2ec

8/8 ficheros publicados coinciden byte a byte con el build local.
```

## 5 · Códigos HTTP de las rutas principales (medidos con `curl`)

| Ruta | HTTP | Bytes |
| --- | --- | --- |
| `/` | 200 | 6561 |
| `/assets/estilo.css` | 200 | 161950 |
| `/assets/paquete.js` | 200 | 1730370 |
| `/manifest.webmanifest` | 200 | 474 |
| `/datos/paquetes.js` | 200 | 7935 |
| `/assets/marca.js` | 200 | 1278 |
| `/paquetes/P20-codigo.zip` | 200 | 17665 |
| `/og/tarjeta-og.png` | 200 | 52411 |

## 6 · Los tres tamaños en la foto publicada

`node _tipografia-publica.mjs` (Playwright contra la URL):

```text
portada 390: H1 34 px · H2 24.7 px · H3 19 px · Georgia
portada 1280: H1 43.5 px · H2 24.7 px · H3 19 px · Georgia
indice 390: H1 34 px · H2 24.7 px · H3 19 px · Georgia
indice 1280: H1 43.5 px · H2 24.7 px · H3 19 px · Georgia
p20 390: H1 34 px · H2 24.7 px · H3 19 px · Georgia
p20 1280: H1 43.5 px · H2 24.7 px · H3 19 px · Georgia

Escala real en la URL publicada: H1 > H2 > H3 en las tres pantallas.
```

## 7 · Lectura

Lo que fallaba no era la tipografía: era que el «8/8» se medía contra un build que ya no era el
publicado, porque **el build no era reproducible**. Con la marca determinista, el 8/8 es una
propiedad comprobable en cualquier compilación, no una foto de un momento. Y la foto publicada
tiene los tres tamaños en las tres pantallas.
