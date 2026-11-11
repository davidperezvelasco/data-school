import numpy as np

ttft = np.array([0.42, 0.51, 0.38, 0.47, 0.55, 0.43, 0.62, 0.48, 1.35, 0.44,
                 0.52, 0.40, 0.58, 0.46, 0.49, 0.53, 0.41, 0.57, 0.45, 1.62])

rng = np.random.default_rng(2026)
n = ttft.size
p95_boot = np.empty(10000)
media_boot = np.empty(10000)
for i in range(10000):
    muestra = rng.choice(ttft, size=n, replace=True)  # remuestreo con reemplazo
    p95_boot[i] = np.percentile(muestra, 95)
    media_boot[i] = muestra.mean()

p95 = np.percentile(ttft, 95)
lo, hi = np.percentile(p95_boot, [2.5, 97.5])
media = ttft.mean()
lo_m, hi_m = np.percentile(media_boot, [2.5, 97.5])
print(f"p95 puntual: {p95:.3f} s · IC 95% bootstrap: [{lo:.3f}, {hi:.3f}] s · ancho {(hi - lo) * 1000:.0f} ms")
print(f"media puntual: {media:.3f} s · IC 95% bootstrap: [{lo_m:.3f}, {hi_m:.3f}] s · ancho {(hi_m - lo_m) * 1000:.0f} ms")
print(f"replicas: {p95_boot.size} · semilla fija para que el resultado se repita")