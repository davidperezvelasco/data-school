# Data School · Verificación independiente de Astra · Ola 2 · V6

## Veredicto · NO-GO

**NO-GO para cerrar la Ola 2 en `2d2931a` a 16 de diciembre de 2026.** Pasan las cuatro reproducciones concretas de [V5](REVISION-ASTRA-OLA2-V5.md), las 206 regresiones y todas las puertas locales repetidas. Quedan **tres bloqueantes en Repaso diferido**. Los tres se reproducen desde un perfil invitado vacío usando los controles del portal, sin inyectar fallos ni editar los datos.

| Prioridad | Hallazgo | Efecto observado | Comparación con `41e1cfc` |
|---|---|---|---|
| 1 · P0 · B1 | Dos pestañas entregan el mismo borrador | Dos elecciones producen cuatro intentos, cuatro eventos y dos intervalos de seis días | Regresión de esta ronda. En la base, la segunda pestaña abría el examen en blanco |
| 2 · P1 · B1/B3 | Tras restaurar una copia anterior, reaparece el examen entregado | Cero opciones disponibles para dos preguntas pendientes. El resumen dice cero aciertos y las dos filas dicen «Bien» | También reproducido en la base |
| 3 · P1 · B1 | Cambiar de modo borra las respuestas pendientes sin confirmar | Desaparecen las dos copias del borrador y se pierde el trabajo sin entregar | También reproducido en la base al pasar a inmediata |

El archivo de copia del punto 2 se restaura con sus valores correctos. La pantalla reutiliza un estado de sesión ajeno a las seis claves restauradas. Rutas y la exportación de emergencia quedan cerradas en los casos revisados.

**Árboles.** Producto `F:/Proyectos/ProyectoServidor/aprender-v2`, rama `v2/ola-1`, HEAD `2d2931ad212dab621aff46a7274f141f59c0f4cd`. Archivo documental `F:/Proyectos/data-school`, rama `main`, HEAD `0256ebf7faf3d8258f4072600934e52826cf2050`. Revisé el inventario de [V1](REVISION-ASTRA-OLA2.md), [V2](REVISION-ASTRA-OLA2-V2.md) y [V3](REVISION-ASTRA-OLA2-V3.md), las reproducciones de [V4](REVISION-ASTRA-OLA2-V4.md) y [V5](REVISION-ASTRA-OLA2-V5.md) y las [correcciones declaradas](OLA-2-ASTRA-CORRECCIONES.md). Las líneas de producto corresponden al candidato.

## Bloqueantes y pruebas de aceptación

### 1. P0 · B1 · La segunda pestaña vuelve a entregar las mismas respuestas

1. En A, entrar en `#/c/sql-select-y-filtros`, marcar Visto, ir a `#/repaso` y elegir diferida. Elegir la opción 2, pulsar Siguiente y elegir la opción 2. Dejar el examen sin entregar.
2. En B, abrir `#/repaso` en el mismo perfil y origen. Se abre la pregunta 2 con la elección marcada y «Todo respondido». No elegir ninguna opción en B.
3. Entregar en A y, una vez visible el resumen, pulsar «Entregar el examen» en B. Recargar A. No hace falta que coincidan las dos escrituras en el tiempo.

| Corte en invitado | Id de intento de SQL #0 y #1, últimos cinco caracteres | Aciertos por tarjeta | Intervalos en días | Actividad |
|---|---|---|---|---|
| Antes de entregar | Ninguno | Sin tarjetas | — | 0 |
| Tras A | `e00d0` y `f2e9c` | 1 y 1 | 1 y 1 | 2 |
| Tras B y al recargar A | `e00d0, 1c016` y `f2e9c, fe877` | 2 y 2 | 6 y 6 | 4 |

Ambas pestañas dijeron «2 de 2 respondidas · 2 correctas». Repetí con Ana y obtuve los mismos recuentos. En la compilación base, B mostraba «2 preguntas sin responder», ninguna selección y la primera pregunta. El cambio de [app.js:7383–7386](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:7383) recupera por primera vez en este recorrido las elecciones aún sin calificar.

**Causa.** [La lectura y la escritura](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:2554) combinan `sessionStorage` con `aprender.v1.borrador` compartido por perfil. La huella de [2840](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:2840) identifica la cola. Cada montaje conserva su propio `entregado` en [7427–7442](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:7427). [El cierre](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:7462) solo consulta ese indicador local antes de crear intentos y programar las tarjetas en 7479–7484. B puede volver a ejecutar el bucle con las respuestas recuperadas. La [regresión de dos pestañas](F:/Proyectos/ProyectoServidor/aprender-v2/scripts/comprobar-ola2-regresiones.mjs:287) usa inmediata y la de [diferida](F:/Proyectos/ProyectoServidor/aprender-v2/scripts/comprobar-ola2-regresiones.mjs:505) usa una sola pestaña.

**Para cerrar.** Asignar identidad estable al borrador compartido y hacer que su entrega solo pueda aplicarse una vez por perfil, también si ambas pestañas pulsan a la vez. Comprobar la vigencia antes de guardar o entregar desde una vista antigua. Una segunda entrega debe recuperar el resultado o avisar de que ya se entregó. Probar ambos órdenes, una entrega casi simultánea y otra sesión legítima posterior con la misma cola. En el caso reproducido deben permanecer los dos identificadores originales, un acierto por tarjeta, intervalos de un día y actividad 2 tras recargar.

### 2. P1 · B1/B3 · Restaurar una copia previa deja el examen entregado sobre una cola pendiente

1. En invitado, marcar SQL como visto, elegir diferida en Repaso y, antes de responder, exportar desde Progreso. La descarga contiene `progreso`, `pref` y `ultimo`.
2. Volver a Repaso, contestar 2 y 2, entregar y comprobar el resumen de dos aciertos. Ir directamente a Progreso e importar el archivo descargado sin editarlo.
3. Volver a Repaso y recargar. El mismo caso pasa con Ana y una copia de dos claves.

Tras importar, el perfil carece de intentos, SRS y actividad, tal como corresponde a la copia. Sin embargo, la vista muestra **«Examen entregado», «2 de 2 respondidas · 0 correctas», dos filas «Bien» y cero botones de opción**. También afirma haber programado dos preguntas. Se mantiene al recargar. En ambas compilaciones encontré `entregado: true` en el borrador después de importar.

**Causa.** [app.js:7486](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:7486) borra la sesión, pero [7505](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:7505) ejecuta `guardar()` y [7439–7442](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:7439) vuelve a escribirla ya entregada. [Progreso:321–372](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/v2/vistas/progreso.js:321) sustituye las seis claves de estudio. Al coincidir otra vez la huella de la cola, [7351–7359 y 7376–7386](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:7351) admiten el registro terminado. En [7418, 7432–7436 y 7451](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:7418) se recuperan las respuestas y la marca de entrega, pero el contador de aciertos empieza a cero. [7552–7555](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:7552) construye el resumen incoherente.

**Para cerrar.** Retirar el borrador al entregar y excluir los registros ya entregados al buscar trabajo pendiente, incluidos los guardados por versiones anteriores. Separar el registro de entregas del punto 1 del borrador recuperable. Tras restaurar la copia previa, probar que aparecen dos preguntas contestables, sin selecciones antiguas ni tarjetas, también al recargar. Mantener el alcance de seis claves por perfil y comprobar que continúa funcionando la reanudación de un borrador genuino.

### 3. P1 · B1 · Cambiar de modo elimina el borrador sin preguntar

Con invitado y SQL visto, elegí diferida, marqué la opción 2 de la primera pregunta y pulsé inmediata. Repetí con las dos respuestas elegidas y cambié a interactiva. Antes del cambio, ambas copias contenían `[2]` o `[2,2]`. Registré **cero diálogos** en los dos recorridos, con un manejador que habría cancelado la confirmación. Tras el clic, `aprender.v1.sesion` y `aprender.v1.borrador` estaban ausentes. Al regresar a diferida y recargar se leía «2 preguntas sin responder».

[El manejador de cambio](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:13394) todavía calcula `aMedias` con [respuestasDe](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:2829), que exige un veredicto booleano. [La elección diferida](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:7666) guarda `correcta: null`. Por eso se omite la confirmación de 13398–13399 y se ejecuta el borrado en 13400. La explicación de [5535–5538](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:5535) dice que cambiar de modo «no cierra nada».

**Para cerrar.** Contar con `elegidaEnBorrador` las elecciones sin entregar del borrador diferido vigente. Si se van a descartar, pedir confirmación con el número real y explicar el efecto en el selector. Probar cambio a ambos modos, con una y dos elecciones. Cancelar debe mantener el modo, la selección y la posibilidad de continuar tras recargar. Aceptar debe descartar únicamente el borrador correspondiente.

## Contraste de los cuatro bloqueantes de V5

### 1. Terminar Repaso · reproducción original corregida

[app.js:7462–7505](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:7462) reserva la creación de intentos al entregar para diferida. En los otros modos, [7685–7713](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:7685), [7796–7815 y 7829–7838](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:7796) registran la elección, marcan cuándo se ha programado y resuelven la seguridad omitida al avanzar. Repetí sobre SQL las cinco variantes de [la batería](F:/Proyectos/ProyectoServidor/aprender-v2/scripts/comprobar-ola2-regresiones.mjs:505) y comparé los mapas completos de intentos, SRS y actividad antes y después de recargar.

| Variante con dos aciertos | Intentos por pregunta | Seguridad registrada | Aciertos e intervalo por tarjeta | Actividad y resumen |
|---|---|---|---|---|
| Inmediata | 1 y 1 | Nula | 1 acierto, 1 día | 2 y 2/2 |
| Inmediata con declaración | 1 y 1 | `mucho` en ambas | 1 acierto, 1 día | 2 y 2/2 |
| Inmediata sin declarar al avanzar | 1 y 1 | Nula | 1 acierto, 1 día | 2 y 2/2 |
| Interactiva a la primera | 1 y 1 | Nula | 1 acierto, 1 día | 2 y 2/2 |
| Diferida en una pestaña | 1 y 1 | Nula | 1 acierto, 1 día | 2 y 2/2 |

En diferida no había intentos, tarjetas ni actividad antes de entregar. La entrega completa tampoco abrió la confirmación errónea de V5. En una segunda prueba cambié 1 por 2 en la primera pregunta, avancé, recargué y dejé la segunda en blanco. La confirmación contó una pendiente. Cancelar conservó los tres mapas vacíos. Aceptar registró solo la opción 2, un evento y un acierto. Al recargar quedó la segunda pregunta.

**Historial lleno.** A eligió 1 y B contestó cinco veces, con recargas, primero en una serie con la opción 1 y después en otra con la 2. A declaró «mucho», respondió la segunda, terminó y recargó. Los cinco registros de B coincidieron íntegros, incluidos id y seguridad nula. SQL #1 conservó una respuesta con «mucho». Hubo un fallo, un acierto, dos eventos y resumen de una correcta. Repetí la declaración y recarga de las dos variantes en el quiz heredado, con `V2_ACTIVAS=[]` solo en ese contexto. Los cinco registros también permanecieron intactos y se programó un único fallo. Véanse [app.js:6638–6662](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:6638) y [regresiones:250–337](F:/Proyectos/ProyectoServidor/aprender-v2/scripts/comprobar-ola2-regresiones.mjs:250).

### 2. Interactiva · salida y programación corregidas

Probé cada fila con seguridad apagada y encendida, avancé a la segunda pregunta, acerté, terminé y recargué. Contrasté además el estado tras cada fallo intermedio. [app.js:7681–7713](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:7681) conserva cada elección y aplaza la programación. [7765–7795](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:7765) actualiza el contador y ofrece la salida. La batería cubre el agotamiento con pista y el acierto tras fallar en [574–688](F:/Proyectos/ProyectoServidor/aprender-v2/scripts/comprobar-ola2-regresiones.mjs:574).

| Secuencia en SQL #0 | Historial de #0 | Tarjeta de #0 | Resumen al acertar #1 |
|---|---|---|---|
| Tres fallos | 1, 1, 1 | Un fallo | 1 correcta de 2 |
| Fallo y acierto | 1, 2 | Un acierto, cero fallos | 2 correctas de 2 |
| Pista y tres fallos | 1, 1, 1 | Un fallo | 1 correcta de 2 |
| Dos fallos y acierto final | 1, 1, 2 | Un acierto, cero fallos | 2 correctas de 2 |

En los ocho recorridos, los fallos intermedios dejaron a cero tarjetas y eventos. Al resolver desaparecieron «Probar otra vez» y «Pedir una pista», se deshabilitaron las opciones y apareció Siguiente. Agotar no pidió seguridad. Al acertar con seguridad activada, «mucho» quedó en el último intento. Tras recargar hubo dos tarjetas con intervalo de un día y dos eventos. Queda una incoherencia de selección accesible descrita en los avisos.

### 3. Rutas · corregido con huecos y cambio de perfil

La [lectura del perfil](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/v2/vistas/rutas.js:185) consulta Visto o Dominado. [El cálculo](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/v2/vistas/rutas.js:255) entrega el conjunto de identificadores a [ambas listas](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/v2/vistas/rutas.js:401) en 515 y 607. Verifiqué los enlaces por fila, la marca de `::before`, la clase `siguiente-paso`, los contadores y el botón. Navegué desde las fichas a Rutas después de cambiar B a Pepe, sin recargar A.

- Ana vio únicamente SQL con ✓ en el tronco (1/14) y Calidad de datos con ✓ en Analista (1/6). Los destacados fueron `como-estudiar` y `sql-subconsultas-y-cte`. El botón apuntó al primero.
- Tras marcar Cómo estudiar y Entorno de Python y desmarcar este último desde su ficha, quedaron Cómo estudiar y SQL (2/14). La fila pendiente y el botón volvieron a `entorno-python`.
- Pepe vio únicamente Entorno de Python (1/14, 0/6). A adoptó exactamente las filas de Pepe al recargar. [La puerta de Rutas:207–246 y 274–321](F:/Proyectos/ProyectoServidor/aprender-v2/scripts/comprobar-rutas.mjs:207) verificó además el hueco de NumPy con 13/14. Pasaron tronco completo, salidas, P66 y móvil.

### 4. Emergencia · corregida la descarga truncada

En Ana preparé seis valores reales de estudio, un segundo perfil y bloques de P20. Tras cambiar B a Pepe, provoqué un error de cuota al responder en A para abrir el aviso y restablecí la escritura. Inyecté un fallo de lectura distinto en cada descarga de [app.js:241–273](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:241), en orden `progreso`, `srs`, `pref`, `dias`, `ultimo` e `intentos`.

**6/6 cancelaciones con aviso, cero descargas fallidas y datos intactos.** Reintenté después de cada fallo. Las seis descargas válidas coincidieron cadena por cadena con las seis claves de Ana y con la descarga ordinaria. Ninguna incluyó a Pepe ni bloques. Retiré los intentos de Ana y restauré el último archivo de emergencia desde Progreso. Se recuperó el estado previo exacto de ambos perfiles y sus bloques. Una copia legítima solo de preferencias también se descargó y restauró como «1 clave restaurada». La [batería:690–753](F:/Proyectos/ProyectoServidor/aprender-v2/scripts/comprobar-ola2-regresiones.mjs:690) prueba las seis interrupciones y un reintento final.

## B1–B7 en el árbol completo

| Área | Dictamen y evidencia |
|---|---|
| B1 · Persistencia | **Abierto por los puntos 1–3.** Pasan las regresiones 71–179 y 250–337 de Lección y Repaso en una y dos pestañas, misma pregunta y distintas, seguridad por id, recarga e historial lleno. [app.js:308,435,554,2888–2910,2917,3224–3265](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:2888) relee los mapas. [Lección:113–125 y 142–202](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/v2/vistas/leccion.js:175) sincroniza Dominado/Visto y crea id. Comprobé el id de Varianza en la descarga. |
| B2 · Perfil de página | **Cerrado en las vistas probadas.** [app.js:127,145–165,8147](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:127) fija el perfil. Pasan [Inicio:118–133](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/v2/vistas/portada.js:118), [P20:111–120,666](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/v2/vistas/proyecto-detalle.js:111), Lección, Rutas y [Progreso:26–46,472](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/v2/vistas/progreso.js:26). Con B en Pepe, A mantiene SQL y guarda el bloque de Ana. Las pruebas 339–387 y 797–980 y la prueba independiente de emergencia separan las seis claves de perfil de bloques, selector, cola y manifiesto. |
| B3 · Copias | **Lectura, validación y reversión correctas en los casos probados. Integración con Repaso abierta por el punto 2.** [Progreso:155–176,180–318,321–372,404–458](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/v2/vistas/progreso.js:155). Resultados detallados debajo. |
| B4 · Navegación tardía | **Cerrado.** [Lección:544–599](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/v2/vistas/leccion.js:544) y [Datasets:150–154,186–229](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/v2/vistas/datasets.js:186). Retuve cada petición antes de navegar y la liberé tras montar el destino. F03 terminó sin cambiar «Varianza y desviación típica» ni su id en `ultimo`. El CSV de ventas terminó con `net::ERR_ABORTED` y quedaron 23 tarjetas. Pasan también ida y vuelta y error tardío en 981–1046. |
| B5 · SQL | **Cerrado.** [Motor:184,290–293](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/v2/sql/motor-sql.js:184) y [Lección:421–478,508–538](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/v2/vistas/leccion.js:421). Cinco editores ejecutados dos veces cada uno y nueve comprobaciones del ejercicio con DuckDB-WASM. |
| B6 · Python | **Cerrado en el ciclo de vida probado.** [Bloque:93–159,179–204](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/v2/python/bloque-python.js:93) y [Lección:42–46,544–550,594–599](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/v2/vistas/leccion.js:544). Pasan cierre interior, reapertura, constructor fallido y desmontaje en 1102–1164. Medí trabajadores creados/terminados acumulados de 1/1 al cerrar desde fuera, 2/2 tras excepción de `postMessage` y 3/3 al salir a Temario. El botón volvió a responder. |
| B7 · Teclado | **Cerrado en los controles previstos.** Tab desde Exportar llegó a Importar, Intro en el quiz enfocó el veredicto con `role=status` e Intro en Siguiente mantuvo el foco en paginación. Los tres destinos mostraron contorno sólido de 3 px. Pasaron cancelación, error de cuota y Avanzado con 199 conceptos, 40 expertos. [Progreso:388–399,415–445](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/v2/vistas/progreso.js:388), [Lección:246–258](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/v2/vistas/leccion.js:246) y [Temario:206,249–259](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/v2/vistas/temario.js:249). |

### Pruebas independientes de copias

- **12/12 ciclos del Plan.** Con Varianza contestada en invitado y Ana elegí 0,5, 1, 1,5, 2, 3 y 4 horas en el selector. Exporté, cambié la duración y restauré cada archivo sin editar. Tras recargar coincidieron todas las cadenas exportadas, incluida la duración.
- **46/46 rechazos** antes de confirmar. Aislé 13 casos de tarjetas, 13 de intentos, 11 de preferencias, 6 de progreso y práctica, 2 de actividad diaria y 1 de última ficha. Incluyen ausencia de cada campo obligatorio, duplicados, fechas imposibles, tipos erróneos y seis intentos. Se conservaron los doce valores de Ana y Pepe. La batería añade versión, valor nulo y clave ajena.
- **23/23 fallos al confirmar** con estado anterior intacto y foco en el aviso. Fallé individualmente seis lecturas, seis escrituras y cinco borrados, y omití silenciosamente seis escrituras. La prueba de cuota real de Chromium conservó las 200 fichas al recargar.
- Importé una tarjeta completa y un intento histórico sin id, respondí en Repaso, exporté y reimporté seis claves. Se conservaron ambos intentos y la tarjeta con dos aciertos.

### D-055, contenido y miniaturas

[La decisión D-055](F:/Proyectos/data-school/DECISIONES.md:138), [la ficha SQL:98–103,132–138](F:/Proyectos/ProyectoServidor/aprender-v2/contenido/f03/sql-select-y-filtros.md:98), los scripts `.verificacion/sql-select-y-filtros--01.sql` y `--03.sql` (4–7) y el ejercicio comparten el empate. Cuatro de cinco scripts coinciden en bytes entre repositorios. El tercero difiere solo en dos tildes de un comentario (línea 16).

La referencia dio «Correcto» antes y después de las diez ejecuciones de los editores, todas en estado `listo`. Obtuve en orden `[2, Luis, 80, 2024-01-06, NULL]` y `[5, Luis, 45.25, 2024-01-06, NULL]`. Las siete negativas devolvieron tabla y «aún no cumple» sin error de motor. Probé desempate inverso, ciudad omitida, `AND 1=0`, `= NULL`, importe «error», importe convertido a texto y fecha con sufijo «xyz».

**467/465 confirmado.** Comparé rutas relativas y bytes de los 467 Markdown en `conceptos/f00..f12` y `contenido/f00..f12`. Todos coincidieron. Contrasté [cifras.py](F:/Proyectos/data-school/tools/cifras.py) con [el manifiesto de producto](F:/Proyectos/ProyectoServidor/aprender-v2/.verificacion/manifiesto.json). Hay 981 entradas con script y salida de archivo presentes, para 465 identificadores distintos. Solo quedan fuera `fuentes-y-canales` y `rutas-de-aprendizaje`. Los seis scripts nuevos de F11 coinciden en bytes. El validador contó 13 fases, 37 fichas en F11, 817 pares competencia-ficha, 1.239 preguntas y 1.499 bloques, 981 verificables.

[Catálogo:26–89](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/v2/vistas/proyectos.js:26) y [detalle:28–91](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/v2/vistas/proyecto-detalle.js:28) coinciden en los 63 identificadores P11–P73 y usan 50 SVG distintos. Decodifiqué las 63 imágenes en seis páginas y comprobé el ancho natural positivo. Repetí en los cuatro detalles y contrasté las rutas con el catálogo.

| Proyecto | SVG en ambas vistas | Líneas de catálogo y detalle |
|---|---|---|
| P54 | `discretas-binomial-pn-limite-y-cola.svg` | 70 y 72 |
| P58 | `integrales-suma-de-riemann.svg` | 74 y 76 |
| P62 | `dispersion-misma-media-dos-equipos.svg` | 78 y 80 |
| P73 | `confusion-matriz-y-prevalencia.svg` | 89 y 91 |

## Diff y puertas

`git diff 41e1cfc..2d2931a` comprende un commit, seis archivos, 531 inserciones y 98 eliminaciones. Revisé [app.js](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js), [Rutas](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/v2/vistas/rutas.js), [Progreso:135](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/v2/vistas/progreso.js:135), [package.json:5](F:/Proyectos/ProyectoServidor/aprender-v2/package.json:5) y los verificadores de [regresiones](F:/Proyectos/ProyectoServidor/aprender-v2/scripts/comprobar-ola2-regresiones.mjs) y [Rutas](F:/Proyectos/ProyectoServidor/aprender-v2/scripts/comprobar-rutas.mjs). Se corrigieron la concordancia de una respuesta, la cifra 467, el texto de emergencia y el uso de estados de muestra en Rutas. Las pruebas del Plan usan el selector, las de fase y CSV exigen observar la petición y las negativas SQL exigen resultado y veredicto.

| Puerta del candidato | Resultado |
|---|---|
| `npm run build` | 369 figuras verificadas e inventario offline resellado |
| `node generar.mjs --validar` y `python -I tools/cifras.py <producto>` | 467/467 válidos y 465 con evidencia |
| `npm test` | Sesión, API aislada con 142 comprobaciones y 0 fallos, 9 recursos HTTP |
| `npm run test:ola2-regresiones` | 206/206 |
| `test:ola2`, `test:v2`, `test:ola1` | 40/40, 34/34, 23/23 |
| `test:sql`, `test:offline` | 24/24 y 100/100 con dos perfiles y corte real de servidor |
| `test:tipografia`, `test:usabilidad`, `test:interfaz`, `test:estados` | 69/69, 131/131, 21/21, 38/38 |
| `node scripts/comprobar-rutas.mjs`, `comprobar-portada.mjs`, `comprobar-proyectos.mjs` | 131/131, 48/48, 87/87 |
| `git diff --check 41e1cfc..2d2931a` | Salida 0 |

## Avisos no bloqueantes y alcance

1. **Selección anterior en interactiva.** Tras fallar con 1 y acertar con 2, la primera opción conserva `aria-pressed="true"` y la segunda queda sin ese atributo. [app.js:7630–7636 y 7759–7764](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:7630) conserva el estado del render anterior. Actualizar la selección al revelar y comprobarla con opciones distintas. Al acertar en el último intento se lee «se han agotado · acertada».
2. **Mensajes de diferida.** Al marcar la segunda respuesta, el preámbulo aún decía «quedan 1 sin responder» mientras el pie decía «Todo respondido». Con una pendiente la confirmación decía «Quedan 1 pregunta». Sincronizar ambos contadores y el singular en [app.js:7585–7592,7668–7675,7722](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:7585). Al recuperar un borrador, el aviso de continuar o empezar de cero de [7884–7895](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:7884) desaparece al reemplazar la zona en 7594. Medí cero botones de continuar tras la recarga.
3. **Presentación y compilación.** Las imágenes de P58 y P62 siguen siendo referencias indirectas a sus temas. La compilación advierte de campos del titular pendientes en las plantillas legales.
4. **Cobertura.** Añadir las tres reproducciones bloqueantes a las regresiones y exigir valores exactos de aciertos, intervalos y resumen. La aserción de historial lleno admite entre cero y dos aciertos para una secuencia fija. El caso de fallo seguido de acierto termina antes de avanzar en 639–688. En V6 lo prolongué hasta la recarga.

Usé extracciones temporales de ambos commits con `git archive`, dependencias locales, Node 24.19.0, Playwright 1.64.1, Chromium 160.0.8195.19 sin interfaz y Python 3.12.10. Compilé las dos revisiones. En la base repetí los casos indicados para atribuir los fallos. Ejecuté las puertas de la tabla sobre el candidato. Los servidores de prueba, perfiles y artefactos generados, incluido el JSON de estados, quedaron fuera de los repositorios.

La revisión es local. No verifiqué GitHub Pages `data-school-site@d4b50af`, otros navegadores, lectores de pantalla, la carga completa de Pyodide desde CDN ni el lote histórico de proyectos guardados. La comprobación de evidencias de contenido cubre inventario y paridad de archivos, sin volver a ejecutar los 981 scripts. No modifiqué el producto ni hice commit, push o despliegue. El único cambio documental es este informe.

**Criterio para GO.** Repetir los tres recorridos bloqueantes con resultados correctos en invitado y perfil nombrado, conservar las cuatro correcciones de V5 y volver a pasar las puertas sobre el siguiente candidato.
