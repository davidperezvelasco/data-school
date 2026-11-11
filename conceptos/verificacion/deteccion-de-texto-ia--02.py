import numpy as np

sensibilidad = 0.80    # detecta el 80 % del texto de IA
especificidad = 0.95   # deja pasar el 95 % del texto humano
prevalencias = np.array([0.01, 0.05, 0.10, 0.25, 0.50, 1.00])

print("prevalencia  P(IA|marcado)  P(humano|no marcado)")
for p in prevalencias:
    vp = sensibilidad * p
    fp = (1 - especificidad) * (1 - p)
    ppv = vp / (vp + fp) if vp + fp else 0.0
    vn = especificidad * (1 - p)
    fn = (1 - sensibilidad) * p
    npv = vn / (vn + fn) if vn + fn else 0.0
    print(f"{p:10.0%}  {ppv:12.2f}  {npv:18.2f}")

# Lectura directa: de cada 1.000 textos revisados al 5 % de prevalencia, cuantos se marcan y cuantos son humanos.
p = 0.05
marcados = (sensibilidad * p + (1 - especificidad) * (1 - p)) * 1000
falsos = (1 - especificidad) * (1 - p) * 1000
print(f"\nal 5 % de prevalencia, de 1.000 textos se marcan {marcados:.0f} y {falsos:.0f} son humanos")