import numpy as np

# 20 peticiones medidas en la misma maquina. ttft = instante del primer token y fin = instante del
# ultimo, en segundos; tokens = tokens generados en esa peticion.
ttft = np.array([0.42, 0.51, 0.38, 0.47, 0.55, 0.43, 0.62, 0.48, 1.35, 0.44,
                 0.52, 0.40, 0.58, 0.46, 0.49, 0.53, 0.41, 0.57, 0.45, 1.62])
fin = np.array([3.10, 2.60, 2.20, 2.90, 3.40, 2.70, 3.80, 3.00, 6.90, 2.80,
                3.20, 2.40, 3.60, 2.90, 3.10, 3.30, 2.50, 3.70, 2.80, 7.40])
tokens = np.array([180, 140, 120, 160, 200, 150, 210, 170, 320, 155,
                   185, 130, 205, 165, 175, 190, 135, 215, 160, 340])

tps = tokens / (fin - ttft)
print(f"peticiones: {ttft.size}")
print(f"TTFT media {ttft.mean():.3f} s · p50 {np.percentile(ttft, 50):.3f} s · p95 {np.percentile(ttft, 95):.3f} s · max {ttft.max():.3f} s")
print(f"tokens/s media {tps.mean():.1f} · p50 {np.percentile(tps, 50):.1f} · min {tps.min():.1f}")

# Memoria de los pesos: parametros x bytes por peso. El KV cache va aparte y crece con el contexto.
parametros = 7e9
print()
for nombre, bytes_peso in [("fp16", 2), ("int8", 1), ("int4", 0.5)]:
    print(f"pesos {nombre}: {parametros * bytes_peso / 1e9:.1f} GB")

# Con la media no se ve la cola: 2 de 20 peticiones se llevan el p95.
print()
print("peticiones por encima de 1 s:", int((ttft > 1.0).sum()), "de", ttft.size)