# Data School · Revisión independiente de Astra · Ola 2 · V5

## Veredicto · NO-GO

**NO-GO para cerrar la Ola 2 en `41e1cfc` a 16 de diciembre de 2026.** Las 101 regresiones y todas las puertas ejecutadas pasan. Al completar los recorridos encontré **cuatro bloqueantes**. Los tres primeros se reproducen con los controles del portal. El cuarto requiere simular un fallo de almacenamiento y afecta a la integridad de una copia de emergencia.

| Prioridad | Hallazgo | Efecto comprobado |
|---|---|---|
| 1 · P0 · B1 | Terminar Repaso vuelve a registrar las respuestas | Dos aciertos se convierten en cuatro. El intervalo pasa de uno a seis días. Con el historial lleno se expulsa un intento ajeno. |
| 2 · P1 · B1 | Repaso interactivo programa cada fallo y se bloquea al agotar los intentos | Tres fallos en la primera pregunta dejan la segunda inaccesible en la sesión. |
| 3 · P1 · Rutas | La lista atribuye los vistos a las primeras posiciones | El recuento y el enlace aciertan, pero las marcas y el paso destacado contradicen el historial. |
| 4 · P1 · B3 | La descarga de emergencia convierte una lectura fallida en una copia parcial aparentemente válida | Al restaurar se eliminan cuatro de las seis claves en el caso probado. |

**Alcance del dictamen.** El punto 3 pertenece al cambio de esta ronda. Los puntos 1 y 2 están en el Repaso compartido, con lógica anterior a la Ola 2, y afectan al recorrido ordinario que abre Progreso v2. El punto 4 está en la exportación de emergencia del árbol completo. Las reproducciones concretas de V4 pasan hasta el paso que comprobaban. El punto 1 reabre B1 al avanzar hasta el final de la sesión.

Producto `F:/Proyectos/ProyectoServidor/aprender-v2`, rama `v2/ola-1`, HEAD `41e1cfc415ad8d45caefe2d36b03953442afee15`. Documentación `F:/Proyectos/data-school`, rama `main`, HEAD `408f4b35d4e1422a7d4599fe5818e7fa1ed25b27`. Las referencias de código son relativas al producto. Contrasté [V1](REVISION-ASTRA-OLA2.md), [V2](REVISION-ASTRA-OLA2-V2.md), [V3](REVISION-ASTRA-OLA2-V3.md), [V4](REVISION-ASTRA-OLA2-V4.md) y [las correcciones declaradas](OLA-2-ASTRA-CORRECCIONES.md).

## Bloqueantes y pruebas de aceptación

### 1. B1 · Terminar la sesión duplica intentos y puede expulsar los de otra pestaña

**Reproducción sin inyección, perfil invitado vacío.** Abrir `#/c/sql-select-y-filtros`, marcar Visto y entrar en `#/repaso`. Elegir la segunda opción de las dos preguntas. Comparar el almacenamiento justo antes y después de «Terminar la sesión» y recargar.

| Medida | Antes de terminar | Después de terminar y recargar |
|---|---|---|
| Intentos de SQL #0 y #1 | 1 por pregunta | 2 por pregunta, con identificadores nuevos para los duplicados |
| Aciertos, intervalo y vencimiento de cada tarjeta | 1, 1 día, 17/12/2026 | 2, 6 días, 22/12/2026 |
| Actividad del 16/12 | 2 | 4 |
| Resumen al entregar | — | «2 de 2 respondidas · 4 correctas.» |

Obtuve el mismo resultado en inmediata, inmediata declarando «mucho» en ambas e interactiva acertando a la primera. En diferida, tras aceptar la confirmación, quedaron dos intentos y dos aciertos totales. Con seguridad activada y omitida en ambas, antes del cierre había dos intentos y ninguna tarjeta. Al terminar aparecieron cuatro intentos y dos tarjetas. Esto importa para la corrección del caso de seguridad pendiente.

**Extensión de la reproducción de V4.** En dos pestañas de Ana con SQL visto y seguridad activada, A eligió 1 en SQL #0. B respondió 2 cinco veces, recargando entre respuestas sin declarar seguridad. Tras declarar «mucho» en A se conservaban los cinco registros de B. A avanzó, eligió 2 en #1, declaró «mucho» y terminó. Tras recargar, los sufijos de los identificadores de #0 cambiaron de `[b5fa5, cd9f7, b39c3, fc337, bae30]` a `[cd9f7, b39c3, fc337, bae30, 4b133]`. El nuevo registro era la opción 1 con «mucho» de A. La declaración por sí sola ya respeta el historial. El cierre vuelve a insertar la respuesta expulsada.

**Causa.** [Al responder](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:7639) ya se guarda el intento. Se programa en `7655` o al declarar en `7755`. [Al agotar la cola](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:7422) inmediata e interactiva llaman a `cerrarSesion`. El bucle de [7434–7455](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:7434) vuelve a llamar a `apuntarIntento`, incrementa aciertos y programa sin distinguir los modos. El recorte a cinco de `app.js:2881` explica la expulsión. `git blame` sitúa las líneas de cierre en `dd929a9`.

**Para cerrar.** Separar el cálculo del resumen de la persistencia. Crear las respuestas diferidas al entregar. En los otros modos conservar el identificador original, programar una sola vez y definir qué sucede al avanzar sin declarar seguridad. Repetir las cinco variantes anteriores, verificar identificadores, tarjetas, actividad y resumen tras recargar, y prolongar [la regresión de historial lleno](F:/Proyectos/ProyectoServidor/aprender-v2/scripts/comprobar-ola2-regresiones.mjs:301) hasta terminar.

### 2. B1 · El modo interactivo deja una sesión sin salida

En un perfil vacío, marcar SQL como visto, entrar en Repaso y elegir el modo interactivo. Pulsar tres veces la opción 1 de SQL #0. Se lee «Llevas 3 de 3 intentos · se han agotado». En `#zona-repaso` conté **tres opciones deshabilitadas, cero botones habilitados y cero elementos `#siguiente-repaso`**. Quedaba la pregunta 2. Tras recargar persistían tres fallos SRS, factor de facilidad 1,3 y tres eventos diarios.

Con fallo y después acierto, antes incluso de terminar ya había dos actualizaciones de la tarjeta y dos eventos. Al acertar seguía visible «Llevas 1 de 3 intentos» junto a «Probar otra vez» y «Pedir una pista». Con seguridad activada, el primer fallo ya se había programado antes de declarar «mucho» en el acierto.

[La plantilla](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:7577) deshabilita las opciones agotadas. [El manejador](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:7631) registra el intento y programa también los fallos intermedios en `7655`. Al fallar vuelve a pintar en `7664` sin pasar por `revelar`, que crea y conecta el botón para seguir en `7737–7770`. La interfaz promete programar el último intento y el comentario de `7642–7649` lo especifica.

**Para cerrar.** Conservar en el historial cada elección real, actualizar la tarjeta una sola vez con el desenlace y ofrecer la salida tanto al acertar como al agotar intentos. Retirar los controles caducados. Cubrir tres fallos, fallo seguido de acierto y agotamiento con pista, con y sin seguridad. Exigir que se llegue a la segunda pregunta y al resumen.

### 3. Rutas · Los vistos fuera de orden se asignan a otros conceptos

Con Ana marqué Visto en `sql-select-y-filtros` y Dominado en `calidad-de-datos` mediante las acciones de las fichas. Abrí `#/rutas?salida=analista-de-datos` sin recargar A, después de que B eligiera Pepe y recargara. En Ana observé lo siguiente.

| Tramo | Dato real y contador correcto | Marca ✓ dibujada | Paso destacado |
|---|---|---|---|
| Tronco | SQL, posición 11, 1 de 14 | `como-estudiar` | `entorno-python` |
| Analista | Calidad de datos, posición 3, 1 de 6 | `sql-subconsultas-y-cte` | `pandas-agrupaciones-y-joins` |

El botón principal enlazaba correctamente a `#/c/como-estudiar`, que la propia lista presentaba como hecho. Comprobé el enlace de cada fila, su clase y la marca ✓ en `::before`. B mostró Pepe con 0/14 y 0/6. Al recargar A adoptó Pepe. La identidad de página y la lectura del almacén funcionan.

[El cálculo](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/v2/vistas/rutas.js:279) usa identificadores y encuentra el primer hueco. [La lista](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/v2/vistas/rutas.js:424) recibe solo la cantidad en `534` y `626`. Asigna `hecho` si `i < hechos` y `siguiente-paso` si `i === hechos`. [El CSS](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/v2/vistas/rutas.css:339) convierte esas clases en la marca y el borde. [La prueba](F:/Proyectos/ProyectoServidor/aprender-v2/scripts/comprobar-rutas.mjs:162) usa prefijos consecutivos del tronco y la salida.

**Para cerrar.** Entregar a ambas listas el conjunto de identificadores vistos o dominados. Marcar cada fila por pertenencia y destacar el primer pendiente real del tramo. Probar perfiles con huecos, desmarcado intermedio y dos pestañas. Comparar los enlaces concretos bajo `.hecho` y `.siguiente-paso` con los datos del perfil y el botón principal.

### 4. B3 · Una lectura fallida produce una copia de emergencia incompleta que se puede restaurar

**Solo con fallos simulados.** Preparé las seis claves en Ana y Pepe y una clave de bloques de P20 por perfil. Tras cambiar a Pepe en B, en A provoqué un error de cuota al responder para mostrar el aviso de emergencia. Restablecí la escritura. La descarga de control coincidió exactamente con la ordinaria de Ana. En una segunda descarga hice fallar una sola vez la tercera lectura de Ana. Se descargó un JSON de versión 1 con solo `progreso` y `srs`, sin comunicar el fallo.

Importé ese archivo en A con el flujo ordinario. La confirmación general sí avisa de que se eliminarán las claves ausentes. No indica que se había truncado la exportación. Tras confirmar se mostró «Copia importada al perfil ana: 2 claves restauradas.» y desaparecieron `pref`, `dias`, `ultimo` e `intentos` de Ana. Pepe conservó sus seis valores. Este caso es independiente de la prueba con cuota real, que pasa.

[La descarga de emergencia](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:240) captura la excepción del bucle en `249` y sigue generando el archivo. [El importador](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/v2/vistas/progreso.js:302) admite copias parciales legítimas y en `335–340` elimina las claves ausentes. No tiene forma de distinguir ambas situaciones.

**Para cerrar.** Si falla una lectura de emergencia, cancelar la generación de la copia ordinaria e informar del fallo con opción de reintentar. Si se ofrece un rescate parcial, identificarlo expresamente e impedir su importación como sustitución completa. Inyectar una excepción en cada una de las seis posiciones de exportación y comprobar que ninguna descarga truncada puede borrar el destino. Mantener el soporte para perfiles que de verdad solo tienen algunas claves.

## Comprobación transversal de B1–B7

| Caso | Resultado V5 | Evidencia adicional |
|---|---|---|
| B1 · Persistencia | **Abierto** | La relectura de `app.js:288–298,415–416,534–535,2861–2883,2890–2891,3197–3205` y la notificación de `vistas/leccion.js:36–38,175–202` conservan Lección y Repaso al alternar vistas y pestañas. La descarga de Varianza lleva identificador. Probé con Ana las opciones 1 y 2 de B, tanto en Repaso como en el quiz antiguo, desactivando la delegación de Lección solo en esos dos contextos. En las cuatro variantes coincidió todo el mapa de intentos tras declarar en A y recargar. Los bloqueantes 1 y 2 aparecen al prolongar el recorrido. |
| B2 · Perfil | **Cerrado** | `sitio/app.js:127,157,243–249,8079` fija el perfil y limita las claves. En `sitio/v2/vistas/` lo consultan `portada.js:118–123`, `leccion.js:60–70`, `progreso.js:26–46,321–324,472`, `proyecto-detalle.js:111–120,666` y `rutas.js:205–225`. Pasaron Inicio, P20 abierto antes o después del cambio, Lección, y exportación normal y de emergencia. Con lectura completa comparé los seis valores de ambas descargas de A tras cambiar B a Pepe. Ninguna contenía bloques de P20 ni datos de Pepe. |
| B3 · Importación | **Importación ordinaria correcta en los casos probados. Abierta la exportación de emergencia** | `sitio/v2/vistas/progreso.js:180–318,321–372,404–458`. 12 ciclos reales del Plan, 46 entradas inválidas aisladas y 23 fallos de lectura, escritura o borrado. La prueba de cuota real conserva 200 fichas al recargar. Véanse el detalle inferior y el bloqueante 4. |
| B4 · Navegación tardía | **Cerrado** | `sitio/v2/vistas/leccion.js:544–599` y `datasets.js:150–154,186–229`. Instalé las interceptaciones antes de navegar y esperé las solicitudes. Liberé F03 tras pintar Varianza. Permanecieron el título «Varianza y desviación típica» y su identificador en `ultimo`. El CSV de ventas terminó con `net::ERR_ABORTED` y quedaron 23 tarjetas. La batería cubrió además ida y vuelta y error tardío. |
| B5 · SQL | **Cerrado** | `sitio/v2/sql/motor-sql.js:184,290–293` y `sitio/v2/vistas/leccion.js:421–478,508–538`. Diez ejecuciones de los cinco editores en una pestaña, dos referencias correctas y siete negativas comprobadas con resultados del motor. |
| B6 · Python | **Cerrado en el ciclo de vida probado** | `sitio/v2/python/bloque-python.js:93–159,179–204` y `sitio/v2/vistas/leccion.js:42–46,544–550,594–599`. La batería cubre cierre interior, reapertura, constructor fallido y salida. Adicionalmente cerré con el botón exterior, provoqué un fallo síncrono de `postMessage` y salí a Temario durante otra ejecución. Conté 1, 2 y 3 terminaciones acumuladas, con cero trabajadores vivos en cada corte. Botón reutilizable y foco devuelto. |
| B7 · Teclado | **Cerrado en los controles previstos** | `sitio/v2/vistas/progreso.js:146–150,388–399,415–421,438–445`, `leccion.js:246–258`, `temario.js:206,256–259`. Tab desde Exportar llegó a Importar. Intro en el quiz enfocó el veredicto con `role=status`. Intro en Siguiente mantuvo el foco en la paginación en «Página 2 de 20». Los tres destinos mostraron contorno sólido de 3 px. Pasaron cancelación, cuota, `aria-pressed` y Avanzado con 199 conceptos, incluidos 40 expertos. |

### Copias, duraciones y recuperación

- En invitado y Ana elegí desde [Plan](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:5631) cada duración de 0,5, 1, 1,5, 2, 3 y 4 horas. Contesté en Varianza, descargué la copia de cada duración, cambié las horas antes de importar y restauré el archivo descargado sin editar. Tras recargar coincidieron todas las cadenas de cada copia y la duración en **12/12** ciclos. [La validación](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/v2/vistas/progreso.js:261) separa las horas de los contadores enteros.
- **46/46 rechazos** antes de confirmar, sin modificar los datos de estudio de Ana o Pepe. Probé por separado 7 variantes de progreso y práctica, 14 de SRS, 11 de intentos, 11 de preferencias, 2 de actividad diaria y 1 de última ficha. Incluyen fechas imposibles, campos obligatorios ausentes, días duplicados, seis intentos, horas negativas o en texto, booleanos falsos como cadenas y modos inválidos. La batería añade versión incorrecta, valor nulo y clave ajena.
- **23/23 fallos aislados al confirmar**. Fallé cada una de las seis lecturas previas, las seis escrituras, cinco borrados de una restauración solo de preferencias y seis escrituras omitidas silenciosamente. Comparé las doce cadenas de ambos perfiles y el foco en el aviso de error. El estado anterior se conservó en todos. El ensayo independiente del bloqueante 4 falla durante la descarga.
- Una copia válida solo de preferencias eliminó las cinco claves ausentes y devolvió «1 clave restaurada» en ambos perfiles. Los textos explican el alcance de las seis claves y la sustitución en `progreso.js:141–147,426–429`.

### D-055 y contenido

[La decisión D-055](F:/Proyectos/data-school/DECISIONES.md:138), [la ficha](F:/Proyectos/ProyectoServidor/aprender-v2/contenido/f03/sql-select-y-filtros.md:100), `.verificacion/sql-select-y-filtros--01.sql:4–7`, `--03.sql:4–7` y [el ejercicio](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/v2/vistas/leccion.js:421) comparten el empate. Cuatro de los cinco pares de scripts coinciden en bytes. El tercero solo difiere en dos tildes de un comentario de la línea 16.

DuckDB-WASM devolvió, en orden, `[2, Luis, 80, 2024-01-06, NULL]` y `[5, Luis, 45.25, 2024-01-06, NULL]`. La referencia obtuvo «Correcto» al principio y al final. Las siete negativas obtuvieron «aún no cumple» sin error de motor. Comprobé los resultados de importe «error», fecha con «xyz», orden 5 y 2, columna omitida, `AND 1=0`, `= NULL` e importe numérico convertido a texto. Ejecuté los bloques 1 a 5 dos veces cada uno y comprobé el estado `listo` en los diez casos.

**467/465 confirmado de forma independiente.** Comparé rutas relativas y bytes de los 467 Markdown en `conceptos/f00..f12` y `contenido/f00..f12`. Coinciden. [cifras.py](F:/Proyectos/data-school/tools/cifras.py) usa las evidencias del archivo para ambas columnas, por lo que también conté directamente [el manifiesto del producto](F:/Proyectos/ProyectoServidor/aprender-v2/.verificacion/manifiesto.json). Hay 981 entradas, 981 scripts presentes, 981 salidas correspondientes en `conceptos/verificacion/salidas` y 465 conceptos distintos. Solo `fuentes-y-canales` y `rutas-de-aprendizaje` carecen de ejecución. Los seis scripts nuevos de F11 coinciden en bytes entre repositorios. Volví a ejecutar los dos de cada ficha de VPN, homelab y exposición de ficheros. Sus seis salidas coinciden tras quitar el espacio exterior.

El validador contabiliza 13 fases, 37 fichas en F11, 817 pares competencia-ficha, 1.239 preguntas y 1.499 bloques, de los que 981 son verificables. Los recuentos por nivel son 81, 187, 159 y 40.

## Diff de la ronda y miniaturas

`git diff d7f45ce..41e1cfc` comprende un commit, cinco archivos, 91 inserciones y 65 eliminaciones. Revisé los cinco. [Rutas](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/v2/vistas/rutas.js:205) sustituye el selector de demostración por el perfil de página, lee Visto o Dominado y escapa el nombre. [El CSS](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/v2/vistas/rutas.css:402) presenta la etiqueta. [El verificador](F:/Proyectos/ProyectoServidor/aprender-v2/scripts/comprobar-rutas.mjs:162) usa almacenamiento real y recarga. Pasan el tronco completo, elección de salida, progreso parcial, P66 y móvil. Falta cubrir el bloqueante 3.

Los mapas de [catálogo](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/v2/vistas/proyectos.js:26) y [detalle](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/v2/vistas/proyecto-detalle.js:28) coinciden en los 63 identificadores P11–P73. Son **50 SVG distintos**. Recorrí seis páginas, forcé la decodificación de las 63 imágenes diferidas, contrasté cada ruta con su identificador y comprobé ancho natural positivo. Repetí la decodificación en las cuatro fichas modificadas.

| Proyecto | Figura verificada en ambas vistas | Líneas de catálogo y detalle |
|---|---|---|
| P54 · Dados | `discretas-binomial-pn-limite-y-cola.svg` | 70 y 72 |
| P58 · Membrana de un tambor | `integrales-suma-de-riemann.svg` | 74 y 76 |
| P62 · Frenada de dos pilotos | `dispersion-misma-media-dos-equipos.svg` | 78 y 80 |
| P73 · Coste del fraude | `confusion-matriz-y-prevalencia.svg` | 89 y 91 |

## Avisos no bloqueantes

1. **Concordancia.** Tras una respuesta, [Progreso](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/v2/vistas/progreso.js:135) muestra «1 respuesta de quiz registradas». Cambiar también el participio a «registrada». La frase «1 clave restaurada» ya es correcta. En `app.js:235–237` faltan la tilde de «así» y una descripción precisa de las seis claves en lugar de «todo tu progreso».
2. **Aviso de entrega diferida.** Tras seleccionar las dos respuestas correctas, la confirmación decía «Quedan 2 preguntas sin responder». Al aceptar, el resumen y el almacenamiento dieron 2/2. [El predicado](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:2798) exige `correcta` booleana y los borradores la dejan en `null` hasta entregar en `7615–7619,7668–7674`. Contar elecciones presentes al comprobar los pendientes.
3. **Miniaturas y restos de demostración.** Las figuras de P58 y P62 ilustran conceptos afines de forma indirecta. Una membrana y dos curvas de frenada serían más precisas. En `rutas.js:173–191,275–277` quedan los estados de muestra y una función sin uso. El encabezado de `scripts/comprobar-rutas.mjs:2` aún menciona el estado de ejemplo.
4. **Cobertura.** Instalar las interceptaciones antes de abrir F03 y CSV en `scripts/comprobar-ola2-regresiones.mjs:698–700,740–742`, y exigir que se observe la solicitud. En `775–785` exigir un resultado SQL y el veredicto negativo, porque la batería acepta también un error del motor. En `449–462` se escriben horas directamente. Es preferible cambiar el selector y comprobar el valor restaurado.
5. **Avisos del build.** La generación advierte de campos del titular pendientes en las plantillas legales. La descripción de `package.json:5` aún habla de 459 fichas. Ninguna de las dos observaciones altera el recuento del portal.

## Puertas ejecutadas y límites

| Comando local | Resultado |
|---|---|
| `npm run build` | Correcto, 369 figuras verificadas e inventario offline resellado. Dos generaciones, 583 archivos de `web/` idénticos en rutas y bytes. |
| `node generar.mjs --validar` y `python -I tools/cifras.py <producto>` | 467/467 válidos y 465 con evidencia |
| `npm test` | Smoke de sesión, API aislada con 142 comprobaciones sin fallos y 9 recursos HTTP |
| `npm run test:ola2-regresiones` | 101/101 |
| `npm run test:ola2`, `test:v2`, `test:ola1` | 40/40, 34/34, 23/23 |
| `node scripts/comprobar-rutas.mjs`, `comprobar-proyectos.mjs`, `comprobar-portada.mjs` | 119/119, 87/87, 48/48 |
| `npm run test:sql`, `test:offline` | 24/24 y 100/100, con dos perfiles y corte real del servidor |
| `npm run test:tipografia`, `test:usabilidad`, `test:interfaz`, `test:estados` | 69/69, 131/131, 21/21, 38/38 |
| `git diff --check d7f45ce..41e1cfc` | Salida 0 |

Usé una extracción temporal de `git archive 41e1cfc` y las dependencias locales con Node 24.19.0, Playwright 1.64.1, Chromium 160.0.8195.19 sin interfaz y Python 3.12.10. La primera extracción con tar de Windows alteró nombres acentuados. Repetí la extracción con soporte UTF-8 y confirmé la igualdad de la distribución ensayada con la de una segunda extracción limpia. Las pruebas usaron servidores locales y perfiles efímeros. Los artefactos generados por las puertas, incluido el JSON de estados, se quedaron fuera de los repositorios.

El alcance es local. No comprobé el despliegue `data-school-site@deb1e58`, otros navegadores, lectores de pantalla ni la descarga completa de Pyodide desde CDN. No repetí los 981 scripts ni la puerta del lote histórico de proyectos guardados. No modifiqué el producto ni hice commit, push o despliegue. El único cambio solicitado en documentación es este informe.

**Criterio para emitir GO.** Repetir las cuatro reproducciones con las correcciones y convertirlas en regresiones que comprueben el estado final tras recargar, las identidades de las filas y la integridad del archivo descargado. Volver a ejecutar las puertas sobre el commit candidato.
