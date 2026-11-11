# P70 · Modelos locales: servir un LLM y medirlo

| Campo | Valor |
| --- | --- |
| ID | P70 |
| Ruta | ciencia |
| Nivel | avanzado |
| Roles | ingeniero de IA, ingeniero de datos |
| Tiempo | 10 h |
| Dataset local | Datos propios: un set de prompts fijo y el registro de medidas del propio proyecto; no hay CSV del catálogo |
| API real | `huggingface-hub` (sin clave para el catálogo público; licencia por modelo en su ficha) |
| Entregable | modelo servido en local con mediciones (tokens/s, TTFT, memoria) y comparación con un servicio remoto |

## Qué demuestra

Que sirves un modelo de lenguaje en tu máquina, no que llamas a una API: lo descargas, lo expones por
HTTP local y lo consultas tú. Que mides lo que se puede medir —**TTFT**, **tokens por segundo**, memoria y
disco— con un protocolo fijo y repetible, que evalúas la calidad con un set de prompts escrito antes de
ver las respuestas, y que comparas con un servicio remoto declarando que el modelo, la cuantización y el
hardware no son los mismos. Y que escribes los límites en vez de decir «funciona bien».

## Enunciado

Elige un modelo pequeño de texto, lee su ficha antes de usarlo y sírvelo en local con un servidor que
exponga una API HTTP (Ollama es la vía corta). Sobre ese servicio, mide con un protocolo cerrado: tiempo
hasta el primer token (TTFT), tokens generados por segundo, memoria que ocupa con el modelo cargado y
tamaño en disco. Evalúa la calidad con un set de 10–20 prompts fijado antes de ejecutar, con un criterio
por prompt (correcto, formato, idioma) y un recuento de aciertos. Cierra comparando la misma batería
contra un servicio remoto, con los mismos parámetros, y escribe qué se puede y qué no se puede concluir.

La dificultad está en medir sin trampa. La primera ejecución incluye carga del modelo: si no se descarta
un calentamiento, el TTFT no significa nada. El caudal depende del hardware, de la cuantización y del
número de tokens de salida; contar caracteres y llamarlos tokens es el error clásico. Y comparar con un
servicio remoto que ejecuta **otro** modelo mide una diferencia de modelo, no de velocidad: se declara.
El modelo elegido se lee de su ficha (`cardData.license`, `gated`, idioma, parámetros) porque un modelo
sin licencia clara no entra en el repositorio.

Todo es local: no hay CSV del catálogo; el dato son tus prompts y tus medidas. El único servicio externo
declarado es **Hugging Face Hub**, que se usa para leer la ficha y los metadatos del modelo sin clave
(catálogo público). La comparación remota del entregable no añade una API al proyecto: se hace contra un
endpoint compatible con OpenAI que ya se tenga, con la clave en una variable de entorno, o contra las
cifras publicadas por el proveedor del modelo si no hay clave; en los dos casos se declara qué se usó y su
límite.

## Datos y preparación

- **No hay CSV.** Los datos son propios: un set de prompts fijado antes de medir, un registro de medidas
  (`resultados/medidas.csv`) y la ficha del modelo. La cabecera lo declara: datos propios, sin dataset del
  catálogo.
- **Modelo del ejemplo:** `HuggingFaceTB/SmolLM2-135M-Instruct`, **134.515.008 parámetros** en BF16,
  `pipeline_tag: text-generation`, `gated: false`, `cardData.license: apache-2.0` y `cardData.language:
  ["en"]`. Datos leídos de la API el 2026-11-06; la respuesta se guarda en el repo como evidencia.
- **Idioma:** el modelo está entrenado en inglés. Los prompts en castellano quedan fuera de su
  distribución: la calidad baja por diseño y el informe lo declara; no es un fallo de la instalación.
- **Servicio local:** Ollama (`smollm2:135m`, **271 MB** en disco, ventana de 8K según su librería),
  licencia del software **MIT** y licencia del modelo la que declare su ficha. Se anota la versión exacta
  de Ollama: los números no valen sin ella.
- **Medidas y definiciones:** TTFT = milisegundos desde la petición hasta el primer token generado;
  tokens/s = `eval_count / eval_duration` del objeto final de Ollama; memoria = la que reporta `ollama ps`
  con el modelo cargado (y el reparto GPU/CPU); disco = tamaño del modelo descargado. Se declara el
  hardware (CPU, RAM, GPU si hay) porque sin él la cifra no es comparable.
- **Protocolo:** temperatura 0, `num_predict` fijo, misma batería de prompts, un calentamiento descartado
  y tres repeticiones; se publica la mediana, no la mejor. El servidor se deja quieto durante la medición.
- **API real — `huggingface-hub` (Hugging Face Hub):** <https://huggingface.co/api/>. Sin clave para el
  catálogo público y con límites de cortesía. Los términos del Hub rigen el servicio y **la licencia de
  cada modelo se declara en su ficha** (`cardData.license` o etiqueta `license:`). Solo se usa un modelo
  cuya licencia permita uso educativo no comercial con atribución; si la ficha no la declara, no entra.
  Leer la ficha es API; descargar los pesos es tráfico de archivos, no API.
- **Lo que no hay:** GPU dedicada garantizada, modelo grande, corpus de evaluación con verdad humana ni
  comparación entre varias máquinas. Con un 135M las respuestas son cortas y flojas; el valor está en el
  método de medida y en los límites, no en la calidad.

## Cómo se hace, paso a paso

**Paso 1 · Lee la ficha del modelo antes de descargarlo.** La API del Hub devuelve los metadatos: licencia,
si está restringido, idioma y tamaño. Se guarda la respuesta para que la ficha del README la cite.

```powershell
curl.exe -s "https://huggingface.co/api/models/HuggingFaceTB/SmolLM2-135M-Instruct" |
  Tee-Object resultados\modelo-ficha.json |
  Select-String -Pattern '"license"|"gated"|"pipeline_tag"|"total"'
```

Salida esperada: `"license":"apache-2.0"`, `"gated":false`, `"pipeline_tag":"text-generation"` y un total
de **134515008** parámetros. **Fallo típico:** elegir un modelo `gated` (pide aceptar condiciones y token)
o sin `license` en la ficha; entonces no se usa. Otro fallo: descargar primero y leer la licencia después.

**Paso 2 · Descarga y sirve el modelo en local.** Ollama deja un servicio HTTP en `localhost:11434` y
gestiona la descarga. El tag del ejemplo pesa 271 MB; si el tag no existe en tu versión, se usa el GGUF
del Hub (`ollama pull hf.co/HuggingFaceTB/SmolLM2-135M-Instruct`).

```powershell
ollama pull smollm2:135m
ollama run smollm2:135m "Reply with one sentence: what is a token?"
curl.exe -s http://localhost:11434/api/tags
```

Salida esperada: el `pull` termina con `success`, `ollama run` devuelve una frase en inglés y
`/api/tags` lista `smollm2:135m` con su tamaño. **Fallo típico:** el puerto 11434 cerrado porque el
servicio no está arrancado (`ollama serve`), o un tag mal escrito. También falla si el disco no tiene sitio:
el modelo se descarga antes de avisar.

**Paso 3 · Mide TTFT y tokens/s con un protocolo fijo.** Se pide en streaming para poder cronometrar el
primer token, y se usan los campos del objeto final (`eval_count`, `eval_duration`) para el caudal. El
calentamiento se descarta y se repite tres veces.

```python
# medir.py — una medición; el runner repite 3 veces y publica la mediana
import json, statistics, time, urllib.request

URL = "http://localhost:11434/api/generate"
MODELO = "smollm2:135m"

def medir(prompt, num_predict=128):
    cuerpo = json.dumps({
        "model": MODELO, "prompt": prompt, "stream": True,
        "options": {"temperature": 0, "num_predict": num_predict},
    }).encode()
    peticion = urllib.request.Request(URL, data=cuerpo,
                                      headers={"Content-Type": "application/json"})
    inicio = time.perf_counter()
    primer, final, trozos = None, None, []
    with urllib.request.urlopen(peticion, timeout=120) as respuesta:
        for linea in respuesta:
            obj = json.loads(linea)
            if obj.get("response"):
                if primer is None:
                    primer = time.perf_counter()
                trozos.append(obj["response"])
            if obj.get("done"):
                final = obj
    return {
        "ttft_ms": (primer - inicio) * 1000,
        "tokens_s": final["eval_count"] / (final["eval_duration"] / 1e9),
        "tokens": final["eval_count"],
        "texto": "".join(trozos),
    }

if __name__ == "__main__":
    medidas = [medir("Explain what a token is in one sentence.") for _ in range(3)]
    print(json.dumps({
        "ttft_ms": statistics.median(m["ttft_ms"] for m in medidas),
        "tokens_s": statistics.median(m["tokens_s"] for m in medidas),
    }, indent=2))
```

Salida esperada: un JSON con `ttft_ms` y `tokens_s` de la mediana de tres ejecuciones, con
`tokens` igual a `num_predict`. **Fallo típico:** medir la primera llamada sin calentamiento (TTFT
inflado por la carga), usar `stream: false` (no hay primer token que cronometrar), contar caracteres como
tokens o dejar la temperatura por defecto.

**Paso 4 · Mide memoria y disco con el modelo cargado.** La memoria se mide después de una petición, no
antes: un modelo descargado pero no cargado no dice nada. El reparto GPU/CPU que reporta `ollama ps` se
copia tal cual.

```powershell
ollama run smollm2:135m "Hola" | Out-Null
ollama ps
Get-ChildItem "$env:USERPROFILE\.ollama\models\blobs" | Measure-Object Length -Sum |
  Select-Object Count,Sum
```

Salida esperada: una fila por modelo cargado con su `SIZE` y su `PROCESSOR` (por ejemplo `100% CPU` si no
hay GPU), y la suma de blobs en disco coincidiendo con lo descargado. **Fallo típico:** medir antes de
cargar y anotar 0; confundir disco con RAM; o no declarar si el reparto es GPU/CPU, con lo que la cifra no
se puede comparar con otra máquina.

**Paso 5 · Fija el set de prompts y mide calidad.** La batería se escribe antes de ver respuestas: 10–20
prompts con su respuesta o formato esperado y el criterio de aprobado. Se ejecuta sobre el servicio local
y se guarda el recuento, no una impresión.

```python
# calidad.py — ejecuta la batería fija y cuenta aciertos
import json
from medir import medir

BATERIA = [
    {"prompt": "Reply with exactly: OK", "esperado": "OK"},
    {"prompt": "What is 7 * 6? Reply with the number only.", "esperado": "42"},
    {"prompt": "Name the capital of France in one word.", "esperado": "Paris"},
    # ... hasta 10–20, fijados antes de ejecutar
]

def aciertos():
    filas = []
    for caso in BATERIA:
        texto = medir(caso["prompt"], num_predict=32)["texto"]
        filas.append({
            "prompt": caso["prompt"],
            "salida": texto,
            "acierto": caso["esperado"].lower() in texto.lower(),
        })
    return filas

if __name__ == "__main__":
    print(json.dumps(aciertos(), ensure_ascii=False, indent=2))
```

Salida esperada: una tabla `resultados/calidad.csv` con prompt, salida, criterio y si acierta; con este
modelo puede haber fallos, y se publican todos. **Fallo típico:** escribir los prompts después de ver las
respuestas para que acierte; juzgar por estilo en vez de por criterio; o no separar el idioma: el modelo es
`en` y los prompts en castellano miden otra cosa.

**Paso 6 · Compara con un servicio remoto, con la misma batería.** Se reutilizan prompts y parámetros; la
clave va en una variable de entorno y el modelo remoto se declara. El script acepta un endpoint
compatible y guarda la misma tabla.

```powershell
# La captura del remoto la haces tú, con la clave en variable de entorno y sin guardarla.
# El repo entrega una captura de ejemplo con el mismo formato: datos-ejemplo/medidas-remoto.json
python comparar.py --local resultados/medidas.csv --remoto datos-ejemplo/medidas-remoto.json
```

Salida esperada: una tabla con TTFT, tokens/s y aciertos por batería para local y remoto, y una columna
con el modelo y la fecha. **Fallo típico:** comparar con distinto `num_predict`, temperatura o idioma; o
presentar la diferencia como «velocidad» cuando el remoto ejecuta otro modelo y otra cuantización.

**Paso 7 · Repite, documenta y declara límites.** Tres ejecuciones por caso, mediana, hardware y versión
de Ollama anotados. El README cierra con lo que estos números **no** demuestran: otra máquina, otro modelo
u otra cuantización dan otra tabla; un 135M no compite con un LLM grande; y la comparación remota depende
de la red, de la cuota y de un modelo distinto.

Salida esperada: `resultados/medidas.csv` reproducible y un `informe.md` con las tres tablas y los
límites. **Fallo típico:** publicar una sola ejecución, ocultar la que salió mal o no fijar la versión del
servidor; con eso el número no se puede repetir.

## Código y lecciones por paso

El proyecto completo está en
[`proyectos/p70-modelos-locales/codigo/`](../p70-modelos-locales/codigo/README.md): ficha del
modelo y latencias de ejemplo, `medir.py` con modos `--simulado` y `--ollama`, `comparar.py`,
`verificar.py` offline y la salida real en `resultados/ejemplo-salida.txt`. Descarga directa:
[`p70-modelos-locales-codigo.zip`](../p70-modelos-locales/p70-modelos-locales-codigo.zip).
Se comprueba con `python codigo/verificar.py` (termina en `RESULTADO: VERDE`) o con
`node tools/verificar-codigo-proyectos.mjs --ejecutar`.

| Paso del código | Qué hace | Lección del temario |
| --- | --- | --- |
| 1 · Ficha y prompts | lee licencia, gating, idioma y batería fija | [Exportar y servir modelos](../../conceptos/f07/exportar-y-servir-modelos.md) |
| 2 · Simulación | genera medidas deterministas sin modelos | [Benchmark de modelos locales](../../conceptos/f08/benchmark-de-modelos-locales.md) |
| 3 · Ollama | mide TTFT y tokens/s en streaming | [Benchmark de modelos locales](../../conceptos/f08/benchmark-de-modelos-locales.md) |
| 4 · Memoria | lee la memoria del modelo cargado en `/api/ps` | [Cuantización y destilación](../../conceptos/f07/cuantizacion-y-destilacion.md) |
| 5 · Resumen | calcula p50/p95 y descarta el calentamiento | [Benchmark de modelos locales](../../conceptos/f08/benchmark-de-modelos-locales.md) |
| 6 · Comparación | contrasta local y remoto declarando el modelo | [Coste y latencia](../../conceptos/f08/coste-y-latencia.md) |
| 7 · Límites | deja escrito qué no demuestran las cifras | [Evaluación de LLMs](../../conceptos/f08/evaluacion-de-llms.md) |

El modo `--simulado` no mide nada real: existe para ejecutar y verificar el flujo en cualquier
máquina. Las cifras que se publican salen de `--ollama`, con la versión de Ollama, el modelo y
el hardware declarados; sin eso, no son comparables.

## Roadmap de 3 fases

| Fase | Objetivo | Entregable |
| --- | --- | --- |
| 1 · Servir | descargar un modelo pequeño y dejarlo servido en local | modelo respondiendo por HTTP local |
| 2 · Medir | medir TTFT, tokens/s y memoria con un protocolo fijo | tabla de medidas reproducible |
| 3 · Comparar | contrastar calidad y latencia con un servicio remoto y declarar límites | informe con comparación y límites |

## Hitos

| Hito | Título | Criterio de cierre |
| --- | --- | --- |
| H1 | Modelo servido | el modelo responde a una petición por HTTP en local y su ficha está guardada |
| H2 | TTFT y tokens/s | cada medida sale con su protocolo y la mediana de tres ejecuciones |
| H3 | Memoria y disco | memoria con el modelo cargado y tamaño en disco están medidos y declarados |
| H4 | Calidad con batería fija | el set de prompts se escribió antes y el recuento de aciertos está publicado |
| H5 | Comparación y límites | tabla local vs remoto con modelos declarados y límites escritos |

## Criterios de terminado

> **Criterio del proyecto (lote de guardados):** «El modelo se sirve en local y responde a un set de
> prompts fijo; TTFT, tokens por segundo y memoria se miden con un protocolo declarado y se reproducen con
> el mismo comando, y la comparación con el servicio remoto se entrega con sus límites.»

- [ ] La ficha del modelo está guardada con `license`, `gated`, idioma y parámetros; la licencia permite
      el uso educativo y está citada en el README.
- [ ] El modelo se sirve en local y responde por HTTP; la versión de Ollama y el tag del modelo están
      fijados.
- [ ] TTFT y tokens/s se miden en streaming, con `temperature: 0` y `num_predict` fijo, descartando un
      calentamiento y publicando la mediana de tres ejecuciones.
- [ ] La memoria con el modelo cargado y el tamaño en disco están medidos, con el reparto GPU/CPU
      declarado y el hardware del equipo.
- [ ] El set de prompts se fijó antes de ejecutar; la tabla de calidad trae aciertos, fallos y el criterio
      por prompt, y declara que el modelo es de inglés.
- [ ] La comparación remota usa la misma batería y los mismos parámetros, declara el modelo remoto y no
      presenta la diferencia como si fuera el mismo modelo.
- [ ] `medir.py` reejecutado da cifras del mismo orden y `resultados/medidas.csv` está en el repo.
- [ ] El README declara los límites (una máquina, un modelo, una cuantización) y ninguna clave real
      aparece en el repositorio.

## Entregables

- `servir/README.md` con el modelo elegido, su ficha, el comando de descarga y la versión del servidor.
- `medir.py` (TTFT y tokens/s), `calidad.py` (batería fija), `comparar.py` (local vs remoto) y
  `prompts.json`.
- `resultados/modelo-ficha.json`, `resultados/medidas.csv`, `resultados/calidad.csv` y
  `resultados/comparacion.csv`.
- `informe.md` con las tres tablas, el hardware, el protocolo y los límites.
- `README.md` con comandos, licencia del modelo, manejo de claves por variable de entorno y alcance.

## Rúbrica

| ID | Criterio | Peso | % | Cómo se comprueba |
| --- | --- | --- | --- | --- |
| R1 | sirve el modelo en local | 3 | 25 % | automático: `/api/tags` y una petición responden; el script falla si no hay servicio |
| R2 | mide TTFT y tokens/s | 3 | 25 % | automático: el registro trae `ttft_ms`, `tokens` y `eval_duration`, y se recalcula el caudal |
| R3 | mide memoria y disco | 2 | 17 % | autoevaluado: `ollama ps`, reparto GPU/CPU y tamaño de blobs están en el informe con fecha |
| R4 | compara con el remoto | 3 | 25 % | autoevaluado: misma batería y parámetros, con el modelo remoto y su fecha declarados |
| R5 | declara los límites | 1 | 8 % | autoevaluado: hardware, versión, cuantización y alcance escritos en el README |

## Riesgos típicos

- **Medir en frío:** incluir la carga del modelo en el TTFT y publicarlo como si fuera latencia de
  servicio; se descarta un calentamiento.
- **Contar caracteres como tokens:** el caudal se calcula con `eval_count` y `eval_duration`, no con la
  longitud del texto.
- **Parámetros distintos en cada medida:** cambiar temperatura, `num_predict` o prompt entre repeticiones
  invalida la tabla.
- **Batería a la medida:** escribir los prompts después de ver las respuestas o elegir solo los que
  acierta; la batería se congela antes.
- **Confundir modelos en la comparación:** el remoto ejecuta otro modelo y otra cuantización; la
  diferencia no es solo de velocidad y se declara.
- **Memoria mal medida:** contar disco como RAM, medir antes de cargar o no decir si el reparto es GPU o
  CPU; el número no se puede comparar.
- **Clave remota en el repositorio:** la clave del servicio de comparación va en variable de entorno y no
  se escribe en scripts, README ni historial.
- **Licencia del modelo sin leer:** usar un modelo `gated` o sin licencia declarada; el Hub la publica en
  la ficha y se copia antes de descargar.

## Repositorios que te sirven para esto

Consulta documentada (RAG local de Inforepositorios, 2026-11-06):
`python F:\Inforepositorios\consultar.py "servir un modelo de lenguaje local y medir su rendimiento" -n 5 --json` · o `node tools/sugerir-repos.mjs P70`.

- **Ollama** (<https://github.com/ollama/ollama>) — ejecutor de modelos abiertos en la propia máquina, con
  CLI, servicio en segundo plano y API REST local: es la vía corta para servir el modelo y medirlo. Licencia
  MIT; límite: no publica requisitos de hardware ni rendimiento esperado, y su API cambia entre versiones,
  así que la versión se fija y se anota.

Solo se pega lo que sirve; el resto de la consulta se descartó. `rec` exige un Mac con Apple Silicon M4
Pro o superior y 48 GB de memoria unificada; `WERM` es un experimento y no un servidor; `ollaya` no genera
texto libre; `Hob` es una aplicación de escritorio sin API. El contrato del hueco está en
[`RAG-REPOSITORIOS.md`](../RAG-REPOSITORIOS.md).

## Enlaces

- [P66 · Homelab con Docker](p66-homelab-docker.md) — el stack donde puede correr el servicio del modelo.
- [P69 · Auditoría de seguridad](p69-auditoria-seguridad.md) — qué revisar en el servicio que expones.
- [Código del proyecto](../p70-modelos-locales/codigo/README.md) ·
  [ZIP de descarga](../p70-modelos-locales/p70-modelos-locales-codigo.zip)
- [Contrato del RAG](../RAG-REPOSITORIOS.md) · [Necesidades del RAG](../rag-necesidades.json)
- [Plantilla de las fichas](../fichas-ideas/PLANTILLA.md) · [Índice del lote](README.md)
