# Revisión del buscador por CLI: Codex y Claude (2026-11-14)

Encargo del paso: el buscador en la barra de navegación superior, siempre visible, con estados de
vacío, carga y «sin resultados», y que funcione a 390 px sin romper la barra. Se pasó **el mismo
encargo** a los dos CLI. Respuestas verbatim.

## A · Codex CLI

**Fuente:** `codex exec --sandbox read-only` con el encargo por `stdin` (codex-cli **0.165.0**,
modelo **gpt-6.1-sol**), 2026-11-14, en `F:\\Proyectos\\ProyectoServidor\\aprender`. Sin
herramientas, para que no se fuera a leer ficheros.

````text
1. **Ubicación permanente.** El buscador pertenece a la cabecera, que permanece visible al desplazarse. El campo está disponible sin pulsar una lupa. Texto del campo vacío: **«Buscar en Data School»**.

2. **Estados explícitos bajo el campo.**
   - Vacío, con foco: **«Escribe para buscar.»** Sin foco, desplegable cerrado.
   - Cargando: **«Cargando el buscador…»**, únicamente mientras el índice no esté disponible.
   - Sin resultados: **«No hay resultados para «{consulta}».»**
   - Error: **«No se pudo cargar el buscador.»**, con acción **«Reintentar»**.
   
   Al cambiar la consulta, ningún resultado anterior debe presentarse como si correspondiera a la nueva.

3. **Encaje a 390 px.** Campo en una segunda fila de la misma cabecera, con márgenes laterales de **16 px**, altura de **44 px** y texto de **16 px**. Presupuesto máximo de cabecera: **112 px**. El desplegable aparece debajo del campo, sin desplazar contenido, ajustado al ancho disponible y con desplazamiento interno cuando no quepa sobre el teclado virtual. Abrirlo no debe mover el foco ni cerrar el teclado.

4. **Foco y teclado predecibles.** Foco visible con contorno de al menos **2 px** y contraste **3:1**. Flechas recorren resultados; **Enter** abre el seleccionado o lleva a `#/buscar` con la consulta si ninguno está seleccionado. **Escape** cierra y conserva consulta y foco. **Tab** permite salir sin quedar atrapado. Los cambios de estado se anuncian al lector de pantalla sin leer cada pulsación.

5. **Aceptación medible a 390 y 1280 px.** A 1280 px, campo de **320 px** en una sola fila de navegación; a 390 px, disposición anterior. En ambas anchuras: **cero desbordamiento horizontal**, cero controles solapados y campo visible tras desplazar una página. Verificar los cuatro estados, apertura de un resultado y envío a `#/buscar`. A 390 px, comprobar además con teclado virtual abierto que el campo y al menos un resultado completo siguen visibles y accesibles.

6. **Riesgos que deben comprobarse.** La cabecera de dos filas reduce el espacio de lectura; el desplegable puede quedar recortado por contenedores o por el teclado; un índice ausente puede inutilizar tanto sugerencias como resultados completos. Mantener `#/buscar` ofrece más espacio para explorar, pero **no resuelve por sí solo un fallo del índice compartido**.

| Before | After | Why |
|---|---|---|
| Índice, ruta y desplegable ya existentes | Buscador integrado y persistente en la cabecera | Acceso constante |
| Comportamiento móvil y estados sin concretar en la descripción | Medidas, textos y pruebas definidos | Aceptación verificable |
````

## B · Claude Code CLI

**Fuente:** `claude -p "<encargo>" --output-format text` (Claude Code **2.1.302**), 2026-11-14,
en el mismo directorio. Esta pasada **leyó el código** (`generar.mjs`, `sitio/estilo.css`,
`sitio/app.js`) y su auditoría coincidió con la mía.

````text
Revisé `generar.mjs:1290-1293`, el bloque de cabecera de `sitio/estilo.css:3093-3102` y la lógica del campo en `sitio/app.js:5622-5644` y `11644-11664`. No he modificado nada. Las medidas que doy son objetivos para comprobar; no las he medido en el navegador.

## Lo que hay ahora

- **Vacío:** el desplegable se oculta y no muestra ningún texto.
- **Cargando:** no hay estado. La primera tecla pide `datos/busqueda.js`, que pesa más de 1 MB, y mientras llega no se ve nada.
- **Error:** el `catch {}` de `buscarConIndice` se traga el fallo. Se busca solo en títulos y la persona no se entera. La página `#/buscar` sí lo avisa (`biblioteca-error-indice`).
- **Teclado:** no hay flechas. La clase `.activo` tiene estilo pero nada la aplica. Tampoco hay `role="combobox"`, `aria-expanded` ni región `aria-live`. `Escape` borra lo escrito.
- **A 390 px:** el buscador baja a una segunda fila y la barra pasa de unos 56 px a unos 108. El desplegable usa `max-height: 60vh`, que no tiene en cuenta el teclado del móvil.
- **A 1280 px:** el desplegable mide lo mismo que el campo (`flex: 1 1 240px`), así que puede quedarse en unos 240–300 px y los títulos largos se parten en varias líneas.

## Decisiones

**1. Cuatro estados, con texto fijo, en una región `role="status"` dentro del desplegable**
- **Vacío** (campo con foco y sin texto): «Escribe un concepto, una etiqueta o una fórmula. Pulsa / desde cualquier página.»
- **Cargando** (el índice completo aún no ha llegado y han pasado más de 300 ms): «Cargando el índice completo… Mientras tanto, resultados por título.» Se pintan ya los resultados del índice ligero y el aviso se quita cuando llega el completo.
- **Sin resultados:** se conserva el actual («Nada para «x».», «¿Buscabas…?», glosario y plan) y se añade el enlace «Buscar «x» en toda la biblioteca» a `#/buscar/x`.
- **Error:** «No se ha podido cargar el índice completo. Buscamos solo en títulos y resúmenes.», con un botón «Reintentar». Es el mismo texto que `#/buscar`, para que el portal hable con una sola voz.

**2. Patrón combobox completo**
- El campo lleva `role="combobox"`, `aria-controls="resultados-busqueda"`, `aria-expanded` y `aria-activedescendant`. La lista lleva `role="listbox"` y cada resultado `role="option"`.
- `↓`/`↑` mueven `.activo` y `Enter` abre el resultado activo (o el primero si no hay ninguno activo).
- La primera vez, `Esc` solo cierra el desplegable; la segunda borra el texto.
- El desplegable se cierra cuando el foco sale del buscador (`focusout`), no solo con un clic fuera.
- Al final de la lista siempre aparece «Ver todos los resultados (N)», que lleva a `#/buscar/consulta`.

**3. Encaje a 390 px**
- La segunda fila se mantiene: el campo ocupa el 100 % y mide 44 px de alto.
- La cabecera completa no pasa de 112 px.
- La fuente del campo es de 16 px o más, para que iOS no amplíe la página al tocarlo.
- `enterkeyhint="search"` y `autocapitalize="off"`.
- La altura del desplegable se calcula sobre el área visible real (`visualViewport` o `dvh`) restando la cabecera, para que el último resultado nunca quede tapado por el teclado.
- Con el desplegable abierto se bloquea el scroll del fondo.

**4. Encaje a 1280 px**
- El campo ocupa entre 240 y 360 px, en la misma fila que los cinco enlaces y las acciones, sin saltar de línea.
- El desplegable puede ser más ancho que el campo (`min-width` de unos 28rem), con un máximo de 8 resultados visibles.
- Debajo del desplegable va la pista «/ para buscar · ↑↓ para elegir · Esc para cerrar».

**5. Una sola caja de búsqueda por pantalla**
- En `#/buscar`, el campo de cabecera y `#buscador` comparten la consulta. Si no, conviven dos campos con el mismo propósito.
- El buscador del héroe de portada (`portada-buscar-form`) se retira o se queda en un enlace.
- `/` siempre enfoca el campo de cabecera.

**6. Sin respuestas viejas**
- Cada búsqueda lleva un número de petición y solo se pinta la respuesta de la petición más reciente.
- Si el texto cambió mientras se resolvía, `Enter` no navega.

## Criterios medibles

| Criterio | 390×844 | 1280×900 |
|---|---|---|
| Alto de `#barra-superior` con el desplegable cerrado | ≤ 112 px | ≤ 64 px, una sola fila |
| Alto del campo / fuente | ≥ 44 px / ≥ 16 px | ≥ 40 px |
| Fondo del desplegable dentro del área visible con el teclado abierto | 0 px fuera | no aplica |
| Desbordamiento horizontal (`scrollWidth − clientWidth`) | 0 | 0 |
| Tiempo hasta el primer contenido en el desplegable tras teclear | ≤ 300 ms (ligero o «Cargando…») | ≤ 300 ms |
| Índice bloqueado (ruta interceptada): se ve el texto de error | sí | sí |
| Recorrido solo con teclado (`/` → texto → ↓↓ → Enter) llega a la ficha | sí | sí |
| Contraste del borde del campo / del foco | ≥ 3:1 | ≥ 3:1 |

## Riesgos

- **Barra fija alta a 390 px:** con unos 108 px de cabecera fija se pierde un 13 % del alto de pantalla, y pueden aparecer separadores huérfanos (las regresiones que trata el commit `7ecc2b7`).
- **Capas:** el desplegable usa `z-index: 50` y la barra `40`. Hay que comprobar que no queda debajo del lateral abierto ni del pie.
- **Datos y offline:** el índice de más de 1 MB se descarga con la primera tecla, lo que pesa en datos móviles. Sin conexión (`offline.js`), el campo debe decir que busca solo en títulos.
- **Cambiar el comportamiento de `Enter`:** si lleva a `#/buscar` en vez de al primer resultado, la ayuda (`app.js:5332`) queda desactualizada. Mi recomendación es mantener que abra el primer resultado.
- **Selectores de pruebas:** pueden apuntar todavía a `#buscador` o al lateral.

| Before | After | Why |
|---|---|---|
| Campo vacío: no se ve nada | Pista fija «Escribe un concepto…» con la tecla `/` | El vacío tiene que enseñar qué se puede buscar |
| Carga de más de 1 MB sin aviso | Resultados ligeros más «Cargando el índice completo…» | No parece colgado y responde en ≤ 300 ms |
| Error del índice silenciado (`catch {}`) | Mismo texto que `#/buscar` y botón «Reintentar» | Se sabe que los resultados son parciales y se dice igual en todo el portal |
| Sin resultados: sin salida a la biblioteca | Añadido «Buscar «x» en toda la biblioteca» | La salida más útil es la página con facetas |
| Sin flechas ni ARIA; `Esc` borra | Combobox completo; el primer `Esc` cierra, el segundo borra | Teclado y lector de pantalla; no se pierde lo escrito |
| `max-height: 60vh` a 390 px | Alto según el área visible menos la cabecera; fuente ≥ 16 px | El teclado no tapa resultados e iOS no amplía la página |
| Desplegable del ancho del campo a 1280 px | `min-width` de unos 28rem y 8 resultados como máximo | Los títulos largos se leen en una línea |
| Hasta tres cajas de búsqueda (cabecera, héroe, `#/buscar`) | Una sola caja, con la consulta compartida en `#/buscar` | Lo que pidió David: el buscador vive en la barra |
| Respuestas asíncronas sin orden garantizado | Número de petición; `Enter` no navega si el texto cambió | No se pintan resultados viejos ni se abre una ficha equivocada |
````

## C · Qué se aplicó (síntesis)

| Decisión | Codex | Claude | Aplicado |
|---|---|---|---|
| Cuatro estados con texto fijo | sí | sí | **sí**: vacío, cargando (>300 ms), sin resultados y error con «Reintentar» |
| Vacío con el campo enfocado | «Escribe para buscar.» | «Escribe un concepto, una etiqueta o una fórmula.» | **sí**, con el texto de Claude (más útil) |
| Carga solo si tarda | sí | >300 ms | **sí**: aviso a 300 ms y solo si el índice no está |
| Error honesto, sin fingir vacío | sí | sí | **sí**, con botón «Reintentar» que reintenta de verdad |
| Sin respuestas viejas | sí | sí (número de petición) | **sí**: contador; una respuesta vieja no se pinta |
| Cabecera ≤112 px a 390 | sí | sí | **sí: 101 px**, campo de 44 px y 358 px de ancho |
| Desplegable más ancho que el campo a 1280 | no lo fija | ≥28rem | **sí: 476 px** |
| Combobox completo con flechas | sí | sí | **no en este paso**: `role="combobox"`, `aria-expanded` y `aria-live` sí; flechas ↑↓ y `aria-activedescendant` quedan para el siguiente |
| Bloquear scroll de fondo y «visualViewport» | sí | sí | **no**: el desplegable sí usa `100dvh`, pero no bloquea el fondo |
