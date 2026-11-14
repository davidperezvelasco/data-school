# Revisión de la academia por CLI: Codex y Claude (2026-11-14)

Tercera ronda. Se les pasó **el mismo estado** del portal y las mismas preguntas: cinco cosas que
faltan para que parezca una academia de verdad, con criterio medible, y dos que sobran. Respuestas
verbatim, cada una con su fuente.

## A · Codex CLI

**Fuente:** `codex exec --sandbox read-only` (codex-cli **0.165.0**, modelo **gpt-6.1-sol**),
2026-11-14, en `F:\\Proyectos\\ProyectoServidor\\aprender`. Sin herramientas.

````text
Con lo que describes, el portal ya tiene estructura y navegación. Para que se perciba como una academia, priorizaría estas cinco mejoras. Son propuestas basadas en tu descripción, sin revisar la web.

1. **Un itinerario que responda «qué estudio y en qué orden».**  
   **Qué se toca:** portada, páginas de nivel y destino de «Empezar»: requisitos, resultados esperados, módulos ordenados y duración estimada.  
   **Criterio medible:** a **390 px**, llegar desde portada a la primera lección en un máximo de dos pulsaciones, viendo antes requisitos y objetivo; a **1280 px**, consultar el orden de módulos y la acción de inicio en una misma vista, sin desplegar tema por tema.  
   **Riesgo:** convertir el catálogo en un recorrido demasiado rígido. Mantener acceso directo a los temas.

2. **Una estructura docente reconocible en cada lección.**  
   **Qué se toca:** plantilla y contenido: objetivo concreto, explicación, ejemplo resuelto, práctica y cierre con siguiente paso.  
   **Criterio medible:** a **390 px**, leer y realizar una lección completa sin desplazamiento horizontal de la página; a **1280 px**, texto de 60–80 caracteres por línea y ejemplo claramente asociado a su explicación. En ambos tamaños, cada lección del itinerario inicial debe incluir una práctica y su solución explicada.  
   **Riesgo:** aplicar la plantilla superficialmente a cientos de temas. Completar primero un módulo que sirva como referencia.

3. **Evaluación que permita demostrar lo aprendido.**  
   **Qué se toca:** ejercicios por módulo y un proyecto final por nivel, con criterios de corrección y feedback. Puede funcionar en una web estática.  
   **Criterio medible:** a **390 px**, responder, revisar y reintentar sin depender de hover; a **1280 px**, consultar enunciado y feedback sin perder la respuesta. En ambos, todos los objetivos del módulo deben tener al menos una comprobación y cada error debe explicar cómo corregirlo.  
   **Riesgo:** confundir aciertos en preguntas sencillas con dominio real. Incluir tareas prácticas y evitar promesas de acreditación.

4. **Continuidad entre sesiones.**  
   **Qué se toca:** conectar «Tu cuaderno» con progreso local, última lección, pendientes y «Continuar»; añadir exportación e importación.  
   **Criterio medible:** a **390 y 1280 px**, tras cerrar y abrir el navegador, retomar la última lección en una acción; exportar e importar debe conservar el 100 % de notas y progreso de una sesión de prueba. Explicar junto al guardado que los datos pertenecen a ese navegador.  
   **Riesgo:** pérdida de datos al borrar almacenamiento o cambiar de dispositivo; el respaldo debe ser fácil de descubrir.

5. **Confianza académica visible.**  
   **Qué se toca:** presentación de la academia y fichas de curso: responsable editorial, fuentes, fecha de revisión del contenido y alcance de cada nivel.  
   **Criterio medible:** a **390 y 1280 px**, localizar desde cualquier lección sus fuentes y revisión en un máximo de dos acciones; todas las fichas de nivel deben declarar requisitos y capacidades que se practicarán.  
   **Riesgo:** fechas automáticas o atribuciones vagas que aparenten una revisión inexistente.

Dos cosas que hoy pueden estorbar:

- **Los recuentos de temas como reclamo principal.** 81/183/155 comunican volumen, pero ayudan poco a decidir. Daría prioridad a «qué aprenderás» y dejaría las cifras como información secundaria.
- **El inglés entre paréntesis en todos los títulos.** Alarga especialmente la navegación móvil. Lo conservaría cuando facilite reconocer vocabulario técnico, con menor peso visual y evitando repetirlo en cada enlace.

| Before | After | Why |
|---|---|---|
| Niveles con temas y «Empezar» | Itinerarios con requisitos y metas | Permite elegir y avanzar con intención |
| Temas consultables | Lecciones con práctica y cierre | Convierte lectura en aprendizaje |
| Consumo de contenido | Evaluación con feedback | Aporta evidencia de comprensión |
| Cuaderno local | Progreso, reanudación y respaldo | Da continuidad al estudio |
| Identidad y fecha en el pie | Responsabilidad editorial y revisión por contenido | Construye confianza verificable |
````

## B · Claude Code CLI

**Fuente:** `claude -p "<estado y preguntas>" --output-format text` (Claude Code **2.1.302**),
2026-11-14. Esta pasada **leyó el código** y encontró un fallo de producto real.

````text
No he modificado nada. Revisé `sitio/app.js` y `generar.mjs`. La revisión sale de leer el código, no de abrir el portal en 390 y 1280 px.

## Lo que más pesa: el enlace "Temario" no lleva al temario

- **El menú.** "Temario" en la cabecera (`generar.mjs:1298`) va a `#/temario`. Esa ruta abre la misma vista que `#/aprender` (`sitio/app.js:7606`), que es el "Índice de aprendizaje": una lista de los **63 paquetes ZIP**, no de los temas.
- **Las tarjetas de nivel.** "81 temas · Empezar →" (`app.js:3509`) acaba en esa misma lista de paquetes, bajada hasta la sección "Básico". La promesa de la tarjeta no se cumple.
- **El temario de verdad** está en `#/plan`, con otro nombre: "Plan de estudio".

## 5 cosas que faltan, de más a menos impacto

**1. Una página por nivel que liste sus temas.**
- **Qué se toca:** `rutaActual` (`app.js:7606`), una vista nueva de nivel (`#/aprender` se queda para los paquetes), el bucle que mueve la página durante 1,5 s (`app.js:11081-11093`) y el enlace de la cabecera (`generar.mjs:1298`).
- **Criterio a 390 y 1280:** al pulsar "Básico", el título dice "Básico" y la página tiene exactamente tantos enlaces a temas como dice la tarjeta (81). El primer tema se abre con un clic. A 390, ese botón se ve sin desplazar.
- **Riesgo:** hay pruebas y enlaces que dan por hecho que `#/temario` muestra paquetes (como la reciente `8fd465e`). Además, ese bucle de 1,5 s pelea con quien desplaza la página a mano, y hay que quitarlo.

**2. Que cada lección diga dónde está y cuánto dura.**
- **Situación actual:** la ficha solo muestra "Nivel: básico". Las migas dicen "Fase N", que es otra forma de clasificar que la portada no usa (`app.js:5474-5478`). "Siguiente" sigue el orden de todo el catálogo, así que puede saltar de nivel sin avisar.
- **Qué se toca:** la cabecera de `vistas.concepto`, `minutosDeFicha` y el orden de `orden`, que pasaría a ir dentro de cada nivel.
- **Criterio:** al principio de la ficha se lee "Básico · módulo X · lección 12 de 81 · 8 min". A 390 entra en los primeros 600 px. A 1280, en la cabecera, sin abrir "Detalles". "Siguiente" no cambia de nivel sin decirlo.
- **Riesgo:** algunas fichas pueden no tener los minutos estimados, y hay que decidir si una fase equivale a un módulo.

**3. Ver lo que llevas hecho de cada nivel y cada módulo.**
- **Situación actual:** "Continúa donde lo dejaste" está bien, pero no dice cuánto llevas.
- **Qué se toca:** las tarjetas de la portada (`app.js:3509-3511`), la página de nivel del punto 1 y `resumenProgreso`.
- **Criterio:** con progreso guardado, la tarjeta dice "14 de 81 hechas" y la cifra coincide con "Mi progreso". Sin progreso, no aparece nada. A 390 cabe en una línea; a 1280 no cambia la altura de la tarjeta.
- **Riesgo:** ahora hay tres estados (marcar como visto, "✓ Leída" automático y "Dominado"). Hay que elegir cuál cuenta como "hecha", o las dos cifras no van a cuadrar.

**4. Las mismas cifras y los mismos nombres en todo el portal.**
- **Cifras escritas a mano:** "459 fichas" en `vistas.quien` y en el CV (`app.js:9637`, `9707`), y "63 paquetes" en el portfolio (`9675-9677`). En cambio, 81 + 183 + 155 = 419.
- **Varios nombres para lo mismo:** Temario, Plan de estudio e Índice de aprendizaje. Para tu zona, "Tu cuaderno", "Mi progreso" y "Progreso".
- **Criterio:** ninguna vista tiene cifras escritas a mano (se comprueba con grep). Cada cosa tiene un solo nombre en la cabecera, el pie, las migas y la barra móvil, a 390 y a 1280.
- **Riesgo:** bajo. Lo más probable es que fallen pruebas que comparan textos literales.

**5. Enseñar una lección real en la portada y decir qué consigues en cada nivel.**
- **Situación actual:** la portada es solo tarjetas y enlaces. Nunca enseña el producto en sí: código ejecutado con su salida.
- **Qué falta:** un trozo real de una ficha y, por cada nivel, "al terminar sabrás…" y su proyecto final.
- **Qué se toca:** `vistas.inicio` y el contenido de los niveles en `contenido/`.
- **Criterio:** a 390, el trozo de código con su salida se ve en las dos primeras pantallas (unos 1.690 px). A 1280, en el primer desplazamiento. El LCP no empeora frente a la medición de `457f19c`.
- **Riesgo:** que la portada pese más y que suene a texto de marketing. Tiene que ser un trozo copiado de una ficha que exista, sin testimonios ni cifras inventadas.

## 2 cosas que sobran

**A. Hay demasiadas entradas que hacen lo mismo.**
- La portada tiene cuatro bloques de tarjetas ("Por dónde entrar", "Cómo funciona", "¿Es para ti?" y "Últimos paquetes") con unos 14 enlaces de acción. "Ver los proyectos" sale tres veces.
- Fuera de la portada hay además Rutas, Mapa, Orientación, Diagnóstico y Plan.
- **Propuesta:** quitar "¿Es para ti?" o fundirlo con los niveles, y sacar los botones de "Descargar ZIP" de la portada.
- **Riesgo:** quien llega por Orientación pierde ese acceso directo. Puede quedarse como un enlace dentro de "Básico".

**B. La parte de búsqueda de empleo, metida dentro de la academia.**
- "Quién está detrás" incluye CV, "Busco prácticas de Business Analyst" y un portfolio que dice "el tema oscuro sigue en obras". Además, se enlaza desde el pie de todas las páginas.
- Con eso parece un portfolio personal, no una academia.
- **Propuesta:** dejar un "Sobre el autor" sobrio, de un párrafo, y llevar el CV y el portfolio a otro sitio o a una ruta sin enlace en el pie.
- **Riesgo:** perder visibilidad ante quien selecciona personal. Se compensa con un enlace directo al CV.

## Before | After | Why

| Before | After | Why |
|---|---|---|
| "Temario" y "81 temas · Empezar" llevan a la lista de 63 paquetes ZIP | Una página por nivel con sus 81, 183 o 155 temas y un botón a la primera lección | La tarjeta promete una cosa y abre otra; es lo primero que pulsa quien llega nuevo |
| La ficha solo dice "Nivel: básico"; las migas, "Fase N"; "Siguiente" puede cambiar de nivel | "Básico · módulo X · lección 12 de 81 · 8 min" arriba del todo, y "Siguiente" dentro del nivel | Una academia te dice dónde estás y cuánto te falta |
| El progreso solo existe en "Mi progreso"; hay tres estados distintos | "14 de 81 hechas" en cada nivel y cada módulo, con un solo criterio de "hecha" | Ver que avanzas es lo que hace volver |
| 459 escrito a mano frente a 419 calculado; tres nombres para el temario y dos para tu zona | Todas las cifras calculadas y un solo nombre para cada cosa | Que no cuadren las cifras resta credibilidad |
| La portada solo tiene tarjetas y enlaces | Una lección real con su código y su salida, y "al terminar sabrás…" en cada nivel | Lo que distingue al portal es el código ejecutado, y la portada no lo enseña |
| Cuatro bloques de tarjetas, "Ver los proyectos" tres veces y botones de ZIP en la portada | Niveles, cómo funciona y continuar | Tanta entrada hace dudar por dónde empezar |
| CV, búsqueda de prácticas y avisos de "en obras" enlazados desde el pie | Un "Sobre el autor" de un párrafo, con el CV aparte | Con eso parece un portfolio personal, no una academia |
````

## C · Qué se hizo con esto (síntesis)

| Hallazgo | Quién | Estado |
|---|---|---|
| «Temario» y las tarjetas de nivel abrían el **índice de 63 paquetes ZIP**, no los temas | Claude | **Corregido** en `410fc90`: vista propia con los **459** temas por nivel y fase (81 / 183 / 195) |
| «Avanzado» prometía 155 y su sección tiene 195 (incluye experto) | Claude (implícito) + prueba | **Corregido**: la tarjeta cuenta 195 y la prueba lo comprueba contra el catálogo |
| Un itinerario que responda «qué estudio y en qué orden» | Codex | Pendiente: los niveles ya listan, falta el orden dentro |
| Estructura docente por lección (objetivo, ejemplo, práctica, cierre) | Codex | Pendiente: es trabajo de contenido, 459 fichas |
| Evaluación con feedback por módulo | Codex | Parcial: hay pruebas por ficha y rúbrica; falta por módulo |
| Continuidad entre sesiones (reanudar, exportar, importar) | Codex | **Hecho** en buena parte: «Continúa donde lo dejaste» y «Guardar una copia» |
| Confianza académica visible (autoría, fuentes, fecha) | Codex | **Hecho**: pie con identidad y fecha de git |
| Sobra: los recuentos como reclamo principal | Codex | **Aceptado como criterio**: las tarjetas dicen cuántos temas hay, pero el texto explica qué se aprende |
| Sobra: el inglés entre paréntesis en todos los títulos | Codex | **En contra, de momento**: la glosa es la regla de la especificación; se revisará si alarga la navegación |
