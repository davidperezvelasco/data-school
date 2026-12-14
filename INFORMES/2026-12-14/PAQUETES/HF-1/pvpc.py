import csv, statistics
from collections import Counter
p = r"F:\Proyectos\ProyectoServidor\aprender\datos\reales\precios-luz-2024.csv"
rows = list(csv.DictReader(open(p, encoding="utf-8-sig")))
vals = [float(r["precio_eur_mwh"]) for r in rows]
trim = [float(r["precio_eur_mwh"]) for r in rows if r["fecha"] <= "2024-03-31"]
extra = [r for r in rows if r["fecha"] > "2024-03-31"]
print(f"n_total={len(vals)} n_trim={len(trim)} extra={extra}")
print(f"media_total={sum(vals)/len(vals):.6f}")
print(f"media_trim={sum(trim)/len(trim):.6f}")
print(f"mediana_total={statistics.median(vals):.4f} min={min(vals)} max={max(vals)}")
c = Counter(r["fecha"] for r in rows)
print("dias_total", len(c), "2024-03-31", c["2024-03-31"], "2024-04-01", c.get("2024-04-01"))
print("trim_days", len([d for d in c if d <= "2024-03-31"]))
# coste simulado si depende de media? solo confirmamos resto no cambia: mediana/min/max sobre total ya impresos
