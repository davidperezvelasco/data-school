# Data School — contexto para un hilo nuevo (14/12/2026)

Documento para que un agente que empieza de cero entienda el proyecto, qué hay que hacer ahora y hacia dónde va. Escrito a partir de los ficheros del repo y de las revisiones del 14/12; todo lo que no esté comprobado se marca así: **[sin verificar]**.

## 1. Qué es

Data School es un portal de datos e IA para aprender: temario ordenado por fases y niveles, código que se ha ejecutado de verdad, datasets con licencia y procedencia, proyectos guiados y rutas. Es proyecto personal de David Pérez Velasco (ingeniero informático, Salamanca) y una pieza principal de su portfolio de candidatura: **tiene que verse a otro nivel**, como se mejoró OpoFuente (listón de referencia: https://davidperezvelasco.github.io/proyectos/opofuente/).

Piezas y dónde están:

| Pieza | Dónde | Notas |
|---|---|---|
| Catálogo y archivo del contenido | `F:\Proyectos\data-school` (repo público `davidperezvelasco/data-school`) | Conceptos, fuentes, datasets, proyectos, tools, designs. Lee `README.md`, `ESPECIFICACION.md`, `BACKLOG.md`, `DECISIONES.md`, `INVENTARIO.md` |
| Producto que lo publica: «Muestra» | Repo privado `davidperezvelasco/muestra`; carpeta local **[por localizar]** (busca en `F:\Proyectos` y mira `investigacion/rediseno-muestra-orca/`) | Genera el sitio |
| Demo pública | https://davidperezvelasco.github.io/data-school-site/ (repo público `data-school-site`, es salida ya compilada) | Sin backend: el «usuario» es un perfil local en el navegador |
| Ficha en el portfolio | `F:\Proyectos\portfolio\web\src\content\projects\data-school\` y `…\datos\` | La web del portfolio la gestiona otro hilo; tú no la edites, pasa los cambios al final (ver §6) |

## 2. Estado real hoy (no te fíes de lo que diga el README sin comprobar)

- La especificación decidió el 14/11 una «vuelta de academia»: portada que orienta por tres niveles (Básico/Intermedio/Avanzado) con «aprender → practicar → demostrar», buscador en cabecera, menú de cinco entradas (Temario · Proyectos · Rutas · Mi progreso · Glosario), perfil local sin contraseña, anglicismos entre paréntesis, pie en cuatro grupos. Mira en la demo cuánto de eso existe de verdad.
- Cifras que **no cuadran** y hay que reconciliar antes de publicar nada: la demo muestra **459** temas, el archivo contiene **464** conceptos y el verificador reconoce evidencia para 459; el portfolio dice 10 datasets propios, pero hay **14 CSV** con checksum correcto (un lote original de 10 y otro de 4). Otras cifras publicadas: 32 fuentes, 13 fases, 2 proyectos completos + 22 proyectos + 8 laboratorios.
- Fallo conocido: la tarjeta «Datos · finanzas» del portfolio y el caso `casos/finanzas.html` de la demo son en realidad el análisis del **precio horario de la luz (PVPC)**; hay que renombrar.
- Pendiente legal: `titular.json` tiene los 9 campos vacíos (los rellena David; mientras no se publique como producto no bloquea).
- Reglas del propio repo que se mantienen: se enlaza y se resume sin copiar fuentes de terceros (15 de 32 solo admiten enlace + resumen propio); todo concepto lleva código ejecutado con evidencia en `conceptos/verificacion/`; todo dataset lleva licencia y procedencia; sin GitHub Actions (todo se comprueba en local); commit local y push selectivo.

## 3. Revisiones que ya están en marcha o hechas el 14/12 (léelas primero)

Se escriben en esta misma carpeta, `F:\Proyectos\data-school\INFORMES\2026-12-14\`:

- `REVISION-neon.md` — Gemini 4 Neon: UI/UX, layouts, pedagogía, plan de paquetes de trabajo (15–30).
- `REVISION-deepseek.md` — DeepSeek V4 Pro: contenido y código (muestra de ≥20 conceptos, ejercicios, datasets, cifras), plan de paquetes.
- (Un tercer revisor, Codex, se quedó sin tokens y no entregó.)

Si aún no existen, espera a que terminen; no dupliques esa revisión.

## 4. Qué quiere David de este proyecto

1. **Ahora (portfolio de mañana, 15/12):** que lo que se publique sea correcto y esté a la altura. Si la reconstrucción completa no llega, publica solo lo verificado: cifras reconciliadas, `finanzas.html` renombrado, capturas actuales. Nada a medias en producción.
2. **Rehacerlo con estilo moderno de academia** (ya lo ha pedido): interfaz, layouts, forma de enseñar, ejercicios y proyectos. Ideas a evaluar, no decididas **[ideas, sin comprometer]**: rutas por perfil (datos, IA aplicada, ingeniería de datos), lecciones cortas con práctica de recuperación y autoevaluación (quizzes con solución y criterio), proyectos guiados con datos reales y rúbrica, progreso y repaso espaciado en el perfil local, modo oscuro/claro, móvil primero, accesibilidad, buscador potente, glosario enlazado. Toma ejemplos reales (Kaggle Learn, DataCamp, Dataquest, Mode SQL Tutorial, freeCodeCamp, Khan Academy) y cita fuentes.
3. **Después:** más contenido y otros temas de IA en la línea del catálogo; una cuenta real con sincronización queda **fuera de alcance** sin un servicio externo (decisión de la especificación).

## 5. Cómo trabajar (método ya acordado)

Lee `F:\Inforepositorios\fabrica\METODO-AGENTES-PROYECTOS-COMPLEJOS.md` y `F:\Inforepositorios\indice\GUIA-UI.md` y `RECETAS-UI.md` (reglas de interfaz: sin texto gratuito ni «eyebrows», informes de cambios con tabla `Before | After | Why`). Resumen:

1. Entrevista a David y `ESPECIFICACION.md` revisada → 2. **maquetas HTML interactivas** de los flujos principales, que David aprueba mirando capturas en 5 minutos → 3. construir por piezas → 4. iterar → 5. si se desvía, tirar y rehacer.
2. Paralelismo: **hilos separados con propiedad de carpetas sin solapes**, no subagentes para trocear código. Un revisor de contexto limpio y de **otra familia de modelos** comprueba cada entrega. No reescribir contenidos y UI a la vez.
3. Modelos: Codex y Claude tienen los tokens casi agotados; usar **Gemini 4 Neon (Antigravity)** para diseño y maquetas, y **Muse (Ember 1.1, Spark 1.3 Contributor) y DeepSeek V4 Pro** para el trabajo masivo. Muse a veces falla el arranque («version check timed out»): reintenta o cambia de modelo.
4. Cada cifra que se publique debe salir de un comando o fichero; si no, no se pone.

## 6. Reglas de la casa

- El usuario de GitHub de David es **davidperezvelasco** (antes tenía un alias; no lo escribas en ningún texto visible). Web: https://davidperezvelasco.github.io/ y demos en `…/<repo>/`.
- Windows, PowerShell/Git Bash, Python 3.12 en `C:\Python312\python.exe`, Node 20+. Commits locales con rutas explícitas; nunca `git add .`. Push solo si David lo ha pedido para esa tarea.
- No publiques ni compres nada sin que David lo apruebe. Sin secretos en ningún fichero.
- La ficha del portfolio (`F:\Proyectos\portfolio\web\src\content\projects\data-school\`) se actualiza **al final**, con evidencia medida y capturas a 390 px, a través del hilo del portfolio o con aviso a David; no edites esa web en paralelo.
- Mensajes a David en español, claros, sin jerga innecesaria.

## 7. Primeros pasos sugeridos

1. Leer §3 (revisiones) y la demo publicada en móvil y escritorio.
2. Reconciliar cifras (459/464, 10/14 CSV) con un comando verificable y corregir la fuente de verdad.
3. Renombrar `finanzas.html` y arreglar la tarjeta del portfolio (pasar el cambio al hilo del portfolio).
4. Entrevistar a David (12 preguntas del método) y producir la `ESPECIFICACION.md` v2 con prioridades de academia.
5. Lanzar a Neon las maquetas HTML (portada, ruta de aprendizaje, lección con ejercicio, proyecto guiado, progreso) y enseñar capturas a David.
