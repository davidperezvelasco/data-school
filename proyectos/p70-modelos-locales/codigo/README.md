# P70 · Modelos locales: servir un LLM y medirlo — código

Mide un modelo de lenguaje servido en local con un protocolo fijo: **TTFT** (tiempo hasta el
primer token), **tokens por segundo**, percentiles **p50/p95** y **memoria**. Trae un modo
`--simulado` que funciona sin modelos ni red, con semilla fija, para que el proyecto se pueda
ejecutar y verificar en cualquier máquina; y un modo `--ollama` que mide el servicio real.

Este código acompaña a la ficha [`p70-modelos-locales.md`](../../fichas-guardados/p70-modelos-locales.md).
No llama a ninguna API de pago, no usa claves y no envía datos: la comparación remota se hace
sobre una captura de latencias guardada en `datos-ejemplo/`.

## Requisitos

- Python **3.10 o superior**.
- Solo biblioteca estándar: `argparse`, `csv`, `json`, `math`, `random`, `statistics`, `time`,
  `urllib`, `pathlib`.
- Para el modo real: **Ollama** instalado y el modelo descargado (`ollama pull smollm2:135m`).
  El modo simulado no lo necesita.

## Instalación

```powershell
cd proyectos\p70-modelos-locales\codigo
python -m pip install -r requirements.txt
```

`requirements.txt` no instala nada: el proyecto es stdlib pura.

## Ejecución

```powershell
# 1. Medición simulada (determinista, sin modelos ni red)
python medir.py --simulado

# 2. Medición real contra Ollama (requiere el modelo descargado y `ollama serve`)
python medir.py --ollama

# 3. Comparación local vs captura remota
python comparar.py
```

Salida esperada del modo simulado:

```text
== Medición · modo simulado · modelo smollm2:135m · 6 prompts × 3 repeticiones ==
18 filas escritas en resultados/medidas.csv (la repetición 1 es calentamiento)
TTFT p50: 212.91 ms · p95: 231.46 ms
tokens/s (mediana): 36.62 · memoria (mediana): 270.4 MB
Licencia del modelo: apache-2.0
RESULTADO: 18 filas · 12 medidas útiles
```

Ficheros que produce: `resultados/medidas.csv` (una fila por prompt y repetición) y
`resultados/resumen.json` (p50/p95, mediana de caudal y de memoria). En el modo real las
cifras cambian: son las de tu máquina y tu versión de Ollama.

## Verificación

```powershell
python verificar.py
```

La puerta comprueba la ficha del modelo (licencia, `gated`, idioma y parámetros), ejecuta el
modo simulado, valida el CSV, **recalcula** el resumen desde las filas, comprueba que dos
ejecuciones dan el mismo CSV y ejecuta la comparación. Termina con `RESULTADO: VERDE` y exit 0.

## Datos de ejemplo

| Fichero | Contenido |
| --- | --- |
| `datos-ejemplo/modelo-ficha.json` | captura real del Hub: `apache-2.0`, `gated: false`, 134.515.008 parámetros, idioma `en` |
| `datos-ejemplo/medidas-remoto.json` | latencias **de ejemplo** para comparar sin red (no son medidas reales) |
| `prompts.json` | batería fija de 6 prompts con su respuesta esperada, congelada antes de medir |

`datos-ejemplo/LEEME.md` explica qué es real y qué es de ejemplo, y cómo capturar la ficha
del modelo y las medidas reales.

## Fuente real y licencias

- **Hugging Face Hub** — <https://huggingface.co/api/>. Sin clave para el catálogo público;
  la licencia de cada modelo se declara en su ficha (`cardData.license`). El modelo del ejemplo,
  `HuggingFaceTB/SmolLM2-135M-Instruct`, declara **apache-2.0**; se comprobó el 2026-11-06.
- **Ollama** — <https://github.com/ollama/ollama>, licencia **MIT**; el modelo que descarga
  conserva su propia licencia.
- **Python** — PSF-2.0.
- No hay claves ni secretos en el repositorio. El servicio remoto, si se usa, va por variable
  de entorno y no se guarda en ningún fichero.

## Mapa paso → lección

| Paso del código | Qué hace | Lección del temario |
| --- | --- | --- |
| Paso 1 · Ficha y prompts | lee licencia, gating, idioma y batería fija | [Exportar y servir modelos](../../../conceptos/f07/exportar-y-servir-modelos.md) |
| Paso 2 · Simulación | genera medidas deterministas sin modelos | [Benchmark de modelos locales](../../../conceptos/f08/benchmark-de-modelos-locales.md) |
| Paso 3 · Ollama | mide TTFT y tokens/s en streaming | [Benchmark de modelos locales](../../../conceptos/f08/benchmark-de-modelos-locales.md) |
| Paso 4 · Memoria | lee la memoria del modelo cargado en `/api/ps` | [Cuantización y destilación](../../../conceptos/f07/cuantizacion-y-destilacion.md) |
| Paso 5 · Resumen | calcula p50/p95 y descarta el calentamiento | [Benchmark de modelos locales](../../../conceptos/f08/benchmark-de-modelos-locales.md) |
| Paso 6 · Comparación | contrasta local y remoto declarando el modelo | [Coste y latencia](../../../conceptos/f08/coste-y-latencia.md) |
| Paso 7 · Límites | deja escrito qué no demuestran las cifras | [Evaluación de LLMs](../../../conceptos/f08/evaluacion-de-llms.md) |

## Estructura

```text
codigo/
├── medir.py              # TTFT, tokens/s, p50/p95 y memoria (modos simulado y ollama)
├── comparar.py           # compara el CSV local con la captura remota
├── verificar.py          # puerta offline: 0 solo si todo pasa
├── prompts.json          # batería fija de prompts
├── requirements.txt      # stdlib, sin dependencias
├── datos-ejemplo/        # ficha del modelo y latencias de ejemplo
└── resultados/           # medidas.csv, resumen.json, comparacion.csv y ejemplo-salida.txt
```

## Límites

El modo simulado no mide nada real: existe para verificar el flujo. Las cifras que se publican
salen del modo `--ollama` en una máquina concreta; sin hardware, versión de Ollama y modelo
declarados, no son comparables. Y el modelo del ejemplo es de 135M y de inglés: su calidad no
representa a un LLM grande.
