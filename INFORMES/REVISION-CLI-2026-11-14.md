# Revisión de interfaz por CLI: Codex y Claude (2026-11-14)

Encargo de David, literal, pasado **igual** a los dos CLI. Las dos respuestas se guardan aquí tal
cual se recibieron, sin corregir ni resumir; la síntesis va al final y en `ESPECIFICACION.md`.

## Encargo

```text
1. La barra de buscador tiene que estar en la navbar de arriba, no suelta.
2. Entrada con usuario para tener registro de lo que se va haciendo.
3. Mejor organización de los temarios: no todo a la izquierda; una página principal con básico, medio y avanzado y los temas organizados de otra manera.
4. Hay demasiados anglicismos que no se entienden.
5. «Disponible sin conexión» aparece en medio y rompe la lectura.
6. Proyectos y temarios son un batiburrillo de apartados: no se explica bien, no se ve la relación entre las cosas, parece una secuencia sin sentido.
7. También hay que mejorar el pie de página.
8. En conjunto: que parezca una academia, no un índice de ficheros.
```

Petición añadida en ambos casos: hasta 8 cambios priorizados, con criterio de aceptación medible a
390 y 1280 px, qué se arriesga, y qué es viable en un sitio estático sin backend.

## A · Codex CLI

**Fuente:** `codex exec --sandbox read-only` con el encargo por `stdin` (codex-cli **0.165.0**,
modelo **gpt-6.1-sol**, razonamiento alto), en `F:\\Proyectos\\ProyectoServidor\\aprender`,
2026-11-14. Sin herramientas: la primera pasada se fue a leer ficheros y murió por memoria
(`0xC0000409`), así que la respuesta válida es la de la pasada sin herramientas.

````text
Estos son criterios propuestos para validar el rediseño, basados únicamente en lo descrito.

| Before | After | Why |
|---|---|---|
| **1. Parece un índice de ficheros.** | **Tocar:** portada y navegación principal. Presentar la academia, explicar qué se aprende y ofrecer tres entradas: Básico, Medio y Avanzado, con requisitos y resultados esperados. **390 px:** tres tarjetas en una columna, sin desplazamiento horizontal. **1280 px:** los tres niveles visibles en una fila. En ambos tamaños, cualquier temario queda a un máximo de dos enlaces desde la portada. | Da una entrada comprensible antes de mostrar documentos. **Riesgo:** los usuarios habituales necesitarán adaptarse; conservar enlaces directos a los temas. **Estático:** sí. |
| **2. Temarios y proyectos aparecen mezclados y sin relación clara.** | **Tocar:** estructura de los itinerarios y fichas de proyectos. Ordenar como nivel → módulo → lección; asociar cada proyecto con conocimientos previos y un resultado concreto. **390 px:** recorrido en una columna y navegación del módulo desplegable. **1280 px:** recorrido central y navegación contextual lateral. En ambos tamaños, el 100 % de los proyectos enlaza sus lecciones previas y cada módulo indica su siguiente paso. | Explica para qué sirve lo aprendido y cuándo aplicarlo. **Riesgo:** reorganizar puede romper enlaces; mantener las direcciones existentes o páginas de continuidad. **Estático:** sí. |
| **3. Se pide entrada con usuario para registrar avances.** | **Tocar:** espacio personal y almacenamiento local. Permitir un nombre opcional, marcar lecciones completadas, continuar y exportar/importar el progreso; mostrar su alcance local. **390 px:** acceso desde el menú y acciones en una columna. **1280 px:** acceso visible en la navbar y resumen del recorrido. En ambos tamaños, completar una lección persiste tras recargar y exportar/importar recupera los mismos avances. | Resuelve el seguimiento personal sin servidor. **Pérdida:** no hay identidad verificada, sincronización automática ni registro fiable para el docente. Las marcas reflejan acciones del usuario, no aprendizaje demostrado. **Estático:** perfil local sí; cuenta real no. |
| **4. El buscador está suelto.** | **Tocar:** navbar y ubicación del buscador. Integrar la búsqueda con etiqueta «Buscar en la academia». **390 px:** campo en una segunda fila dentro de la navbar, visible sin abrir el menú. **1280 px:** campo en la misma fila que la navegación. En ambos tamaños, cero solapamientos y búsqueda operable con teclado, con resultados enlazados a las páginas. | Hace reconocible y constante una herramienta principal. **Riesgo:** aumenta la altura de la cabecera móvil. **Estático:** sí, mediante un índice de búsqueda generado. |
| **5. Hay demasiados anglicismos incomprensibles.** | **Tocar:** menús, botones, títulos y explicaciones. Usar español claro; conservar nombres técnicos necesarios con explicación en su primera aparición. **390 y 1280 px:** cero etiquetas de navegación con anglicismos sin explicar; revisar el 100 % de las etiquetas. A **390 px**, ninguna etiqueta queda cortada; a **1280 px**, ninguna se superpone. | Reduce barreras para principiantes. **Riesgo:** una traducción forzada dificulta reconocer términos profesionales; conservar el original entre paréntesis cuando ayude. **Estático:** sí. |
| **6. «Disponible sin conexión» interrumpe la lectura.** | **Tocar:** ubicación y contenido del aviso. Trasladarlo a un área de estado junto al pie, fuera del contenido didáctico; indicar qué contenido está guardado solo si se puede comprobar. **390 px:** estado compacto que ocupa como máximo dos líneas. **1280 px:** una línea. En ambos tamaños, cero avisos insertados entre párrafos de una lección. | Mantiene la continuidad de lectura. **Riesgo:** menor visibilidad de la función; no prometer acceso completo sin comprobar páginas y recursos. **Estático:** sí, mediante caché del navegador. |
| **7. Falta una experiencia de clase que dé sentido al recorrido.** | **Tocar:** plantilla de lección. Añadir objetivo, requisitos, explicación, práctica, comprobación y siguiente paso. **390 px:** una columna y acciones al final. **1280 px:** contenido central con índice contextual. En ambos tamaños, el 100 % de las lecciones muestra esos seis elementos y enlaza la práctica correspondiente. | Convierte documentos aislados en unidades de aprendizaje. **Riesgo:** exige trabajo editorial; añadir secciones vacías no cumple el criterio. **Estático:** sí; evaluar respuestas abiertas automáticamente requiere otra solución. |
| **8. El pie necesita mejorar.** | **Tocar:** pie común. Incluir identidad de Data School, acceso a niveles, ayuda y explicación de cómo se guarda el progreso. **390 px:** grupos apilados, sin desbordamiento. **1280 px:** grupos distribuidos en columnas. En ambos tamaños, todos los enlaces tienen destino válido y el texto explica el almacenamiento local. | Cierra la experiencia con orientación y confianza. **Riesgo:** acumular enlaces puede recrear el índice de ficheros; limitarlo a esas cuatro funciones. **Estático:** sí. |
````

## B · Claude Code CLI

**Fuente:** `claude -p "<encargo>" --output-format text` (Claude Code **2.1.302**), en
`F:\\Proyectos\\ProyectoServidor\\aprender`, 2026-11-14. Esta pasada **sí leyó el código** del repo
(`generar.mjs`, `sitio/app.js`, `sitio/offline.js`, `sitio/config.js`), y sus datos de partida
coinciden con lo que he medido después.

````text
# Revisión de producto: Data School. 8 cambios por orden de prioridad

He trabajado sobre el código de la rama `codex/regresion-navegadores` (`generar.mjs`, `sitio/app.js`, `sitio/offline.js`, `sitio/config.js` y los metadatos de `contenido/`). No he abierto la URL publicada en un navegador, así que los criterios están pensados para medirse con los scripts de viewport que ya tiene el repo. No he escrito código.

Lo que muestra el código hoy:
- **Buscador:** está dentro de la barra lateral (`#lateral > .buscador`), no en la cabecera.
- **Menú superior:** tiene 7 enlaces más los botones de tema y "Entrar".
- **Aviso sin conexión:** el panel se inserta justo después del `h1` de cada página (`heading.after(panel)` en `offline.js`). En los listados, además, cada elemento lleva "Sin conexión: comprobando…".
- **Niveles:** las lecciones ya tienen nivel en sus metadatos (81 básico, 183 intermedio, 155 avanzado, 40 experto) y se reparten en 13 fases (F0–F12). El dato para organizar por niveles ya existe; lo que falta es la página que lo muestre.
- **Cuentas:** el portal funciona sin servidor (`config.js`, `api: ""`). Ya existen perfiles locales (T17) y un módulo de transferencia.

---

### 1. Buscador en la cabecera y menú reducido
**Qué se toca:** cabecera en `generar.mjs` y su CSS. El campo de búsqueda pasa de la barra lateral a la cabecera. El menú baja de 7 a 5 enlaces: Temario, Proyectos, Rutas, Mi progreso y Glosario. "Método" y "Pendientes" pasan a Mi progreso y al pie.
**Criterio de aceptación:**
- 1280: el campo se ve en la cabecera, sin abrir nada, con al menos 240 px de ancho. La cabecera ocupa una sola línea de 64 px o menos, sin que nada se monte. La tecla `/` lleva el foco al campo. La barra lateral ya no contiene ningún campo de búsqueda.
- 390: en la cabecera hay un botón de lupa de al menos 44×44 px. Al tocarlo se abre el campo a todo el ancho con el foco puesto. La cabecera mide 56 px o menos y no hay desplazamiento horizontal. El "Buscar" de la barra inferior abre ese mismo campo, no otro.

**Qué se pierde o se arriesga:** quien ya usaba "Método" o "Pendientes" desde arriba los encontrará en otro sitio. Hay que mantener las rutas `#/...` para no romper enlaces. Las pruebas que buscan `#campo-busqueda` dentro de `#lateral` tienen que actualizarse.

### 2. Quitar "Disponible sin conexión" del cuerpo de la lectura
**Qué se toca:** `offline.js` y la tarjeta de cada elemento en `app.js`. El panel deja de insertarse tras el `h1`. Al final del artículo queda una línea discreta ("Guardar en este dispositivo") y la gestión completa pasa a una página propia (Mi progreso → Material sin conexión). Se quita el "Sin conexión: comprobando…" de cada elemento de los listados.
**Criterio de aceptación:**
- En ambos anchos, entre el `h1` y el primer párrafo de la lección no aparece ningún texto sobre conexión.
- En los listados, ninguna tarjeta muestra estado de conexión.
- 390: el primer párrafo de la lección empieza en los primeros 300 px de la pantalla.
- 1280: el primer párrafo empieza en los primeros 250 px.
- La descarga sin conexión sigue funcionando: la prueba de la PWA debe seguir pasando.

**Qué se pierde o se arriesga:** la función sin conexión se ve menos y quizá se use menos. Hay pruebas de T21 y T48 que esperan el panel donde está ahora y habrá que ajustarlas sin rebajar lo que comprueban.

### 3. Página "Temario" por niveles; la barra lateral solo dentro de una lección
**Qué se toca:** una ruta nueva `#/temario` que pasa a ser la entrada del menú. Tiene tres bloques, Básico, Intermedio y Avanzado (experto entra en Avanzado con una etiqueta propia). Cada bloque agrupa los temas por área, no por número de fase. Cada tema muestra cuántas lecciones tiene, el tiempo estimado y un botón "Empezar". El árbol lateral desaparece de la portada, del temario y de proyectos. Dentro de una lección solo muestra la fase actual desplegada.
**Criterio de aceptación:**
- 1280: los tres niveles se ven en columnas sin hacer scroll, en una pantalla de 1280×900. No hay barra lateral en `#/`, `#/temario` ni `#/proyectos`.
- 390: los niveles van apilados y el primero, con su botón "Empezar", cabe en los primeros 844 px.
- En una lección, a 1280, la barra lateral tiene una sola fase desplegada.
- El 100 % de las lecciones aparece en algún nivel, sin huérfanas.

**Qué se pierde o se arriesga:** el nivel está en cada lección, no en cada fase, así que una fase mezcla niveles. Agrupar por nivel puede separar una lección de lo que necesita saber antes. Hay que respetar `dependencias.json` y marcar "requiere X" cuando el requisito esté en otro nivel. Antes de elegir los agrupamientos conviene revisar la mezcla de niveles de cada fase. Quien prefiera el recorrido F0→F12 pierde esa vista como principal; se puede dejar como "Ver por fases".

### 4. Relacionar proyectos, temario y rutas
**Qué se toca:** las tarjetas de proyecto y las páginas de fase o tema. La estructura queda explícita: **Ruta → Nivel → Temas → Proyecto de cierre**.
- Cada proyecto dice qué nivel pide, qué temas practica (con enlace) y qué se obtiene al terminarlo.
- Cada tema dice "Lo aplicarás en: proyecto Z".
- La página de proyectos deja de ser una lista plana y se agrupa por nivel, con un filtro por ruta (BI, ciencia de datos, ingeniería, cuantitativo).

**Criterio de aceptación:**
- El 100 % de las tarjetas de proyecto muestra nivel y al menos un tema enlazado.
- El 100 % de los temas enlaza al menos un proyecto, o dice expresamente que no tiene.
- 1280: la cabecera de cada grupo y sus tarjetas se leen en una rejilla de 2 o 3 columnas.
- 390: tarjetas en una columna, y el nivel y los requisitos se ven sin desplegar nada.
- Una persona que no conoce el sitio responde "¿qué proyecto hago después de los básicos?" en menos de 30 segundos. Es una prueba de pasillo con 3 personas, y conviene anotar el resultado como evidencia.

**Qué se pierde o se arriesga:** es la tarea más cara, porque obliga a rellenar la relación tema↔proyecto en los datos de cada proyecto. Si se infiere automáticamente se generan relaciones falsas, así que hay que revisarlas a mano.

### 5. Lenguaje: menos anglicismos y menos jerga interna
**Qué se toca:** textos de la interfaz (menús, botones, títulos, avisos) y una lista cerrada de equivalencias. En la interfaz salen hoy, entre otros, *dataset* (86), *quiz* (69), *lab* (48) y *README*. También hay jerga propia que confunde tanto como un anglicismo: *ficha* (306), *paquete* (69), *itinerario* frente a *ruta*. Propuesta:
- dataset → conjunto de datos
- quiz → autoevaluación
- lab → práctica
- ficha y paquete → proyecto, y "Descargar el material" para el ZIP
- un solo término, "ruta"

En las lecciones, los términos técnicos que de verdad se usan en el oficio (*pipeline*, *dashboard*) se quedan, pero en la primera aparición de cada página llevan una explicación o un enlace al glosario.
**Criterio de aceptación:**
- En ambos anchos, 0 apariciones de la lista prohibida en menús, botones, encabezados y avisos. Se comprueba con un script sobre el HTML renderizado de las rutas principales.
- En las lecciones, el 100 % de los términos de la lista tiene una aparición enlazada al glosario.
- 390: ningún botón se parte en dos líneas por el texto más largo.

**Qué se pierde o se arriesga:** las búsquedas por "dataset" deben seguir encontrando resultados, así que hay que mantener sinónimos en el índice de búsqueda. Hay textos más largos, que se notan a 390. Si se reemplaza a ciegas en el contenido se rompen bloques de código y nombres de librerías: el cambio va solo sobre prosa e interfaz.

### 6. "Entrar" pasa a "Mi perfil", con registro de actividad y sin servidor
**Qué se toca:** el enlace "Entrar" y la pantalla `#/entrar`. Se aprovecha el perfil local que ya existe (T17) y el módulo de transferencia. La pantalla tiene:
- un nombre de perfil
- un **historial fechado** de lo hecho (lecciones leídas, autoevaluaciones con su nota, proyectos entregados)
- **Exportar o importar mi progreso** como un archivo, para cambiar de equipo

**Criterio de aceptación:**
- Crear un perfil cuesta como mucho 2 interacciones.
- Tras recargar, el historial sigue ahí.
- Exportar en un navegador e importar en otro restaura el 100 % de las entradas.
- 390: el perfil está a un toque desde la cabecera.
- 1280: el nombre del perfil se ve en la cabecera.
- El texto dice literalmente "se guarda en este navegador".

**Qué se pierde o se arriesga:** no es una cuenta de verdad. No hay contraseña, quien use el mismo equipo ve el perfil, no se sincroniza solo entre dispositivos y borrar los datos del navegador lo borra todo (de ahí el aviso y la exportación). Véase la sección de viabilidad.

### 7. Portada con aspecto de academia
**Qué se toca:** la portada `#/`, en este orden:
1. Una propuesta en una frase.
2. "Cómo funciona" en 3 pasos: elige ruta, estudia por niveles, demuéstralo con un proyecto.
3. Los tres niveles, como acceso a `#/temario`.
4. Las rutas presentadas por perfil de persona.
5. 3 proyectos destacados con su nivel.
6. Un botón "Empezar por lo básico".

Se quitan los recuentos técnicos del tipo "N paquetes con el código descargable".
**Criterio de aceptación:**
- 1280: la propuesta, los 3 pasos y el botón se ven sin scroll en 1280×900.
- 390: la propuesta y el botón caben en los primeros 844 px y el conjunto de la portada no pasa de 4 pantallas.
- 0 recuentos internos en la portada.
- Se mantienen los 5 criterios de portada ya en verde (commit 1d87fa2). Esa evidencia hay que volver a generarla.

**Qué se pierde o se arriesga:** invalida las capturas y mediciones de portada recién publicadas (a3d23b4, 1d87fa2) y obliga a repetirlas. Es el cambio con más riesgo de quedarse en estética si no van antes el 3 y el 4.

### 8. Pie de página ordenado
**Qué se toca:** el `#pie` en `generar.mjs`. La columna "Estudiar" tiene hoy 11 enlaces, entre ellos páginas internas o de muestra ("Artículo de ejemplo", "Ficha de proyecto (plantilla)", "Ruta BI"). Se reorganiza en 4 columnas de 5 enlaces como mucho: **Aprender**, **Tu progreso**, **Sobre la academia** y **Legal y privacidad**. Debajo va una línea con el nombre, la fecha de la última actualización y el contacto. Las páginas de muestra salen del pie.
**Criterio de aceptación:**
- 1280: 4 columnas, como mucho 320 px de alto y ningún grupo con más de 5 enlaces.
- 390: los grupos son desplegables, o van en 2 columnas, y el pie cerrado mide 400 px o menos.
- Todos los enlaces llevan a páginas existentes, comprobado con `_comprobar-enlaces`.
- Se mantienen los criterios actuales de "cero separadores huérfanos" y "pie al final del scroll" (7ecc2b7).

**Qué se pierde o se arriesga:** las páginas que salen del pie pierden su punto de acceso. Hay que decidir si se borran, se enlazan desde otro sitio o se quedan sin enlazar. El último commit midió el pie y habrá que volver a medirlo.

---

## Viabilidad en un sitio estático (GitHub Pages)

| Petición | Viable sin servidor | Comentario |
|---|---|---|
| 1, 2, 3, 5, 7, 8 | Sí | Todo es generación de HTML, CSS y JS en el cliente. |
| 4 | Sí | Requiere completar datos a mano, no infraestructura. |
| 6, registro en este navegador | Sí | localStorage o IndexedDB y exportación a archivo. Ya existe la base (T17 y transferencia). |
| 6, cuenta real con inicio de sesión y sincronización | **No con GitHub Pages solo** | Hace falta algún servicio externo. |

**Cómo resolver "entrada con usuario" sin backend propio.** Recomiendo dos fases:
1. **Ahora: el cambio 6.** Perfil local, historial y exportar/importar. Coste cero, sin datos personales en ningún servidor y sin obligaciones de RGPD más allá de lo que ya dice la página de datos. Cubre "tener registro de lo que se va haciendo" en un mismo equipo.
2. **Si David quiere varios dispositivos: un servicio de autenticación alojado**, por ejemplo Supabase Auth con enlace mágico por correo y reglas de seguridad por fila. Se llama directamente desde la página estática mediante el hueco `api` que ya existe en `config.js`. Es un servidor gestionado por terceros, no "sin backend", e implica:
   - guardar correos de personas reales
   - actualizar la política de privacidad
   - un posible coste
   - depender de un proveedor

   Es decisión de David, no algo para activar por iniciativa propia.

**Lo que no es viable:** un inicio de sesión con GitHub o Google sin servidor, porque el intercambio de credenciales necesita un secreto que no puede estar en el navegador. Tampoco `plataforma/servidor.mjs` en GitHub Pages, porque ese servidor necesita alojamiento propio.

---

## Antes y después

| Before | After | Why |
|---|---|---|
| Buscador dentro de la barra lateral | Campo en la cabecera (1280) o lupa en la cabecera (390), con la tecla `/` | Es donde se busca en cualquier web, y queda accesible desde todas las páginas |
| 7 enlaces más tema y "Entrar" en la cabecera | 5 enlaces, buscador y "Mi perfil" | Deja sitio al buscador y reduce decisiones |
| Panel "Disponible sin conexión" tras cada `h1` y en cada tarjeta | Línea discreta al final y gestión en Mi progreso | El título debe ir seguido del contenido; la utilidad no debe cortar la lectura |
| Todo el temario en un árbol lateral F0–F12 | `#/temario` con Básico, Intermedio y Avanzado; lateral solo dentro de una lección | El nivel ya está en los datos; se elige por nivel, no por número de fase |
| Proyectos en lista plana, sin relación visible | Ruta → Nivel → Temas → Proyecto, con enlaces en ambos sentidos | Se ve para qué sirve cada tema y qué hacer después |
| *dataset*, *quiz*, *lab*, *ficha*, *paquete* | Conjunto de datos, autoevaluación, práctica, proyecto; glosario en la primera aparición | Se entiende sin conocer la jerga ni el inglés |
| "Entrar" sin servidor de cuentas detrás | "Mi perfil" local con historial fechado y exportación | Cumple el "registro de lo que hago" sin servidor y sin prometer una cuenta que no existe |
| Portada con recuentos técnicos | Propuesta, 3 pasos, niveles, rutas y proyectos destacados | Que parezca una academia y no un índice de ficheros |
| Pie con 11 enlaces mezclados y páginas de muestra | 4 grupos de 5 enlaces como mucho, más fecha y contacto | Orden y confianza; las páginas internas no se exponen |
````

## C · Coincidencias y divergencias (síntesis propia)

**Coinciden los dos en lo importante**, y por ese orden: (1) portada de academia con tres niveles y
una entrada comprensible; (2) explicar la relación temario → práctica → proyecto; (3) buscador en la
cabecera, no en el lateral; (4) perfil **local** como única forma honesta de «entrada con usuario»
sin backend; (5) sacar el aviso de conexión del cuerpo de lectura; (6) pie en 3-4 grupos.

**Divergencias útiles:** Codex insiste en el «perfil local con copia exportable» y avisa de que no
hay identidad verificada; Claude aporta los datos concretos del repo (7 enlaces en el menú, panel
tras el `h1`, niveles ya presentes en las lecciones: 81 básico, 183 intermedio, 155 avanzado, 40
experto) y propone bajar el menú a **5 entradas** con atajo `/`.

**Lo que descarto de ambos, con motivo:** ni el «buscador con resultados enlazados» (ya existe
`#/buscar`) ni la «página de fase» nueva son necesarios para esta vuelta; y ninguna cuenta real
—con correo, recuperación y sincronización— es viable sin backend, así que no se promete.
