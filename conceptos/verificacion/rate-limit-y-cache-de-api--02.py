# Servidor simulado: el ETag cambia cuando cambia la version del recurso.
versiones = {
    "precios": [(0.0, "v1"), (2.0, "v2"), (5.0, "v3")],
    "cartera": [(0.0, "a1"), (4.0, "a2")],
}
CUERPO_BYTES = 1000
TTL = 1.0


def etag_en(url, ahora):
    vigente = None
    for instante, etag in versiones[url]:
        if instante <= ahora:
            vigente = etag
    return vigente


cache = {}  # url -> (etag, caduca_en)
peticiones = [(0.0, "precios"), (0.3, "cartera"), (0.8, "precios"), (2.2, "precios"),
              (2.5, "cartera"), (4.1, "precios"), (5.4, "precios"), (5.6, "cartera"),
              (6.0, "precios"), (6.2, "precios")]
sin_red = revalidaciones = descargas = bytes_evitados = 0

for ahora, url in peticiones:
    etag_servidor = etag_en(url, ahora)
    if url in cache and ahora < cache[url][1]:
        sin_red += 1
        bytes_evitados += CUERPO_BYTES
        continue
    if url in cache and cache[url][0] == etag_servidor:
        revalidaciones += 1          # If-None-Match -> 304: sin cuerpo
        bytes_evitados += CUERPO_BYTES
        cache[url] = (etag_servidor, ahora + TTL)
        continue
    descargas += 1                   # 200: cuerpo completo y ETag nuevo
    cache[url] = (etag_servidor, ahora + TTL)

total = len(peticiones)
print("peticiones:", total)
print("servidas de cache sin red:", sin_red)
print("revalidaciones 304       :", revalidaciones)
print("descargas 200            :", descargas)
print(f"bytes evitados: {bytes_evitados} de {total * CUERPO_BYTES} "
      f"({bytes_evitados / (total * CUERPO_BYTES):.0%})")