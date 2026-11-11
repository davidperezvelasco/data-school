# Repositorios que te sirven para esto — consumo del RAG de Inforepositorios

**Qué es este documento.** El contrato de la sección que llevan las **35 fichas de proyecto** (30 del
catálogo y 5 del lote de guardados) para responder a una pregunta concreta: *«¿qué repositorios de los que
ya tengo me sirven para este proyecto?»*. En `F:\Inforepositorios` hay un **catálogo local** de 530 fichas
documentales y ~1.400 repositorios dentro de recopilaciones, con licencia, límite y recomendación, y un
**RAG local** que se consulta por línea de comandos. No hay red, ni claves, ni servicio que mantener: se
ejecuta en esta máquina.

## El comando

```powershell
python F:\Inforepositorios\consultar.py "<necesidad>" -n 5 --json
```

- Devuelve `{ consulta, total_documentos, resultados[], aviso }`; cada resultado trae `nombre`, `url`,
  `licencia` (nunca vacía; `no-verificada` si no consta), `recomendacion`, `categoria`, `para_que`,
  `limite`, `ruta_ficha` y `puntuacion`.
- Códigos: `0` éxito (también sin resultados), `2` error de uso, `1` índice ausente o incompatible.
- La guía completa del catálogo está en su `RAG.md`; aquí solo se documenta lo que usan las fichas.
- **Si Python o el índice fallan**, queda la búsqueda manual del catálogo, que no necesita modelos:
  `& F:\Inforepositorios\scripts\Buscar-Todo.ps1 -Texto "<necesidad>"` (y `Buscar-Repos.ps1 -Categoria`
  para explorar por categoría). Es la red de seguridad; la vía principal es el RAG.

Sobre esa orden hay un atajo de este repositorio, que lee la necesidad de cada proyecto y presenta los
candidatos en el formato de la ficha:

```powershell
node tools/sugerir-repos.mjs P62            # consulta y presenta candidatos
node tools/sugerir-repos.mjs P62 --json     # salida máquina
node tools/sugerir-repos.mjs P62 --seco     # solo la necesidad y el comando
node tools/sugerir-repos.mjs --listar       # las 30 necesidades documentadas
```

## Una sola verdad por proyecto

Las necesidades viven en [`rag-necesidades.json`](rag-necesidades.json): el id del proyecto y la frase
con la que se consulta. **La ficha cita exactamente esa frase**, y la puerta lo comprueba. Si cambia la
necesidad, se cambia en el JSON y en la ficha; no hay dos listas que se puedan desfasar.

| Proyecto | Necesidad |
| --- | --- |
| P35 | vectorizar operaciones con NumPy y medir tiempos frente al bucle |
| P36 | limpiar y agregar tablas con pandas sin perder filas |
| P37 | pipeline de scikit-learn con validación cruzada y sin fuga de datos |
| P38 | XGBoost con clases desequilibradas y umbral por coste |
| P39 | embudo de conversión y cohortes de producto |
| P40 | test A/B con tamaño muestral y significación |
| P41 | contrato de calidad de datos y registros rechazados |
| P42 | ingesta incremental idempotente desde una API |
| P43 | clasificación de texto clásica y embeddings |
| P44 | tokenizador BPE y atención de un transformer |
| P45 | RAG con embeddings y base de datos vectorial |
| P46 | agentes con herramientas y salida estructurada |
| P47 | orquestación de DAG con reintentos |
| P48 | clasificación de imágenes con PCA y scikit-learn |
| P49 | análisis de acciones: retornos, volatilidad y ratios |
| P50 | modelo financiero de estados contables |
| P51 | valoración por flujos descontados y comparables |
| P52 | riesgo de crédito: ratios y probabilidad de impago |
| P53 | dashboard de cartera: asignación, riesgo y benchmark |
| P54 | simulación de Monte Carlo con NumPy |
| P55 | criterio de Kelly y riesgo de ruina |
| P56 | backtesting con costes y sesgo de lookahead |
| P57 | valoración de opciones con Black-Scholes y Monte Carlo |
| P58 | ecuación de onda con diferencias finitas |
| P59 | red neuronal desde cero con NumPy |
| P60 | regresión por kernel y ancho de banda |
| P61 | métricas con datos desbalanceados: precisión, recall y PR-AUC |
| P62 | telemetría de Fórmula 1 y frenadas |
| P63 | estrategia de paradas y undercut en Fórmula 1 |
| P64 | probabilidad de victoria y simulación de torneos de fútbol |
| P66 | Docker Compose con volúmenes, proxy inverso y copias de seguridad |
| P67 | lakehouse local con DuckDB y capas bronze silver gold |
| P68 | ingesta paginada de la API de GitHub con rate limit y caché |
| P69 | auditoría de seguridad de servicios autoalojados y cabeceras |
| P70 | servir un modelo de lenguaje local y medir su rendimiento |

## Lo que dio de sí el 2026-11-06

Se consultaron las 30 necesidades del catálogo con `-n 5 --json`. Resultado honesto: **11 proyectos
tienen al menos un repositorio que sirve de verdad** (P41, P45, P46, P47, P49, P53, P55, P56, P59, P62 y
P63) y **19 no tienen ninguno**. En esos 19 la ficha lo dice con esas palabras: el catálogo pesa hoy hacia
herramientas de agentes e IA local, y no hay nada que cubra pandas, scikit-learn, cuant clásico, fútbol o
EDPs. Las **5 necesidades del lote de guardados** (P66–P70) se consultaron el mismo día con su propia
sección; el RAG devolvió, entre otras cosas, herramientas de Docker autoalojado, `security-audit-skill` y
Ollama, y esas fichas citan solo lo que sirve.

- Los **14 repositorios** que sí se citan están en las fichas con su licencia y su límite, y con la
  advertencia cuando son adyacentes y no la herramienta exacta (por ejemplo, `The Trader skill` para
  Kelly, o `Handwired` para la red desde cero).
- Se descartó el resto de resultados aunque la consulta los devolviera: pegar ruido en una ficha es
  peor que dejarla sin sugerencias.
- **Lo que hay que pedir a Inforepositorios**: ingerir repos de datos y matemáticas (pandas,
  scikit-learn, backtesting, EDPs, analítica de fútbol) o sus recopilaciones. Con el catálogo actual,
  la mitad de nuestros proyectos no puede recibir sugerencias.

## Guardados: la tercera capa

El RAG ya indexa la biblioteca de guardados (Instagram, TikTok, YouTube): `datos/guardados/guardados.json`
y `resumen.json`, que hoy están **a 0** porque no hay exportaciones importadas. Cuando existan:

```powershell
python F:\Inforepositorios\consultar.py "lo que buscas" -n 5 --json --tipo guardado
node tools/leer-guardados.mjs            # resumen de la biblioteca de guardados
```

Y su conversión a ideas de proyectos y concepts está en [`GUARDADOS-A-IDEAS.md`](GUARDADOS-A-IDEAS.md).

## Cómo se rellena una ficha

1. Ejecutar `node tools/sugerir-repos.mjs <id>`.
2. Elegir **solo lo que sirve al entregable**, con su `para qué` y su `límite`; no por estrellas.
3. Pegar 2–3 líneas (1–2 si solo hay uno) con nombre, URL, licencia y límite.
4. Anotar la fecha de la consulta.
5. Si no sirve nada, escribir que la consulta no devolvió repositorios y por qué; **no se inventa ni se
   rellena con ruido**.

Formato ya relleno (el de P62):

```markdown
## Repositorios que te sirven para esto

Consulta documentada (RAG local de Inforepositorios, 2026-11-06):
`python F:\Inforepositorios\consultar.py "telemetría de Fórmula 1 y frenadas" -n 5 --json` · o `node tools/sugerir-repos.mjs P62`.

- **F1ReplayTiming** (<https://github.com/adn8naiagent/F1ReplayTiming>) — visualización de telemetría
  sincronizada con repeticiones de F1: referencia de datos y de interfaz. Licencia MIT; límite: desde el
  2026-10-15 exige suscripción F1 TV; ficha automática, sin instalar ni probar.

Solo se pega lo que sirve; el resto de resultados de la consulta se descartó. El contrato del hueco y
cómo se rellena están en [`RAG-REPOSITORIOS.md`](../RAG-REPOSITORIOS.md).
```

## Lo que comprueba la puerta

`node tools/verificar-fichas-proyecto.mjs` exige, en cada ficha: la sección con la necesidad **literal**
del JSON, la orden con `consultar.py` y `--json`, el atajo `sugerir-repos.mjs`, la fecha, el enlace a
este documento y **o** un repositorio de GitHub **o** la frase «no devolvió». Un hueco vacío, una
consulta inventada o un resultado de relleno fallan.

## Lo que no se toca

El catálogo de `F:\Inforepositorios` se lee en **solo lectura**: aquí se ejecuta su CLI y se leen sus
JSON, no se escribe nada. Si su contrato cambia (`RAG.md`, campos del `--json`), el adaptador que hay
que tocar es `tools/sugerir-repos.mjs`, no las 30 fichas.
