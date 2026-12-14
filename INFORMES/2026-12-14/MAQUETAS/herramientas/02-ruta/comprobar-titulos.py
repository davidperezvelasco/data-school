import pathlib, json, re, sys
sys.stdout.reconfigure(encoding="utf-8", errors="replace")
items = json.loads(pathlib.Path(r"F:\Proyectos\data-school\INFORMES\2026-12-14\MAQUETAS\herramientas\02-ruta\catalogo.json").read_text(encoding="utf-8"))
by = {i["id"]: i for i in items}
html = pathlib.Path(r"F:\Proyectos\data-school\INFORMES\2026-12-14\MAQUETAS\02-ruta.html").read_text(encoding="utf-8")
# extract JS step triples: ["id","Titulo","nivel",...]
triples = re.findall(r'\["([a-z0-9-]+)","([^"]+)","(básico|intermedio|avanzado|experto)"', html)
print(f"pasos en HTML: {len(triples)}")
mal = 0
for cid, titulo, nivel in triples:
    i = by.get(cid)
    if not i:
        print("ID INEXISTENTE", cid); mal += 1; continue
    real = i["titulo"].strip().strip('"')
    if real != titulo or i["nivel"] != nivel:
        print(f"DISTINTO {cid}: HTML={titulo}/{nivel} vs ficha={real}/{i['nivel']}"); mal += 1
print("distintos:", mal)
# ids unicos y repetidos entre ramas (calidad-de-datos se repite a proposito: analista y DE)
from collections import Counter
c = Counter(t[0] for t in triples)
print("repetidos:", {k: v for k, v in c.items() if v > 1})
print("unicos:", len(c))
# proyectos citados existen en portal.js?
pp = pathlib.Path(r"F:\Proyectos\ProyectoServidor\aprender\web\datos\portal.js").read_text(encoding="utf-8", errors="replace")
for code in ["P66", "P47", "P37", "P45"]:
    print(code, "en portal.js:", f'"proj:{code}"' in pp or f'proj:{code}' in pp)
