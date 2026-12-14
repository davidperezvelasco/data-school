import pathlib, json, re
pp = pathlib.Path(r"F:\Proyectos\ProyectoServidor\aprender\web\datos\portal.js").read_text(encoding="utf-8",errors="replace")
print(pp[:1200])
print("len",len(pp))
# try extract JSON after =
idx=pp.find("=")
data=json.loads(pp[idx+1:].strip().rstrip(";"))
print("keys", list(data.keys()) if isinstance(data,dict) else type(data))
if isinstance(data,dict):
    for k,v in data.items():
        print(k, type(v).__name__, len(v) if hasattr(v,'__len__') else '')
        if isinstance(v,list) and v:
            print("  sample:", json.dumps(v[0],ensure_ascii=False)[:800])
        if isinstance(v,dict) and v:
            kk=list(v.keys())[:3]
            for key in kk:
                print(" ",key, json.dumps(v[key],ensure_ascii=False)[:600])
