# Clasificación de los 325 guardados — 2026-11-06

Clasificación de los **325 guardados** de David (Instagram 21, TikTok 294, YouTube 10) en buckets,
temas y destino, con la fecha de corte **2026-11-06**. Fuente: `F:\Inforepositorios\datos\guardados\guardados.json`
(solo lectura; el volcado legible es `GUARDADOS-2026-11-06.md`). Máquina: `proyectos/guardados-clasificacion.json`
(325 registros, uno por guardado). No se ha tocado el portal, ni `conceptos/`, ni `tools/`, ni git.

- **Resultado en una línea:** 177 guardados con destino útil (54,5 %) y **148 descartados** (45,5 %); **3 proyectos** mapeados a P66–P70, **36 conceptos**, **2 datasets**, **2 APIs**, **85 herramientas**, **28 fuentes** y **21 ideas sueltas**.

## 1. Método

1. **Leer los 325, uno a uno.** Se volcó cada guardado a una línea (índice, plataforma, título,
   descripción, URL, enlaces a GitHub) y se leyó entera. La descripción es la que da el tema: en TikTok
   el título suele ser un gancho y el contenido real está en el texto. **Cuatro capturas de TikTok no
   traen ni título ni descripción** (i=112, 130, 147 y 242): en el JSON se marcan con «(sin título en la
   captura)»; i=112 se descarta por falta de información y las otras tres se descartan como fútbol
   porque la cuenta de origen es de entrenamientos.
2. **Aplicar reglas fijas** (las del encargo), no impresiones:
   - `proyecto`: algo que se construye y entrega (pipeline, servicio, modelo, dashboard) y que solo
     puede mapearse a los ids nuevos del lote, **P66–P70**. Cualquier otra idea de proyecto va a
     `idea-suelta`, porque no hay id con el que comprometerla.
   - `concepto`: técnica explicada, con destino a un concepto **existente** de `conceptos/fXX/`; solo
     se propone `nuevo:<slug>` cuando no hay ninguno que la cubra.
   - `dataset` y `api`: datos o servicio consultable concretos, con su fuente y la licencia si consta
     (si no consta, se dice).
   - `herramienta`: software que se instala o se usa. `fuente`: curso, certificación, guía, roadmap,
     vídeo formativo. `idea-suelta`: inspiración sin forma de proyecto ni técnica concreta.
   - `no-aplica`: lo que no tiene relación con datos/IA/software/infra (fútbol, dropshipping, apps de
     consumo, música, coches, recetas, semillas, política, series, turismo, oposiciones, sorteos).
3. **Revisar a mano todos los proyectos, conceptos, datasets y APIs** (43 fichas en total): para cada
   `concepto` se comprobó que el fichero de destino existe en `conceptos/` (grep por slug); para cada
   `api` que el id exista en el catálogo del portal (`sitio/proyectos.js` → `APIS`, leído en solo
   lectura) o que se marque `propuesta`.
4. **Construir y validar con script** (`.tmp/g-construir.mjs`): vuelca el JSON, comprueba 325 registros,
   `i` de 0 a 324 sin huecos, listas permitidas, destinos de concepto existentes y recuentos. Los
   números de este informe salen del propio JSON, no de contar a mano.
5. **Duplicados y ruido**: un guardado repetido conserva su bucket y su nota dice «duplicado de N»
   (así se ve que el ruido real es mayor de lo que parece). No se ha borrado ningún registro.

## 2. Recuentos

### Por bucket (325 registros)

| Bucket | Nº | % |
|---|---|---|
| no-aplica | 148 | 45,5 % |
| herramienta | 85 | 26,2 % |
| concepto | 36 | 11,1 % |
| fuente | 28 | 8,6 % |
| idea-suelta | 21 | 6,5 % |
| proyecto | 3 | 0,9 % |
| api | 2 | 0,6 % |
| dataset | 2 | 0,6 % |

### Por tema

| Tema | Nº | % |
|---|---|---|
| otros | 97 | 29,8 % |
| llm | 47 | 14,5 % |
| ia | 39 | 12,0 % |
| futbol | 34 | 10,5 % |
| servidores | 22 | 6,8 % |
| web | 22 | 6,8 % |
| de | 19 | 5,8 % |
| datos | 15 | 4,6 % |
| seguridad | 9 | 2,8 % |
| docker | 8 | 2,5 % |
| github | 8 | 2,5 % |
| quant | 5 | 1,5 % |

### Por plataforma

| Plataforma | Total | proyecto | concepto | dataset | api | herramienta | fuente | idea-suelta | no-aplica |
|---|---|---|---|---|---|---|---|---|---|---|
| instagram | 21 | 0 | 4 | 0 | 0 | 0 | 4 | 9 | 4 |
| tiktok | 294 | 3 | 30 | 2 | 2 | 83 | 20 | 12 | 142 |
| youtube | 10 | 0 | 2 | 0 | 0 | 2 | 4 | 0 | 2 |

La lectura de la tabla: TikTok es donde está todo el volumen (294 de 325) y donde está el ruido;
Instagram (21) es casi todo ideas de proyecto y ganchos de formación; YouTube (10) es la plataforma con
mejor proporción de material útil (cursos, listas de repos y vídeos formativos).

## 3. Temas más repetidos

| # | Tema | Nº | Ejemplos (índice del JSON) |
|---|---|---|---|
| 1 | otros | 97 | 1, 8, 24, 26, 28, 31 |
| 2 | llm | 47 | 10, 15, 21, 23, 33, 44 |
| 3 | ia | 39 | 4, 11, 17, 18, 19, 27 |
| 4 | futbol | 34 | 22, 74, 77, 81, 83, 94 |
| 5 | servidores | 22 | 32, 36, 45, 53, 54, 61 |

- **`otros` manda porque incluye casi todo el ruido que no es de fútbol** (97 registros:
  series, música, coches, oposiciones, gadgets, marketing, turismo, política…). No es un tema de
  contenido: es el cajón del descarte.
- **`llm` (47) es el tema técnico dominante**: agentes, skills, RAG,
  modelos locales, coste de inferencia. Es donde más guardados nuevos hay y donde el catálogo ya tiene
  más conceptos (`f08`).
- **`futbol` (34) es el ruido mayoritario de TikTok**: 34 guardados, de los
  que solo **2** son de datos (predicción de La Liga y FBref); los otros 32 son ejercicios de
  entrenamiento o una app de entrenamientos.
- **`servidores` y `web` (22 cada uno)** son el segundo bloque de material:
  homelab, servicios autoalojados, VPN y proxys por un lado; frontend y herramientas de diseño por otro.
  El segundo es mucho más prescindible que el primero.

## 4. Guardados útiles (177, bucket ≠ no-aplica)

| i | Título corto | Tema | Bucket | Destino |
|---|---|---|---|---|
| 0 | Esto pronto será el estándar en equity research #parati #vira… | quant | idea-suelta | candidato: análisis de valoraciones con datos SEC |
| 2 | La gestión cuantitativa de portafolios va mucho más allá de r… | quant | concepto | f09/construccion-de-carteras |
| 3 | the NFL offered $25,000 for the best predictive model so obvi… | datos | idea-suelta | candidato: competición de predicción con datos deportivos |
| 4 | Build these 15 projects to make the upgrade from Software Eng… | ia | idea-suelta | candidato: 15 ideas de AI engineer; roza P70 |
| 5 | 1. Stock Market Analysis 📈 Analyze a company or a group of s… | quant | idea-suelta | candidato: análisis bursátil con precios-accion y cartera-acciones |
| 9 | Probability Distribution #statistics #math | datos | concepto | f01/distribuciones-continuas |
| 10 | Claude Code Subagents: A Smarter Way to Build with AI Discove… | llm | concepto | f08/agentes-y-herramientas |
| 11 | ↓ 3 space machine learning projects built on real NASA data 1… | ia | idea-suelta | candidato: proyectos con datos abiertos de la NASA (Kepler) |
| 12 | Una cadena de Markov es el modelo más sencillo de algo que ca… | datos | concepto | f01/cadenas-de-markov |
| 13 | Ever wondered which are the top GitHub repos of 2026? Wellll…… | github | fuente | presentación: lista de repos top 2026 |
| 14 | #CourseraPartner 6 weeks, 6 certificates before 2027! 🎀💻 Yo… | datos | fuente | presentación: roadmap de 6 certificaciones Coursera |
| 15 | 3 AI projects that put you ahead of 99% of CS students 📌 1.… | llm | idea-suelta | candidato: chat con documentos (RAG) |
| 16 | I struggled with learning data science and machine learning u… | datos | fuente | presentación: 3 cursos (ISL Python de Stanford) |
| 17 | 🚀 BECOME AN AI ENGINEER BY 2027 — YOUR 8-WEEK ROADMAP Want t… | ia | fuente | presentación: roadmap de 8 semanas de AI engineer |
| 18 | 3 ML projects you can build in a weekend instead of doomscrol… | ia | idea-suelta | candidato: pronóstico de tráfico con sensores públicos |
| 19 | If I wanted to build a machine learning project using Spotify… | ia | idea-suelta | candidato: proyectos con Spotify Tracks (Kaggle) |
| 20 | 🚀 AGENTIC AI IS CHANGING THE FUTURE OF DATA ENGINEERING! 🤖… | de | idea-suelta | idea: agentes de IA en data engineering |
| 21 | 🎨 Repositorio oficial de Hallmark: https://github.com/nutlop… | llm | herramienta | Hallmark (nutlope/hallmark); repositorio ya en Inforepositorios |
| 23 | Claude tiene un punto ciego enorme que casi nadie habla. No p… | llm | idea-suelta | idea: dar acceso a redes a un modelo |
| 25 | Repositorio: https://github.com/CERT-Polska/Artemis #segurida… | seguridad | herramienta | Artemis (CERT-Polska) |
| 27 | #Google #antigravity más Google #Stitch para crear páginas in… | ia | herramienta | Google Antigravity y Stitch |
| 29 | ¡Acaba de salir React Doctor! Una herramienta que detecta ant… | web | herramienta | React Doctor (CLI y agente) |
| 32 | Necesitas instalar estas herramientas en tú terminal de coman… | servidores | herramienta | utilidades de terminal |
| 33 | Claude Code gratis, sin límites y sin depender de nadie ⚡️ En… | llm | herramienta | Ollama + Claude Code en local |
| 36 | Hoy instalamos Immich en nuestro homelab, para sincronizar la… | servidores | herramienta | Immich (fotos autohospedadas) |
| 38 | Asegurar Tu Servidor Parte 3.2 - SSH #Linux #ciberseguridad #… | seguridad | herramienta | SSH endurecido (parte 3.2) |
| 39 | 🎨📊 Si todas tus presentaciones de NotebookLM se ven iguales… | ia | herramienta | NotebookLM (presentaciones) |
| 42 | A developer put all Spanish laws on GitHub. Every law is a ma… | datos | dataset | propuesta: repositorio de leyes españolas versionado en GitHub |
| 43 | Wikipedia ha actualizado su guía para detectar texto de IA (b… | ia | concepto | nuevo:deteccion-de-texto-ia |
| 44 | Un dev japonés encontró el truco definitivo de Claude Code: u… | llm | herramienta | vercel-labs/skills; repositorio ya en Inforepositorios |
| 45 | Instalando #tailscale para conectar a nuestro servidor local… | servidores | herramienta | Tailscale |
| 47 | Utiliza git de forma gráfica con esto 👀 . . #programacion #j… | github | herramienta | cliente git gráfico |
| 49 | Con esto detectas y arreglas errores en tu app de React. Se l… | web | herramienta | React Doctor |
| 50 | ⚠️ Vulnerabilidad Web - Web Cache Deception en menos de 1 min… | seguridad | concepto | f11/seguridad-owasp |
| 51 | Docker 101: Tenemos nuestros contenedores y sabemos gestionar… | docker | concepto | f11/contenedores |
| 52 | Claude Code + NotebookLM. Nadie habla de esto y es una locura… | llm | herramienta | NotebookLM-Py |
| 53 | Nginx Proxy Manager permite gestionar nuestros certificados S… | servidores | herramienta | Nginx Proxy Manager |
| 54 | 🚀 ¿Quieres practicar servicios tipo AWS sin depender de infr… | servidores | herramienta | Floci, emulador de AWS en local |
| 55 | La API de WhatsApp open source que tienes que ver 🤯 OpenWA #… | web | herramienta | OpenWA, API de WhatsApp no oficial |
| 57 | GitHub lanza Spec Kit: el nuevo estándar para programar con I… | github | herramienta | GitHub Spec Kit |
| 58 | ¿Sabías que existe un repositorio llamado “Todo lo que un Pro… | github | fuente | presentación: repositorio de conocimiento general |
| 60 | Dominios gratis de por vida para tus proyectos 🤯 #dominio #c… | web | herramienta | dominios gratis con Cloudflare |
| 61 | Hoy instalamos Homarr, un servicio que nos dará la posibilida… | servidores | herramienta | Homarr (panel de servicios) |
| 62 | 🔥 Simulé un problema REAL de Black Friday usando Docker. Un… | docker | concepto | f11/rendimiento-y-perfilado |
| 64 | 3 trucos de VSCode que tienes que conoces 👨‍💻 Para ver más… | otros | herramienta | trucos de VS Code |
| 65 | Clase sobre Lakehouse, tenes que saber que es para tu próxima… | de | concepto | f04/lakehouse-y-table-formats |
| 66 | Replying to @𝓨ᴀᴄᴏ Guárdate el video, porque te hará falta 10… | llm | herramienta | Obsidian + Claude Code |
| 73 | Link (o mi GitHub santifs): https://github.com/santifs/thesis… | llm | herramienta | thesis-writing-skill (repo) |
| 76 | ¿Pagando de más por asistentes de programación? 😱 👉🏻 Una h… | llm | herramienta | asistente de código con modelos propios |
| 79 | Herramientas para monitorizar tus aplicaciones ✌🏻 . . #progr… | servidores | herramienta | herramientas de monitorización |
| 80 | How to use Claude code and Obsidian to create an autonomous A… | llm | herramienta | Claude Code + Obsidian como agente |
| 84 | Una sola palabra tiró todo mi stack de Docker 💀 latest Loki… | docker | concepto | f11/contenedores |
| 85 | 🔥 SpectKit de Github. Si vale, no ha salido hace poco, pero… | github | herramienta | GitHub Spec Kit |
| 86 | Deja de utilizar Prettier y ESLint ‼️ . . #programacion #java… | web | herramienta | alternativa a Prettier y ESLint |
| 87 | Día 1 CI/CD, “repositorio” y te envío el flujo. #devops #dev… | de | fuente | serie de CI/CD (día 1) |
| 90 | Todavía me cuesta creer que este flujo funcione tan bien. Her… | ia | herramienta | Hermes + Torlink (agentes para multimedia) |
| 92 | Si tu factura de Claude Code es más baja que la mía, no es po… | llm | herramienta | Headroom (filtrar contexto) |
| 93 | Acaban de liberar un CRM open source que es el clon de Salesf… | web | herramienta | CRM de código abierto |
| 96 | cuidado con este repositorio si utilizas Claude!! ⚠️⚠️ . . .… | llm | concepto | f08/seguridad-y-prompt-injection |
| 98 | Three RAG projects you can build in a few hours that actually… | llm | idea-suelta | candidato: RAG con búsqueda híbrida y citas |
| 100 | What happens when a million users hit your app at once? Syste… | de | fuente | presentación: System Design 101 (repo) |
| 102 | Hoy te cuento las tres formas en las que puedes exponer los s… | servidores | concepto | nuevo:exponer-un-homelab |
| 103 | 5 courses that helped me go from Software Engineer to Ai Engi… | ia | fuente | presentación: 5 cursos de AI engineering |
| 104 | 🚀 Si querés aprender Kubernetes de verdad, dejá de mirar úni… | de | fuente | presentación: 5 repos para aprender Kubernetes |
| 105 | Aprende a como crear un perfil profesional de GitHub 🐙 Para… | github | fuente | presentación: perfil profesional de GitHub |
| 110 | Si estás estudiando Linux, Kubernetes o querés meterte en el… | servidores | fuente | presentación: roadmap de certificaciones Linux/K8s/DevOps |
| 115 | Mi IA se arregló un bug de producción sola. Diagnóstico, fix,… | llm | herramienta | agente que arregla bugs en producción |
| 116 | Mi respuesta: para el proyecto que llevo desarrollando, querí… | de | concepto | f03/sql-indices-y-planes |
| 119 | 🚀 Repositorio oficial: https://github.com/obra/superpowers C… | llm | herramienta | Superpowers (skill); repositorio ya en Inforepositorios |
| 121 | ¿Quieres un clúster Kubernetes multinodo local en 4 clics? Do… | docker | concepto | f04/kubernetes-basico |
| 128 | Combina tu cuenta de Claude con Codex | llm | herramienta | combinar Claude con Codex |
| 131 | 5 de estas 7 certificaciones de IA son gratis de verdad. Las… | ia | fuente | presentación: 7 certificaciones de IA (5 gratis) |
| 135 | ¡Guía para entrevistas técnicas de programación! ✓ Patrones d… | otros | fuente | presentación: guía de entrevistas técnicas |
| 136 | Cámaras de seguridad en casa sin pagar cuota, sin nube y sin… | servidores | herramienta | Frigate (NVR con detección) |
| 137 | Un agente de código con IA gratis, sin suscripción y sin tarj… | llm | herramienta | agente de código gratis con anuncios |
| 138 | Los mejores agentes de IA ya no son suficientes. El siguiente… | llm | concepto | f08/agentes-y-herramientas |
| 139 | THIS WEBSITE FULL OF AI TOOLS IS A DAMN INSANITY.🤯 YOU'RE GO… | ia | herramienta | recopilatorio de herramientas de IA |
| 141 | Como uso la IA para programar mas rapido 🚀 Mi setup ahora mi… | llm | herramienta | setup de agentes de código (Herdr, Linear, MCP) |
| 143 | Monta tu propia agencia de IA: agentes con personalidad propi… | llm | herramienta | agencia de IA con agentes |
| 144 | Un ex-Google creó una skill que lleva tu código del plan a pr… | llm | herramienta | skill de 24 flujos de ingeniería |
| 146 | Alibaba acaba de soltar un sandbox 100% gratis para que tus a… | llm | herramienta | sandbox de agentes (Alibaba) |
| 148 | Si tu contenido hecho con IA huele a IA a kilómetros, el prob… | ia | herramienta | skill de diseño para contenido visual |
| 150 | A day in the life of an AI engineer building LLM-powered data… | de | fuente | presentación: un día de un AI engineer |
| 152 | What if you could test your app on millions of different peop… | ia | herramienta | MatrAI (usuarios simulados) |
| 153 | OpenBot acaba de salir y puede cambiar bastante cómo usamos l… | llm | herramienta | OpenBot (agentes con entorno aislado) |
| 154 | ¡Una alternativa de código abierto a Claude Code! Un agente d… | llm | herramienta | agente de código de 6 MB |
| 156 | Hands down the absolute best way to learn AWS right now that… | servidores | fuente | presentación: aprender AWS |
| 161 | DevOps y SRE: automatizando el futuro con IA. Adiós deuda téc… | servidores | fuente | presentación: DevOps y SRE con IA |
| 163 | Omarchy vs Windows/macOS para DevOps: La diferencia es abisma… | servidores | herramienta | Omarchy (Linux para DevOps) |
| 164 | Open Source Projects You Should Know #code #programming #codi… | web | herramienta | figranium (repositorio) |
| 167 | This IDE Turns All Your AI Terminals Into One Infinite Canvas… | llm | herramienta | 49 Agents IDE |
| 168 | ¡AWS tiene certificaciones prácticas GRATIS! Se llaman microc… | servidores | fuente | presentación: microcredenciales AWS gratis |
| 170 | Certifícate para conseguir chamba #datascience #datascienceed… | de | fuente | presentación: certificaciones Databricks y Snowflake |
| 172 | Tu agente puede generar una app funcional y aun así diseñarla… | llm | herramienta | Appllama Skills |
| 175 | 📌 Video 39/100 — Git básico para Data Science ¿Qué haces si… | datos | concepto | f03/git-para-datos |
| 176 | Open Source Projects You Should Know #opensource#code#program… | ia | herramienta | pdfcn (repositorio) |
| 178 | Open Source Projects You Should Know #code #programming #codi… | web | herramienta | patchright (automatización de navegador) |
| 179 | Estas herramientas convierten una web en un archivo DESIGN.md… | llm | herramienta | herramientas web a DESIGN.md |
| 180 | ¡Esto es genial! Convierte tu proyecto en un diagrama de arqu… | web | herramienta | diagrama de arquitectura interactivo |
| 181 | Clearcam convierte una cámara compatible en un sistema de vig… | ia | herramienta | Clearcam (vigilancia local con IA) |
| 182 | Open Source Projects You Should Know #code #programming #codi… | web | herramienta | archify (repositorio); ya en Inforepositorios |
| 184 | Describe an Android bug in plain English, and this AI agent c… | ia | herramienta | Artemis (automatización de Android) |
| 186 | God’s Eye View blew up and hit Number 1 on GitHub Trending. T… | ia | herramienta | God's Eye View (repositorio) |
| 187 | Qwen 3.8 una IA sin censura. | llm | herramienta | Qwen 3.8 (modelo abierto) |
| 188 | Desarrollo con IA - Single Responsibility. Si tu código no ti… | web | concepto | f11/principios-solid |
| 190 | Arquitecturas Medallón #databricks #dataengineering #datascie… | de | concepto | f04/arquitectura-medallion |
| 192 | SnagTime es una alternativa autohospedada a Calendly que pued… | servidores | herramienta | SnagTime (agenda autoalojada) |
| 193 | 🎓 ¿Te quieres sacar la certificación de Claude? Apunta esta… | llm | fuente | presentación: Claude Certification Guide |
| 194 | En esta segunda parte de la serie vemos Frigate, un NVR que p… | servidores | herramienta | Frigate en Docker (parte 2) |
| 195 | Open Source Projects You Should Know #code #programming #codi… | ia | herramienta | needle (repositorio) |
| 196 | ¿Sabías que un simple error de configuración puede dejar expu… | seguridad | concepto | nuevo:dorking-y-exposicion-de-ficheros |
| 198 | Una IA que cabe en 2 GB y puedes tener en tu portátil o en tu… | llm | herramienta | MiniCPM5 (modelo local de 2.500 M) |
| 199 | Resolvamos este caso en una cervecería con ciencia de datos #… | datos | idea-suelta | idea: caso de negocio con ciencia de datos |
| 200 | DeepSeek V4.1 Flash: gratis en su chat y a céntimos por API.… | llm | api | propuesta: DeepSeek API |
| 204 | ¡Convierte tu agente de IA en un auditor de seguridad! Esta s… | seguridad | proyecto | P69 |
| 206 | The Single Best Way for learning AWS this is year #aws #cyber… | servidores | fuente | presentación: aprender AWS |
| 210 | Jev Ultrafast clicks through a webpage without generating a s… | ia | herramienta | Jev (clic sin coordenadas) |
| 212 | Open Source Projects You Should Know #code #programming #codi… | ia | herramienta | google/artemis (repositorio); ya en Inforepositorios |
| 213 | En una entrevista para Data Engineer, no me preguntaron teorí… | de | concepto | f04/spark-particiones-y-shuffle |
| 214 | 🤖 JEV. ¿lo conocías? #jev #trading #ai #artificelintelligence | ia | herramienta | Jev (decisión rápida) |
| 215 | El tío que ayudó a crear ChatGPT se fue de OpenAI hace dos añ… | llm | concepto | f08/coste-y-latencia |
| 218 | Adicto a los agentes de IA? Mira esto #python #programacion #… | ia | herramienta | recursos sobre agentes de IA |
| 220 | Google acaba de publicar sus propios manuales internos. Grati… | llm | herramienta | Google Agent Skills |
| 222 | 240 mil estrellas en GitHub. Diez meses de trabajo. Una sola… | llm | herramienta | ECC (63 agentes y 249 skills) |
| 224 | Día 1/100 #100DML . . . A partir de hoy, voy a dedicar 1 hora… | datos | concepto | f00/medir-tu-progreso |
| 225 | Cómo utilizar la inteligencia artificial de forma totalmente… | seguridad | herramienta | IA para ciberseguridad y hacking ético |
| 229 | Cinco proyectos open source que puedes evaluar como alternati… | ia | herramienta | 5 alternativas open source (Metabase, Chatwoot...) |
| 230 | 🤖 3 RAG PROJECTS YOU CAN BUILD Want to learn Retrieval-Augme… | llm | idea-suelta | candidato: 3 proyectos de RAG |
| 231 | 🛡️ **He Creado Mi Propio EDR** ¿Y si en lugar de utilizar un… | seguridad | idea-suelta | candidato: construir un EDR propio |
| 232 | Reemplacé Docker Desktop por LazyDocker: más liviano, mismas… | docker | herramienta | LazyDocker |
| 234 | Always-free cloud tiers in 2026, and what each one gives you.… | servidores | concepto | f04/nubes-y-servicios-gestionados |
| 237 | Un ingeniero de Vercel ha construido la skill más útil que he… | llm | herramienta | bancos de datos de skills (Vercel) |
| 239 | ¿Cuánta estadística necesitas realmente para trabajar como ci… | datos | concepto | f12/especializacion-y-carrera |
| 241 | 🚀 5 MACHINE LEARNING PROJECTS YOU CAN BUILD IN 1 WEEK You do… | ia | idea-suelta | candidato: proyectos ML de fin de semana (churn) |
| 244 | El tío que ganó el hackathon de Anthropic montó el producto e… | ia | fuente | presentación: caso de un hackathon con Claude Code |
| 245 | El hype de la IA nos hace mirar siempre a la feature equivoca… | servidores | herramienta | CloudWatch Omni |
| 251 | Lo he vuelto a hacer 🤹🏻‍♂️ He cogido todos los partidos de… | futbol | idea-suelta | candidato: predicción de La Liga con XGBoost y cuotas |
| 252 | Alguien subió a GitHub un repo que convierte HTML en video 🤯… | ia | herramienta | HyperFrames (HTML a vídeo); ya en Inforepositorios |
| 256 | 🚀 3 MACHINE LEARNING PROJECTS YOU CAN BUILD IN ONE WEEKEND N… | ia | idea-suelta | candidato: 3 proyectos ML de fin de semana |
| 257 | Descubre qué IA elegir según tu propósito #python #programaci… | ia | herramienta | qué IA elegir según propósito |
| 259 | No te pongas a construir tu app con IA hasta que no tengas es… | ia | concepto | f12/documentacion-tecnica |
| 260 | Un fundador en solitario de Kazajistán acaba de convertirse e… | llm | herramienta | entrenar y servir un modelo en un portátil con GPU de 4 GB |
| 261 | De un .git expuesto a todo el código fuente. Un .git accesibl… | seguridad | concepto | f11/secretos-y-configuracion |
| 263 | ¿Cuál es el PEOR y cuál el MEJOR WAF para tu arquitectura clo… | seguridad | concepto | f11/seguridad-owasp |
| 266 | Bases de datos vectoriales en 2:37 🧭 No buscan palabras igua… | llm | concepto | f08/bases-de-datos-vectoriales |
| 267 | ¿Por qué las apps que hace todo el mundo con Claude Code pare… | llm | herramienta | 5 herramientas de diseño para agentes |
| 269 | ¿Un HomeLab completo en la palma de la mano? 🤯 He probado du… | docker | proyecto | P66 |
| 272 | ¿Cómo consiguió PewDiePie una IA que nunca se niega a nada? P… | llm | concepto | f08/instruccion-y-alineamiento |
| 275 | 🏠💻 ¿Cómo tengo montado mi HomeLab? 🚀 Te enseño la arquitec… | docker | proyecto | P66 |
| 277 | Hay una base de datos que maneja transacciones y análisis en… | de | concepto | f04/oltp-vs-olap |
| 278 | Deberías dejar que tu IA se ponga a hacer scroll. Y lo digo e… | llm | idea-suelta | idea: usar un LLM para triar guardados |
| 279 | Alguien acaba de liberar una forma de probar tu lanzamiento c… | ia | herramienta | MiroFish (usuarios simulados) |
| 283 | ¿Cómo consigo datos si no tengo proveedores? FBref es pública… | futbol | dataset | propuesta: FBref, export a Excel; revisar términos |
| 285 | "Explicame tu pipeline end-to-end." El 80% se traba porque ar… | de | concepto | f04/etl-vs-elt |
| 288 | Un proyecto de Data Science contado como si durase un solo dí… | datos | idea-suelta | idea: proyecto de data science contado en un día |
| 291 | Your second brain, powered by AI. Every day, we consume infor… | ia | herramienta | Neomas (segundo cerebro) |
| 292 | Designing Machine Learning Systems - Chip Huyen #machinelearn… | ia | fuente | presentación: libro Designing Machine Learning Systems |
| 293 | El bootstrap no te da más datos. Te enseña cuánto puedes fiar… | datos | concepto | f02/bootstrap |
| 295 | Cerebro Digital: el proyecto para digitalizar todo el conocim… | llm | idea-suelta | candidato: RAG local para el conocimiento de una empresa |
| 298 | Respuesta a @suministrosrojas tailscale como con #tailscale #… | servidores | herramienta | Tailscale frente a NetBird (VPN) |
| 300 | Una IA como ChatGPT, gratis y en tu ordenador, que sigue cont… | llm | herramienta | Jan (ChatGPT local con Gemma) |
| 301 | 🤖 3 MACHINE LEARNING VIDEOS TO WATCH INSTEAD OF DOOMSCROLLIN… | ia | fuente | presentación: 3 vídeos de machine learning |
| 302 | Un fundador en solitario de Kazajistán acaba de convertirse e… | llm | herramienta | entrenar un modelo en un portátil |
| 305 | Parte 2 construyendo mi propio “banco” con inteligencia artif… | quant | idea-suelta | candidato: conectar el banco con Open Banking y un backend |
| 307 | ¿Por qué las apps que hace todo el mundo con Claude Code pare… | llm | herramienta | 5 herramientas de diseño para agentes |
| 309 | Respuesta a @kstfa4como Montar tú VPN en la nube con una Rasp… | servidores | concepto | nuevo:redes-privadas-y-vpn |
| 312 | Access over 80 top AI models for free with NVIDIA’s new platf… | llm | api | propuesta: NVIDIA NIM |
| 313 | Mi modelo tenía buena accuracy. Sus probabilidades eran menti… | ia | concepto | f06/calibracion |
| 314 | La universidad de Stanford ha publicado su curso completo par… | ia | fuente | presentación: curso de Stanford para crear modelos |
| 315 | 15 ways to use AI that will change your life in 2027 | ia | fuente | presentación: 15 formas de usar IA en 2027 |
| 316 | Every IoT protocol you need to know | servidores | concepto | nuevo:protocolos-iot |
| 317 | How To Use DeepSeek + REA To Clone Anything (90% Cheaper) | ia | herramienta | DeepSeek + REA para clonar |
| 319 | Give me 31 minutes, I will make PyTorch click forever | ia | concepto | f07/pytorch-fundamentos |
| 320 | The Fastest-Rising Repo on GitHub Is a Little Scary REA | github | herramienta | repositorio más rápido de GitHub |
| 322 | GitHub Repositories That Get You Hired 🧑‍💻 | github | fuente | presentación: repositorios que te contratan |
| 323 | 🚀 14 Aplicaciones Docker que Puedes Instalar en Tu Propio Se… | docker | fuente | presentación: 14 aplicaciones Docker para tu servidor |
| 324 | The Complete Python Course For Beginners | datos | fuente | presentación: curso completo de Python |

## 5. Guardados descartados (148)

Motivos más repetidos: promoción (10), solo hashtags (10), dropshipping (3), patrón de pases (3), sin contenido (3), fútbol inferido por la cuenta (3), ejercicio de pases (3), anuncio de crear proyectos con ia (2). Un guardado puede ser ruido por tema o por ser un duplicado de
otro; en ambos casos se dice en la columna «motivo».

| i | Título corto | Tema | Motivo |
|---|---|---|---|
| 1 | Mejora así tu currículum #parati #viral #trend #fyp | otros | carrera: consejo de CV |
| 6 | Having a fancy finance degree means nothing if you cannot act… | quant | carrera financiera (Excel, banca) |
| 7 | Comment “Python” to get all 5 resources. If you want to learn… | datos | promoción: pide comentario a cambio de recursos |
| 8 | Get learning guys | otros | frase motivacional |
| 22 | ⚽️ Position-Specific Passing Drill for Central Midfielders —… | futbol | ejercicio de fútbol |
| 24 | sígueme para más contenido!📈 #ia #vibecoding #automaten | otros | solo hashtags |
| 26 | 🚨 Muchos Data Scientists se equivocan aquí Siguen persiguien… | otros | negocio con datos |
| 28 | Acabo de crear mi primera app móvil sin experiencia previa y… | otros | tutorial de una app móvil |
| 30 | Este es mi stack favorito para diseñar webs 🦸‍♂️ Hero sectio… | web | curaduría de sitios de diseño web |
| 31 | EverShop: eCommerce Open Source con React y TypeScript 🤯 #ec… | otros | ecommerce de código abierto (EverShop) |
| 34 | Solo es copiar un linkkkkk #dropshipping #shopify #ecom #aidr… | otros | dropshipping |
| 35 | #IA #claude #tech | otros | solo hashtags |
| 37 | Easy, esta es solo una parte eh🦦#dropshipping #shopify #ecom… | otros | dropshipping |
| 40 | Crea proyectos 33 veces más rápido ‼️ . . #programacion #java… | web | anuncio de crear proyectos con IA |
| 41 | Baje mi plagio 🗿 #turnitin #plagio #universidad #parciales #… | otros | qué es el plagio |
| 46 | La tierra de Salamanca a vista de pájaro programa de TVE #sal… | otros | vídeo de turismo (Salamanca) |
| 48 | Desarrolla aplicaciones responsive 👀 . . #programacion #java… | web | consejo de CSS responsive |
| 56 | Aprende a programar lo que te propongas con este recurso #pyt… | datos | promoción: recurso sin enlace |
| 59 | Crea proyectos 33 veces más rápido ‼️ . . #programacion #java… | web | anuncio duplicado de crear proyectos con IA |
| 63 | Cómo ver los mapas completos de tus juegos favoritos #python… | otros | mapas de videojuegos |
| 67 | Tip #1 para hacer mejor tus trabajos con IA | otros | tip genérico de usar IA |
| 68 | Uno de los errores más comunes cuando empezamos a aprender nu… | de | promoción: plataforma de laboratorios |
| 69 | 🤖 Sígueme para aprender IA y Big Data aplicada al trabajo. �… | otros | Claude + CapCut para editar vídeo |
| 70 | Asi usa Uncle Bob la Inteligencia Artificial | otros | opinión sobre IA de Uncle Bob |
| 71 | Si estás buscando casas baratas en España, te dejo estas pági… | otros | Casas baratas y subastas |
| 72 | Cómo crear tu primera App/SaaS rentable #ai #saas #founder #c… | otros | crear una app/SaaS rentable |
| 74 | Top drill for CB’s replicating real game scenarios 🔥 Header… | futbol | ejercicio de fútbol (central) |
| 75 | Sígueme en @jhonmezaaa 👈🏼 para aprender IA y automatización… | otros | solo promoción de cuenta |
| 77 | Bridges & Tunnels! ⚽️🔥 #PhysicalEducation #physed #wannateac… | futbol | ejercicio de fútbol (educación física) |
| 78 | Tutorial para estudiar el examen de inglés más facil de españ… | otros | tutorial de examen de inglés |
| 81 | Treino de Pliometria para iniciantes! 🚀✅ Guarda para fazeres… | futbol | pliometría para fútbol |
| 82 | Esta extensión convierte cualquier web en un diseño editable… | web | HTML to Design (web a Figma) |
| 83 | One touch, firm long passes and soft lay offs 😮‍💨 \| Top pas… | futbol | patrón de pases |
| 88 | ChatGPT + Claude + Higgsfield = Resultados 🤑 #dropshipping #… | otros | dropshipping |
| 89 | Orjinal ATA TOHUMU ✅ 2026 hasat ✅ Büyük başak yüksek verim ✅… | otros | semillas de trigo |
| 91 | Soluciones simples a problemas complejos #politica #españa #e… | otros | opinión política y vivienda |
| 94 | Enlace en la descripción ⬅️ // ig: areafutmadrid ✅ // #futbol… | futbol | pliometría y fuerza |
| 95 | Simple 🤷‍♂️ | otros | sin contenido |
| 97 | Crossing & finishing drills #football #soccer #remix | futbol | ejercicios de centros y remate |
| 99 | ⚽️ One transition isn’t enough… so why not add another at Bri… | futbol | ejercicio de transiciones |
| 101 | Another simple yet effective login animation #programming #ui… | web | animación de login con CSS |
| 106 | /handoff + /teach is awesome for learning while coding | otros | atajo de editor (/handoff + /teach) |
| 107 | they still didn’t win 🫠🫠🫠 | futbol | resultado de fútbol |
| 108 | Librería para animaciones de carga 👀 . . #programacion #java… | web | librería de animaciones de carga |
| 109 | #dataanalysis #datascience #powerbi #microsoftexcel #dataengi… | otros | solo hashtags |
| 111 | Lento y explosivo no son lo mismo — y esa diferencia se entre… | otros | sesión de fuerza y velocidad |
| 112 | (sin título en la captura) | otros | falta de información |
| 113 | ⚽️Passing without pressure is easy. Passing under pressure is… | futbol | pases bajo presión |
| 114 | Este recurso es oro puro para aprender una profesión en data… | de | promoción: recurso de data sin enlace |
| 117 | Noticias IA-mativas para este verano #python #programacion #j… | otros | noticias de IA |
| 118 | 🔥 New Pre-Season Practice: Press to Regain Rondos! Organisat… | futbol | rondo de presión |
| 120 | Cómo empezar Ecommerce en 2026 | otros | empezar un ecommerce |
| 122 | Un chico chino acaba de construir una máquina de hacer víde… | otros | máquina de vídeos faceless |
| 123 | #dataanalysis #datascience #dataengineer #powerbi #data | otros | solo hashtags |
| 124 | Cómo crear una Tarea a partir del estudio del juego. | futbol | tarea de entrenamiento táctico |
| 125 | Así utilizo la IA en mi trabajo 👀 . . #programacion #javascr… | otros | cómo uso la IA en mi trabajo |
| 126 | Enlace en la descripción ⬅️ // ig: areafutmadrid ✅ // #futbol… | futbol | pliometría |
| 127 | Cuanto gasto al mes en IA para crear mi próxima App #claude #… | otros | gasto mensual en IA |
| 129 | En mi perfil tienes la plataforma para aprender profesiones r… | de | promoción: plataforma de datos |
| 130 | (sin título en la captura) | futbol | fútbol inferido por la cuenta |
| 132 | #programming #webdevelopment #coding | otros | solo hashtags |
| 133 | Vídeo completo 👉 https://youtu.be/oJpNL_p4uuk | futbol | táctica de fútbol |
| 134 | Claude + Trendtrack es la combinación que nadie te está conta… | otros | Claude + Trendtrack para PR |
| 140 | 📱 5 herramientas que uso para crear mi app móvil: 💰 Revenue… | otros | stack para una app móvil |
| 142 | COMO SE REPITE UNA CIUDAD： SALAMANCA [1957] Parte 1 de 2 #FYP… | otros | historia de Salamanca |
| 145 | Trucazo para acceder a la BIOS de tu PC 😮 #trucos #pctricks… | otros | truco de BIOS |
| 147 | (sin título en la captura) | futbol | fútbol inferido por la cuenta |
| 149 | Un pipeline que te saca los Shorts con captions estilo karaok… | otros | pipeline de Shorts con subtítulos |
| 151 | Por cada euro que una empresa gasta en software, gasta 6 en l… | otros | gasto en software frente a personas |
| 155 | Y-Shape Passing Drill \| Part 2/3 🔀⚽️ Second progression from… | futbol | patrón de pases en Y |
| 157 | que consideráis que falta? si queréis más partes pedidlo en c… | otros | qué falta en vibe coding |
| 158 | This app lets you clone voices, dub videos, and generate audi… | otros | clonar voz y doblar en local |
| 159 | Mi estación de trabajo en 2026. ¿Cuáles son las herramientas… | otros | estación de trabajo (stack sin nombres) |
| 160 | TU PÁGINA CREADA CON IA SE VE BIEN PERO CUANDO LLEGUEN CLIENT… | otros | lanzar una web hecha con IA |
| 162 | Anyone can do this and I’m helping people get started. Commen… | otros | clipping como negocio |
| 165 | This Free Open-Source Video Editor Is a CapCut Alternative Wi… | otros | WolfCut (editor de vídeo) |
| 166 | This Android app does more than play songs—it actively mixes… | otros | Bitchord (DJ para Android) |
| 169 | Publica en varias redes desde un solo panel y responde coment… | otros | PostSyncer (redes sociales) |
| 171 | Ya no echo tanto en falta claude ni codex #ia #codex #claude… | otros | no echo de menos Claude ni Codex |
| 173 | Mensaje urgente | otros | mensaje urgente |
| 174 | Why use three different music apps when one native player can… | otros | reproductor de música |
| 177 | Viernes de Nuri #datascience #nuridatascience #machinelearnin… | otros | Viernes de Nuri |
| 183 | Alternativa gratis a Autocad para todos los sistemas #python… | otros | alternativa a AutoCAD |
| 185 | VibeUI reúne prompts para construir heros, precios, rejillas,… | web | VibeUI (prompts de interfaz) |
| 189 | ¿Necesitas descargar un vídeo, audio o imagen pública sin ins… | otros | Daun.pw (descargas) |
| 191 | #parati | otros | solo hashtags |
| 197 | Most “glass” UI is just blur and transparency. This actually… | web | QuickLiquid (efecto de cristal) |
| 201 | Programa TikTok, Instagram y YouTube desde tu ordenador, sin… | otros | AutoSocial (publicar en redes) |
| 202 | Company refreshed turned into a revenue stream for this org #… | otros | revender PC gaming |
| 203 | Hola me llamo Rubén y he creado una app para organizar la com… | otros | app de la compra |
| 205 | Este es mi stack de trabajo actual, probablemente cambie en u… | otros | mi stack de trabajo |
| 207 | Ahora sopla el viento... 🎧 Pájaros de Barro - Manolo García… | otros | música y coches |
| 208 | Comenta "ISO" y te envío la guía completa por privado 📩👇 Si… | otros | isométricos de fuerza |
| 209 | ¿Conocías esta web que tiene un montón de herramientas online… | otros | 123apps (herramientas online) |
| 211 | #fyp | otros | sin contenido |
| 216 | ¿Tienes un problema con tu coche y no sabes por dónde empezar… | otros | app para el coche |
| 217 | This Gym Tracker Literally Cannot Connect to the Internet Gym… | otros | app de gimnasio |
| 219 | Llevas años pagando una suscripción para que tus grabaciones… | otros | Recordly (grabación de pantalla) |
| 221 | Hablemos del CONTRASTE FRANCÉS 🇫🇷 Si quieres ganar potencia… | otros | contraste francés (entrenamiento) |
| 223 | Solar Powered Chiller Freezes Water in SECONDS! You can watch… | otros | enfriador solar |
| 226 | PASSING PATTERN 2️⃣ \| SET & PLAY THROUGH ⚽️ Progression from… | futbol | patrón de pases |
| 227 | #programacion #informatica #ingenieria #tecnologia #software | otros | solo hashtags |
| 228 | Sígueme y Guárdalo para recordarlo 🤝 | otros | solo promoción de ventas |
| 233 | The 1-2 is the trigger 👀 One touch, all the way round the tr… | futbol | ejercicio de pases |
| 235 | PASSING DRILL #2 Players: 6-8 is ideal Key moments: 1️⃣ One-t… | futbol | ejercicio de pases |
| 236 | Hola, me llamo Aarón y he creado una calculadora para hacer d… | otros | app de dietas |
| 238 | Coméntame SCROLL y te paso el enlace directo para instalar la… | web | skill de efecto scroll |
| 240 | Todos los productos de Adobe reimplementados desde cero, grat… | otros | alternativas a Adobe |
| 242 | (sin título en la captura) | futbol | fútbol inferido por la cuenta |
| 243 | Le hicieron ingeniería inversa a Adobe y esto pasó... #inteli… | otros | ingeniería inversa a Adobe |
| 246 | ⚽️👇 Practice Breakdown This technical practice takes place i… | futbol | práctica de fútbol |
| 247 | alternativa gratuita a typeform📈 #ia #vibecoding | otros | alternativa a Typeform |
| 248 | PASSING PATTERN 1️⃣ ⚽️ A simple sequence built around set pas… | futbol | patrón de pases |
| 249 | Ya puedes tener Opus Clip sin pagarlo, con un repositorio ope… | otros | Supo Clip (cortar vídeos) |
| 250 | 7 apps GRATIS que quieren plantar cara a Adobe 👀🔥 PhotoCraf… | otros | 7 apps frente a Adobe |
| 253 | Han Clonado el Office con IA y es GRATIS ✅ #ia #ofgice #opens… | otros | clon de Office |
| 254 | CADCraft , lo que me gusta es que pueden modificarlo con IA s… | otros | CADCraft (CAD con IA) |
| 255 | they’re not really the same thing but like kind of | otros | sin contenido |
| 258 | En mi perfil tienes la plataforma para aprender profesiones d… | de | promoción: plataforma de datos |
| 262 | Crea proyectos 33 veces más rápido ‼️ . . #programacion #java… | web | anuncio de crear proyectos con IA |
| 264 | Esta salida de balón te hará romper la presión del rival. Es… | futbol | salida de balón |
| 265 | Muchos alumnos vienen con esos mismos pasos y se preguntan po… | de | promoción: bootcamp de data engineer |
| 268 | os presento el Catastro del Marqués de la Ensenada 🤸🏻 para… | otros | Catastro histórico |
| 270 | Respuesta a @carloszamora182 #datascience #cienciadedatos #ma… | otros | respuesta a un seguidor |
| 271 | #dataanalysis #dataengineer #dev #developer | otros | solo hashtags |
| 273 | Go, una opción fuerte de lenguaje para el backend en esta era… | otros | opinión sobre Go |
| 274 | Acaban de hacerle ingeniería inversa a SemRush y lo hicieron… | otros | ingeniería inversa a SemRush |
| 276 | ¿Se ha vuelto la gente loca? Así es como hackean su TV con in… | otros | hackear la TV con IA |
| 280 | En mi perfil tienes la plataforma para aprender profesiones d… | de | promoción: plataforma de datos |
| 281 | #dataanalysis #dataengineer #dev #developer #datascience | otros | solo hashtags |
| 282 | Tutorial: 🤖 CÓMO ENCONTRAR CLIENTES INFINITOS CON CLAUDE Y L… | otros | encontrar clientes con IA |
| 284 | En mi perfil tienes la plataforma para aprender profesiones d… | de | promoción: plataforma de datos |
| 286 | Coque cuando se separa de la linea: #laqueseavecina #lqsa #lq… | otros | serie de televisión |
| 287 | La presidencia se decide en la cancha. #laqueseavecina #lqsa… | otros | serie de televisión |
| 289 | Technical passing drill: in, lay-off, up to the second middle… | futbol | ejercicio de pases |
| 290 | ⚽️ How to create sessions with thedrillsapp.com 📹 800+ Train… | futbol | app de entrenamientos |
| 294 | Watch the red marker 🔺 the 3rd man run Up, set back, diagona… | futbol | third man run |
| 296 | Overlap run passing drill👀 Both ends, two balls, one rhythm.… | futbol | overlap run |
| 297 | ⚽️ One-touch technical passing drill from PSV #football #socc… | futbol | pases de un toque |
| 299 | He creado una página para opositores. Herramientas y prompts,… | otros | página para opositores |
| 303 | Programar con IA y metodología: mis ingenieros me decían una… | otros | programar con IA y metodología |
| 304 | #programacion #informatica #ingenieria #software #techgirl | otros | solo hashtags |
| 306 | ⚽ BREAK OUT \| POSSESSION & TRANSITIONS A great practice for d… | futbol | break out de posesión |
| 308 | FIREWORKS OF FINISHING 🎆⚽️ A finishing drill inspired by Pep… | futbol | ejercicio de finalización |
| 310 | This video is for developers or software engineers who have b… | otros | promoción: habilidades frente a la IA |
| 311 | Diamond passing pattern with a 1-2 round the mannequin. Both… | futbol | patrón de pases en diamante |
| 318 | cómo veo pelis que no están en plataformas | otros | ver películas fuera de plataformas |
| 321 | My DIY NETFLIX now downloads movies ALL BY ITSELF!!! | otros | Netflix casero que descarga películas |

## 6. Lo que ya está cubierto

Estos guardados no piden nada nuevo: la técnica o el tema ya está en el catálogo y el destino apunta
ahí. Agrupados por lo que los absorbe:

- **`f08` (LLM y agentes)** absorbe la mayor parte del material técnico: agentes y herramientas
  (i=10, 138), RAG y chunking (i=15, 98, 230, 295), bases de datos vectoriales (i=266), coste y latencia
  (i=215), seguridad y prompt injection (i=96) e instrucción/alineamiento (i=272). También absorbe las
  herramientas de modelos locales y APIs (i=33, 187, 198, 200, 260, 300, 312).
- **`f04` (data engineering)** cubre lakehouse y medallón (i=65, 190), pipelines ETL/ELT (i=285),
  OLTP frente a OLAP (i=277), Spark (i=213), Kubernetes (i=121) y nubes gestionadas (i=234).
- **`f11` (software y operación)** cubre Docker y volúmenes (i=51, 84), rendimiento (i=62), seguridad
  OWASP (i=50, 263), secretos y configuración (i=261), CI/CD (i=87), resiliencia (i=161) y SOLID (i=188).
- **`f03`/`f02`/`f01`/`f00`** cubren SQL y git (i=116, 175), bootstrap (i=293), cadenas de Markov y
  distribuciones (i=12, 9) y el hábito de medir el progreso (i=224). **`f06`/`f07`/`f09`/`f12`** cubren
  calibración (i=313), PyTorch (i=319), carteras cuantitativas (i=2), carrera (i=239), entrevistas
  (i=135), documentación técnica (i=259) y portafolio (i=105).
- **Fuentes del catálogo**: Coursera (i=14), ISLR (i=16), DeepLearning.AI y Hugging Face (i=103) ya
  están en `fuentes/FUENTES.md`; las certificaciones (i=110, 131, 168, 170, 193) son material de
  fuentes, no de proyectos.
- **6 guardados apuntan a repositorios que ya están en el catálogo de Inforepositorios** (i=21, 44,
  119, 182, 212 y 252): no hay que darlos de alta, solo enlazarlos.
- **Datasets locales ya disponibles** para las ideas de proyecto: `precios-accion` y `cartera-acciones`
  (i=5), `clientes-churn` (i=241, 256) y `futbol-partidos` (i=251).

## 7. Huecos que piden proyecto nuevo

- **P66 — homelab con Docker.** 2 guardados describen el proyecto completo
  (i=269: Proxmox 28 días; i=275: arquitectura K8s + Raspberry + VPS + Nginx + NetBird) y **17 piezas**
  más lo alimentan como herramientas o conceptos (i=36 Immich, 38 SSH, 45 Tailscale, 51 volúmenes,
  53 Nginx Proxy Manager, 61 Homarr, 84 versiones fijas, 102 exponer el homelab, 121 Kind, 136 y 194
  Frigate, 181 Clearcam, 192 SnagTime, 232 LazyDocker, 298 Tailscale/NetBird, 309 VPN y 323 apps Docker).
  Es el hueco mejor surtido: el proyecto puede escribirse ya.
- **P69 — auditoría de seguridad de servicios autoalojados.** 1 guardado la
  describe (i=204: auditoría en 6 fases con informe) y hay técnicas sueltas que la nutren: SSH (i=38),
  Web Cache Deception (i=50), directory listing y dorking (i=196), `.git` expuesto (i=261), WAF (i=263),
  Frigate y Clearcam (i=136, 181, 194) y un EDR casero (i=231).
- **P67 — lakehouse local con DuckDB:** **0 guardados** describen el proyecto. Lo que hay es teoría que
  ya cubre `f04` (i=65 lakehouse, i=190 medallón, i=285 pipeline). Si se quiere P67, nace del backlog,
  no de la biblioteca de guardados.
- **P68 — GitHub como fuente de datos:** **0 guardados** describen el proyecto. La fuente sí está: el
  repositorio de leyes españolas versionado (i=42, dataset propuesto) es el caso de uso perfecto para
  ingesta de historial de commits, y hay material formativo de repos (i=13, 58, 100, 104, 322).
- **P70 — modelos locales: servir y medir:** **0 guardados** describen el proyecto. Hay **7 piezas**
  (Ollama+Claude Code i=33, Qwen i=187, MiniCPM5 i=198, entrenar con GPU de 4 GB i=260, Jan i=300,
  Headroom i=92, API de NVIDIA i=312) pero ninguna plantea servirlo y medirlo; el hueco real es el
  banco de pruebas.
- **Otros huecos con datos accesibles:** un proyecto de **datos de fútbol** (i=251 predicción con cuotas
  y i=283 FBref; la licencia de las cuotas y de FBref hay que confirmarla), un proyecto de **finanzas
  personales con Open Banking** (i=305; depende de Enable Banking) y un **RAG on-prem** para el
  conocimiento de una empresa (i=295).

## 8. Dudas y decisiones para el Lead

1. **El ruido medido es 45,5 %, no el 60 % estimado.** La diferencia son las
   herramientas de IA y de autoalojamiento, que son software y por tanto no se descartan con la regla
   actual. Si el Lead prefiere un criterio más duro («solo lo que alimente datos/IA en sentido
   estricto»), se puede mover a `no-aplica` el bloque de utillaje general (≈30 registros de frontend,
   productividad y contenido) y el descarte subiría a ~55 %.
2. **P67, P68 y P70 no tienen guardado de origen** (solo piezas). ¿Se mantienen en el lote P66–P70 o
   se dejan para el backlog general? P66 y P69 sí salen de la biblioteca.
3. **5 conceptos nuevos propuestos**: deteccion-de-texto-ia (i=43), exponer-un-homelab (i=102), dorking-y-exposicion-de-ficheros (i=196), redes-privadas-y-vpn (i=309), protocolos-iot (i=316). Son huecos reales de `conceptos/`
   (no hay nada de homelab, VPN, dorking, IoT ni detección de texto IA), pero conviene confirmarlos
   antes de escribirlos.
4. **2 datasets y 2 APIs propuestos, todos con licencia por confirmar**: los datasets son
   i=42 (repositorio de leyes españolas versionado en GitHub) y i=283 (FBref, export a Excel; revisar términos); las APIs,
   i=200 (DeepSeek API) y i=312 (NVIDIA NIM). Sin licencia clara
   no se dan de alta (regla de la casa).
5. **Los guardados de fútbol de datos** (i=251, 283) son los únicos 2 de 34: si interesa el nicho, hay
   que decidir si Data School lo cubre; hoy el catálogo tiene `futbol-partidos` y la API de StatsBomb.
6. **Ruido duplicado**: hay 7 guardados que repiten otro (i=49, 59, 85, 126, 256, 302, 307). Se quedan
   con su bucket y su nota lo dice; no se han borrado.

## Segunda pasada (2026-11-06)

Este informe es la primera pasada: clasifica los 325 y deja **177 útiles**. La segunda pasada no
reclasifica nada (el JSON de
[`guardados-clasificacion.json`](../proyectos/guardados-clasificacion.json) sigue siendo la máquina) y
se dedica a exprimir esos 177:

- **86 ya tienen destino**: 3 proyectos (P66 y P69 del lote de guardados), 33 conceptos (31 existentes
  y los 2 nuevos `deteccion-de-texto-ia` y `protocolos-iot`, que dejan el temario en 464), 21 fuentes
  (la de Coursera ya estaba y 20 van a fichas de candidatas), 24 herramientas (18 piezas de P66/P69/P70
  y 6 que ya están en Inforepositorios) y 5 ideas convertidas en 4 briefs.
- **91 siguen sin absorber**, con su motivo escrito: 61 herramientas de consulta, 16 ideas sin forma, 7
  fuentes descartadas por no identificar recurso, 4 datos/APIs sin licencia verificada y 3 conceptos
  candidatos que no entran en las 464.

El detalle, las cuentas que cuadran y el porqué de lo que queda están en
[`guardados-resto-2026-11-06.md`](guardados-resto-2026-11-06.md). Las **17 fuentes candidatas** (con su
«licencia no verificada») están en
[`../fuentes/DESDE-GUARDADOS-2026-11-06.md`](../fuentes/DESDE-GUARDADOS-2026-11-06.md) y los **4 briefs
de proyecto** que aún no existen, en
[`../proyectos/IDEAS-GUARDADOS.md`](../proyectos/IDEAS-GUARDADOS.md).

## Cierre de los 91 (2026-11-07)

Tercera y última pasada: los 91 que quedaban sin absorber ya tienen destino final, y la biblioteca
queda cerrada (148 descartados + 86 con destino + 91 cerrados = **325**).

| Destino final | Nº |
|---|---:|
| Herramienta consultable (índice por tema, sin alta) | 61 |
| Descartado con motivo (16 ideas + 7 fuentes) | 23 |
| Dato/API bloqueado por licencia (BACKLOG #10) | 4 |
| Concepto en backlog (BACKLOG #11) | 3 |
| **Total** | **91** |

El cierre, con la tabla de los 91 y una línea de porqué para cada uno, está en
[`guardados-cierre-2026-11-07.md`](guardados-cierre-2026-11-07.md); las 61 herramientas de consulta,
agrupadas por tema y con qué proyecto podrían servir, en
[`../proyectos/HERRAMIENTAS-GUARDADOS.md`](../proyectos/HERRAMIENTAS-GUARDADOS.md). No se ha inventado
ninguna licencia ni se han comprobado URLs de plataforma.

## Ampliación 2026-11-07: segunda captura (18 nuevos)

David volvió a guardar contenido y el importador de Inforepositorios lo capturó el 2026-11-07 a las
11:56 UTC: la biblioteca pasa de **325 a 343** registros (Instagram 10, TikTok 4, YouTube 4). Los 18
están clasificados en el mismo JSON (`i` 325–342) y en
[`guardados-nuevos-2026-11-07.md`](guardados-nuevos-2026-11-07.md).

| Bucket | 2026-11-06 (325) | Nuevos (18) | Total (343) |
|---|---:|---:|---:|
| no-aplica | 148 | 4 | 152 |
| herramienta | 85 | 3 | 88 |
| concepto | 36 | 1 | 37 |
| fuente | 28 | 2 | 30 |
| idea-suelta | 21 | 8 | 29 |
| proyecto | 3 | 0 | 3 |
| api | 2 | 0 | 2 |
| dataset | 2 | 0 | 2 |

De los 18, **14 aportan algo** (dos roadmaps como fuentes candidatas, un concepto que ya existía, tres
herramientas y ocho ideas) y **4 son promoción o empleo** sin recurso identificable. Se incorporan en
[`../fuentes/DESDE-GUARDADOS-2026-11-07.md`](../fuentes/DESDE-GUARDADOS-2026-11-07.md) y con el brief
I-05 en [`../proyectos/IDEAS-GUARDADOS.md`](../proyectos/IDEAS-GUARDADOS.md).
