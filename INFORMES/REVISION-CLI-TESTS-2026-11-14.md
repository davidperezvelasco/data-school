# Práctica con tests para TAI: revisiones de Codex y Claude (2026-11-14)

Encargo: preparación de oposiciones de **técnico auxiliar de informático**, con la práctica con tests
como pieza principal. Se les pasó el mismo encargo: banco de preguntas, corrección, repetición
espaciada y seguimiento de fallos, todo en estático y sin backend. Respuestas verbatim, con fuente.

## A · Codex CLI

**Fuente:** `codex exec --sandbox read-only` (codex-cli **0.165.0**, modelo **gpt-6.1-sol**),
2026-11-14. Sin herramientas.

````text
La práctica debe ayudar a **resolver preguntas nuevas**, no solo a reconocer las ya vistas. Propongo seis decisiones para una web estática, con corrección en el navegador y progreso guardado en el dispositivo. Los tamaños y umbrales siguientes son criterios de aceptación del diseño, pendientes de comprobar.

1. **Publicar un banco inicial de 600 preguntas revisadas, con cobertura explícita.**

   Distribución: **180 de conceptos, 300 de aplicación con respuesta única, 60 de selección múltiple y 60 ejercicios breves con rúbrica**. Los casos prácticos incluirían interpretar código, consultas, comandos, incidencias y decisiones técnicas. La selección múltiple sería entrenamiento; los simulacros usarían únicamente formatos compatibles con la convocatoria elegida.

   Taxonomía: convocatoria y versión del temario → bloque → tema → objetivo de aprendizaje. Etiquetas adicionales: tecnología, dificultad estimada y error conceptual trabajado.

   Cada pregunta necesita identificador estable, versión, enunciado, opciones, solución razonada, explicación de los distractores, fuente y fecha de revisión. Las variantes comparten una familia y no cuentan como preguntas independientes para medir dominio.

   **Criterio medible:** cubrir inicialmente 40 objetivos con al menos 15 preguntas distintas por objetivo, incluyendo seis de aplicación. Mostrar qué partes del temario quedan pendientes; 600 preguntas no equivalen por sí solas a cobertura completa.

   **A 390 px:** filtros en un panel desplegable; enunciados y opciones sin desplazamiento horizontal. **A 1280 px:** filtros laterales y columna de lectura de hasta 760 px.

   **Se arriesga:** retrasar el lanzamiento por revisión editorial. Es preferible reducir la cobertura declarada antes que rellenar el banco con variantes superficiales.

2. **Separar entrenamiento, repaso y simulacro.**

   El acceso principal sería **«Practicar 10 preguntas»**, sin configuración obligatoria. La sesión combinaría seis repasos pendientes y cuatro preguntas nuevas; cuando falte un grupo, se completaría con el otro. Habría elección opcional de tema y sesiones de cinco o veinte preguntas.

   En entrenamiento, se corrige después de confirmar cada respuesta. En simulacro, al entregar el conjunto. Tiempo, número de opciones y penalización serían parámetros versionados de la convocatoria, visibles antes de comenzar.

   **Criterio medible:** iniciar una sesión en dos acciones como máximo; conservar la sesión al recargar; no repetir una familia dentro de las diez preguntas iniciales.

   **A 390 px:** una pregunta por pantalla, opciones completas y botones de al menos 44 × 44 px. **A 1280 px:** la misma secuencia, con navegación lateral entre preguntas; nunca dos preguntas compitiendo por atención.

   **Se arriesga:** que las sesiones cortas preparen poco para sostener un examen largo. El simulacro completo debe tener entrada propia y mostrar cuándo se hizo el último.

3. **Corregir automáticamente lo verificable y distinguir la autoevaluación.**

   Las **540 preguntas cerradas** tendrían corrección automática mediante claves y reglas versionadas. Los 60 ejercicios abiertos usarían rúbricas de tres a cinco comprobaciones observables: por ejemplo, resultado obtenido, pasos necesarios y explicación del fallo.

   Antes de revelar la solución se exige confirmar respuesta y confianza —baja, media o alta—. Consultar una pista marca el intento como asistido. Tras revelar, una modificación cuenta como práctica adicional: **el primer intento sigue siendo el que alimenta la precisión**.

   En autoevaluación, el usuario entrega primero su respuesta y después contrasta cada punto con la rúbrica. El resultado aparece como «autoevaluado», separado de los aciertos comprobados. La aplicación puede dificultar el autoengaño accidental; no puede impedir que alguien manipule sus datos locales.

   **Criterio medible:** el 100 % de las preguntas publicadas tiene explicación; ningún intento asistido o autoevaluado incrementa la precisión automática.

   **A 390 px:** solución debajo de la respuesta y foco trasladado al resultado. **A 1280 px:** respuesta y explicación comparables en dos columnas, conservando el orden de lectura.

   **Se arriesga:** añadir fricción al pedir confianza. Una sola selección por pregunta permite medirla sin convertirla en otro formulario.

4. **Usar Leitner con intervalos explícitos y almacenamiento local.**

   Encaja un sistema sencillo y auditable con intervalos de **1, 3, 7, 14, 30 y 60 días**. No necesita servidor ni un modelo que estime una precisión inexistente.

   - Primera respuesta correcta: revisión al día siguiente.
   - Acierto posterior, sin ayuda y con confianza alta: avanzar un nivel.
   - Acierto con dudas: retroceder un nivel y revisar como máximo en tres días.
   - Fallo: volver al intervalo de un día y repetir en la sesión tras cinco preguntas intermedias.
   - Intento asistido: no avanzar. Ejercicio autoevaluado: intervalo máximo de siete días.

   La repetición inmediata sirve para aprender; no demuestra retención. Un acierto de ese mismo día no permite volver a subir de nivel. Los vencimientos atrasados se reparten según el límite diario elegido, sin convertirlos en una sesión obligatoria interminable.

   **Criterio medible:** cada tarjeta muestra por qué vuelve y su próxima fecha; cambiar la fecha del dispositivo o detectar fechas incoherentes genera un aviso, sin borrar historial.

   **A 390 px:** resumen «pendientes hoy / próximos siete días». **A 1280 px:** añadir distribución semanal y desglose por tema.

   **Se arriesga:** intervalos menos personalizados y dependencia del reloj del dispositivo. La simplicidad facilita explicar y verificar el comportamiento.

5. **Mostrar fallos accionables, con denominadores y evidencia de recuperación.**

   El panel priorizaría estas métricas:

   | Métrica | Qué informa |
   |---|---|
   | Precisión inicial | Aciertos automáticos sin ayuda / primeros intentos válidos |
   | Retención | Aciertos / repasos realizados al menos siete días después |
   | Fallos con confianza alta | Errores que el usuario creía dominar |
   | Reincidencia | Objetivos fallados en dos o más sesiones |
   | Cobertura | Objetivos practicados / objetivos publicados y previstos |

   Cada fallo mostraría respuesta elegida, razonamiento correcto, sesiones en que reapareció y un botón **«Practicar este objetivo»**. El usuario podría indicar su causa: desconocimiento, confusión, lectura o procedimiento; esa clasificación sería declarada, no diagnosticada automáticamente.

   Un objetivo solo figuraría como **«dominio demostrado»** tras acertar tres preguntas distintas, una de aplicación y una en repaso separado al menos siete días. Con menos de diez intentos por tema, se mostrarían cantidades y «evidencia insuficiente», sin rankings.

   **A 390 px:** tres prioridades accionables y detalle desplegable. **A 1280 px:** matriz por objetivos y evolución temporal, sin depender exclusivamente del color.

   **Se arriesga:** que los umbrales parezcan una certificación. Deben presentarse como reglas internas de seguimiento.

6. **Hacer que el progreso local sea recuperable y comprensible.**

   Guardar intentos, calendario y preferencias en **IndexedDB**. Los recursos estáticos permitirían continuar sin conexión después de descargarlos. Cada intento conservaría la versión de la pregunta: si cambia su solución, los resultados anteriores quedarían identificados y se solicitaría una nueva revisión.

   Incluir exportación e importación de un archivo de progreso, con vista previa antes de reemplazar datos. Mostrar claramente **«Guardado en este navegador»** y la fecha del último respaldo. Sin backend no existe sincronización automática entre dispositivos.

   **Criterio medible:** recargar o cerrar el navegador no pierde un intento confirmado; exportar e importar reproduce los mismos totales y vencimientos; un fallo de guardado se comunica antes de continuar acumulando respuestas.

   **A 390 px:** estado de guardado breve y respaldo accesible desde el panel. **A 1280 px:** estado y último respaldo visibles junto al resumen. En ambos tamaños: navegación completa por teclado, foco visible y funcionamiento con zoom al 200 %.

   **Se arriesga:** perder datos al borrar el almacenamiento del navegador. El respaldo reduce ese riesgo, pero exige una acción del usuario.

La comparación toma como *Before* un patrón básico de tests, no una auditoría de la web actual.

| Before | After | Why |
|---|---|---|
| Preguntas agrupadas solo por tema | Banco versionado por objetivos y familias | Permite medir cobertura y detectar duplicados |
| Test configurable desde cero | Sesiones breves y simulacro separado | Facilita practicar y entrenar resistencia |
| Resultado editable tras ver la solución | Primer intento conservado y ayudas identificadas | Evita inflar el rendimiento accidentalmente |
| Repetición aleatoria | Leitner con fechas y reglas visibles | Prioriza repaso con poca complejidad técnica |
| Porcentaje global de aciertos | Retención, reincidencia y fallos seguros | Convierte los errores en próximas acciones |
| Progreso local sin respaldo | Guardado verificable, exportación e importación | Permite recuperar el trabajo sin backend |
````

## B · Claude Code CLI

**Fuente:** `claude -p "<encargo>" --output-format text` (Claude Code **2.1.302**), 2026-11-14.
Leyó el código actual (quiz, SRS, intentos) antes de responder.

````text
# Preparación de oposiciones TAI en Data School: diseño de la práctica con tests

He leído `sitio/app.js`, `sitio/correccion.js` y un bloque `:::quiz` real. No he modificado nada. Antes de diseñar, esto es lo que ya existe y lo que choca con una oposición.

## 0. Lo que ya existe

| Pieza | Dónde | Qué hace hoy | Problema para la oposición |
|---|---|---|---|
| Pregunta | `:::quiz` en `contenido/fXX/*.md` | `p` / `o` / `a` / `e`, normalmente 3 opciones | El examen tiene 4 opciones; no hay tema, norma ni origen |
| Identidad | `clavesDeConcepto` (`sitio/app.js:3101`) | La clave es `id#n`, según la posición dentro de la ficha | Si se inserta o reordena una pregunta, su historial pasa a otra |
| Corrección | `sitio/correccion.js`; cierre en `sitio/app.js:6967` | Tipos `opcion`, `numerica` y `breve`; compara `elegida === q.a` por índice | Si se barajan las opciones, la comparación por índice falla |
| Repaso espaciado | `intervaloDe` (`sitio/app.js:2327`), `programar` (`:3045`) | SM-2 con la calidad sacada del acierto y la seguridad declarada; un segundo acierto el mismo día no alarga el intervalo; consolidada = 3 días distintos con acierto | Buena base. No sabe la fecha del examen ni detecta preguntas que se fallan una y otra vez |
| Cola | `repasoPendiente` (`:3111`), `topeCola` (`:6840`) | Solo fichas marcadas como vistas; primero vencidas, luego nuevas; tope de 20 | No filtra por bloque o tema ni prioriza por peso en el examen |
| Intentos | `apuntarIntento` (`:2714`), `TOPE_INTENTOS = 5` | Guarda fecha, opción elegida, acierto, seguridad, segundos y ayuda pedida | Bien. Falta distinguir «en blanco», el modo y el tiempo dentro de un simulacro |
| Modos | `MODOS_RESPUESTA` (`:2419`) | Inmediata, diferida e interactiva (con pistas y reintentos), más la matriz de revisión de estilo Moodle | La diferida es casi un simulacro, pero sin cronómetro, sin penalización y sin «en blanco» como decisión |
| Autoevaluación | `estadoConcepto` (`:769`) | Se guarda aparte y no cuenta como evidencia | Principio correcto; hay que mantenerlo |

**Conclusión:** el motor sirve. Lo que falta es un banco con identidad estable, un modo simulacro con penalización y métricas por tema. No hace falta reescribir el repaso espaciado.

---

## 1. Banco de preguntas

**Ubicación:** un banco propio, separado de las fichas, por ejemplo `contenido/oposiciones/tai/bloque-N/tema-NN.md`. Usa una extensión de `:::quiz`, así el generador y `correccion.js` sirven sin cambios de concepto.

**Campos de cada pregunta:**
- `id` estable y permanente, por ejemplo `tai.b1.t05.0042`. Nunca se reutiliza.
- `tipo`: `opcion` (la gran mayoría), `numerica`, `breve`, o `grupo` para un supuesto práctico (enunciado compartido y N preguntas con id propio).
- Opciones con id propio (`o1`…`o4`), y `a` apunta al id de la opción, no a su posición.
- `tema` y `epigrafe`, alineados con el temario literal de la convocatoria.
- `norma` y `revisada`, obligatorios en las preguntas sobre leyes (por ejemplo «Ley 39/2015, art. 30», revisada 2026-10).
- `origen`: `oficial:<convocatoria>:<n>`, `adaptada` o `propia`. Las oficiales se toman de la plantilla **definitiva**, no de la provisional.
- `trampa`: el tipo de distractor (plazo, órgano, sigla parecida, absolutos, norma derogada o versión antigua). Alimenta el diagnóstico de fallos.
- `e`: la explicación, que debe justificar también por qué cada distractor es falso.
- `ficha`: el concepto de la academia relacionado, que es adonde se envía al alumno cuando falla.

**Taxonomía:** convocatoria → bloque → tema → epígrafe, más etiquetas transversales (`plazos`, `cifras`, `siglas`, `artículo-literal`, `cálculo`). El perfil de la convocatoria guarda el número de preguntas, el tiempo, la penalización y el peso de cada bloque. Esos datos se copian de la convocatoria vigente en el BOE y no se escriben a mano en el código. Ojo: el temario de la AGE y los de ayuntamientos o comunidades no coinciden.

**Tipos:** `opcion` con 4 opciones es el que se mide. `numerica` cubre subredes, cambios de base y capacidades. `breve` cubre puertos, comandos y siglas, y solo como práctica, porque no existe en el examen. No se añade verdadero/falso: no aparece en el examen y entrena otra habilidad.

## 2. Corrección automática frente a autoevaluada

- **Todo lo que tiene clave se corrige solo, siempre.** Las preguntas `opcion`, `numerica` y `breve` pasan por `correccion.js`. Nunca se pregunta «¿lo has acertado?».
- **La autoevaluación queda para ejercicios de desarrollo o de recitar un artículo**, y nunca entra en la nota del simulacro ni en el porcentaje por tema. Se muestra con su nombre, igual que hoy.
- **Medidas contra el autoengaño:**
  1. **Compromiso antes de ver la solución.** En autoevaluación, el alumno escribe su respuesta antes de revelar la correcta (mínimo unos 40 caracteres; no vale revelar y luego decidir).
  2. **Lista de comprobación concreta, no un «¿lo sabías?».** Entre 2 y 4 puntos verificables («cita el plazo de 3 meses», «nombra el órgano competente»). La nota es el número de puntos marcados, nunca un sí o un no global.
  3. **Opciones barajadas en cada presentación.** Así se deja de memorizar «la buena es la B».
  4. **Calibración visible.** Se muestra el porcentaje de acierto real según la seguridad declarada. Un fallo marcado como «Seguro del todo» ya vale calidad 0 (`calidadDe`, `:2308`); falta enseñarlo.
  5. **El repaso espaciado usa siempre el último intento.** Es la regla actual (`politicaIntentos`): insistir hasta acertar no alarga el intervalo.
  6. **Sospecha de memorizar la pregunta y no el contenido.** Si una pregunta oficial se acierta en menos de 4 segundos tres veces seguidas, se marca «¿la reconoces o la sabes?» y se propone una pregunta hermana del mismo epígrafe. Es solo un aviso, no un castigo.

## 3. Repaso espaciado viable en local

**Recomendación: mantener el SM-2 actual y adaptarlo.** No conviene migrar a FSRS ni a Leitner.
- FSRS da mejor predicción, pero sin optimizar sus parámetros con datos propios la ventaja es pequeña. Además, cambiaría un motor que ya tiene pruebas (`_comprobar-quiz.mjs`, caso 5). Lo dejaría para una segunda fase, solo si hay datos que demuestren sobrecarga.
- Leitner sería un paso atrás: ignora la facilidad de cada pregunta.

**Cuatro adaptaciones:**
1. **Fecha del examen como tope del intervalo.** El intervalo nunca supera la mitad de los días que faltan, y cada pregunta vista sale al menos una vez en los 14 días anteriores al examen.
2. **Prioridad por peso en el examen.** La cola ordena las vencidas por retraso relativo multiplicado por el peso del bloque. Hoy el orden es solo el del temario.
3. **Preguntas que se fallan sin parar.** Con 4 o más fallos y la última fallada, la pregunta sale de la cola diaria y manda a su ficha y a la explicación. Vuelve a la cola cuando el alumno lo pida.
4. **Reaprendizaje en la misma sesión.** Lo fallado se repite al final de la sesión. Por la regla actual, un acierto el mismo día no alarga el intervalo, así que no infla nada.

**Almacenamiento:** el registro de intentos pasa a IndexedDB; el estado del repaso, compacto, puede seguir en `localStorage`. Se pide `navigator.storage.persist()`, se muestra un medidor de cuota y se recuerda exportar cada semana usando `transferencia.js`, que ya existe. El cálculo de cuota está en los riesgos.

## 4. Seguimiento de fallos

**Métricas** (ventana de 30 días; no se muestra ningún porcentaje con menos de 20 respuestas, se escribe «pocos datos (n = 7)»):

| Métrica | Definición | Para qué sirve |
|---|---|---|
| Nota neta | aciertos − fallos × penalización, sobre el total y en escala de 10 | Es la nota que cuenta en el examen |
| Puntos perdidos por tema | (fallos × (1 + penalización) + blancos) × peso del tema | Ordena qué estudiar primero |
| Rentabilidad de arriesgar | % de acierto cuando la seguridad es «poco», comparado con el umbral p/(1+p) (un 25 % con penalización de 1/3) | Dice si conviene contestar o dejar en blanco al dudar |
| Calibración | % de acierto para cada nivel de seguridad declarada | Detecta exceso de confianza |
| Tipo de trampa | % de fallo por tipo de distractor | Por ejemplo, «fallas el 58 % de las de plazos» |
| Retención real | % de acierto en repasos con intervalo de 7 días o más | Distingue saber de haberlo visto ayer |
| Ritmo | segundos por pregunta frente al tiempo del examen dividido entre sus preguntas | Avisa si no se llega a terminar |
| Cobertura | % del banco visto por tema y vencidas pendientes | Muestra lo que queda sin tocar |

**Cómo se ven:**
- **390 px:** una lista vertical de temas ordenada por puntos perdidos. Cada fila lleva el nombre, una barra, el porcentaje con su n y un botón «Practicar estos fallos». Sin tablas anchas.
- **1280 px:** una cuadrícula de bloques por temas coloreada según la nota neta, con un panel lateral de detalle (preguntas recurrentes y tipos de trampa) y la misma acción.

---

## Seis decisiones concretas

1. **D1 · Identidad estable.** Cada pregunta lleva un `id` permanente y cada opción el suyo. Se elimina la clave posicional `id#n` en el banco de la oposición. El build falla si hay ids duplicados o si una pregunta sobre leyes no tiene `norma` y `revisada`.
2. **D2 · 4 opciones barajadas.** El tipo `opcion` del banco exige exactamente 4 opciones. Se barajan en cada presentación y se guarda el id de la opción elegida.
3. **D3 · Dos modos distintos.** En **Práctica** (modo inmediato) se corrige al pulsar, hay explicación y la respuesta alimenta el repaso. En **Simulacro** (basado en el diferido) hay cronómetro, penalización, «en blanco» explícito, ni pistas ni reintentos, y nota neta al entregar. Ambos programan el repaso con el último intento.
4. **D4 · La autoevaluación no cuenta.** Solo existe en ejercicios de desarrollo, con respuesta escrita antes de revelar y lista de comprobación. No entra en la nota neta ni en los porcentajes por tema.
5. **D5 · SM-2 adaptado y guardado en IndexedDB.** El SM-2 actual gana el tope por fecha de examen, la prioridad por peso y la retirada de preguntas que se fallan sin parar. El registro va en IndexedDB con `persist()` y exportación. FSRS queda aplazado.
6. **D6 · El panel ordena por puntos perdidos.** No ordena por porcentaje de fallo: se exige n ≥ 20 y se muestra la rentabilidad de arriesgar. Cada fila lleva a una práctica filtrada con esos fallos.

## Criterios medibles

| Criterio | 390 × 844 | 1280 × 800 |
|---|---|---|
| Sin desbordamiento horizontal | `scrollWidth ≤ clientWidth` en práctica, simulacro, resultado y panel | Igual |
| Pregunta típica (60 palabras y 4 opciones de 15) | Enunciado, opciones y botón de confirmar caben en la primera pantalla sin hacer scroll | Pregunta y navegador de 100 casillas visibles a la vez, sin scroll en ninguno |
| Zonas táctiles | Cada opción ocupa la fila entera, de al menos 44 px de alto, con 8 px o más entre opciones | Opciones seleccionables con las teclas 1–4 o A–D, y Enter para confirmar |
| Texto | 16 px o más (evita el zoom de iOS); líneas de 75 caracteres o menos | Líneas de 80 caracteres o menos |
| Cronómetro | Fijo arriba, ocupa el 8 % del alto o menos; no tapa ninguna opción | Fijo, junto al navegador de preguntas |
| Panel de fallos | Los 5 temas con más puntos perdidos se ven sin scroll | La cuadrícula completa de bloques y temas, sin scroll horizontal |
| Rendimiento | Simulacro de 100 preguntas listo en menos de 1 s con un móvil medio (CPU ×4 más lento); el banco se carga por bloque y cada bloque pesa 200 KB comprimido o menos | En menos de 300 ms |
| Recuperación | Recargar a mitad de un simulacro conserva respuestas, tiempo restante y la pregunta actual | Igual |

## Riesgos

1. **Cuota y borrado del almacenamiento.** Con 3.000 preguntas, cada entrada del repaso guarda hasta 60 fechas (~0,9 KB) y los 5 intentos ocupan ~1 KB. Son unos 5–6 MB, por encima de los ~5 MB de `localStorage`. Además, en GitHub Pages **todos los proyectos de `usuario.github.io` comparten origen y cuota**. Y Safari en iOS borra los datos de una web que no se abre en 7 días si no está instalada como PWA. Mitigación: D5, guardar solo las últimas 5 fechas (la consolidación necesita 3), instalación como PWA y aviso de exportar.
2. **Normas que caducan.** Una reforma legal convierte en falsas preguntas que eran correctas. Mitigación: `norma` y `revisada` obligatorios, y una marca visible en preguntas con más de 12 meses sin revisar.
3. **Plantillas oficiales erróneas o impugnadas.** Mitigación: usar solo plantillas definitivas, con el campo `origen` y un botón «creo que esta clave está mal» que exporta un informe local sin enviar nada.
4. **Derechos de autor.** Usar solo exámenes oficiales publicados y preguntas propias, nunca bancos de academias privadas. Hay que confirmar la licencia de reutilización de cada fuente.
5. **Memorizar exámenes antiguos.** Las preguntas oficiales rara vez se repiten literales. Mitigación: el aviso de reconocimiento del apartado 2 y mezclar preguntas propias del mismo epígrafe.
6. **Sin servidor no hay nota de corte ni comparación con otros.** La nota de corte la introduce el alumno con su fuente; nunca se inventa.
7. **Una sola autora o autor.** Los errores de clave no tienen revisión cruzada. Mitigación: comprobaciones en el build (4 opciones distintas, `a` válido, explicación que cite la opción correcta) y un historial de cambios por `id`.
8. **Ansiedad con el cronómetro en móvil.** Debe poder ocultarse en Práctica; en Simulacro es obligatorio.

## Before | After | Why

| Before | After | Why |
|---|---|---|
| Clave posicional `id#n` | `id` permanente por pregunta y por opción | Reordenar o insertar no traspasa el historial a otra pregunta |
| Normalmente 3 opciones, orden fijo, `a` como índice | 4 opciones barajadas, `a` como id de opción | El examen tiene 4 opciones y así no se memoriza la letra |
| Preguntas ligadas a fichas de la academia | Banco propio por bloque, tema y epígrafe, con `norma`, `origen` y `trampa` | Permite filtrar, ponderar y revisar la vigencia |
| Modo diferido sin penalización | Simulacro con cronómetro, «en blanco» y nota neta | Es la nota que decide la plaza |
| Nota de 0 a 1 por pregunta según el criterio elegido | Nota neta con la penalización de la convocatoria | El acierto bruto sobrevalora contestar a ciegas |
| SM-2 sin horizonte, cola en orden de temario, tope de 20 | SM-2 con tope por fecha de examen, prioridad por peso y retirada de las que se fallan sin parar | El tiempo hasta el examen es finito y no todos los temas pesan igual |
| Seguridad declarada solo para calcular la calidad | Además, una calibración visible y la rentabilidad de arriesgar | Es la decisión táctica más rentable del test |
| Autoevaluación guardada aparte | Respuesta escrita antes de revelar, lista de comprobación y fuera de todo cómputo | Evita aprobarse a uno mismo |
| Todo en `localStorage` | Registro en IndexedDB, `persist()`, medidor de cuota y exportación | La cuota se agota con unas 3.000 preguntas y Safari borra los datos |
| Estado por ficha (R1–R5) | Panel por tema ordenado por puntos perdidos, con n ≥ 20 | Dice qué estudiar mañana, no solo qué falta |

**Pendiente de comprobar:** el número de preguntas, el tiempo, la penalización y el peso de cada bloque deben salir de la convocatoria concreta en el BOE. No los he contrastado con ninguna convocatoria; las cifras que aparecen (1/3, 100 preguntas) son solo ejemplos para dimensionar.
````

## C · Qué se decide (síntesis, no copia)

| Decisión | Codex | Claude | Se adopta |
|---|---|---|---|
| Banco con cobertura declarada por bloque | 600 preguntas revisadas | taxonomía por epígrafe y peso | **sí**: cada bloque declara cuántas preguntas tiene y de qué epígrafe |
| Separar modos entrenamiento / repaso / simulacro | sí | sí | **sí**: tres modos, no un único «hacer test» |
| Corrección automática solo de lo verificable | sí | sí | **sí**: test de opción múltiple, automática; supuestos abiertos, con lista de comprobación |
| Autoevaluación con compromiso previo | no lo detalla | **sí** (≥40 caracteres antes de revelar) | **sí**: se escribe la respuesta antes de ver la solución |
| Repetición espaciada | **Leitner** con intervalos explícitos | fecha del examen como tope + peso del bloque | **Leitner** ya está; se añade el tope por fecha de examen |
| Seguimiento de fallos con denominadores | sí | sí (calibración y fallos repetidos) | **sí**: fallos por bloque sobre total, no un porcentaje suelto |
| Progreso local recuperable | sí | sí | **ya existe**: exportar e importar |

**Lo que descarto, con motivo:** el «banco de 600 preguntas» no se puede escribir de golpe sin
revisión (Codex lo plantea como banco inicial revisado); se hará por lotes y con el mismo criterio de
verificación que el resto del temario.
