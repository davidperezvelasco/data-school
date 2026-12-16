# P74 · Mapa de la biblioteca de guardados

| Campo | Valor |
| --- | --- |
| ID | P74 |
| Ruta | datos |
| Nivel | básico |
| Roles | científico de datos, ingeniero de datos |
| Tiempo | 6 h |
| Dataset local | Datos propios: `F:\Inforepositorios\datos\guardados\guardados.json` (solo lectura) y `proyectos/guardados-clasificacion.json`; no hay CSV del catálogo |
| API real | Ninguna: solo datos propios locales |
| Entregable | informe reproducible con el mapa de la biblioteca de guardados y un panel estático con las conclusiones |

## Qué demuestra

Convertir una biblioteca personal desordenada en un análisis reproducible: medir proporción de útil
frente a ruido, temas, plataformas, autores y duplicados, y explicar cada discrepancia contra una
clasificación ya existente. Es un ejercicio de EDA, limpieza y control de calidad con datos propios,
sin depender de licencias externas.

## Enunciado

Analiza la biblioteca local de guardados de Inforepositorios (343 registros en la última captura; el
brief original hablaba de 325) y produce un informe con su mapa: cuántos registros hay por plataforma,
tema, bucket y autor, qué proporción se clasificó como útil o ruido, qué duplicados aparecen por URL o
título y qué autores concentran más piezas. Compara tus recuentos con
`proyectos/guardados-clasificacion.json` y explica las discrepancias en lugar de esconderlas.

El entregable es el informe y un panel estático que se pueda abrir sin servidor. No es una aplicación
con cuentas ni una ingesta automática: se lee el JSON local en modo solo lectura y se deja una semilla
y un comando que reproduzcan las cifras.

## Datos y preparación

- **Dos fuentes propias:** la biblioteca exportada `guardados.json` y la clasificación manual
  `guardados-clasificacion.json`; ambas viven fuera del repositorio o en él, pero se leen sin modificarlas.
- **Lo que no trae:** no hay CSV del catálogo, no hay API y no se copian contenidos de las plataformas;
  solo metadatos de los guardados.
- **Limpieza mínima:** normaliza espacios y tildes en campos de texto, trata títulos vacíos como
  «(sin título)», cuenta plataformas y autores ausentes como «(sin dato)» y declara el total real frente
  al `total` que anuncie el fichero.
- **Duplicados:** se detectan por URL idéntica o por título normalizado; se informa cuántos hay y qué se
  conserva como representante, sin borrar registros del origen.
- **Límites que se declaran:** la clasificación manual es subjetiva; el ruido y los duplicados son parte
  del ejercicio y no se corrigen por el camino. La captura es una foto de una fecha, no una serie
  temporal.

## Cómo se hace, paso a paso

**Paso 1 — Lee la biblioteca sin escribirla.** Usa el lector que ya existe y guarda una copia de
trabajo JSON para analizarla.

```powershell
node tools/leer-guardados.mjs --json > biblioteca-guardados.json
```

Salida esperada: un JSON con `total` (343 en la captura de 2026-11-07), recuentos por plataforma,
colecciones, autores y enlaces a GitHub. Fallo típico: apuntar a una ruta que no existe; el lector
devuelve código 1 y lo dice, no inventa una biblioteca vacía.

**Paso 2 — Normaliza y perfila en Python.** Carga el JSON, cuenta nulos, plataformas y longitudes de
título y guarda una tabla de perfilado.

```python
import json
from pathlib import Path

datos = json.loads(Path("biblioteca-guardados.json").read_text(encoding="utf-8"))
guardados = datos["guardados"]
print("total:", len(guardados))
print("sin título:", sum(not (g.get("titulo") or "").strip() for g in guardados))
print("plataformas:", sorted({g.get("plataforma") for g in guardados}))
```

Salida esperada: el total de registros, los títulos vacíos y las plataformas presentes (Instagram,
TikTok y YouTube en la captura). Fallo típico: tomar `datos["total"]` sin comprobar la lista de
guardados; si no coinciden, hay que declarar el aviso.

**Paso 3 — Cruza con la clasificación.** Une por el índice `i` de cada guardado y compara bucket,
tema y destino con lo que has observado.

```python
import json
from pathlib import Path

guardados = json.loads(Path("biblioteca-guardados.json").read_text(encoding="utf-8"))["guardados"]
clasificacion = json.loads(Path("proyectos/guardados-clasificacion.json").read_text(encoding="utf-8"))
por_i = {x["i"]: x for x in clasificacion if "i" in x}
print("clasificados:", len(por_i), "sin clasificar:", len([g for g in guardados if g.get("i") not in por_i]))
print("propuestas pendientes:", sum(str(x.get("destino", "")).startswith("propuesta:") for x in por_i.values()))
```

Salida esperada: 343 clasificados y 0 propuestas pendientes tras la revisión de licencias de 2026-12-16.
Fallo típico: asumir que el índice de la biblioteca es el mismo que el de la clasificación sin
comprobarlo; informa de cada hueco como discrepancia.

**Paso 4 — Detecta duplicados y autores dominantes.** Agrupa por URL y por título normalizado y
enumera los autores con más piezas.

```python
import json, re
from collections import Counter
from pathlib import Path

guardados = json.loads(Path("biblioteca-guardados.json").read_text(encoding="utf-8"))["guardados"]
norm = lambda s: re.sub(r"\s+", " ", (s or "").strip().lower())
urls = Counter(g.get("url") for g in guardados if g.get("url"))
titulos = Counter(norm(g.get("titulo")) for g in guardados)
print("urls repetidas:", sum(1 for v in urls.values() if v > 1))
print("autores top:", Counter(g.get("autor") or "(sin autor)" for g in guardados).most_common(5))
```

Salida esperada: el número de URLs repetidas, los títulos normalizados repetidos y el top de autores.
Fallo típico: contar como duplicados dos piezas distintas que comparten título genérico; explica el
criterio y no borres registros del JSON original.

**Paso 5 — Publica el informe y el panel.** Escribe las tablas y conclusiones en Markdown y genera un
HTML estático a partir de las mismas cifras; abre el panel desde el disco para comprobar que no
necesita red.

```powershell
python informe.py --entrada biblioteca-guardados.json --salida informe.md --panel panel.html
```

Salida esperada: un informe con totales, temas, plataformas, autores, duplicados y discrepancias, y un
panel que se abre sin servidor. Fallo típico: escribir cifras a mano en el HTML que no salgan del
script; si cambia la captura, el panel y el informe deben cambiar juntos.

## Roadmap de 3 fases

| Fase | Objetivo | Entregable |
| --- | --- | --- |
| 1 · Perfilar | medir el tamaño, los campos vacíos y las plataformas | tabla de perfilado |
| 2 · Clasificar y depurar | cruzar con la clasificación y localizar duplicados y autores | tabla de discrepancias |
| 3 · Contar | redactar el informe y publicar el panel estático | informe y panel reproducibles |

## Hitos

| Hito | Título | Criterio de cierre |
| --- | --- | --- |
| H1 | Leer la biblioteca | el recuento coincide con `guardados.json` o se declara el aviso |
| H2 | Perfilar los metadatos | hay recuentos por plataforma, autor, tema y campos vacíos |
| H3 | Cruzar con la clasificación | cada discrepancia con `guardados-clasificacion.json` está explicada |
| H4 | Publicar el mapa | el informe y el panel salen del mismo script y se abren sin red |

## Criterios de terminado

> **Criterio del catálogo:** el informe y el panel presentan el mapa completo de la biblioteca con proporción de útil frente a ruido, temas, plataformas, autores, duplicados y discrepancias explicadas, y se reproducen con un comando local.

- [ ] El informe declara la fecha de captura y el total real frente al total anunciado.
- [ ] Hay tablas de plataforma, bucket, tema y autores con sus recuentos.
- [ ] La proporción de útil frente a ruido se calcula sobre el total y se explica.
- [ ] Los duplicados se cuentan por URL y por título normalizado con su criterio escrito.
- [ ] Cada discrepancia con la clasificación manual está listada y justificada.
- [ ] El panel HTML se abre desde disco sin peticiones de red.
- [ ] El comando de generación reproduce informe y panel con los mismos números.

## Entregables

- Script de análisis y generación del panel.
- Informe en Markdown con tablas, metodología, discrepancias y límites.
- Panel HTML estático con las conclusiones y las tablas principales.
- README con el comando de reproducción y la fecha de la captura analizada.

## Rúbrica

| ID | Criterio | Peso | % | Cómo se comprueba |
| --- | --- | ---: | ---: | --- |
| R1 | mide el total y los campos vacíos sin inventar datos | 3 | 30 % | automático: el informe muestra el total real y los vacíos frente al JSON |
| R2 | desglosa por plataforma, bucket, tema y autor | 3 | 30 % | automático: las tablas suman el total o explican la diferencia |
| R3 | detecta duplicados y explica el criterio | 2 | 20 % | autoevaluado: se revisa una muestra de duplicados y su justificación |
| R4 | el informe y el panel salen del mismo script y se abren sin red | 2 | 20 % | automático: el comando regenera ambos y el panel no pide red |

## Riesgos típicos

- **Contar títulos vacíos como títulos distintos:** convierte «(sin título)» en una categoría artificial
  con decenas de piezas; normalízalo y dilo.
- **Confundir duplicados con piezas parecidas:** dos guardados con el mismo título genérico pueden ser
  vídeos distintos; revisa una muestra y documenta la regla.
- **Copiar el total anunciado sin comprobarlo:** si el fichero declara un total y la lista tiene otro,
  publica el recuento real y el aviso.
- **Borrar registros del origen:** el JSON de Inforepositorios es de solo lectura; los descartes se
  anotan en el informe, no se eliminan de la biblioteca.
- **Escribir las cifras a mano en el panel:** el panel y el informe deben salir del mismo cálculo para
  que no se contradigan al cambiar de captura.
- **Presentar la clasificación manual como verdad:** es una decisión editorial; las discrepancias se
  explican, no se ocultan.

## Repositorios que te sirven para esto

Consulta documentada (RAG local de Inforepositorios, 2026-12-16), con la necesidad literal de
[`../rag-necesidades.json`](../rag-necesidades.json):

`python F:\Inforepositorios\consultar.py "analizar una biblioteca local de guardados: proporción útil, temas, autores, duplicados y panel estático" -n 5 --json`

Atajo: `node tools/sugerir-repos.mjs P74`. La consulta no devolvió repositorios que sirvan para este
análisis local: el dato es propio y se trabaja con herramientas de serie (Node/Python y HTML estático).
El contrato de uso está en [`../RAG-REPOSITORIOS.md`](../RAG-REPOSITORIOS.md).

## Enlaces

- [Brief original I-04](../IDEAS-GUARDADOS.md) y [clasificación de guardados](../guardados-clasificacion.json)
- [Informe de la clasificación de 2026-11-06](../../INFORMES/guardados-clasificacion-2026-11-06.md)
- [RAG de Inforepositorios](../RAG-REPOSITORIOS.md) y [necesidades del RAG](../rag-necesidades.json)
