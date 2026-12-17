# Data School · Revisión independiente de Astra · Ola 2 · V9

## Veredicto · NO-GO

**17 de diciembre de 2026 · NO-GO para cerrar la Ola 2 en `3d98ab4`.** Las 312 regresiones pasan. Quedan pérdidas reproducibles de versiones de proyecto y respuestas de examen. Una pestaña que abrió Repaso en blanco también puede modificar un examen creado después de un descarte. En la actualización desde V7, entrar primero como Ana deja sin migrar el registro de invitado.

**Impacto inmediato.** Hasta corregirlo, conviene editar cada proyecto o examen en una sola pestaña, cerrar las vistas antiguas y conservar aparte los textos entregados. La copia de las seis claves de estudio excluye el historial T34.

| Criterio de [V8](REVISION-ASTRA-OLA2-V8.md) | Resultado en el candidato |
|---|---|
| 1 · T34 relee al entregar | Pasa el envío atrasado en serie con y sin examen intercalado. Dos envíos solapados pueden confirmar la misma versión. Una excepción al releer puede borrar el historial. |
| 2 · Migración previa a T34 y al esquema | Pasa el mapa del perfil activo en ambos esquemas. Falla el mapa global de invitado cuando Ana abre primero. |
| 3 · Dos vistas en blanco | Pasan los dos órdenes sucesivos y la calificación vigente. Si las primeras escrituras se solapan, nacen dos ids y solo sobrevive una respuesta. |
| 4 · Última edición explícita | Pasa 2 → 1 → 2 dentro y fuera del mismo segundo. Si la última edición es remota, la pestaña que entrega puede mostrar 2 y calificar 1 sin avisar. |
| 5 · Vista atrasada y rotación | Pasan los descartes, el modo y la elección tardía con id conocido, incluso tras rotar 51 ids. Una vista aún sin id acepta un examen posterior o una cola incompatible. |

## Bloqueantes reproducidos

Salvo indicación expresa, usé contextos limpios de Chromium, dos pestañas del mismo origen y perfil, SQL SELECT y filtros como única ficha vista y modo diferido. Las dos respuestas correctas son 2. Los ids abreviados muestran los seis caracteres finales. Comparé el DOM, la copia privada, el borrador común, los intentos, las tarjetas y la actividad. Los casos con fallos inyectados se identifican por separado.

### 1 · P0 · T34 confirma dos envíos y solo conserva uno

1. Entregar `analisis.md` con «primera» en `#/proyecto`. Abrir dos formularios con esa versión.
2. Rellenarlos con «A1» y «B1». Lanzar en paralelo los dos clics DOM sobre el botón de envío mediante `Promise.all`, sin pausa entre ellos.
3. Ambas páginas llegan a `#/proyecto/entregado`. En invitado y Ana queda `[(1, primera), (2, B1)]`. Falta A1 y nunca se crea la versión 3.
4. Repetir con `requestSubmit()` programado para el mismo milisegundo en las dos páginas. En ambos perfiles se solaparon los manejadores y tras recargar solo quedaron la primera versión y la de B. No se manipuló el almacenamiento en estas carreras.

**Control en serie.** Cuando A termina antes del envío atrasado de B, se conservan 1/2/3 y los tres textos en ambos perfiles. Intercalé además un examen 2/2 entre el segundo y el tercer texto con esquemas 1 y 2. Las cuatro listas y los cuatro registros nuevos sobrevivieron.

**Fallo de lectura inyectado.** Con dos versiones válidas y el registro de Repaso ya migrado, hice fallar una sola lectura de `aprender.v1.entregas` durante la tercera entrega y restablecí inmediatamente `getItem`. En ambos perfiles la ruta indicó éxito y tras recargar solo quedó `[(1, tercera)]`. Este caso requiere una excepción de lectura. La pérdida por concurrencia anterior ocurre en condiciones normales.

[La relectura](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:10416) convierte el error en lista vacía. [El formulario](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:10511) lee, [numera por longitud](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/entregas.js:79) y reemplaza la lista sin exclusión mutua. Tampoco comprueba el resultado de escritura antes de indicar éxito.

**Cierre.** Serializar la operación completa por la clave global de T34 o detectar el conflicto y mantener el texto recuperable. Distinguir ausencia de fallo de lectura. Exigir tres textos tras recargar o un conflicto explícito sin pérdida, y mantener intacta la lista previa si no se puede leer o escribir.

### 2 · P1 · Ana puede normalizar o sustituir el registro antiguo de invitado

Generé dos exámenes SQL 2/2 con la aplicación de V7 en un mismo origen, primero invitado y después Ana. Comprobé los dos mapas antiguos y la ausencia de las claves nuevas. Cerré las páginas de V7, abrí el candidato en Proyecto, entregué un texto y cambié de perfil mediante recarga.

| Primer perfil en V9 | Esquema al abrir | Invitado | Ana |
|---|---|---|---|
| Ana | 2 original | `e74ffd` aún estaba en la clave global al abrir. T34 la sustituyó por la lista. La clave nueva siguió ausente al volver a invitado. | `5fd479` migrado |
| Ana | Sin marcador, retirado para probar la normalización | `1df09f` pasó a la copia técnica `aprender.v2.copia`. La clave global pasó a `[]` antes de enviar y la nueva quedó ausente. | `14f3df` migrado |
| Invitado | 2 original | `f384e5` migrado | `53bc0f` migrado al abrir Ana |

Se pierde el acceso al registro de entrega de invitado. No observé borrado de sus intentos o tarjetas por este mecanismo. En el segundo caso queda una copia técnica del valor antiguo.

[leerEntregas](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:2593) aplica [el sufijo activo](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:128). Tanto [el arranque](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:9172) como T34 llaman a esa función. [La normalización](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/migracion.js:75) y T34 escriben siempre en la clave global.

**Cierre.** Migrar y verificar expresamente el mapa global de invitado antes de normalizar o reemplazar esa clave, cualquiera que sea el perfil abierto. Preservar por separado el mapa del perfil activo y las listas T34. Probar ambos órdenes con los dos mapas coexistiendo.

### 3 · P1 · Dos primeras elecciones simultáneas crean dos borradores

Abrir A y B en blanco, avanzar B a la segunda sin elegir y pulsar 2 en ambas preguntas en el mismo milisegundo. Anoté el id que vio cada manejador al terminar su clic. Tras esperar a que ambas páginas vieran el mismo almacenamiento, entregué desde la que conservaba el id vigente y acepté el aviso de una pendiente.

| Perfil | Id de A | Id de B | Resultado persistido |
|---|---|---|---|
| Invitado | `a11be4` | `6cd4fd` | Solo SQL #0, revisión 1, actividad 1 |
| Ana | `f66435` | `09e575` | Solo SQL #0, revisión 1, actividad 1 |

En ambos casos se leyó «1 de 2 respondidas · 1 correcta». El diálogo fue coherente con el mapa ya incompleto. También ocurrió sin alinear relojes en uno de siete ensayos con clics DOM paralelos, en Ana con ids `81edc5` y `84fd79`. La frecuencia depende de la planificación del navegador.

**Control en serie.** A → B y B → A pasan en invitado (`234d2c`, `7c52bb`) y Ana (`b5ed00`, `0767e6`). En los cuatro casos hubo dos respuestas, dos aciertos, un intento e intervalo 1 por tarjeta, actividad 2 y ningún diálogo de pendientes. También pasó completar A y repetir la segunda en B.

[guardar](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:7597) fusiona si ya ve una copia. Dos primeras lecturas vacías permiten [crear ids independientes](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:7644). El [bloqueo de entrega](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:7729) llega después.

**Cierre.** Coordinar también la creación y actualización del borrador por perfil. Releer dentro de la operación protegida y conservar ambas ediciones compatibles o detenerse ante el conflicto. Repetir con clics sucesivos y solapados.

### 4 · P1 · La calificación vigente puede contradecir la selección visible

En A completar [2,2]. Abrir B, continuar en la segunda y cambiar a 1. Volver a A y entregar sin editar. En invitado (`080c3d`) y Ana (`c8ff35`) A mostraba la segunda opción 2 con `aria-pressed=true` y «Todo respondido». La revisión 4 común contenía [2,1]. Sin aviso de cambio se registró 1 en la segunda y el resumen dio una correcta. La última edición de B se respetó. El defecto es que A no pudo comprobar qué iba a entregar. Con preguntas distintas también vi «1 pregunta sin responder» en A cuando ambas ya estaban guardadas y acabaron en 2/2 sin diálogo.

**Control de V8.** A y B en la segunda, clics A2 → B1 → A2. En ambos perfiles las revisiones 4/5/6 registraron 2/1/2 con tiempos 0/0/0 segundos (`7f4b61`, `09b1cf`). También pasó espaciando la última pulsación 1,3 segundos. Selección 2, «Todo respondido» y dos aciertos.

[La sincronización](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:7658) cambia el mapa en memoria. [El manejador](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:8031) comprueba pendientes y entrega sin actualizar la opción visible ni señalar la edición remota.

**Cierre.** Reflejar la revisión vigente en selección y contadores antes de entregar. Si cambia una respuesta que la persona acaba de revisar, permitir comprobar el cambio antes de confirmar. Mantener el último clic explícito y la entrega única.

### 5 · P1 · Una vista en blanco anterior adopta otro examen

**Misma cola, nuevo examen.** Abrir A en blanco. En B elegir 1, recargar, pulsar «Empezar de cero» y completar [2,2] con id nuevo. En A, que nunca vio el examen descartado, pulsar 1 en la primera. En invitado (`2c9006`) y Ana (`7e08e7`) el examen nuevo pasó de revisión 3 con [2,2] a revisión 4 con [1,2]. B entregó sin diálogo y solo obtuvo un acierto. A diferencia del caso 4, la pulsación procede de una vista anterior al descarte sin vínculo con el examen nuevo.

**Cola distinta, pérdida al recargar.** Dejar A en blanco con las dos de SQL. En B marcar Varianza como vista desde la lección, abrir Repaso y elegir 2 en la primera de las cinco. En A marcar 2. El mismo id (`416dcd` o `cbfcdf`) pasó de cinco preguntas a dos y retuvo una respuesta de Varianza fuera de la cola. Al recargar B se descartó el borrador por cambio de lista. Quedaron cinco pendientes y cero intentos. El aviso afirmaba que lo respondido seguía en el historial.

[La adopción](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:7610) toma cualquier id cuando la vista aún carece de uno. [El guardado](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:7647) escribe la cola local y su huella. [La siguiente carga](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:7516) elimina el borrador incompatible.

**Cierre.** Diferenciar las vistas en blanco contemporáneas de las anteriores a un descarte. Verificar la vigencia y la huella de la cola antes de adoptar. Si no coinciden, conservar el borrador nuevo completo y pedir recargar la vista atrasada. No basta con impedir toda adopción, pues dejaría de funcionar el caso 3.

## Controles favorables y revisión transversal

**Vistas con id conocido.** B descarta por «Empezar de cero» o cambia a interactiva y vuelve a diferida. B completa otro examen. Desde A probé el antiguo «Empezar de cero» seguido de una elección, el cambio de modo y la elección directa atrasada. En ambos perfiles se mantuvieron el id nuevo, revisión 3 y [2,2]. B entregó con dos aciertos, dos intentos y actividad 2. El cambio de modo aún afecta a la preferencia del perfil, como se detalla en los avisos.

**Rotación confirmada.** Dejé A con copia privada y recorrí en B 51 descartes mediante los selectores de modo, con 51 ids distintos y 51 confirmaciones por perfil. Las listas de 50 ya no contenían `f089e3` ni `b4d989`. Al recargar A, [leerSesion](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:2647) retiró la copia privada. Aparecieron dos pendientes sin selección ni «Continuar». Elegir 1 creó `a1bad4` y `e3d753`, respectivamente.

| Antecedente | Evidencia actual |
|---|---|
| [V5](REVISION-ASTRA-OLA2-V5.md) | La batería conserva los cinco ids del historial lleno en las dos variantes, evita duplicar al terminar y permite salir de interactiva al agotar o acertar tras fallo. Pasan los seis fallos de lectura de la copia de emergencia, la cancelación de la descarga parcial y el reintento íntegro. Rutas pasa con huecos. |
| [V6](REVISION-ASTRA-OLA2-V6.md) | Con borrador compartido, dos entregas simultáneas dieron un solo aviso de entrega previa y un registro por perfil (`a8c3d2`, `33b353`). Un intento y un acierto por tarjeta, intervalo 1 y actividad 2. Pasan la restauración de copia previa, la nueva sesión legítima, cancelar con una elección y aceptar con dos hacia inmediata e interactiva. |
| [V7](REVISION-ASTRA-OLA2-V7.md) | Se separan las listas T34 de los exámenes nuevos. Avanzar en blanco no bloquea la primera elección. Navegar sin editar conserva la última respuesta remota. También repetí doble entrega tras corregir 1 por 2 en B. Tras recargar quedaron dos aciertos y actividad 2 en ambos perfiles. |

| Área | Evidencia y alcance |
|---|---|
| B1 · Persistencia | **Abierta** por los cinco casos. Pasan el tránsito Lección → Repaso, seguridad por id, intentos en preguntas iguales y distintas, Visto y Dominado. |
| B2 · Perfil | [Perfil fijado al cargar](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:127). Pasan Inicio, bloques P20, Lección y Progreso con cambio a Pepe en otra pestaña. T34 usa una lista global, distinta de esos bloques. Persiste el problema de migración cruzada. |
| B3 · Copias | Descargué copias reales desde la pestaña original con la otra ya en Pepe. Exactamente seis valores idénticos al almacenamiento en ambos perfiles, `progreso`, `srs`, `pref`, `dias`, `ultimo` e `intentos`, con sufijo solo para Ana. Sin sesión, borrador, entregas ni descartes. Pasan validación, reversión, cuota real con 200 fichas y Plan de 0,5/1/1,5 horas. |
| B4 · Navegación | SQL → Varianza → SQL, error tardío y CSV lento respetan la vista actual. |
| B5 · SQL | Motor y comprobador D-055 correctos en los casos ensayados. |
| B6 · Python | Cerrar devuelve el foco y reabrir permite ejecutar. Se recupera de la excepción síncrona de Worker y termina el trabajador al salir. |
| B7 · Teclado y estados | Pasan foco de importación y cancelación, veredicto, paginación, estados y contraste. Avanzado anuncia 199 incluyendo expertos. |

## Rutas, D-055, contenido y miniaturas

- **Rutas.** En [el control con huecos](F:/Proyectos/ProyectoServidor/aprender-v2/scripts/comprobar-rutas.mjs:207) solo SQL figura hecho en el tronco (1/14) y solo Calidad de datos en Analista (1/6). Los primeros pendientes son `como-estudiar` y `sql-subconsultas-y-cte`. El botón coincide con la fila destacada. Pasan desmarcado intermedio, perfiles, recarga y móvil.
- **D-055.** Concuerdan [la decisión](F:/Proyectos/data-school/DECISIONES.md:138), [la ficha](F:/Proyectos/ProyectoServidor/aprender-v2/contenido/f03/sql-select-y-filtros.md:100) y [el comprobador](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/v2/vistas/leccion.js:425). Ejecuté dos veces cada uno de los cinco editores en una página, con diez resultados «listo». Antes y después, `ciudad IS NULL ORDER BY fecha, id` dio «Correcto» con Luis, fecha 2024-01-06, ciudad nula, ids 2 y 5 e importes 80 y 45,25. Se rechazó el importe convertido a texto. La batería rechazó también `= NULL`, orden inverso, columna omitida, cero filas, importe «error» y fecha con sufijo. Los cinco scripts coinciden línea a línea salvo dos tildes en un comentario del tercero.
- **467/465.** Las 467 rutas relativas y los bytes de las fichas coinciden entre archivo y producto. El [manifiesto](F:/Proyectos/ProyectoServidor/aprender-v2/.verificacion/manifiesto.json) contiene 981 entradas para 465 conceptos. Verifiqué la presencia de los 981 scripts en ambos árboles y de las 981 salidas archivadas. Solo quedan fuera `fuentes-y-canales` y `rutas-de-aprendizaje`. El validador cuenta 13 fases, 37 fichas en F11, 817 pares competencia-ficha, 1.239 preguntas y 1.499 bloques.
- **Miniaturas.** Coinciden las 63 asignaciones de [catálogo](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/v2/vistas/proyectos.js:26) y [detalle](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/v2/vistas/proyecto-detalle.js:28), con 50 SVG distintos. Decodifiqué las imágenes de las seis páginas y de los 63 detalles. Coincidieron ruta y ancho natural en los 63 pares, con mínimo de 683 px. P54, P58, P62 y P73 dieron 1.029, 741, 914 y 1.077 px.

## Puertas ejecutadas

Las 17 ejecuciones siguientes devolvieron código 0 en una extracción limpia de Git. También pasaron `git diff --check 0ad988a..3d98ab4` y `git diff --check` en producto.

| Comando | Resultado |
|---|---|
| `npm run build` | 369 figuras, 23 conjuntos e inventario offline resellado |
| `node generar.mjs --validar` | 467/467 válidos |
| `python -I F:/Proyectos/data-school/tools/cifras.py .` desde la extracción | 467/465 en ambos árboles y 63 ZIP |
| `npm test` | Sesión, API aislada con 142 comprobaciones y 0 fallos, 9 recursos HTTP |
| `npm run test:ola2-regresiones` | 312/312, incluidas 23 nuevas |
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

- Al cambiar de modo desde la vista antigua se conserva el examen nuevo, pero B recarga en interactiva y deja de ofrecer «Continuar». Al volver a diferida recuperé el mismo id y las dos respuestas. Conviene explicar que el modo se comparte entre pestañas.
- Al simular una sola excepción de cuota al guardar la segunda elección, en ambos perfiles apareció el aviso de almacenamiento, pero la tarjeta decía «Todo respondido». El diálogo sí advirtió de una pendiente y al aceptar se calificó una. [escribirSesion](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:2658) ignora el resultado de la escritura común. Conviene indicar qué elección falta por guardar y permitir reintentar.
- La compilación sigue avisando de campos del titular pendientes. Las figuras de P58 y P62 conservan una relación temática indirecta. La [batería nueva](F:/Proyectos/ProyectoServidor/aprender-v2/scripts/comprobar-ola2-regresiones.mjs:1701) prueba envíos T34 sucesivos y migraciones de un único perfil activo. Conviene añadir los cruces anteriores, comprobar la opción visible al entregar y verificar la rotación completa.
- **Referencia.** Producto `v2/ola-1` en `3d98ab478d44da7f88d7f22496ad73722ac53f87`, base `0ad988a9812621e7c5af0be53b56357e91fdac9c`. Documentación `main` en `35b746d973376f4b09ae39d0c417138ceb564e77`. Revisé el diff completo, 374 inserciones y 11 eliminaciones en dos archivos, y contrasté [las correcciones declaradas](OLA-2-ASTRA-CORRECCIONES.md) con V5–V8.
- **Método.** Node 24.19.0, Playwright 1.64.1, Chromium 160.0.8195.19 y Python 3.12.10. Repetí la extracción con nombres UTF-8 tras detectar que el extractor inicial alteraba una tilde. Pruebas independientes en contextos sin service worker. Para generar el legado sustituí en memoria únicamente el bloque de la aplicación de `assets/paquete.js` por el de `557d433`. Verifiqué dos cargas, retiré la sustitución antes de abrir el candidato y ejecuté las puertas sin interceptaciones propias.
- **Límites.** Revisé el producto local. La referencia de despliegue comunicada es `data-school-site@e20ec14`. No validé el sitio público, otros motores, la falta de Web Locks, lectores de pantalla ni la carga completa de Pyodide desde CDN. El recuento de evidencia no implica volver a ejecutar los 981 scripts. Producto limpio, sin cambios de código, commit, push ni despliegue.

**Criterio para GO.** Repetir las cinco familias de casos en invitado y Ana. Deben conservarse las versiones confirmadas, los dos mapas antiguos y las respuestas compatibles, con revisión visible antes de calificar y sin que una vista anterior al descarte pueda alterar otra sesión. Mantener las puertas en verde.
