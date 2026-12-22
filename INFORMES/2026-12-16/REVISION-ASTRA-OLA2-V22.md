# Data School · Verificación independiente de Astra · Ola 2 · V22

**22 de diciembre de 2026 · NO-GO en `f126c26`**

Se superaron las **17/17 puertas, incluidas 649/649 regresiones**. Quedan cuatro bloqueantes P0 y uno P1 en B1 y B3, uno por cada apartado de V21. Se corrigen varios recorridos originales, entre ellos la conservación de ambas declaraciones al elegir la misma opción en pestañas independientes. Aún se puede perder una respuesta viva, registrar dos veces un acierto o restaurar actividad incorrecta. Basta cerrar una pestaña después de elegir y antes de declarar para dejar bloqueadas las copias del perfil en otra pestaña.

Revisé el [diff de producto](https://github.com/davidperezvelasco/muestra/compare/c24b4d4...f126c26) en `v2/ola-1` de `c24b4d46a84a8212c682edd08376dedc1167d00a` a `f126c26bf0c80a6961457a1fc78069c2eb5566ed`, también en la referencia local `origin/v2/ola-1`. Solo cambia [sitio/app.js](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js), +180 y −68, sin incidencias en `git diff --check`. Contrasté [V21](REVISION-ASTRA-OLA2-V21.md), las revisiones V5–V20 y las [correcciones declaradas](OLA-2-ASTRA-CORRECCIONES.md) en `main@d1413f1cd42990f7b307773c4cb028c1b0eda8d3`. La suite del producto sigue sin incorporar casos específicos de V19–V21.

## Método

Extraje `git archive f126c26` en un directorio temporal fuera de los repositorios. Usé Node 24.19.0, Python 3.12.10, las dependencias instaladas del producto y Chromium 160.0.8195.19 con Playwright. Cada sonda parte de un contexto nuevo con el servidor local de la compilación, sin service worker. La puerta offline usa su propio entorno. Adapté los guiones auxiliares de V21 y añadí controles de orden, identidad de ventana, cierre, navegación, fecha y operaciones intercaladas.

- Las cuatro combinaciones son Inmediata e Interactiva, invitado y Ana. Para Ana usar `aprender.perfil=ana` y sufijo `.ana` en las claves `aprender.v1.*`. En invitado se omite el sufijo. Sembrar `progreso={"sql-select-y-filtros":{"visto":true}}`, preferencias `repasoDia=objetivoDia=20`, modo y `seguridadDeclarada` según el caso. Las preguntas #0 y #1 de SQL se aciertan con la opción 2. C es Progreso del mismo perfil, abierto antes del corte.
- Los fallos lanzan una excepción de Storage por método, clave y ordinal dentro de la acción. Para un corte se toma el mapa exacto de cadenas de localStorage en la frontera indicada, se cierra la vista autora y se repone el mapa. Es una reproducción lógica del estado persistido. La cuota sí es real, con relleno por bisección hasta el máximo y liberación solo de ese relleno.
- Para cambiar de versión se sirve a la vista antigua únicamente el paquete de [V18](https://github.com/davidperezvelasco/data-school-site/tree/c33660e) o [V20](https://github.com/davidperezvelasco/data-school-site/tree/f0a7000). Para cambiar de día se adelanta 24 h el reloj de la vista de recuperación. Cuando se indica copia restaurada, se recarga C dos veces, se descarga desde Progreso, se importa confirmando y se recarga otras dos veces. Los identificadores de intentos y entregas se muestran abreviados.

## 1 · P0 · El orden de recuperación cambia el total incluso con objetivo explícito

**Control de V21.** Con base 8, A entrega solo #0 en Diferida y se corta justo antes de escribir `dias`. B, abierta previamente en Inmediata o Interactiva, responde #0. El [lector](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:574) ya reintenta hasta cuatro veces y el [escritor](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:9967) eleva el objetivo antes de la tarjeta y del día. Con un fallo de lectura del registro, tres consecutivos o fallo de la segunda lectura de días se conservan ambos intentos y el total 10. Lo mismo al cortar después de `srs` o `dias`. Con cuatro lecturas fallidas del registro o de la coordinación del día, o al fallar la primera escritura del registro, B se rechaza sin efectos y queda solo A con 9. Los nueve recorridos, incluido el control sin fallo, dan el resultado esperado en los cuatro cruces.

**Cuota real y V18.** En esta configuración medí 351 caracteres de crecimiento hasta escribir el día. Con margen 350 se revierte B y A se recupera con 9. Con 351 y 352 se mantienen dos intentos, dos aciertos y total 10 en los cuatro cruces. En V18 con base 0 y [2,2], cortar antes o después del día y contestar dos veces en B deja cuatro aciertos y actividad 4 en 8/8. Si se impide actualizar el registro al responder en B solo quedan los dos efectos de A.

**Reproducción con dos preguntas.**

1. Con actividad 8, entregar [2,2] en A y cortar justo **después** de escribir `dias`. El contador vale 10 y la entrega aún está pendiente. En el candidato tiene `a="11111"`, base 8 y objetivo 10.
2. En B responder #0 y cortar tras `srs`. Hay tres ids y tres aciertos. El objetivo explícito ya vale 11 y el contador aún vale 10.
3. En C fallar `getItem(intentos)` 1 y 2 al exportar. La primera descarga se bloquea, pero la entrega ya figura completa con **12 en lugar de 11**. Tras recargar, exportar e importar se mantiene el 12. Ejemplo de invitado, entrega `814b` e intento `23b8cf`.

[Progreso](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:3559) sigue con la entrega aunque la reconciliación del intento devuelva fallo. El [cálculo](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:3336) usa `max(11, 10 + 2)` y vuelve a atribuir al examen dos unidades ya aplicadas. El objetivo ya incluía la respuesta de B. Se reproduce tanto con A en el candidato como con A en V18, 8/8. Sin las lecturas fallidas el resultado es 11 en 8/8. Con A actual, cortar antes de su día o después del día de B también deja 11 aun con el fallo de lectura.

**Otra frontera.** Repetir el control de una sola pregunta, pero cortar B después de actualizar `repaso.entregas` y antes de escribir `srs`. Al recuperar se alcanza 10 con solo un acierto. Inicialmente la copia queda bloqueada. Resolver la única pregunta restante (#1) [retira el intento incompleto](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:3463) de B y permite restaurar **11 con dos ids y dos aciertos desde base 8**. Si se corta una escritura antes, justo tras `intentos`, quedan 10 al terminar. El objetivo reservado para B sobrevive a la eliminación de su intento.

## 2 · P0 · Una ventana viva pierde su intento y Siguiente lo considera programado

En dos pestañas independientes se elige 2 en #0 y A declara «poco» antes de que B declare «mucho» u omita. Se mantienen los dos ids, dos aciertos y actividad 2. Al declarar quedan «poco» y «mucho» en los ids respectivos. El [control de destino](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:9127) rechaza programar un id ausente al declarar.

**Sin fallos de almacenamiento.** Abrir B desde A con `window.open(location.href, "_blank")` conservando `window.opener`. En A elegir 2 y dejar pendiente la seguridad. B elige 2, declara «mucho», avanza y termina #1. La [clave de pestaña](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:134) se ha copiado con sessionStorage. En el ejemplo `tmxyvyy0d05te4u`, ambas vistas tienen ese mismo valor. [Al terminar B](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:3534) se borra el intento `e4b052` de A, que sigue abierta. A recibe «No se ha podido guardar» al declarar, pero pulsa Siguiente y termina con «2 de 2 respondidas · 2 correctas». En los cuatro cruces, la copia restaurada tiene solo tres intentos y tres aciertos entre las dos sesiones. El control con pestañas independientes conserva cuatro.

[El manejador](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:10184) también convierte una lectura incierta en ausencia y marca `programada=true`. Si se hacen fallar las cuatro primeras lecturas de `intentos` al omitir la seguridad, la vista avanza a la pregunta 2 sin tarjeta ni actividad para #0. Su id queda pendiente. También se puede expulsar un intento aún vivo al [recortar a cinco](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:9939). Abrir seis vistas antes de contestar, elegir en A y dejarla pendiente, elegir y declarar en las otras cinco. A ya no puede declarar y vuelve a avanzar con un 2/2 que incluye la respuesta desaparecida. El límite de historial no debe hacer que una respuesta sin programar figure como completada.

## 3 · P0 · El rescate y una declaración intercalada aún duplican aciertos

Sin actividad, historial ni tarjetas iniciales, responder 2 en #0 y fallar el primer `setItem(dias)` y el primer `removeItem(srs)`. La reversión se detiene, se conserva la tarjeta junto al intento y se marca la reconciliación.

- **Reintento directo.** Volver a elegir 2 y terminar #1 da dos ids, dos aciertos y actividad 2. También pasa al liberar espacio tras un fallo de cuota con margen 260.
- **Rescate antes del reintento.** Descargar en la propia vista completa el día y limpia el estado pendiente. Quedan tres opciones habilitadas para #0. Volver a elegir 2 y terminar #1 muestra 2/2 con **tres ids, tres aciertos y actividad 3**. Se reproduce en 4/4. Con base 8 repetí la recuperación desde la descarga local y desde C en otra pestaña. Las ocho copias restauradas terminan en 11 en vez de 10. La [rama de fallo](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:9972) vuelve antes de guardar el id en `respuestas`. Al reintentar, [la búsqueda](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:9871) ya no encuentra el estado pendiente y [la sincronización nueva](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:9901) carece de `prevResp`.
- **Seguridad.** En vista única funcionan volver a declarar, omitir, rescatar antes de repetir y volver a declarar tras un rescate incompleto rechazado. En dos pestañas independientes elegir 2 en ambas, provocar el doble fallo al declarar «poco» en A, declarar «mucho» en B y repetir «poco» en A. Terminar #1 solo en A. La copia restaurada tiene dos ids y **tres aciertos en #0**, uno en #1 y actividad 3. Se reproduce en 4/4. [La comprobación](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:9131) solo reconoce el último id de la tarjeta y B lo ha cambiado.
- **Tarjeta huérfana de V20.** Corregida en los cuatro cruces de V21. Tras el doble fallo en V20 comprobé cero intentos, una tarjeta con un acierto, actividad cero y marca de reconciliación. Cerré A y elegí 2 en B, abierta con el candidato. La [limpieza](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:3489) permite restaurar un intento, un acierto y actividad 1 sin marca.

## 4 · P1 · Cerrar la pestaña o navegar fuera deja las copias bloqueadas

Con seguridad activada, descargar primero una copia válida en C. A elige 2 en #0 y deja pendiente la declaración. Seguir el recorrido de cada fila. Recargar C dos veces, exportar e intentar restaurar la copia inicial.

| Salida y continuación | Resultado |
|---|---|
| Recargar dos veces sin terminar | 4/4 sigue pendiente y bloquea ambas operaciones |
| Tras recargar, volver a resolver las dos preguntas en el mismo modo | 4/4 dos intentos completos y copias desbloqueadas |
| Tras recargar, cambiar a Diferida y entregar [2,2] | 4/4 se retira el pendiente y vuelven a funcionar exportación e importación |
| Tras recargar, acertar #0 en Lección, recargar Repaso y terminar #1 | 4/4 copias desbloqueadas |
| Cerrar A y terminar en otra pestaña independiente | 4/4 bloqueadas ambas operaciones |
| Pasar de Repaso a Progreso y volver a Repaso en el mismo documento, sin recargar, y terminar | 4/4 bloqueadas ambas operaciones |

En los dos últimos recorridos hay tres ids, dos tarjetas con un acierto cada una y actividad 2. Persiste el primer `pendiente-repaso`. Ejemplos de invitado y Ana al cerrar A en Inmediata, `d1bc7a` y `b22823`. La [limpieza](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:3522) requiere misma pestaña y distinta vista. El [id de vista](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:133) dura todo el documento. Una pestaña cerrada ya no ejecutará esa limpieza y un cambio de ruta mantiene el id de vista. El caso inverso de §2 demuestra el riesgo de identificar una vista abandonada solo por esos dos valores.

## 5 · P0 · La fecha mejora, pero el contador sigue sin probar qué operación se aplicó

Base 8 el 22 de diciembre. Contestar #0 y reponer en C el estado capturado tras la escritura indicada. Cada corte se verificó en los cuatro cruces de modo y perfil. La tabla muestra los valores tras restaurar la copia.

| Origen | Corte | Recuperación | Actividad del 22 | Actividad del 23 |
|---|---|---|---|---|
| Candidato | Tras `srs` o `dias` | Día siguiente | 9 | Sin entrada |
| V20 | Tras `srs` | Mismo día | 9 | Sin entrada |
| V20 | Tras `dias` | Mismo día | **10** | Sin entrada |
| V20 | Tras `srs` | Día siguiente | **8** | **1** |
| V20 | Tras `dias` | Día siguiente | 9 | **1** |

El valor esperado en todos los casos es 9 el día 22 y ninguna entrada el 23. Ejemplo de V20, el intento `95273f` ya tiene 9 al cortar tras el día y se restaura con 10.

[La recuperación](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:3426) usa el día actual cuando falta `diasFecha`, aunque el intento antiguo tenga `fecha`, y suma siempre que falta la base. Cuando sí hay base, considera suficiente que otra operación haya hecho crecer el total.

**Sin migración.** En dos pestañas con seguridad, B acierta #0 y declara «poco» (total 9), avanza y elige 2 en #1 sin declarar. A acierta #0 y al declarar «mucho» se corta después de `srs`. B declara «bastante» en #1 antes de recuperar A. El incremento de B lleva el total a 10 y oculta el que falta de A. La copia restaurada da **10 en vez de 11**, tres aciertos y tres ids completos (`d68f2b`, `ca0632`, `0764d7`). Recuperar A antes de declarar en B o cortar A después del día da 11. Si B declara el 23, quedan 10 el día 22 y 1 el 23.

## Revisión transversal

Conté 649 líneas de éxito, 439 con prefijos V6–V18. La prueba de copia privada acredita en ambos perfiles dos respuestas locales, una compartida y un aviso de dos respuestas. No repetí manualmente cada permutación de las 17 revisiones previas.

| Historial | Comprobaciones |
|---|---|
| V5–V6 | Cierre de sesión, agotamiento, huecos, rescate, entrega diferida concurrente, copia y cambio de modo. |
| V7–V10 | Histórico y migración de T34, dos primeras elecciones, revisión visible, descarte, adopción, navegación, perfiles y alternativa sin Web Locks. |
| V11–V14 | Diálogos, reinicios, reserva caducada, lectura del registro, cortes, época, intentos expulsados, examen sin id, edición de T34 y primera copia privada. |
| V15–V18 | Prueba del intento y de los efectos, diario, recorte, actividad concurrente, reversión, restauración, modo, títulos, colas y recuperación privada. |
| V19–V21 | Sondas adicionales de actividad, declaración, cuota, copia, reintento, avance, Lección y migración. Repetí además el descarte de V20 §5 con margen 400, reinicio a 1 o cambio a Inmediata a 2, lecturas 3 y 4 y segunda escritura del registro fallidas. En 4/4 se reabre [2,2] y se entrega el mismo id con actividad 2. |

- **B1 y B3.** Pasan los recorridos ordinarios Lección ↔ Repaso, el límite de cinco intentos y la validación de versión, tipos y claves de copia. En Lección, tras acertar #0, fallar al contestar #1 por margen 300, primera escritura de tarjeta o lecturas 2 y 3 de tarjeta conserva las cadenas exactas de historial y SRS en 6/6. Restaurar sobre historial dañado o ambos mapas dañados recupera las cadenas originales en 4/4. Los apartados 1–5 impiden cerrar ambos bloques.
- **B2.** Con el selector cambiado a Pepe desde otra pestaña, la exportación ordinaria y el rescate con margen 600 conservan las cinco claves del perfil inicial. Tras importar, quedan dos tarjetas y actividad 2 sin alterar el selector ni la preferencia 37 de Pepe. 4/4. La suite restaura las preferencias de Plan de 0,5, 1 y 1,5 horas.
- **B4, B6 y B7.** Pasan SQL → Varianza → SQL, éxito y error tardíos, CSV lento, excepción síncrona al crear el Worker de Python, cierre, reapertura y desmontaje, foco de importación, veredicto y paginación. Avanzado coincide con 199 conceptos incluidos los expertos.
- **B5 y [D-055](F:/Proyectos/data-school/DECISIONES.md:138).** Coinciden [ficha](F:/Proyectos/ProyectoServidor/aprender-v2/contenido/f03/sql-select-y-filtros.md:100), [script](F:/Proyectos/ProyectoServidor/aprender-v2/.verificacion/sql-select-y-filtros--03.sql) y [ejercicio](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/v2/vistas/leccion.js:585). Ejecuté dos veces cada uno de los cinco editores por perfil, 20/20 en `listo`. Antes y después, `SELECT id, cliente, importe, fecha, ciudad FROM pedidos WHERE ciudad IS NULL ORDER BY fecha, id` devuelve Correcto con Luis, fecha 2024-01-06, ids 2 y 5, importes 80 y 45,25 y ciudad nula. Se rechazan `= NULL`, el desempate inverso, la columna omitida, cero filas y los valores inválidos de importe y fecha.
- **[Rutas](F:/Proyectos/ProyectoServidor/aprender-v2/scripts/comprobar-rutas.mjs:224).** Con huecos se cuentan SQL en el tronco y Calidad de datos en Analista. Los primeros pendientes son Cómo estudiar y SQL subconsultas y CTE. Al desmarcar NumPy coinciden botón y fila. Pasan también los perfiles simultáneos y móvil.
- **Miniaturas.** Forcé la decodificación en seis páginas y 63 detalles por perfil. Coinciden URL y ancho en 63/63 pares por perfil. Hay 50 recursos, mínimo 683 px. P54, P58, P62 y P73 miden respectivamente 1029, 741, 914 y 1077 px.
- **Contenido.** 467/467 fichas de F00–F12 con las mismas rutas y bytes. El [manifiesto](F:/Proyectos/ProyectoServidor/aprender-v2/.verificacion/manifiesto.json) contiene 981 scripts distintos para 465 conceptos con sus 981 salidas documentales. Al comparar líneas observé dos tildes en un comentario de SQL y diferencias de terminación de archivo. Sin evidencia ejecutada quedan `fuentes-y-canales` y `rutas-de-aprendizaje`. El validador cuenta 13 fases, 37 fichas en F11, 817 pares competencia-ficha, 1239 preguntas y 1499 bloques. Los 63 ZIP pasan CRC.

## Procedencia y publicación en lectura

De los 5258 ficheros del ZIP de Git, 5253 coinciden directamente con los blobs del commit y cinco scripts PowerShell al normalizar los saltos de línea. El árbol de [data-school-site@69c5c5e](https://github.com/davidperezvelasco/data-school-site/commit/69c5c5e3e56d4c420608a17c9177f56dc8c4395a) contiene los 583 archivos de `web/` del producto con los mismos blobs, más tres propios de publicación. Obtuve HTTP 200 y blob correcto en 7/7 descargas del [sitio](https://davidperezvelasco.github.io/data-school-site/) para índice, aplicación, paquete, Lección, Progreso, inventario y service worker. Se sirven la aplicación `970e962`, el paquete `701ea63` y Lección `86e12e1`.

La compilación aislada coincide en 577/583. Las hojas CSS de Lección, Progreso, Rutas y Temario coinciden al normalizar los saltos de línea. Cambian también el inventario y el service worker. Verifiqué tamaños y SHA-256 de las 473 entradas de cada inventario, versiones `25d8dd91af62911d605d` en la extracción y `166bf05d1f1029d979a4` en publicación. El paquete contiene una vez los bytes de la aplicación en ambas compilaciones.

## Puertas ejecutadas

| Comando | Resultado |
|---|---|
| `npm run build` | 369 figuras, 23 conjuntos, inventario resellado |
| `node generar.mjs --validar` | 467/467, contenido válido |
| `python -I F:/Proyectos/data-school/tools/cifras.py .` | 467/465 en ambos árboles y 63 ZIP |
| `npm test` | Sesión, API aislada 142/142 y 9 recursos HTTP |
| `npm run test:ola2-regresiones` | 649/649 en la primera ejecución íntegra, código 0 |
| `npm run test:ola2` | 40/40 |
| `npm run test:v2` | 34/34 |
| `npm run test:ola1` | 23/23 |
| `npm run test:sql` | 24/24 |
| `npm run test:offline` | 100/100 |
| `npm run test:tipografia` | 69/69 |
| `npm run test:usabilidad` | 131/131 |
| `npm run test:interfaz` | 21/21 |
| `npm run test:estados` | 38/38 |
| `node scripts/comprobar-portada.mjs` | 48/48 |
| `node scripts/comprobar-rutas.mjs` | 131/131 |
| `node scripts/comprobar-proyectos.mjs` | 87/87 |

## Avisos no bloqueantes y alcance

- El build avisa de datos pendientes del titular. El [guion de copia privada](F:/Proyectos/ProyectoServidor/aprender-v2/scripts/comprobar-ola2-regresiones.mjs:6313) aún espera una opción visible tras Siguiente. Esperar la identidad de la segunda pregunta daría una comprobación más precisa.
- Las sondas adicionales registraron 290 ejecuciones. En las cuatro primeras del caso de seis vistas, el guion abrió las últimas cuando la cola ya había cambiado y agotó la espera. Las repetí abriendo las seis antes de responder. Los resultados se basan en 286 ejecuciones completas, sin excepciones de página.
- Chromium con perfiles sintéticos. No probé otros motores, lectores de pantalla ni la descarga completa de Pyodide desde CDN. Revisé correspondencia técnica de las miniaturas, sin valoración temática. Comprobé el inventario de evidencias sin volver a ejecutar los 981 scripts.

**Decisión final · NO-GO.** Para cerrar, exigir que cada id acredite su tarjeta y su actividad en la fecha correcta, incluso al intercalar operaciones o invertir la recuperación. Si un registro antiguo es ambiguo, mantener la copia incompleta hasta resolverlo. La vista debe reconocer la respuesta ya rescatada y solo avanzar con un resultado comprobado. Añadir a la suite el cierre, el cambio de ruta y las ventanas con almacenamiento de sesión clonado, con controles de persistencia y restauración.
