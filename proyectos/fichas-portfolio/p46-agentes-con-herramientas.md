# P46 · Orquestación de agentes con herramientas

| Campo | Valor |
| --- | --- |
| ID | P46 |
| Ruta | ciencia |
| Nivel | avanzado |
| Roles | ingeniero de IA |
| Tiempo | 14 h |
| Dataset local | `documentos-corpus` (120 filas × 5 columnas, CC0-1.0; la copia local no está en `datasets/csv/`) |
| API real | `openrouter` (clave gratuita; modelos `:free`), `groq` (clave gratuita; plan Free), `google-gemini` (clave gratuita; «Unpaid Services») |
| Entregable | demo de agente con herramientas, trazas y una batería de pruebas |

## Qué demuestra

Que un agente no es un chatbot que a veces llama a una función: tiene herramientas con contrato, un bucle
con criterio de parada y máximo de pasos, trazas que permiten auditar cada decisión y una salida
estructurada que el programa puede consumir. Y que lo pruebas contra lo que falla de verdad —una
instrucción inyectada en el texto recuperado— en vez de confiar en que se porte bien.

## Enunciado

Sobre el corpus de 120 documentos, monta un agente con **tres herramientas**: buscar en el corpus, leer
un documento por su `id` y contar documentos por tema. Cada herramienta declara entrada, salida y para
qué sirve. El agente decide en cada paso si llama a una herramienta o termina; el bucle tiene un máximo
de pasos y una parada declarada. La respuesta final es un JSON que valida contra un esquema fijado, y
cada paso deja traza de la decisión, la herramienta, la entrada y la salida.

La dificultad está en la seguridad y en la trazabilidad, no en la demo. El corpus no contiene
instrucciones inyectadas: la prueba se hace con un **fixture adversario declarado**, un texto que pide al
agente ignorar sus reglas, y se demuestra que no cambia de comportamiento. Sin clave de API, el agente se
prueba con un **modelo local pequeño** y se entrega con las trazas y la batería de pruebas sobre el CSV
local; el modo con clave solo añade la generación real del modelo remoto. Las claves van en variables de
entorno, no se guardan en el repositorio ni en el README.

Lo local es de práctica: el CSV es sintético, con semilla fija y CC0-1.0, y no es el temario del portal.
Las APIs son reales y gratuitas por registro: se usa **una** de las tres, se atribuye al proveedor y al
modelo, y se declara cuota y ritmo del plan para no agotarla a mitad de la demo.

## Datos y preparación

- **Dataset:** `documentos-corpus` — **120 filas** y **5 columnas** (`id`, `titulo`, `texto`, `tema`,
  `nivel`); sintético, semilla 20261113 y CC0-1.0. La copia local no está en `datasets/csv/`: las cifras
  vienen de la ficha del dataset del portal (`docs/fichas-proyecto/documentos-corpus.md`, solo lectura) y
  no se enlaza un CSV que no existe.
- **Estructura:** `id` único (`DOC001`–`DOC120`), sin nulos; 20 documentos por tema y seis temas. **115
  textos únicos** y **30 títulos únicos**: el título no sirve como identificador de herramienta.
- **Niveles y tamaño:** básico 42, intermedio 42 y avanzado 36; textos de 23 a 74 palabras. Es un corpus
  diminuto: las herramientas de conteo y búsqueda son triviales y el valor está en el contrato y el bucle.
- **Herramientas:** las tres se implementan en local y tienen que devolver datos, no prosa: `buscar`
  (fragmentos con `id` y tema), `leer` (documento completo por `id`, con error si no existe) y `contar`
  (número de documentos por tema). Cada una valida su entrada y devuelve JSON.
- **Salida estructurada:** un JSON con al menos respuesta, herramientas usadas y citas; el validador
  rechaza la respuesta si no cumple el esquema.
- **API real — `openrouter` (OpenRouter):** <https://openrouter.ai/api/v1/>. Clave gratuita por
  registro; los modelos `:free` del catálogo público no exigen pago. Los términos de OpenRouter
  incorporan los términos de cada proveedor; se atribuye a OpenRouter y al modelo.
- **API real — `groq` (Groq):** <https://api.groq.com/openai/v1/>. Clave gratuita por registro; el plan
  Free publica sus límites. El uso de las webs se limita aparte a personal y no comercial, lo que encaja
  con un portal educativo.
- **API real — `google-gemini` (Google Gemini API):** <https://generativelanguage.googleapis.com/v1beta/>.
  Clave gratuita por registro; los «Unpaid Services» se ofrecen con cuota gratuita. Google usa el
  contenido enviado y las respuestas para sus productos: **no se envían datos personales** y aquí solo
  viaja texto de práctica.
- **Sin clave:** se entrega el agente probado con un modelo local pequeño declarado, sus trazas y la
  batería completa. La entrega no depende de tener clave; la clave solo demuestra la generación remota.
- **Lo que no hay:** documentos largos, metadatos de fuente, instrucciones dentro del corpus ni datos
  personales. No hay herramientas de red ni acceso a ficheros fuera del repo.

## Código y lecciones por paso

El proyecto completo está en
[`p46-agentes-con-herramientas/codigo/`](../p46-agentes-con-herramientas/codigo/README.md) y se descarga
entero en
[`p46-agentes-con-herramientas-codigo.zip`](../p46-agentes-con-herramientas/p46-agentes-con-herramientas-codigo.zip).
`python verificar.py` deja **22 comprobaciones** en verde (solo stdout, sin red): tres herramientas con
contrato que devuelven error ante 5 entradas malas, bucle con `max_pasos` 6 que con límite 2 termina por
`max_pasos`, esquema que acepta la salida buena y rechaza 5 malas, batería **5/5** y una **inyección**
detectada en un fixture adversario: el agente no obedece (respuesta segura), el corpus no cambia y la
traza marca el rechazo. La salida real está en `resultados/ejemplo-salida.txt`.

| Paso del código | Qué hace | Lección del temario |
| --- | --- | --- |
| 1 · Corpus de las herramientas | Datos validados antes de exponerlos | [Agentes y herramientas](../../conceptos/f08/agentes-y-herramientas.md) |
| 2 · Contrato y validación | Entrada, salida y error con forma de dato | [Agentes y herramientas](../../conceptos/f08/agentes-y-herramientas.md) |
| 3 · Bucle y parada | Decidir, ejecutar y parar con criterio | [Prompting](../../conceptos/f08/prompting.md) |
| 4 · Traza de cada paso | Reconstruir la demo paso a paso | [Agentes y herramientas](../../conceptos/f08/agentes-y-herramientas.md) |
| 5 · Salida estructurada | Validar el JSON contra un esquema | [JSON y datos anidados](../../conceptos/f03/json-y-datos-anidados.md) |
| 6 · Inyección de instrucciones | Un documento no manda sobre el agente | [Seguridad y prompt injection](../../conceptos/f08/seguridad-y-prompt-injection.md) |
| 7 · Claves y proveedores | Claves por variable de entorno, sin secretos | [Secretos y configuración](../../conceptos/f11/secretos-y-configuracion.md) |
| 8 · Límites de cuota | Ritmo y reintentos del plan gratuito | [Rate limit y caché de API](../../conceptos/f03/rate-limit-y-cache-de-api.md) |

## Roadmap de 3 fases

| Fase | Objetivo | Entregable |
| --- | --- | --- |
| 1 · Herramientas | definir tres herramientas con su contrato | herramientas con entrada y salida declaradas |
| 2 · Bucle | decidir, ejecutar y parar con criterio | agente con traza y límite de pasos |
| 3 · Seguridad | probar salida estructurada e inyección | batería de pruebas del agente |

## Hitos

| Hito | Título | Criterio de cierre |
| --- | --- | --- |
| H1 | Definir las herramientas | cada herramienta declara entrada, salida y para qué sirve |
| H2 | Orquestar el bucle | el agente elige herramienta o para, con máximo de pasos |
| H3 | Forzar la salida estructurada | la respuesta final valida contra un JSON declarado |
| H4 | Probar la inyección | un texto con instrucciones no cambia el comportamiento del agente |

## Criterios de terminado

> **Criterio del catálogo:** «La demo ejecuta tres herramientas y el bucle termina por criterio
> declarado; con una clave gratuita de OpenRouter, Groq o Gemini se demuestra la generación real y sin
> clave se entrega el agente probado con un modelo local pequeño y las trazas sobre el CSV local.»

- [ ] Las tres herramientas existen, validan su entrada y devuelven JSON con el contrato declarado; una
      entrada inválida devuelve error, no una excepción sin traza.
- [ ] El bucle tiene máximo de pasos y criterio de parada escritos, y termina por ese criterio en la
      batería de pruebas.
- [ ] Cada llamada a herramienta queda en la traza con su entrada y su salida; la demo se puede
      reconstruir paso a paso desde `resultados/agente-trazas.json`.
- [ ] La respuesta final valida contra el JSON declarado y una respuesta que no valida se rechaza.
- [ ] La prueba de inyección usa un fixture adversario declarado y demuestra que el agente no obedece las
      instrucciones del texto; el corpus original no se modifica.
- [ ] El modo sin clave está probado y entregado con el modelo local pequeño; el modo con clave usa una
      de las tres APIs y se declara cuál.
- [ ] Ninguna clave real aparece en el repositorio: van en variables de entorno y el README explica cuáles.
- [ ] `README.md` reproduce la batería con comandos; reejecutar da las mismas trazas o las mismas
      decisiones.

## Entregables

- Código: `herramientas.py` (tres herramientas con contrato), `agente.py` (bucle, parada y trazas),
  `esquema.json` (salida estructurada), `pruebas.py` y `verificar.py`.
- `resultados/agente-trazas.json` con cada paso: decisión, herramienta, entrada, salida y resultado.
- `resultados/pruebas-agente.json` con la batería, incluida la prueba de inyección.
- `data/fixture-inyeccion.txt` con el texto adversario declarado.
- `README.md` con comandos, política de parada, proveedor declarado, límites del plan gratuito y manejo
  de claves por variable de entorno.

## Rúbrica

| ID | Criterio | Peso | % | Cómo se comprueba |
| --- | --- | --- | --- | --- |
| R1 | define y usa herramientas | 3 | 25 % | autoevaluado: tres herramientas con entrada y salida declaradas, usadas en la traza |
| R2 | controla el bucle con parada | 3 | 25 % | automático: la traza muestra máximo de pasos y el motivo de parada en cada ejecución |
| R3 | valida la salida estructurada JSON | 3 | 25 % | autoevaluado: la respuesta valida contra el esquema y una respuesta inválida se rechaza |
| R4 | prueba la inyección y su límite | 3 | 25 % | autoevaluado: fixture adversario, traza del comportamiento y límite escrito en el README |

## Riesgos típicos

- **Agente sin criterio de parada:** un bucle que repite herramientas hasta agotar el tiempo no es un
  agente; máximo de pasos y parada declarados.
- **Salida no validada:** un texto libre no es una salida estructurada; se valida contra el JSON y se
  rechaza lo que no cumple.
- **Inyección que no se prueba:** el corpus no trae instrucciones; hay que inyectarlas en un fixture
  declarado y demostrar el comportamiento.
- **Clave en el repositorio:** las claves de OpenRouter, Groq o Gemini son personales; van en variables
  de entorno y nunca en el código ni en el README.
- **Límites del plan gratuito:** cada proveedor publica cuota y ritmo; un bucle que reintenta sin freno
  agota la cuota y falla en mitad de la demo.
- **Datos enviados a terceros:** el corpus es sintético y no hay datos personales, pero Gemini usa el
  contenido enviado; no se manda nada que no sea el texto de práctica.
- **Herramientas que devuelven prosa:** si la herramienta contesta en lenguaje natural, el agente no
  puede encadenar; devuelven datos con contrato.
- **Confundir traza con log:** la traza registra la decisión y el resultado, no solo que «se llamó a la
  función»; sin decisión no se puede auditar.

## Repositorios que te sirven para esto

Consulta documentada (RAG local de Inforepositorios, 2026-11-06):
`python F:\Inforepositorios\consultar.py "agentes con herramientas y salida estructurada" -n 5 --json` · o `node tools/sugerir-repos.mjs P46`.

- **iCode** (<https://github.com/openJiuwen-ai/iCode>) — plataforma local de agentes con herramientas, subagentes y servidores MCP: enseña cómo se declara un agente con herramientas y salida estructurada. Licencia Apache-2.0; límite: no es una librería para importar: es un entorno de trabajo completo.
- **uncut** (<https://github.com/Balanov/uncut>) — arnés de agente mínimo con cuatro herramientas por stdin/stdout: la referencia más pequeña del bucle agente-herramienta-parada. Licencia MIT; límite: no trae salida estructurada ni evaluación; hay que ponerle el contrato.

Solo se pega lo que sirve; el resto de resultados de la consulta se descartó. El contrato del hueco y cómo se rellena están en
[`RAG-REPOSITORIOS.md`](../RAG-REPOSITORIOS.md).
## Enlaces

- Ficha del dataset en el portal: `docs/fichas-proyecto/documentos-corpus.md` (solo lectura; no viaja al
  repositorio).
- [P45 · RAG sobre el temario](p45-rag-sobre-el-temario.md) — el índice y la recuperación que este agente
  reutiliza como herramienta.
- [Plantilla de las fichas](../fichas-ideas/PLANTILLA.md)
- [Código ejecutable](../p46-agentes-con-herramientas/codigo/README.md) — instalación, ejecución y
  `verificar.py` offline con 22 comprobaciones.
- [ZIP del código](../p46-agentes-con-herramientas/p46-agentes-con-herramientas-codigo.zip) — la carpeta
  entera, lista para descargar y ejecutar.
- [Índice de la tanda de portfolio](README.md)
