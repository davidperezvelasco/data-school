# Data School · Revisión independiente de Astra · Ola 2 · V7

## Veredicto · NO-GO

**NO-GO para cerrar la Ola 2 en `557d433` · 17 de diciembre de 2026.** La entrega diferida en invitado sobrescribe el historial local de versiones de proyecto. El riesgo afecta al trabajo ya entregado y las copias de las seis claves de estudio no incluyen ese historial. Recomiendo corregir esta pérdida de datos con prioridad antes de seguir usando Repaso diferido en invitado.

Pasan los tres recorridos originales de [V6](REVISION-ASTRA-OLA2-V6.md), las cuatro correcciones de [V5](REVISION-ASTRA-OLA2-V5.md), las 276 regresiones y todas las puertas solicitadas tras repetir dos por tiempo de espera. Las pruebas adicionales dejan **cuatro bloqueantes**.

| Prioridad | Área | Efecto reproducido en Chromium |
|---|---|---|
| P0 | B1/B2 · Historial de proyectos | En invitado, dos versiones guardadas pasan a cero tras entregar SQL. La siguiente versión vuelve a ser la 1. |
| P1 | B1 · Reapertura sin elecciones | Avanzar sin responder, cerrar la pestaña y abrir otra bloquea la primera elección. Persiste tras dos recargas. |
| P1 | B1 · Dos revisiones del mismo borrador | Una pestaña atrasada pierde una elección de la otra al avanzar, o entrega una respuesta sustituida y la califica como fallo. |
| P1 | B1 · Descarte entre pestañas | Tras aceptar el cambio de modo o empezar de cero en B, A ofrece continuar las respuestas descartadas y falla al editarlas. |

**Árboles revisados.** Producto `F:/Proyectos/ProyectoServidor/aprender-v2`, rama `v2/ola-1`, HEAD `557d433be1cd1ebe3ffb5a65b332cec8e6155cab`, base `2d2931ad212dab621aff46a7274f141f59c0f4cd`. Archivo documental `F:/Proyectos/data-school`, rama `main`, HEAD `1b3e1694c3496c93a67e284d826e7c24a81cdf3d`. Ambos limpios al inicio. El diff contiene un commit, 540 inserciones y 77 eliminaciones en [app.js](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js) y [comprobar-ola2-regresiones.mjs](F:/Proyectos/ProyectoServidor/aprender-v2/scripts/comprobar-ola2-regresiones.mjs). Contrasté el historial de [V1](REVISION-ASTRA-OLA2.md), [V2](REVISION-ASTRA-OLA2-V2.md), [V3](REVISION-ASTRA-OLA2-V3.md), [V4](REVISION-ASTRA-OLA2-V4.md), V5 y V6 con las [correcciones declaradas](OLA-2-ASTRA-CORRECCIONES.md).

## Bloqueantes y pruebas de aceptación

En las reproducciones usé contextos limpios, una sola ficha marcada como Visto en `#/c/sql-select-y-filtros` y modo diferido en `#/repaso`. Las dos respuestas correctas son 2 y 2. A y B comparten origen y perfil. Las lecturas de almacenamiento sirven para contrastar la pantalla. Ninguno de los cuatro fallos requiere corromper datos, forzar errores ni sincronizar dos clics al milisegundo.

### 1 · P0 · El examen sustituye el historial de versiones de proyecto

1. En invitado, abrir **Espacio de proyecto** en `#/proyecto` (singular). Entregar dos versiones de `analisis.md` con textos distintos. Volver a la ruta entre entregas. Recargar y comprobar dos filas con versiones 1 y 2.
2. En Repaso, contestar ambas preguntas y entregar. Examinar `localStorage["aprender.v1.entregas"]` antes de regresar al proyecto.
3. Volver a `#/proyecto` y recargar para releer el almacenamiento. Se lee «Todavía no hay entregas». Entregar el tercer texto y consultar el número asignado.

| Prueba | Antes del examen | Tras entregar y recargar el proyecto | Al entregar el tercer texto |
|---|---|---|---|
| `557d433` · invitado | Lista con 2 versiones y sus textos | Objeto de Repaso con una entrada terminada en `ec9a2`, 2 respondidas y 2 aciertos. Cero filas de proyecto | Solo versión 1. También desaparece el registro del examen |
| `557d433` · Ana | Lista con 2 versiones | Lista intacta y objeto de Repaso separado en `aprender.v1.entregas.ana` | Versiones 1, 2 y 3 |
| `2d2931a` · invitado | Lista con 2 versiones | Las dos versiones siguen presentes | Versiones 1, 2 y 3 |

**Causa.** El [perfil invitado no lleva sufijo](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:127). La [nueva clave de Repaso](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:149) coincide literalmente con el [historial de T34](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:10264). [leerEntregas y registrarEntrega](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:2570) convierten una lista en un mapa vacío y escriben el resumen en la misma clave al [entregar](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:7647). El proyecto solo muestra listas en 10277. [Versionar](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/entregas.js:79) inicia la cuenta en cero si recibe un objeto y [vuelve a escribir la lista](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:10351). La pérdida ya existe en almacenamiento antes de recargar. El código guarda el último texto en otra clave, pero no recupera las versiones anteriores. [Migración](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/migracion.js:75) también espera una lista.

**Cierre esperado.** Usar una clave exclusiva de Repaso por perfil, fuera de las seis exportables. Respetar las listas de T34 existentes y distinguir el mapa de esta versión al migrar. Repetir la prueba en invitado y Ana, comparar la lista completa antes y después, exigir 1/2/3 y conservar el registro del examen al crear la versión 3. Probar también el orden inverso y una pestaña atrasada. Una migración por sí sola no reconstruirá textos ya sobrescritos.

### 2 · P1 · Un borrador vacío impide contestar en una nueva pestaña

1. En A, sin elegir nada en la primera pregunta, pulsar Siguiente y cerrar la pestaña. Abrir Repaso en una pestaña nueva del mismo contexto, sin duplicar la anterior.
2. La primera pregunta ofrece tres opciones. Elegir 2. Desaparecen las opciones y aparece «Examen ya entregado» con el mensaje «Este examen ya se entregó o dejó de estar vigente en otra pestaña. No se han guardado cambios nuevos».
3. Recargar y repetir dos veces. Obtuve el mismo bloqueo **3/3 en invitado y 3/3 en Ana**. Persisten los mismos ids de borrador, terminados en `7b14c` y `baf5e`, con `respuestas: {}` y `entregado: false`. No hay registro de entrega, intentos, SRS ni actividad. En `2d2931a`, la nueva pestaña guardó la opción 2 y mostró una pendiente.

**Causa.** [Siguiente](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:7890) llama a guardar incluso sin elecciones. [La revisión](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:7456) exige al menos una para reanudar y solo limpia el resto si encuentra una copia en el almacenamiento de esa pestaña. La copia local vacía sobrevive al cierre. [El siguiente guardado](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:7524) genera otro id, lo compara con el que aún existe y [declara obsoleta la vista](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:7835).

**Cierre esperado.** Evitar generar un borrador bloqueante sin respuestas o reconocer y retirar de forma segura ese estado al reabrir. Cubrir también los borradores vacíos ya persistidos. Tras cerrar y abrir, la primera elección debe mantenerse al recargar y se deben poder entregar las dos preguntas una sola vez. Preservar el borrador real de otra pestaña.

### 3 · P1 · El id identifica el examen, pero no la versión de sus respuestas

**Pérdida al navegar.** En A elegir 2 en la primera pregunta. Abrir B, pulsar Continuar y dejarla en la primera. En A avanzar y elegir 2 en la segunda. Con el borrador ya en `[2,2]`, pulsar únicamente Siguiente en B. El almacenamiento pasa a `[2]` con el mismo id. Tras recargar A vuelve a haber una pendiente. Reproducido en invitado y Ana, con ids terminados en `63e58` y `4dc36`. En la base también se perdía la segunda elección.

**Calificación de una versión anterior.** Repetir desde la primera elección compartida. En A avanzar y elegir 1 en la segunda. En B avanzar y elegir 2. Verificar que la copia compartida contiene `[2,2]`. Entregar en A sin tocar otra opción, después en B y recargar. En ambos perfiles se registró `[(2,true),(1,false)]`, un acierto de dos y actividad 2. El registro único impide duplicar la entrega, pero la última corrección guardada desaparece sin advertencia de conflicto.

**Causa.** [guardar](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:7524) compara los ids y [escribirSesion](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:2606) pone una fecha nueva a todo el mapa en memoria. [Anterior y Siguiente](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:7889) escriben aun sin editar. [entregarDiferida](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:7595) lee la copia dentro del bloqueo, comprueba el id y corrige el mapa local `respuestas` en 7627–7646. Dos revisiones distintas superan el mismo control.

**Cierre esperado.** Una navegación sin edición debe conservar ambas respuestas. Comparar la revisión leída con la vigente antes de escribir y entregar. Si divergen, recuperar los cambios o pedir que se revise el conflicto antes de calificar. Probar ambos órdenes y perfiles, cambios en preguntas distintas y en la misma. Con `[2,2]` confirmado deben quedar dos aciertos, un intento e intervalo de un día por tarjeta y actividad 2 tras recargar.

### 4 · P1 · Una pestaña ofrece reanudar un descarte ya confirmado

1. En A elegir 2 en la primera. En B abrir el mismo examen, continuar, cambiar a interactiva, aceptar el descarte de una respuesta y volver a diferida. La clave compartida ya está ausente.
2. Recargar A. Se ofrece Continuar con la opción 2 marcada y una pregunta pendiente. Intentar cambiar a 1. Se muestra «Examen ya entregado» y quedan cero opciones.
3. Repetir sustituyendo el cambio de modo por «Empezar de cero» al reabrir B. Mismo resultado. **Cuatro reproducciones** entre ambos mecanismos e invitado y Ana.

**Causa.** [leerSesion](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:2596) devuelve la copia privada de A cuando falta la compartida. El [cambio de modo](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:13560) y [Empezar de cero](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:7758) retiran la copia común y la de B. El id descartado carece de marca de entrega y [revisarSesionGuardada](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:7440) acepta la copia privada. El control de vigencia la rechaza al intentar guardarla.

**Cierre esperado.** Invalidar por identidad la copia descartada en todas las pestañas. Al recargar A deben aparecer dos preguntas limpias y editables. Una sesión creada después en B debe sobrevivir a cualquier operación tardía de A. Repetir con cancelación, que sí debe permitir continuar en ambas.

## Repetición independiente de los tres casos de V6

### B1 · Entrega única con la misma cola y las mismas elecciones

En la base, A y B entregaron el mismo trabajo y al recargar quedaron dos intentos por pregunta, dos aciertos por tarjeta, intervalos de seis días y actividad 4. En el candidato verifiqué el id al elegir la primera opción, al avanzar, tras la segunda y al abrir B sobre la pregunta 2 con «Todo respondido». Antes de entregar no había intentos, tarjetas ni actividad.

Ejecuté ambos órdenes y envié los dos clics con `Promise.all` en contextos nuevos por perfil. En cada pareja hubo un resumen de entrega y un aviso de entrega previa, ambos con «2 de 2 respondidas · 2 correctas». En serie tomé la instantánea tras el primer envío y la comparé con el resultado del segundo. En simultáneo tomé el resultado conjunto. Recargué las dos pestañas y comparé los mapas completos de intentos, SRS, días y entregas. Estos son los últimos seis caracteres de cada id.

| Perfil | Orden | Borrador | Intento SQL #0 | Intento SQL #1 | Registró |
|---|---|---|---|---|---|
| Invitado | A → B | `704f14` | `339c02` | `c6567c` | A |
| Invitado | B → A | `36312b` | `21cf98` | `ecedb6` | B |
| Invitado | Simultáneo | `22b8ca` | `f00822` | `23be56` | A |
| Ana | A → B | `b4161c` | `315df8` | `4d7a4e` | A |
| Ana | B → A | `640975` | `5dbb5c` | `75196d` | B |
| Ana | Simultáneo | `25bf11` | `56aa08` | `c0e3f7` | A |

**6/6 correctos.** Quedaron los dos ids originales, un acierto e intervalo de un día por tarjeta, actividad 2 y un único registro de entrega. [Web Locks por perfil](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:2588) serializa las entregas en este Chromium. Al restaurar la copia previa y volver a entregar la misma cola obtuve ids nuevos de borrador `86b81d` y `5f88e4`, dos entradas de entrega por perfil y solo los dos intentos nuevos de estudio. En otra prueba B entregó, restauró e inició otro borrador antes del clic tardío de A. La copia nueva de B sobrevivió intacta en los dos perfiles. El fallo 3 ocurre con revisiones que comparten id.

### B1/B3 · Copia anterior y reanudación auténtica

En `2d2931a` reproduje el resumen fantasma de cero correctas, cero opciones y `entregado: true` después de importar y recargar. En el candidato descargué desde Progreso antes de responder, entregué, importé el archivo sin modificar y volví a Repaso. Probé tanto invitado como Ana.

- La descarga previa contenía `progreso`, `pref` y `ultimo`. Tras importar faltaban intentos, tarjetas, actividad y ambas copias del borrador terminado. El registro interno de entrega permaneció aparte.
- Inspeccioné las preguntas 1 y 2, antes y después de recargar. En las ocho observaciones hubo **tres opciones habilitadas por pregunta**, dos pendientes, cero elecciones y ningún resumen ni aviso de continuar. Tras contestar de verdad y recargar sí se conservó la selección y funcionó Continuar.
- Como prueba adicional introduje en los dos almacenes una copia del borrador con `entregado: true` y sin id, equivalente al formato anterior. En los dos perfiles se retiró y apareció la primera pregunta limpia. Véase [revisión de entregas](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:7440).
- Tras completar el examen, las descargas ordinarias contenían exactamente `progreso`, `srs`, `pref`, `dias`, `ultimo` e `intentos`, con sufijo `.ana` solo en Ana. [Progreso](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/v2/vistas/progreso.js:11) deja fuera borrador, sesión, registro de entrega y versiones de proyecto.

### B1 · Confirmación al cambiar de modo

En la base, con dos elecciones, el cambio a inmediata produjo cero diálogos y borró el borrador. En el candidato crucé **dos perfiles × dos destinos × una o dos elecciones**. En cada una de las ocho combinaciones cancelé, recargué, continué y acepté el mismo cambio. Fueron 16 confirmaciones.

- El [selector](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:5600) explica el descarte. El [manejador](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:13560) cuenta mediante [elegidaEnBorrador](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:2888). Los diálogos indicaron «1 respuesta sin entregar» o «2 respuestas sin entregar» y explicaron que se descartan.
- Cancelar mantuvo todos los valores comprobados, la elección 2, el id y Continuar tras la recarga. Aceptar cambió a inmediata o interactiva, retiró la sesión y el borrador correspondientes y conservó el resto del estado de estudio. Al volver a diferida y recargar quedaron dos pendientes. El fallo 4 requiere otra pestaña con copia privada.
- Comprobé también el singular «Queda 1 pregunta sin responder» al intentar entregar con una en blanco. Cancelar dejó los intentos vacíos. Tras completarla, el resumen fue 2/2. Las [regresiones nuevas](F:/Proyectos/ProyectoServidor/aprender-v2/scripts/comprobar-ola2-regresiones.mjs:711) cubren ambos órdenes, simultaneidad en invitado, restauración en Ana y el cambio en invitado. La verificación adicional amplía esos cruces.

## Cuatro correcciones de V5 y revisión transversal

| Foco de V5 | Evidencia actual |
|---|---|
| Terminar Repaso | Pasan [las cinco variantes](F:/Proyectos/ProyectoServidor/aprender-v2/scripts/comprobar-ola2-regresiones.mjs:505) de inmediata, inmediata con seguridad declarada u omitida, interactiva al primer intento y diferida. Sin duplicación al terminar y recargar. Con [historial lleno](F:/Proyectos/ProyectoServidor/aprender-v2/scripts/comprobar-ola2-regresiones.mjs:287), B conserva los cinco ids recientes en ambas opciones y el resumen de A exige exactamente una correcta. |
| Interactiva | Pasan agotamiento con pista y fallo seguido de acierto con y sin seguridad, incluida salida, programación y segunda pregunta. Además probé 1, 1, 2 en Ana. Tras los dos fallos no había actividad. Al acertar se leía «Llevas 3 de 3 intentos · acertada», solo 2 estaba seleccionada y había un evento. Tras acertar la segunda y recargar, las dos tarjetas tenían un acierto, cero fallos, intervalo 1 y actividad total 2. |
| Rutas | [131 comprobaciones](F:/Proyectos/ProyectoServidor/aprender-v2/scripts/comprobar-rutas.mjs:207). Con huecos, solo SQL figuró hecho en el tronco y solo Calidad de datos en Analista. Primeros pendientes `como-estudiar` y `sql-subconsultas-y-cte`. El botón enlazó al primero. Pasan desmarcado intermedio, dos perfiles en pestañas distintas, tronco completo, salidas y móvil. [La vista](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/v2/vistas/rutas.js:185) usa Visto o Dominado por id del perfil. |
| Copia de emergencia | [Seis fallos de lectura](F:/Proyectos/ProyectoServidor/aprender-v2/scripts/comprobar-ola2-regresiones.mjs:983) en las seis posiciones. Ninguna descarga parcial, aviso visible y valores intactos. El reintento produjo las seis cadenas originales de Ana, sin claves de Pepe ni globales. |

| Área | Resultado de la revisión del candidato |
|---|---|
| B1 · Persistencia | Abierta por los casos documentados. Pasan Lección → Repaso, misma pregunta y preguntas distintas en dos pestañas, seguridad por id, historial de cinco, sincronización Visto/Dominado y cálculo de próxima tarjeta elegible. |
| B2 · Perfil de página | [El perfil se fija al cargar](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:127). Con B en Pepe, A mantiene el enlace de Ana en Inicio, escribe su bloque en P20 y conserva su perfil en Lección, Rutas, Progreso y exportación. La colisión del punto 1 afecta a la clave global de versiones, distinta de los bloques de P20. |
| B3 · Copias | Pasan restauración de claves ausentes, confirmación y cancelación, rechazo de versión, tipos, rangos, fechas y perfiles ajenos, seis fallos de lectura previa, reversión al fallar la segunda escritura y cuota real de Chromium con 200 fichas. Pasan importar → responder → exportar → reimportar y las duraciones de 0,5, 1 y 1,5 horas del Plan. [Aplicación y reversión](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/v2/vistas/progreso.js:321). |
| B4 · Navegación tardía | [Pruebas con peticiones interceptadas](F:/Proyectos/ProyectoServidor/aprender-v2/scripts/comprobar-ola2-regresiones.mjs:1274). SQL → Varianza → SQL, error tardío sin sustituir ni marcar Varianza y CSV lento sin desplazar el catálogo. |
| B5 · SQL | Motor y ejercicio D-055 correctos en los casos detallados a continuación. |
| B6 · Python | [Ciclo de vida](F:/Proyectos/ProyectoServidor/aprender-v2/scripts/comprobar-ola2-regresiones.mjs:1395). Cerrar durante la ejecución devuelve el foco, reabrir permite ejecutar, el fallo síncrono de Worker no bloquea el botón y desmontar termina el trabajador. |
| B7 · Teclado y estados | Importar y cancelar devuelven el foco, el veredicto del quiz lo recibe y paginar lo conserva. Avanzado anuncia 199 con los 40 expertos. Pasan última ficha abierta, panel offline único, estados y contraste. |

## D-055, contenido y miniaturas

**SQL.** La [decisión D-055](F:/Proyectos/data-school/DECISIONES.md:138), la [ficha](F:/Proyectos/ProyectoServidor/aprender-v2/contenido/f03/sql-select-y-filtros.md:98) y el [ejercicio](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/v2/vistas/leccion.js:421) comparten el empate. Ejecuté los cinco editores dos veces por editor en la misma página. Las diez ejecuciones llegaron a `listo`. Antes y después, la consulta con `ciudad IS NULL ORDER BY fecha, id` devolvió «Correcto» con las filas `[2, Luis, 80, 2024-01-06, NULL]` y `[5, Luis, 45.25, 2024-01-06, NULL]`, en ese orden. El motor devolvió tabla y el comprobador rechazó convertir el importe a texto. La batería rechazó además `= NULL`, id descendente, omitir ciudad, `AND 1=0`, importe «error» y fecha con sufijo. Los cinco scripts SQL coinciden entre archivo y producto salvo dos tildes de un comentario en la línea 16 del tercero.

**467/465.** Comparé las rutas relativas y los bytes de las 467 fichas Markdown en ambos árboles. Todas coinciden. El [manifiesto](F:/Proyectos/ProyectoServidor/aprender-v2/.verificacion/manifiesto.json) contiene 981 entradas para 465 conceptos. Encontré los 981 scripts en ambos repositorios y sus 981 salidas en el archivo. Solo quedan fuera `fuentes-y-canales` y `rutas-de-aprendizaje`. Los seis scripts de VPN, homelab y exposición de ficheros de F11 coinciden línea a línea. El validador contó 13 fases, 37 fichas en F11, 817 pares competencia-ficha, 1.239 preguntas y 1.499 bloques, de los que 981 son verificables.

**Proyectos.** [Catálogo](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/v2/vistas/proyectos.js:26) y [detalle](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/v2/vistas/proyecto-detalle.js:28) coinciden en 63 asignaciones y 50 SVG distintos. Decodifiqué las imágenes de las seis páginas de resultados, con 63 enlaces únicos y ancho natural mínimo de 683 píxeles. En los cuatro detalles revisados comprobé la misma ruta y decodificación correcta.

| Proyecto | Archivo SVG en catálogo y detalle | Ancho natural |
|---|---|---|
| P54 | `discretas-binomial-pn-limite-y-cola.svg` | 1.029 px |
| P58 | `integrales-suma-de-riemann.svg` | 741 px |
| P62 | `dispersion-misma-media-dos-equipos.svg` | 914 px |
| P73 | `confusion-matriz-y-prevalencia.svg` | 1.077 px |

## Puertas ejecutadas en el candidato

| Puerta | Resultado |
|---|---|
| `npm run build` | Pasa. Integridad de 369 figuras, 23 conjuntos e inventario offline resellado |
| `node generar.mjs --validar` | Pasa. 467/467 válidos |
| `python -I tools/cifras.py F:\Proyectos\ProyectoServidor\aprender-v2` | Pasa. 467/465 en ambos árboles y 63 ZIP |
| `npm test` | Pasa. Sesión, API aislada con 142 comprobaciones y 0 fallos, 9 recursos HTTP |
| `npm run test:ola2-regresiones` | 276/276 |
| `npm run test:ola2` | 40/40 |
| `npm run test:v2` | 34/34 |
| `npm run test:ola1` | 23/23 |
| `npm run test:sql` | 24/24 |
| `npm run test:offline` | 100/100, dos perfiles y corte real de servidor |
| `npm run test:tipografia` | 69/69 |
| `npm run test:usabilidad` | 131/131 |
| `npm run test:interfaz` | 21/21 |
| `npm run test:estados` | 38/38 al repetir |
| `node scripts/comprobar-portada.mjs` | 48/48 al repetir |
| `node scripts/comprobar-rutas.mjs` | 131/131 |
| `node scripts/comprobar-proyectos.mjs` | 87/87 |
| `git diff --check 2d2931a..557d433` y `git diff --check` | Salida 0, sin incidencias |

Estados y Portada agotaron los 30 segundos de `page.goto` en la primera ejecución con otras tareas en curso. Repetí ambos comandos en serie sin modificar código, aserciones ni tiempos de espera. Las dos puertas terminaron con salida 0. En las sondas propias repetí el tramo de Ana tras un tiempo de espera de navegación y el control de proyecto en la base tras rechazos de conexión local. Los resultados de la tabla proceden de los comandos del producto.

## Avisos no bloqueantes y alcance

- **Aviso de cambio de cola.** Tras guardar una respuesta SQL, marcar Varianza como vista y volver a Repaso, la cola cambió de dos a cinco preguntas. En ambos perfiles se descartó la sesión por huella distinta, como prevé el código, pero no se explicó el descarte. Medí cero elementos `#sesion-descartada`. [componerColaRepaso](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:7415) sobrescribe `ultimaRevision` en 7425 antes de que [la vista](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:7743) pueda pintar el motivo. Conservar el motivo y comprobar el texto al cambiar de cola.
- **Cobertura.** Añadir los cuatro recorridos anteriores a las pruebas automáticas. La prueba simultánea actual recrea la cola borrando tres claves directamente. La prueba independiente empleó una exportación e importación real. Conviene conservar ambas variantes. El bloqueo depende de Web Locks. [La alternativa sin esa API](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:2588) no serializa pestañas y [el resultado de registrarEntrega](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:7647) no se comprueba ante un fallo de escritura. No doy por verificados esos entornos.
- **Presentación y compilación.** Las imágenes de P58 y P62 siguen siendo referencias indirectas. Quedan campos de titular pendientes en las plantillas legales. La primera extracción con tar de Windows alteró nombres acentuados. Utilicé una extracción limpia con Python para las compilaciones y los resultados de esta revisión.
- **Método y límites.** Compilé extracciones temporales de ambos commits con `git archive`, dependencias locales, Node 24.19.0, Playwright 1.64.1, Chromium 160.0.8195.19 sin interfaz y Python 3.12.10. Repetí en la base los controles indicados. La referencia de despliegue facilitada es `data-school-site@fc58daa`. La revisión es local y no certifica GitHub Pages, otros motores, lectores de pantalla, la carga completa de Pyodide desde CDN ni el lote de proyectos guardados. La paridad de contenido no implica reejecutar los 981 scripts.
- **Integridad del trabajo.** Servidores y contextos de prueba cerrados, extracciones y artefactos temporales retirados. El [JSON de estados](F:/Proyectos/ProyectoServidor/aprender-v2/docs/revision-ui/estados-2026-11-13.json) del producto conserva el blob de HEAD `0379c87590071bfc740563cc374385ee81d7d1d0`. Sin cambios de producto, commit, push ni despliegue. El único cambio documental es este informe.

**Criterio para GO.** Conservar las versiones de proyecto y los registros de examen en ambos órdenes, permitir la reapertura sin elecciones, impedir sobrescrituras y calificaciones obsoletas, y retirar de todas las pestañas los borradores descartados. Repetir después los tres casos originales de V6, las cuatro correcciones de V5 y las puertas de la tabla sobre el siguiente candidato.
