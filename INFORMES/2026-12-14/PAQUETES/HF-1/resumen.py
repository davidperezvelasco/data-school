import json
for et in ("antes", "despues"):
    d = json.load(open(rf"F:\Proyectos\data-school\INFORMES\2026-12-14\PAQUETES\HF-1\{et}\contrastes.json", encoding="utf-8"))
    print(f"== {et} ==")
    for clave in ("claro-1280", "oscuro-1280", "claro-390", "oscuro-390"):
        v = d[clave]
        pasos = v["portada"]["pasos"]
        past = v["proyectos"]["pastilla"]
        nodo = v["p20"]["biNodo"]; kpi = v["p20"]["biKpi"]
        logo = v["portada"]["logo"]
        foco = v["focoTrasRuta"]
        print(f"{clave}: pasos-li={pasos[0].get('contraste')} pasos-p={pasos[1].get('contraste')} paso-num={pasos[2].get('contraste')} pastilla={past.get('contraste')} bi-nodo={nodo.get('contraste')} bi-kpi={kpi.get('contraste')} logo-lineas={logo.get('lineasAprox')} logo-nowrap={logo.get('nowrap')} foco-activo={foco.get('activo')} foco-outline={foco.get('principalOutline')}")
