import pathlib, json, re
pp = pathlib.Path(r"F:\Proyectos\ProyectoServidor\aprender\web\datos\portal.js").read_text(encoding="utf-8",errors="replace")
data=json.loads(pp[pp.find("=")+1:].strip().rstrip(";"))
for rid,v in data["recursos"].items():
    if v.get("resourceType")!="concept":
        print(f"{rid} | {v.get('t')} | {v.get('n')} | rutas={','.join(v.get('r',[]))} | ds={v.get('dataset','')} | {v.get('s','')[:140]}")
print("\n--- itinerarios proyecto detalle ---")
p = pathlib.Path(r"F:\Proyectos\ProyectoServidor\aprender\web\datos\itinerarios.js").read_text(encoding="utf-8",errors="replace")
itin=json.loads(re.search(r"window\.ITINERARIOS\s*=\s*(\[.*\])\s*;?\s*$",p,re.S).group(1))
for it in itin:
    print(it["id"], "|", it["proyecto"]["titulo"], "|", it["proyecto"]["entregable"][:200])
# check proyectos field elsewhere in portal.js raw
for m in re.finditer(r'"(?:proyecto|paquete)"\s*:\s*"([^"]+)"', pp[:200000]):
    print("projRef", m.group(1))
    break
# buscar P\d\d en recursos
print([k for k in data["recursos"] if k.startswith("P")][:20])
