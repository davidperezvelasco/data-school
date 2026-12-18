# Data School · Revisión independiente de Astra · Ola 2 · V10

## Veredicto · NO-GO

**18 de diciembre de 2026 · NO-GO para cerrar la Ola 2 en `d4aaf43`.** Las 330 regresiones pasan. Repaso todavía puede calificar una elección distinta de la revisada sin avisar. Una vista en blanco anterior a un descarte puede ocupar el lugar de la sesión reiniciada. T34 pierde el texto de un envío rechazado y, si falta espacio al migrar, puede eliminar el registro antiguo de invitado.

**Impacto.** Los dos primeros fallos y el rechazo de un nombre de fichero se reproducen con Web Locks y espacio disponible. El riesgo de migración se comprobó con cuota real y también con errores inyectados. En un origen HTTP sin Web Locks reaparecen además pérdidas de versiones confirmadas y de primeras elecciones. No atribuyo este último entorno al despliegue HTTPS comunicado.

**Mientras se corrige**, conviene cerrar las vistas antiguas de Repaso, usar una sola pestaña por examen y conservar el texto de cada proyecto fuera del formulario. La copia de estudio de seis claves no incluye el historial T34 ni el registro de entregas de Repaso.

| Frente de [V9](REVISION-ASTRA-OLA2-V9.md) | Resultado en V10 |
|---|---|
| 1 · T34 serializado y lectura fallida | Con Web Locks conserva 1/2/3 y los tres textos. Un fallo de lectura o escritura conserva el historial y da error. Al reconstruir el formulario se pierde el texto nuevo. |
| 2 · Migración global con Ana primero | Pasan los dos órdenes con datos de V7 y con o sin marcador de esquema. Sigue abierta la integridad ante falta de espacio y error al leer el destino. |
| 3 · Primeras elecciones simultáneas | Pasa con Web Locks en los dos perfiles. Se conservan las dos respuestas y hay una sola identidad. Falla la ruta sin Web Locks. |
| 4 · Cambio remoto tras revisar | Pasa si B terminó de guardar y A entrega directamente. Fallan el solapamiento, la navegación intermedia y una edición posterior al aviso. |
| 5 · Vista en blanco antigua o incompatible | Pasa si el nuevo borrador ya existe. Falla si A se adelanta a la primera respuesta de B después del descarte. La cola de cinco queda protegida frente a la de dos. |

## 1 · P1 · Repaso puede calificar sin aviso una respuesta que A no revisó

### Reproducción exacta de la ejecución interrumpida

Recuperé el script de prueba y su registro original del 17 de diciembre. Comprobé que el SHA-256 de `sitio/app.js` en aquella extracción coincide con el de la nueva. Repetí el ensayo con el mismo script en una compilación nueva. Cada ensayo parte de un contexto limpio de Chromium con dos páginas A y B del mismo origen, service workers bloqueados y Web Locks disponibles. Las cifras de clics simultáneos excluyen el ensayo de control que retiene el bloqueo.

1. Abrir `/index.html#/repaso` en A. Para invitado dejar ausente `aprender.perfil` y usar sufijo vacío. Para Ana fijarlo a `ana` y añadir `.ana` a las claves de estudio. Antes de cargar, establecer `aprender.v1.progreso` con `{"sql-select-y-filtros":{"visto":true}}` y `aprender.v1.pref` con `{"repasoDia":20,"objetivoDia":20,"modoRespuesta":"diferida"}`, aplicando el sufijo.
2. En A pulsar opción 2, Siguiente y opción 2. Esperar 60 ms tras cada clic. El borrador común queda en revisión 3 con `[2,2]`. A muestra la pregunta 2, opción 2 pulsada y «Todo respondido».
3. Abrir B en la misma ruta y pulsar «Continuar» en la segunda. Registrar y cancelar cualquier diálogo de A. **El clic de A es Entregar y el de B es la opción 1 de la segunda pregunta**. No son dos clics de entrega ni dos primeras elecciones.
4. Ejecutar este fragmento Playwright. La espera activa de 140 ms se usa solo para alinear los dos manejadores DOM en la prueba. No se modifican las respuestas, el reloj ni las primitivas de almacenamiento.

```js
const avisos = []
a.on('dialog', d => { avisos.push(d.message()); return d.dismiss() })
const t = Date.now() + 140
const tiempos = await Promise.all([a, b].map((p, i) => p.evaluate(([t, selector]) => {
  while (Date.now() < t) {}
  const inicio = Date.now()
  document.querySelector(selector).click()
  return [inicio, Date.now()]
}, [t, i ? '#zona-repaso .opcion[data-opcion="1"]' : '#repaso-entregar'])))
await a.waitForTimeout(400)
```

5. Leer `#repaso-resumen`, `avisos` y `JSON.parse(localStorage.getItem("aprender.v1.intentos" + sufijo))["sql-select-y-filtros#1"][0].elegida`. En el fallo queda **«2 de 2 respondidas · 1 correcta.», cero diálogos y elección 1**. La selección que A acababa de revisar era 2.

| Serie | Invitado | Ana | Resultado |
|---|---|---|---|
| Registro original del 17/12 | 3/3 | 3/3 | 6/6 fallos. Ambos clics comenzaron en el mismo milisegundo en los seis ensayos. |
| Repetición del 18/12 | 3/3 | 2/3 | 5/6 fallos. En el tercero de Ana se calificó 2 y hubo dos aciertos. Los seis pares comenzaron en el mismo milisegundo. |
| Orden impuesto mediante Web Locks, 18/12 | 1/1 | 1/1 | Ambos fallaron. Otra repetición instrumentada confirmó el DOM anterior y los intentos tras recargar. |

**Control determinista.** Tras el paso 3, retener desde A el bloqueo `aprender.v1.entrega` más el sufijo. Encolar primero el clic de A, luego el de B y liberar cuando haya dos solicitudes pendientes del mismo nombre. En lugar del temporizador del paso 4, usar el siguiente bloque con el mismo observador de diálogos.

```js
const lock = 'aprender.v1.entrega' + sufijo
await a.evaluate(k => {
  navigator.locks.request(k, () => new Promise(resolve => { window.soltar = resolve }))
}, lock)
await a.waitForFunction(() => !!window.soltar)
await a.evaluate(() => document.querySelector('#repaso-entregar').click())
await b.evaluate(() => document.querySelector('#zona-repaso .opcion[data-opcion="1"]').click())
await a.waitForFunction(async k =>
  (await navigator.locks.query()).pending.filter(x => x.name === k).length === 2, lock)
await a.evaluate(() => window.soltar())
```

En invitado `0f2e9b` y Ana `1f7ede` comprobé antes del clic `aria-pressed=true` en la opción 2. Tras recargar había una entrega con un acierto, actividad 2 y un intento por pregunta, respectivamente `(2, correcta)` y `(1, incorrecta)`. Los ids se abrevian a los seis caracteres finales.

**Causa.** [El primer bloqueo](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:7692) compara y actualiza las respuestas. [El manejador](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:8098) libera ese bloqueo antes de [pedir el de calificación](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:7772). Entre ambos entra el guardado de B. [La segunda lectura](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:7798) reemplaza el mapa sin comprobar si coincide con lo que A vio o aceptó. La [regresión añadida](F:/Proyectos/ProyectoServidor/aprender-v2/scripts/comprobar-ola2-regresiones.mjs:2178) espera a que B haya guardado antes de pulsar Entregar.

### Variantes sin necesidad de alinear clics

- **Navegar.** A completa 2/2, B continúa y cambia la segunda a 1. En A todavía aparece 2. Pulsar Anterior y después Entregar. En `c7e5db` y `6d69dc` se pasa de revisión 4 a 5 y se califica `[2,1]` sin diálogo. [Guardar al navegar](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:8078) ya [incorporó el valor remoto](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:7662) sin llegar a mostrarlo en la segunda.
- **Editar mientras se confirma.** B cambia 2 a 1. A pulsa Entregar y aparece el aviso correcto de revisión 4. Mientras sigue abierto, B vuelve a 2. A acepta el único aviso y se califica la revisión 5 con dos aciertos (`c21b6c`, `bca989`). También se puede dejar una pendiente, cambiar en B la primera de 2 a 1 mientras A ve la confirmación de pendientes y aceptar. Queda una respondida y cero aciertos sin aviso de cambio.
- **Control favorable.** Si B termina y A pulsa directamente Entregar, cancelar el aviso deja la opción 1 visible y pulsada, cero intentos y ningún resumen. Entregar de nuevo da un acierto. Pasa en ambos perfiles.

**Cierre.** Conservar la revisión de las respuestas efectivamente mostradas. Dentro del bloqueo final, comparar identidad, cola y elecciones con lo revisado o confirmado antes de registrar ningún intento. Si difieren, volver a la revisión y pedir confirmación sobre los cambios. Revalidar después de cada diálogo. La navegación sin edición no debe contar como revisión de una respuesta que nunca llegó a mostrarse. Mantener la entrega única y la fusión de primeras elecciones compatibles.

## 2 · P1 · La vista en blanco anterior puede adelantarse al reinicio

1. Abrir A y B en blanco en Repaso con la configuración SQL anterior. No tocar A. En B elegir 1, recargar y pulsar «Empezar de cero». Comprobar época 1 y borrador común ausente.
2. **Antes de que B elija nada**, pulsar 1 en A. El borrador pasa de ausente a revisión 1, con nueva identidad y la primera respuesta de A.
3. En B pulsar 2. B muestra «Examen ya entregado» y rechaza el cambio. Al recargar B ofrece continuar con 1, la elección de la vista anterior. Avanzar y elegir 2 deja un único acierto. Reproducido en invitado (`ce27cd` → `6a0255`) y Ana (`7b5c33` → `59093c`).

**Tras una entrega también ocurre.** Dejar A en blanco mientras B completa y entrega 2/2. Sin recargar A, contestar allí las dos y entregar. Pasan `f7d008` → `0888ce` y `8cfdae` → `aef824`. Se registran dos ids distintos, actividad 4, dos intentos por pregunta y dos aciertos por tarjeta con intervalo 6. Esta reproducción exige volver a contestar en la vista antigua. No es una doble entrega del mismo id.

[La época](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:7644) se contrasta al adoptar un borrador existente. [Al crear desde cero](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:7677) se omite. [El reinicio](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:7940) deja una identidad privada nueva y ningún borrador común hasta la primera respuesta.

**Controles favorables.** Si B ya ha completado el examen nuevo, A no cambia ni un byte del borrador y B entrega 2/2 (`93eb5f`, `7a9f28`). Con A en SQL y B recargada tras añadir Varianza al progreso, la elección de A tampoco altera la cola de cinco (`02b5ac`, `708134`). B recupera la opción 2 de Varianza y cuatro pendientes. Tras 51 descartes por perfil, 51 ids y 51 confirmaciones, las 50 marcas restantes ya no contienen el primer id. A recarga sin selección ni «Continuar» y puede empezar una sesión nueva.

**Cierre.** Verificar la generación también al crear y entregar sin id. Renovarla en la vista que acaba de reiniciar legítimamente. Evitar que una limpieza atrasada invalide sesiones ajenas. Probar los dos órdenes del primer clic posterior al descarte y conservar la fusión de dos vistas contemporáneas.

## 3 · P1 · T34 conserva el historial al fallar, pero descarta el texto recién escrito

**Reproducción sin inyección.** En un contexto limpio abrir `#/proyecto`, escribir `analisis` sin extensión y «texto aun sin guardar». Pulsar «Entregar una versión». El mensaje explica la extensión incorrecta. En ambos perfiles los dos campos quedan vacíos y `aprender.v1.entrega-borrador` sigue ausente. Corregir el nombre exige rehacer el texto.

**Con historial.** Entregar `analisis.md` con «uno» y «dos». Volver al formulario y escribir la tercera versión sin guardar el borrador por separado. Probé las siguientes condiciones en invitado y Ana.

- Fallar una vez en la lectura efectiva de `aprender.v1.entregas` durante el envío, tercera lectura global en invitado y segunda en Ana porque las anteriores son consultas de migración. También probé un fallo persistente tras teclear «tercera version escrita» carácter a carácter.
- Agotar la cuota real con una clave de relleno, dejar margen para 200 caracteres y enviar `"tercera".repeat(180)`. Por separado, lanzar una excepción en la escritura de la lista.

Los errores de lectura y escritura conservan las versiones previas y ya no indican éxito. El formulario vuelve a «dos» y el nuevo texto se pierde. En la prueba de cuota comprobé también que no estaba en ningún valor de almacenamiento local. [El formulario](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:10510) se reconstruye desde el borrador anterior cuando [el error cambia la ruta](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:10587).

**Control favorable.** Con Web Locks, después de «primera», programé `requestSubmit()` en el mismo milisegundo desde A y B con «A1» y «B1». Ambos llegaron a `#/proyecto/entregado`. En ambos perfiles tras recargar quedaron `[(1, primera), (2, A1), (3, B1)]`. Pasan también los envíos sucesivos atrasados y la coexistencia con Repaso.

**Cierre.** Mantener los campos editados en pantalla ante cualquier rechazo y permitir corregir, copiar y reintentar sin depender de que haya cuota. Exigir que el historial no cambie al fallar y que el reintento añada una sola versión con el texto original.

## 4 · P1 · Migración sin verificar antes de sustituir la clave global

**Control con datos de V7.** Generé exámenes SQL 2/2 en invitado y Ana cargando en memoria el bloque de `sitio/app.js` de `557d433` en `assets/paquete.js`. Comprobé los dos mapas antiguos y la ausencia de los nuevos. Retiré la sustitución y usé el candidato con el esquema 2 original y sin marcador. Abrí Proyecto, entregué «T34», cambié de perfil y recargué. Con Ana primero se preservaron completos `fb0f2b` y `3acd8f`. También pasaron los dos ensayos con invitado primero. En las cuatro combinaciones sobrevivieron los dos mapas y la lista T34.

**Cuota real, sin sustituir métodos del navegador.** En un contexto nuevo abrir Proyecto, fijar `aprender.v2.esquema` a `{"version":2}`, retirar `aprender.v2.copia` y preparar en `aprender.v1.entregas` y `aprender.v1.entregas.ana` sendos mapas de 50 entradas de formato histórico. Usé claves `guest-0`…`guest-49` y `ana-0`…`ana-49` con `{total:2,aciertos:1,respondidas:2,momento:1000+i}`. Buscar por bisección la mayor longitud de una cadena de «x» que cabe en `test-fill` y reducir esa longitud en 480. Abrir otra pestaña de Proyecto, entregar `analisis.md` con «texto», quitar el relleno, cambiar de perfil y recargar.

| Perfil inicial | Espacio | Invitado tras el cambio | Ana tras el cambio | Clave global |
|---|---|---|---|---|
| Ana | Normal | 50 | 50 | Lista con «texto» |
| Invitado | Normal | 50 | 50 | Lista con «texto» |
| Ana | Limitado | 0 | 50 | Lista con «texto» |
| Invitado | Limitado | 0 | 50 | Lista con «texto» |

En los dos fallos la ruta indica éxito, no hay copia técnica y liberar espacio después no recupera los 50 registros de invitado. La prueba mide pérdida del registro de entregas. No demuestra pérdida de tarjetas o intentos. Sin marcador y con una excepción inyectada al escribir el mapa de invitado, la normalización dejó una copia técnica pero el registro no llegó a la clave nueva.

**Lectura fallida del destino.** Preparar el mapa antiguo con `legado` y el nuevo con `legado` y `nueva`. Durante la recarga lanzar una sola excepción en la primera lectura de `aprender.v1.repaso.entregas` del perfil. En ambos perfiles, tras recuperar el lector solo queda `legado`.

[La fusión](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:2600) interpreta como vacío un destino que no pudo leer y devuelve `null` si falla la escritura. [El arranque](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:9247) sigue hacia [la normalización](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/migracion.js:75). [T34](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:10491) da por preservado cualquier mapa antiguo de formato reconocido.

**Cierre.** Distinguir ausencia, migración confirmada y fallo. Comprobar la unión persistida antes de sustituir el origen. Conservar origen y destino ante fallos de lectura o escritura y reintentar al recuperar espacio. Cubrir los dos órdenes, los dos esquemas y la coexistencia con registros nuevos.

## 5 · P0 condicionado al entorno · Sin Web Locks se pierden versiones confirmadas

Serví la misma compilación en bucle local bajo `http://ds10.test:<puerto>`, resolviendo el nombre a `127.0.0.1` solo en Chromium mediante `--host-resolver-rules=MAP ds10.test 127.0.0.1` y `--no-proxy-server`. La página informó `isSecureContext === false` y `typeof navigator.locks === "undefined"`. No modifiqué la API en este ensayo.

- **T34.** Al repetir el envío simultáneo del apartado 3, A y B confirmaron y tras recargar solo quedaron `[(1, primera), (2, B1)]` en ambos perfiles. También se reproduce si se simula la ausencia de la API en el origen local habitual.
- **Repaso.** A y B en blanco, avanzar B a la segunda sin elegir y pulsar 2 simultáneamente en ambas. En invitado se crearon ids privados terminados en `j88mox` y `guavhe`, en Ana `1a9h7n` y `jvmyng`. En los dos casos el borrador común quedó en revisión 1 solo con SQL #0.
- **Control con Web Locks.** En 12 repeticiones, seis por perfil, las dos copias privadas y la común compartieron id y conservaron ambas opciones 2. En 11 pares los clics comenzaron en el mismo milisegundo. En dos recorridos adicionales con entrega, `08172c` y `be1c0c`, quedaron dos aciertos y actividad 2.

[El camino alternativo de T34](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:10606) ejecuta directamente el envío. [El de Repaso](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:2654) difiere el trabajo en la misma página sin coordinar pestañas. **Cierre para ese entorno.** Serializar también sin esta API o impedir la confirmación insegura con mensaje y texto recuperable. La decisión general de NO-GO se sostiene incluso si se limita el soporte a contextos con Web Locks.

## V5–V8 y revisión transversal

| Antecedente | Evidencia actual |
|---|---|
| [V5](REVISION-ASTRA-OLA2-V5.md) | Se conservan los cinco ids del historial lleno en ambas variantes. Terminar no duplica intentos. Interactiva permite salir al agotar o al acertar tras fallo. Pasan los seis fallos de lectura de emergencia, la cancelación de la descarga y el reintento íntegro. Rutas pasa con huecos. |
| [V6](REVISION-ASTRA-OLA2-V6.md) | Para el mismo id, los dos órdenes y la entrega simultánea dejan un intento por pregunta, una programación y actividad 2. La restauración previa no revive el examen. Pasan cancelar con una elección y aceptar con dos al cambiar a inmediata o interactiva. El apartado 2 genera otro id. |
| [V7](REVISION-ASTRA-OLA2-V7.md) | Separación de T34 y entregas de Repaso, retirada del borrador vacío, primera elección tras recargar e invalidación de copias conocidas. Navegar conserva la elección remota, aunque el apartado 1 demuestra que puede no llegar a revisarse. |
| [V8](REVISION-ASTRA-OLA2-V8.md) | Pasan T34 sucesivo atrasado, migración ordinaria, las dos secuencias de primeras elecciones, última edición explícita 2 → 1 → 2 y protección del examen nuevo frente a una vista con id conocido. Verificada también la rotación completa de descartes. |

| Área | Resultado y alcance |
|---|---|
| B1 · Persistencia | **Abierta** por los casos documentados. Pasan la transición Lección → Repaso, la conservación de intentos de otra pestaña y la seguridad declarada por id. |
| B2 · Perfil | [Perfil fijado al cargar](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:127). Inicio, P20, Lección y Progreso conservan a Ana mientras otra pestaña pasa a Pepe. T34 usa una lista global. La migración cruzada requiere el control del apartado 4. |
| B3 · Copias | Descargué desde la pestaña original con la otra ya en Pepe. Exactamente seis valores idénticos al almacenamiento en ambos perfiles, `progreso`, `srs`, `pref`, `dias`, `ultimo` e `intentos`, con sufijo solo para Ana. Pasan validación, reversión, cuota real con 200 fichas y Plan de 0,5/1/1,5 horas. |
| B4 · Navegación | SQL → Varianza → SQL, error tardío y CSV lento respetan la vista actual. |
| B5 · SQL | Motor y comprobador D-055 correctos en los casos indicados abajo. |
| B6 · Python | Cerrar devuelve el foco y reabrir permite ejecutar. Se recupera de la excepción síncrona de Worker y termina el trabajador al salir. |
| B7 · Teclado y estados | Pasan foco de importación y cancelación, veredicto, paginación, estados y contraste. Avanzado anuncia 199 incluyendo expertos. |

### Rutas, D-055, contenido y miniaturas

- **Rutas.** En [el caso con huecos](F:/Proyectos/ProyectoServidor/aprender-v2/scripts/comprobar-rutas.mjs:207) solo SQL figura hecho en el tronco (1/14) y solo Calidad de datos en Analista (1/6). Los primeros pendientes son `como-estudiar` y `sql-subconsultas-y-cte`. El botón coincide con la fila destacada. Pasan desmarcado intermedio, perfiles, recarga y móvil.
- **D-055.** Concuerdan [la decisión](F:/Proyectos/data-school/DECISIONES.md:138), [la ficha](F:/Proyectos/ProyectoServidor/aprender-v2/contenido/f03/sql-select-y-filtros.md:100) y [el comprobador](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/v2/vistas/leccion.js:425). Ejecuté dos veces cada uno de los cinco editores en una página, con diez resultados «listo». Antes y después, `WHERE ciudad IS NULL ORDER BY fecha, id` dio «Correcto» con Luis, fecha 2024-01-06, ciudad nula, ids 2 y 5 e importes 80 y 45,25. El comprobador rechazó convertir el importe a texto. La batería también rechazó `= NULL`, orden inverso, columna omitida, cero filas, importe no numérico y fecha con sufijo.
- **467/465.** Idénticas las 467 rutas relativas y los bytes de las fichas. El [manifiesto](F:/Proyectos/ProyectoServidor/aprender-v2/.verificacion/manifiesto.json) tiene 981 entradas distintas y 465 conceptos. Existen los 981 scripts en ambos árboles y las 981 salidas en el archivo documental. Tras comparar líneas sin diferencias de terminador, solo difiere el comentario del tercer script de SQL por dos tildes. Quedan fuera de la evidencia ejecutada `fuentes-y-canales` y `rutas-de-aprendizaje`. El validador cuenta 13 fases, 37 fichas en F11, 817 pares competencia-ficha, 1.239 preguntas y 1.499 bloques.
- **Miniaturas.** Forcé la decodificación de las seis páginas de [catálogo](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/v2/vistas/proyectos.js:275) y de las imágenes de [detalle](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/v2/vistas/proyecto-detalle.js:213). En los 63 proyectos coincidieron origen de imagen y ancho natural. Hay 50 recursos distintos, mínimo de 683 px. P54, P58, P62 y P73 dieron 1.029, 741, 914 y 1.077 px.

## Puertas ejecutadas

Las 17 puertas alcanzaron código 0. **Una necesitó repetición.** En el primer `npm test`, tras comprobar el 413 de progreso, la API aislada se detuvo con `fetch failed / UND_ERR_SOCKET` en la comprobación 51. Dos repeticiones sin cambios finalizaron con 142 comprobaciones y cero fallos. No he aislado la causa del fallo intermitente.

| Comando | Resultado |
|---|---|
| `npm run build` | 369 figuras, 23 conjuntos e inventario offline resellado |
| `node generar.mjs --validar` | 467/467 válidos |
| `python -I F:/Proyectos/data-school/tools/cifras.py .` desde la extracción | 467/465 en ambos árboles y 63 ZIP |
| `npm test` | Sesión, API aislada 142/142 y 9 recursos HTTP tras repetir |
| `npm run test:ola2-regresiones` | 330/330, incluidas 18 nuevas |
| `npm run test:ola2` | 40/40 |
| `npm run test:v2` | 34/34 |
| `npm run test:ola1` | 23/23 |
| `npm run test:sql` | 24/24 |
| `npm run test:offline` | 100/100, dos perfiles y corte real del servidor |
| `npm run test:tipografia` | 69/69 |
| `npm run test:usabilidad` | 131/131 |
| `npm run test:interfaz` | 21/21 |
| `npm run test:estados` | 38/38 |
| `node scripts/comprobar-portada.mjs` | 48/48 |
| `node scripts/comprobar-rutas.mjs` | 131/131 |
| `node scripts/comprobar-proyectos.mjs` | 87/87 |

## Avisos no bloqueantes y alcance

- Tras las dos primeras elecciones compatibles, una de las pestañas aún muestra «1 pregunta sin responder» mientras la otra ya dice «Todo respondido». La entrega da 2/2. En un ensayo aparte, una sola excepción de cuota al cambiar de 2 a 1 hizo que el aviso atribuyera la discrepancia a «otra pestaña» sin intervención de B. [La escritura del borrador](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:2693) ignora el resultado de la copia común. Conviene distinguir errores locales y cambios remotos.
- «Examen ya entregado» también aparece ante un descarte o una cola incompatible sin entrega. Conviene diferenciar los estados e indicar cómo recuperar el examen vigente. La compilación sigue avisando de campos del titular pendientes. P58 y P62 conservan figuras de relación temática indirecta.
- **Base.** Producto `v2/ola-1` en `d4aaf431106ac75de532091b3b1d58d26ffc4b96`, base `3d98ab478d44da7f88d7f22496ad73722ac53f87`. Documentación `main` en `2459266999eca637c7a60d0a31fca8fd1c16d710`. Revisé el diff completo, 520 inserciones y 116 eliminaciones en dos archivos, y contrasté [las correcciones declaradas](OLA-2-ASTRA-CORRECCIONES.md) con V5–V9. Pasan `git diff --check 3d98ab4..d4aaf43` y `git diff --check` en producto.
- **Método.** Extracción temporal de Git, Node 24.19.0, Playwright 1.64.1, Chromium 160.0.8195.19 y Python 3.12.10. Pruebas independientes en contextos aislados. Las puertas usaron la aplicación sin sustituciones. La referencia de despliegue recibida es `data-school-site@a2081ad`. No validé el sitio público, otros motores, lectores de pantalla ni la carga completa de Pyodide desde CDN. No reejecuté los 981 scripts de contenido. Producto limpio, sin cambios de código, commit, push ni despliegue.

**Criterio para GO.** Repetir en ambos perfiles el control determinista de entrega, la navegación y los diálogos con edición intermedia, los dos órdenes posteriores al descarte, los rechazos recuperables de T34 y la migración bajo cuota y lectura fallida. Impedir que el modo sin bloqueo confirme escrituras perdidas. Mantener las puertas en verde y documentar cualquier nueva intermitencia.
