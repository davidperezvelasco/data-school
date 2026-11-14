# Cierre: tres tamaños tipográficos y build publicado (2026-11-14)

Paso corto de cierre. **No hizo falta republicar**: la comprobación demuestra que el build ya
publicado es byte a byte el del fuente y que la URL sirve los tres tamaños tipográficos. Queda
aquí la salida literal.

- Publicación: `bd078db` (ErDeivih/data-school-site, rama `main`, `deploy=success`).
- Fuente: commit `3eab89b` (código de la portada y de la tipografía); después solo han cambiado
  evidencias y documentos, no `sitio/`, `generar.mjs` ni `web/`.
- Comandos: `node _verificar-publicacion-2026-11-13.mjs`, `curl`, `node _tipografia-publica.mjs`.

```text
## Hashes publicado vs fuente
ok    index.html · http=200 · 6561 B · 503d0025582b / 503d0025582b
ok    assets/estilo.css · http=200 · 161950 B · aef110aa246e / aef110aa246e
ok    assets/paquete.js · http=200 · 1730566 B · 27049b9818af / 27049b9818af
ok    manifest.webmanifest · http=200 · 474 B · 3ee5fd531b4d / 3ee5fd531b4d
ok    datos/paquetes.js · http=200 · 7935 B · 511692ef8692 / 511692ef8692
ok    assets/marca.js · http=200 · 1278 B · 6be19c5528b3 / 6be19c5528b3
ok    paquetes/P20-codigo.zip · http=200 · 17665 B · 63f6bfd076d6 / 63f6bfd076d6
ok    og/tarjeta-og.png · http=200 · 52411 B · f54359dde2ec / f54359dde2ec
8/8 ficheros publicados coinciden byte a byte con el build local.

## Códigos HTTP
200  6561 B  https://erdeivih.github.io/data-school-site/
200  161950 B  https://erdeivih.github.io/data-school-site/assets/estilo.css
200  1730566 B  https://erdeivih.github.io/data-school-site/assets/paquete.js
200  474 B  https://erdeivih.github.io/data-school-site/manifest.webmanifest
200  52411 B  https://erdeivih.github.io/data-school-site/og/tarjeta-og.png
200  17665 B  https://erdeivih.github.io/data-school-site/paquetes/P20-codigo.zip

## Tres tamaños en la URL publicada
portada 390: H1 34 px · H2 24.7 px · H3 19 px · Georgia
portada 1280: H1 43.5 px · H2 24.7 px · H3 19 px · Georgia
indice 390: H1 34 px · H2 24.7 px · H3 19 px · Georgia
indice 1280: H1 43.5 px · H2 24.7 px · H3 19 px · Georgia
p20 390: H1 34 px · H2 24.7 px · H3 19 px · Georgia
p20 1280: H1 43.5 px · H2 24.7 px · H3 19 px · Georgia
Escala real en la URL publicada: H1 > H2 > H3 en las tres pantallas.
```

Lectura: **8/8 hashes idénticos**, **HTTP 200** en índice, CSS, JS, manifiesto, tarjeta OG y ZIP
P20; y la escala real (H1 > H2 > H3) presente en portada, índice y P20 a 390 y 1280. La «foto
publicada» ya tiene los tres tamaños que tiene la app.
