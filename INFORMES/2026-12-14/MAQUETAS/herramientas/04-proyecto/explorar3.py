# -*- coding: utf-8 -*-
import re, os, sys, json, csv, glob, zipfile
sys.stdout.reconfigure(encoding="utf-8", errors="replace")
base = r"F:\Proyectos\ProyectoServidor\aprender"
app = open(os.path.join(base,"sitio","app.js"), encoding="utf-8", errors="replace").read()

# buscar literal de secciones en render de proyecto: imprimir contexto de palabras clave de interfaz
for kw in ["Criterio de terminado","Tu entregable","Cómo se verifica","Como se verifica","Paquete verificable","Descargar el paquete","Abrir en SQL","hoja de ruta","Hitos","Rúbrica","Evaluación automática","referencia"]:
    idxs=[m.start() for m in re.finditer(re.escape(kw), app, re.I)]
    print(kw, len(idxs))
    for i in idxs[:2]:
        print("   ...", app[max(0,i-200):i+300].replace("\n"," ")[:500])

print("\n=== buscar 'verificar' contexto ===")
for m in list(re.finditer(r"verific\w*", app, re.I))[:15]:
    i=m.start()
    print(app[max(0,i-160):i+220].replace("\n"," ")[:380])
    print("---")

print("\n=== ZIPs P28 P66 localizables ===")
for raiz in [base, r"F:\Proyectos\data-school"]:
    for p in glob.glob(os.path.join(raiz,"**","P28-codigo.zip"), recursive=True)[:3]:
        print(p)
    for p in glob.glob(os.path.join(raiz,"**","P66-codigo.zip"), recursive=True)[:3]:
        print(p)

print("\n=== paquetes en recursos ===")
for p in glob.glob(os.path.join(base,"**","paquetes","*"), recursive=True)[:10]:
    print(p)
for p in glob.glob(os.path.join(base,"web","paquetes","*"))[:10]:
    print(p)

print("\n=== schema 8: buscar arrays de secciones del proyecto ===")
# imprimir todo literal h2/h3 dentro de funcion de detalle proyecto: buscar 'criterioTerminado' en app.js
for m in re.finditer(r"criterioTerminado", app):
    i=m.start()
    print(app[max(0,i-600):i+1800])
    print("=====")
    break
print("count criterioTerminado", len(re.findall(r"criterioTerminado", app)))
print("count roadmap en app", len(re.findall(r"roadmap", app)))
for m in re.finditer(r"roadmap", app):
    i=m.start(); print(app[max(0,i-300):i+400].replace("\n"," ")[:700]); print("---")
