# Fuentes de aprendizaje de los guardados (candidatas)

**Qué es.** Las fuentes de aprendizaje —cursos, certificaciones, guías, repos de estudio y libros— que
aparecen en los 325 guardados de David y que **no están en el catálogo**
[`FUENTES.md`](FUENTES.md). Es una lista de **candidatas**: ninguna se da de alta aquí y de ninguna se ha
leído la licencia. No se copia ni se resume contenido ajeno: se dice qué aporta y se enlaza el guardado.

**Por qué candidatas y no fuentes.** Una captura de TikTok o Instagram no es una fuente: da un nombre, a
veces una URL, y promete cosas. La regla de la casa exige licencia escrita, enlace vivo y fecha
([`PLANTILLA-RESUMEN.md`](PLANTILLA-RESUMEN.md)). Por eso cada ficha marca en rojo lo que falta:
**licencia y condiciones no verificadas**.

**Base.** `proyectos/guardados-clasificacion.json`, bucket `fuente` (28 registros), contrastado con
`fuentes/FUENTES.md`. De los 28: **1 ya está representada** en el catálogo, **7 se descartan** aquí (no
hay recurso identificable) y **20 dan lugar a 17 candidatas** (algunas se repiten entre guardados y se
agrupan en una ficha).

> **Aviso de método.** Todo lo que sigue —nombre, plataforma, idioma y coste— sale de **la captura**.
> Cuando la captura no da la URL del recurso, se enlaza la del guardado y se dice expresamente. Ningún
> dato de licencia se ha comprobado: **no verificado**.

---

## Cómo se ha hecho

1. Se parten de los 28 guardados clasificados como `fuente` en la primera pasada.
2. Se descartan los que no identifican un recurso (un consejo, un vídeo divulgativo, una lista sin
   nombre) y los que ya cubre `FUENTES.md` (Coursera, DeepLearning.AI, el libro de ISLR).
3. Se agrupan por plataforma y se escribe **una ficha corta por candidata**, con el guardado que la
   sostiene y lo que falta para darla de alta.
4. No se ha abierto ninguna de las fuentes ni se ha comprobado su licencia: eso es exactamente lo que
   falta y lo que dice la última sección.

---

## Resumen de candidatas (17)

| # | Fuente | Tipo | Guardados | ¿En FUENTES.md? |
|---|---|---|---|---|
| C01 | Curso de Stanford para crear modelos propios | curso | i=314 | No |
| C02 | Curso en vídeo de ISL (ISLP, Stanford) | curso | i=16 | No (el libro sí) |
| C03 | Hugging Face Learn (LLM y agentes) | curso | i=103 | No (la plataforma, sí) |
| C04 | AWS microcredenciales y ruta de aprendizaje | certificación | i=156, 168, 206 | No |
| C05 | Certificaciones de Databricks y Snowflake | certificación | i=170 | No |
| C06 | Claude Certification Guide | guía de certificación | i=193 | No |
| C07 | Siete certificaciones de IA (cinco gratis) | certificación | i=131 | No |
| C08 | Mapa de certificaciones Linux/K8s/DevOps | guía | i=110 | No |
| C09 | Repositorio «Todo lo que un programador debería saber» | repo de estudio | i=58 | No |
| C10 | System Design 101 | repo de estudio | i=100 | No |
| C11 | Cinco repositorios para aprender Kubernetes | repo de estudio | i=104 | No |
| C12 | Guía de entrevistas técnicas | repo/guía | i=135 | No |
| C13 | Listas de repositorios que «te contratan» | lista curada | i=322, i=13 | No |
| C14 | Libro *Designing Machine Learning Systems* (Chip Huyen) | libro | i=292 | No |
| C15 | Vídeo «DevOps y SRE» | vídeo formativo | i=161 | No |
| C16 | Vídeo «14 aplicaciones Docker para tu servidor» | vídeo tutorial | i=323 | No |
| C17 | Curso completo de Python | curso en vídeo | i=324 | No |

---

## Fichas

### C01 — Curso de Stanford para crear modelos propios
- **Plataforma**: Stanford (el guardado es un TikTok de @midudev) · **Guardado**: i=314
- **URL del guardado**: https://www.tiktok.com/@midudev/video/7704417191021645078
- **Qué aporta**: curso completo para entrenar modelos propios, con tokenización, datos, inferencia y
  post-entrenamiento; la captura destaca 18 vídeos, en español, con Python y PyTorch.
- **Idioma**: español (según la captura) · **Coste**: gratis (según la captura)
- **Licencia/uso**: **no verificado**. No se ha leído la licencia del curso ni sus condiciones; no se
  copia contenido. La URL real del curso no consta en la captura.
- **Nota**: si entra, es la alternativa «de universidad» a MIT OCW en el tramo AI.

### C02 — Curso en vídeo de ISL (ISLP, Stanford)
- **Plataforma**: Stanford / YouTube (guardado de Instagram) · **Guardado**: i=16
- **URL del guardado**: https://www.instagram.com/reel/DfVhvwUPTTN/
- **Qué aporta**: curso en vídeo basado en *An Introduction to Statistical Learning*, con la versión en
  Python (ISLP); la captura lo pone como primer recurso para aprender estadística y ML.
- **Idioma**: inglés (según la captura) · **Coste**: gratis (según la captura)
- **Licencia/uso**: **no verificado**; el libro sí está en `FUENTES.md` con «sin licencia explícita», el
  curso de vídeo no consta en el catálogo.
- **Nota**: se relaciona con el libro ISLR ya catalogado, pero es otro recurso y puede ir como fuente
  del tramo DS.

### C03 — Hugging Face Learn (LLM y agentes)
- **Plataforma**: Hugging Face (guardado de TikTok) · **Guardado**: i=103
- **URL del guardado**: https://www.tiktok.com/@bashifuirkashi/video/7662472059456359694
- **Qué aporta**: los cursos abiertos del Hub: curso de LLM y curso de agentes; la captura los usa como
  ruta de «software engineer a AI engineer».
- **Idioma**: inglés · **Coste**: gratis (según la captura)
- **Licencia/uso**: **no verificado**. Hugging Face está en `FUENTES.md` por Datasets y Papers, pero sus
  **cursos** no están catalogados: hay que leer sus términos antes de darlos de alta.
- **Nota**: la otra pata del guardado (DeepLearning.AI) ya está en `FUENTES.md`.

### C04 — AWS microcredenciales y ruta de aprendizaje
- **Plataforma**: AWS (guardados de TikTok) · **Guardados**: i=156, i=168, i=206
- **URL de los guardados**: https://www.tiktok.com/@wjpearce_/video/7676535775369907478 ·
  https://www.tiktok.com/@midudev/video/7680600085868154134 ·
  https://www.tiktok.com/@wjpearce_/video/7686443102726262038
- **Qué aporta**: microcredenciales prácticas gratuitas (serverless, agentic AI, MLOps, seguridad…) con
  entorno real de AWS, y una ruta de aprendizaje gratuita de cloud.
- **Idioma**: español (las microcredenciales) e inglés (los vídeos que las presentan), según la captura
  · **Coste**: gratis (según la captura)
- **Licencia/uso**: **no verificado**. AWS no está en `FUENTES.md`; hay que leer sus términos de
  formación y el uso de las cuentas de laboratorio.
- **Nota**: es la mejor candidata del bloque de cloud para el tramo DE.

### C05 — Certificaciones de Databricks y Snowflake
- **Plataforma**: Databricks / Snowflake (guardado de TikTok) · **Guardado**: i=170
- **URL del guardado**: https://www.tiktok.com/@selectdata/video/7680760773181787399
- **Qué aporta**: las certificaciones de datos más pedidas en ofertas, según la captura: Databricks y
  Snowflake.
- **Idioma**: no consta · **Coste**: no consta (las certificaciones suelen ser de pago; no se afirma)
- **Licencia/uso**: **no verificado**; ni la captura ni el catálogo dan precios ni condiciones.
- **Nota**: antes de darla de alta hay que comprobar precio y si el material de preparación es libre.

### C06 — Claude Certification Guide
- **Plataforma**: web de terceros (guardado de TikTok) · **Guardado**: i=193
- **URL del guardado**: https://www.tiktok.com/@alex.indev/video/7684323925307723030
- **Qué aporta**: guía gratuita de preparación para la certificación de Claude: módulos, preguntas y
  examen de simulación, según la captura.
- **Idioma**: no consta · **Coste**: gratis (según la captura)
- **Licencia/uso**: **no verificado**; es material de terceros, no una certificación oficial.
- **Nota**: se enlazaría como guía, no como curso oficial; hay que comprobar quién lo publica.

### C07 — Siete certificaciones de IA (cinco gratis)
- **Plataforma**: varias (guardado de TikTok) · **Guardado**: i=131
- **URL del guardado**: https://www.tiktok.com/@saul_vicentem/video/7670568306167909634
- **Qué aporta**: lista contrastada de siete certificaciones de IA, cinco gratuitas de verdad y dos que
  no lo son; el valor es la advertencia sobre qué cuesta el **certificado**, no el curso.
- **Idioma**: no consta · **Coste**: mixto, según la captura (5 gratis, 2 de pago)
- **Licencia/uso**: **no verificado**; las condiciones de cada certificación no se han leído.
- **Nota**: como fuente es una **guía de decisión**, no un curso; encaja en `fuentes/` como artículo.

### C08 — Mapa de certificaciones Linux/K8s/DevOps
- **Plataforma**: web de terceros (guardado de TikTok) · **Guardado**: i=110
- **URL del guardado**: https://www.tiktok.com/@jmartinez.sh/video/7664642408142916885
- **Qué aporta**: página con el orden recomendado de certificaciones de Linux, Kubernetes y DevOps, con
  temario oficial y rutas.
- **Idioma**: español · **Coste**: gratis (según la captura)
- **Licencia/uso**: **no verificado**; la captura no da el nombre ni la URL de la página.
- **Nota**: sin URL no se puede ni comprobar el enlace; queda como candidata de segundo nivel.

### C09 — Repositorio «Todo lo que un programador debería saber»
- **Plataforma**: GitHub (guardado de TikTok) · **Guardado**: i=58
- **URL del guardado**: https://www.tiktok.com/@mouredev/video/7642778096621325590
- **Qué aporta**: repositorio curado con una colección grande de conocimientos técnicos y recursos por
  tema: algoritmos, estructuras, redes, etc.
- **Idioma**: español · **Coste**: gratis (según la captura)
- **Licencia/uso**: **no verificado**; la captura no da el repositorio ni su licencia.
- **Nota**: como fuente es material de consulta general, no un curso con progresión.

### C10 — System Design 101
- **Plataforma**: GitHub (guardado de TikTok) · **Guardado**: i=100
- **URL del guardado**: https://www.tiktok.com/@fork_cast/video/7661687666437655822
- **Qué aporta**: explicación visual de la arquitectura de sistemas grandes (qué pasa cuando un millón
  de usuarios entra a la vez); el repositorio complementa la parte de sistemas distribuidos.
- **Idioma**: inglés · **Coste**: gratis (según la captura)
- **Licencia/uso**: **no verificado**; falta la URL y la licencia del repositorio.

### C11 — Cinco repositorios para aprender Kubernetes
- **Plataforma**: GitHub (guardado de TikTok) · **Guardado**: i=104
- **URL del guardado**: https://www.tiktok.com/@jmartinez.sh/video/7662793599960059157
- **Qué aporta**: cinco repos con proyectos reales para aprender Kubernetes en producción, en vez de
  cursos.
- **Idioma**: español · **Coste**: gratis (según la captura)
- **Licencia/uso**: **no verificado**; cada repo tiene su licencia y la captura no los nombra uno a uno.

### C12 — Guía de entrevistas técnicas
- **Plataforma**: repo/guía (guardado de TikTok) · **Guardado**: i=135
- **URL del guardado**: https://www.tiktok.com/@midudev/video/7671669089886031126
- **Qué aporta**: guía para entrevistas técnicas: patrones de diseño, arquitectura, clean code,
  algoritmos y preguntas típicas por lenguaje.
- **Idioma**: español · **Coste**: gratis (según la captura)
- **Licencia/uso**: **no verificado**; no consta el repositorio.

### C13 — Listas de repositorios que «te contratan»
- **Plataforma**: YouTube + Instagram (dos guardados) · **Guardados**: i=322, i=13
- **URL de los guardados**: https://www.youtube.com/watch?v=d0scFBpBpB4 ·
  https://www.instagram.com/reel/DfU0kNxoLR0/
- **Qué aporta**: listas de repositorios de 2026 para aprender y para portafolio; inspiración de qué
  estudiar y qué enseñar.
- **Idioma**: inglés (los dos guardados) · **Coste**: gratis (según la captura)
- **Licencia/uso**: **no verificado**; son listas de terceros, no un curso.
- **Nota**: baja prioridad: es una recomendación, no una fuente con progresión.

### C14 — Libro *Designing Machine Learning Systems* (Chip Huyen)
- **Plataforma**: libro (guardado de TikTok) · **Guardado**: i=292
- **URL del guardado**: https://www.tiktok.com/@biblioklept_ar/video/7702127805315829014
- **Qué aporta**: el manual de referencia de MLOps: ciclo de vida, datos, despliegue y monitorización de
  sistemas de ML.
- **Idioma**: inglés · **Coste**: de pago (libro; precio no consta)
- **Licencia/uso**: **no verificado**; al ser libro comercial se enlaza, no se resume su contenido.
- **Nota**: cubre el hueco de MLOps del tramo DE/AI; hoy no hay libro de sistemas en `FUENTES.md`.

### C15 — Vídeo «DevOps y SRE»
- **Plataforma**: YouTube (guardado de TikTok; el enlace completo está en la descripción) · **Guardado**: i=161
- **URL del guardado**: https://www.tiktok.com/@daveops/video/7677716468661865736
- **Qué aporta**: vídeo formativo sobre DevOps y SRE con automatización; la descripción enlaza
  `https://youtu.be/NFOZRH-Dr2s`.
- **Idioma**: español · **Coste**: gratis (según la captura)
- **Licencia/uso**: **no verificado** (términos de YouTube, como cualquier vídeo; no se copia).
- **Nota**: para dar de alta el vídeo haría falta su URL canónica y comprobar licencia de reproducción.

### C16 — Vídeo «14 aplicaciones Docker para tu servidor»
- **Plataforma**: YouTube (guardado de YouTube) · **Guardado**: i=323
- **URL del guardado**: https://www.youtube.com/watch?v=lRtugzugiCk
- **Qué aporta**: tutorial de servicios autoalojados que alimenta el proyecto **P66** (homelab con
  Docker); sirve como catálogo de piezas, no como curso.
- **Idioma**: español · **Coste**: gratis (según la captura)
- **Licencia/uso**: **no verificado**; se enlaza el vídeo, no se copian comandos ni capturas.
- **Nota**: el proyecto P66 ya usa este material como pieza; como fuente sería de apoyo, no principal.

### C17 — Curso completo de Python
- **Plataforma**: YouTube (guardado de YouTube) · **Guardado**: i=324
- **URL del guardado**: https://www.youtube.com/watch?v=sxTmJE4k0ho
- **Qué aporta**: curso completo de Python para principiantes, en vídeo; cubre el tramo F (fundamentos).
- **Idioma**: inglés · **Coste**: gratis (según la captura)
- **Licencia/uso**: **no verificado**; canal y licencia de reproducción sin comprobar.
- **Nota**: el tramo F ya tiene MIT OCW, freeCodeCamp y Docs de Python; esta sería cuarta opción y no
  debería entrar por la regla de «un principal y dos alternativas».

---

## Lo que ya está en `FUENTES.md` y no se repite

| Guardado | Qué es | Dónde está ya |
|---|---|---|
| i=14 | Roadmap de 6 certificaciones con Coursera Plus | Coursera ya es fuente del catálogo (mixto, avisado) |
| i=16 (parte) | *An Introduction to Statistical Learning* | ISLR ya está como libro del tramo DS |
| i=103 (parte) | Especializaciones de DeepLearning.AI | DeepLearning.AI ya está como fuente del tramo AI |
| Cualquier canal de YouTube genérico | StatQuest, Alex The Analyst, 3Blue1Brown, DataTalksClub | La fila «YouTube — canales técnicos» ya los recoge |

## Descartadas como fuente (7)

| Guardado | Por qué no es fuente |
|---|---|
| i=17 | «Roadmap de 8 semanas de AI engineer»: un plan genérico de un creador, sin recurso identificable |
| i=87 | «Día 1 de CI/CD»: una serie de TikTok; no hay un recurso con URL y licencia |
| i=105 | «Perfil profesional de GitHub»: un consejo, no un curso ni una guía |
| i=150 | «Un día en la vida de un AI engineer»: divulgación, no formación |
| i=244 | Caso de un hackathon: una anécdota de proceso, no material de estudio |
| i=301 | «3 vídeos de ML para ver»: una recomendación de vídeos, sin curso detrás |
| i=315 | «15 formas de usar IA»: lista de usos, sin progresión ni material |

## La puerta de enlaces no aplica (todavía)

Estas fichas enlazan **el guardado** (TikTok, Instagram, YouTube), no la URL canónica del recurso, y la
mitad no la tienen. La puerta [`tools/comprobar-enlaces.ps1`](../tools/comprobar-enlaces.ps1) y
`npm run check:links` comprueban los enlaces del **catálogo** (`fuentes/FUENTES.md`,
`fuentes/POR-TRAMO.md`, `investigacion/INVESTIGACION.md`); este fichero no entra en esa pasada y no debe
entrar hasta que cada candidata tenga su URL oficial. Cuando se den de alta, sí pasarán por la puerta.

## Qué falta para darlas de alta

1. **Encontrar la URL oficial** de cada candidata (la captura casi nunca la trae) y comprobar que
   responde: es el primer campo de la plantilla.
2. **Leer la licencia y las condiciones de uso** en su propia página o en el `LICENSE` del repositorio;
   sin eso, la ficha se queda en «no verificado» y no entra. No se copia texto, figura ni temario: solo
   se enlaza y se resume con palabras propias.
3. **Leer el coste real** (gratis, gratis con cuenta, mixto avisado o de pago) y decirlo antes de
   recomendar; las capturas prometen «gratis» y no siempre es así.
4. **Asignar tramo y clase de licencia** (F, DE, DS, AI, T; solo enlace, por ítem o reutilizable con
   atribución) y decidir si es principal o alternativa: hoy los tramos están cubiertos y no se debe
   romper la regla de un principal y dos alternativas.
5. **Pasar por [`PLANTILLA-RESUMEN.md`](PLANTILLA-RESUMEN.md)** con sus campos y su puerta, y añadir la
   fila a `FUENTES.md` con fecha de comprobación. Mientras no se haga, esto es una **lista de candidatas**,
   no catálogo.

_Estado: 17 candidatas, 0 dadas de alta. Fecha de la lista: 2026-11-06._
