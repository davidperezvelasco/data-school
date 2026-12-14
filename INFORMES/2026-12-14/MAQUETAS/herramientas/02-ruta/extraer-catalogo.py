import pathlib, re, json
root = pathlib.Path(r"F:\Proyectos\ProyectoServidor\aprender\contenido")
out = pathlib.Path(__file__).parent / "catalogo.json"

def parse_fm(text):
    if not text.startswith("---"):
        return {}
    end = text.find("\n---", 3)
    fm = text[3:end]
    d = {}
    for line in fm.splitlines():
        m = re.match(r"^(\w+):\s*(.*)$", line)
        if m:
            d[m.group(1)] = m.group(2).strip()
    return d

def parse_list(s):
    s = s.strip()
    if s.startswith("[") and s.endswith("]"):
        inner = s[1:-1].strip()
        if not inner:
            return []
        # simple split respecting quotes (values here are simple)
        parts, cur, q = [], "", None
        for ch in inner:
            if q:
                cur += ch
                if ch == q:
                    q = None
            elif ch in "\"'":
                q = ch; cur += ch
            elif ch == ",":
                parts.append(cur.strip()); cur = ""
            else:
                cur += ch
        if cur.strip():
            parts.append(cur.strip())
        return [p.strip("\"'") for p in parts]
    return [s] if s else []

items = []
for p in sorted(root.glob("f*/*.md")):
    text = p.read_text(encoding="utf-8", errors="replace")
    fm = parse_fm(text)
    if not fm.get("id"):
        continue
    items.append({
        "id": fm.get("id", ""),
        "titulo": fm.get("titulo", ""),
        "fase": fm.get("fase", ""),
        "nivel": fm.get("nivel", ""),
        "rutas": parse_list(fm.get("rutas", "")),
        "prerequisitos": parse_list(fm.get("prerequisitos", "")),
        "tags": parse_list(fm.get("tags", "")),
        "resumen": fm.get("resumen", ""),
        "fichero": str(p.relative_to(root)),
        "bloques_codigo": text.count("```"),
    })
out.write_text(json.dumps(items, ensure_ascii=False, indent=1), encoding="utf-8")
print(f"total={len(items)} -> {out}")
from collections import Counter
print("niveles", Counter(i["nivel"] for i in items))
print("rutas", Counter(r for i in items for r in i["rutas"]))
print("fases", Counter(i["fase"] for i in items))
# itinerarios / proyectos reales
for name in ["itinerarios.js", "paquetes.js", "planes.js"]:
    pp = pathlib.Path(r"F:\Proyectos\ProyectoServidor\aprender\web\datos") / name
    if pp.exists():
        t = pp.read_text(encoding="utf-8", errors="replace")
        print(f"\n==== {name} ({len(t)} chars) primeras 3000 ====")
        print(t[:3000])
