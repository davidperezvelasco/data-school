# Data School · Verificación independiente de Astra · Ola 2 · V13

**18 de diciembre de 2026 · NO-GO para cerrar la Ola 2 en `c9bd503`.** Pasan las **17 puertas** y las **384 regresiones**. B1 sigue abierto. Una sola excepción de lectura puede reiniciar el historial de una tarjeta y otra puede hacer desaparecer un examen vigente. Un fallo doble al confirmar deja un registro completo sin resultados. En T34 se pierde la edición realizada durante la espera incluso cuando el envío tiene éxito.

| Frente de [V12](REVISION-ASTRA-OLA2-V12.md) | Qué se ha corregido | Qué impide cerrar |
|---|---|---|
| 1 · Entrega y cuota | Con las dos elecciones persistidas, los 16 ensayos de cuota terminan íntegros al primer intento o al reintentar. | La recuperación de efectos parciales duplica intentos o pierde el borrador. Una reversión fallida puede dejar un registro completo vacío. |
| 2 · Lecturas | Pasan los primeros fallos desde el clic y el doble fallo sobre la primera escritura del registro. | Fallan la segunda lectura de SRS y la lectura de época al montar la vista. |
| 3 · Descartes | **10/10** pares simultáneos con una retirada, una renovación y un único ganador. | Si falla la retirada o la escritura de época, una vista anterior vuelve a poder crear la sesión. |
| 4 · Reserva y trabajo en curso | Se rechazan caducidad, plazo agotado y pérdida de titularidad. El agotamiento de la espera conserva el texto. Funciona la entrega sin id al recuperarse todas las escrituras. | T34 pierde la edición si consigue la reserva. Repaso puede calificar sin persistir la elección o invalidarla tras liberar espacio. |

## 1 · P0 · La entrega no se recupera de todos los estados intermedios

**Preparación común.** Contextos limpios de Chromium, invitado y Ana, SQL SELECT y filtros como única ficha vista, modo diferido, opción 2 en ambas preguntas. Las claves abreviadas llevan `aprender.v1.` delante y el sufijo del perfil cuando corresponde. Comprobé los mapas tras recargar, además de los mensajes.

### Cuota real con borrador íntegro · Pasa

Usé el [relleno binario de V12](REVISION-ASTRA-OLA2-V12.md) después de verificar las dos elecciones. Precargué una entrega previa, un intento y una tarjeta de Varianza y una respuesta en otro día. Sin interceptar métodos de almacenamiento, calculé la longitud máxima de `aux.relleno` en caracteres ASCII y le resté cada margen. Retiré solo el relleno, recargué, reintenté si seguía pendiente y volví a leer.

| Margen | Resultado en ambos perfiles |
|---|---|
| 0, 220, 580 | **6/6** rechazos recuperables. Mismo id y elecciones [2,2], registro y estudio previos intactos. Un clic tras recargar completa la entrega. |
| 1050, 1200, 1280, 1350, 1800 | **10/10** entregas íntegras al primer intento. |

En los 16 finales hay una sola entrada nueva completa del id esperado, dos intentos SQL, dos tarjetas con un acierto cada una y actividad 2 en el día. Se conservan Varianza, la actividad anterior y el registro previo. También reintenté con margen 580 sin recargar en ambos perfiles y obtuve 2/2. La [regresión añadida](F:/Proyectos/ProyectoServidor/aprender-v2/scripts/comprobar-ola2-regresiones.mjs:3003) simula la segunda escritura fallida de intentos.

### Fallos de verificación y reversión · Bloqueante

Precargar `repaso.entregas` con una entrada previa completa. Interceptar únicamente las operaciones indicadas desde el clic. Dejar que todos los demás accesos usen el método nativo. Repetí cada fila en ambos perfiles.

| Punto de fallo | Estado y resultado |
|---|---|
| Tras la primera escritura del registro, fallan su relectura y la escritura de restauración | **Pasa V12.** El id queda pendiente sin intentos. Tras recargar hay opción de continuar y el reintento produce un intento por pregunta. |
| Dejar pasar las dos escrituras del registro. Fallar el primer `getItem` posterior a la segunda y el tercer `setItem` del registro | **2/2 pérdidas.** El aviso dice que sigue pendiente. Queda el id como `completa` con dos aciertos, sin intentos, SRS ni actividad. Recargar retira [2,2] y avanza la época de 1 a 2. Ids terminados en `0e4719` y `5c427b`. |
| Sin historial inicial de intentos, fallar el segundo `setItem(intentos)` y el `removeItem(intentos)` de la reversión | **2/2 duplicaciones.** Queda un intento de SQL #0. Recargar y reintentar deja dos intentos de #0 y uno de #1, dos tarjetas y actividad 2. Ids terminados en `d5dce5` y `ec6037`. |

[La reversión](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:7939) sigue restaurando las otras claves aunque no haya podido restaurar el registro. Si [la confirmación final](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:8033) sí se escribió, se pueden retirar todos sus efectos y conservar la marca definitiva. [La recuperación](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:7665) confía en esa marca. En el reintento [se generan nuevos ids de intento](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:3173) sin reconciliar los ya aplicados para el mismo examen.

### Reapertura de cortes intermedios · Bloqueante

Capturé el contenido exacto de `localStorage` en cuatro puntos de una entrega que acabó 2/2. Reproduje cada captura en un contexto nuevo sin sesión privada. Es una simulación de interrupción mediante estados observados, sin provocar un cierre físico del navegador. Los ocho resultados coinciden por punto entre invitado y Ana.

- Tras el primer intento, se puede continuar. Entregar duplica SQL #0, igual que en el fallo doble.
- Tras la primera tarjeta o la primera actualización de actividad, desaparece el borrador. Queda el registro pendiente con solo una pregunta aplicada y actividad 0 o 1. La tarjeta recién programada altera la cola. [La comparación de huella](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:7674) descarta el examen antes de resolver la entrega.
- Justo antes de escribir `completa`, están todos los efectos. Se retira el borrador y el registro sigue pendiente.

**Criterio de cierre.** Resolver el estado pendiente antes de recalcular o invalidar la cola. Identificar cada efecto por sesión y pregunta, recuperar o revertir de forma verificable y conservar una vía de reintento hasta comprobar el conjunto. Una entrada definitiva debe corresponder al resultado íntegro. Añadir cortes tras cada escritura, incluida la última, y comprobar que el segundo intento de entrega no modifica de nuevo el estudio.

## 2 · P1 · Dos lecturas aún autorizan pérdida de datos

**Controles.** Al fallar por separado el primer acceso desde Entregar a `borrador`, `repaso.epoca`, `intentos`, `srs` o `dias`, en **10/10** ensayos se conserva el id con [2,2] y el registro previo. Tras recargar, el reintento produce exactamente un intento por pregunta. Las regresiones también conservan los datos previos de Varianza.

**SRS de la propia pregunta.** Precargar solo SQL #0 con tres aciertos, un fallo, tres repeticiones, intervalo 5, factor 2,5, tres días y vencimiento 2026-01-01. Fallar únicamente la **segunda** lectura de `srs` desde el clic. La primera, que toma la instantánea, tiene éxito. Repetí el ensayo y el control en ambos perfiles.

| Tras recargar | Aciertos / fallos | Repeticiones / intervalo | Días | Vencimiento |
|---|---|---|---|---|
| Control | 4 / 1 | 4 / 13 | 4 | 2026-12-31 |
| Excepción de lectura | 1 / 0 | 1 / 1 | 1 | 2026-12-19 |

La interfaz confirma 2/2. [Programar](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:3502) relee con valor por defecto vacío. [La verificación](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:8000) excluye las preguntas respondidas al comparar con el mapa original y contrasta su tarjeta con el cálculo que ya partió de cero. Calcular el resultado esperado desde la instantánea validada o rechazar la operación si falla esa relectura.

**Época al reabrir.** Guardar una respuesta, recargar, pulsar Empezar de cero, responder [2,2] y comprobar época 1. En la siguiente carga, lanzar una sola vez al leer `repaso.epoca`. La vista ofrece continuar. Pulsar Entregar con las lecturas ya operativas. **En ambos perfiles** se declara obsoleta la vista, desaparece el examen, la época sube a 2 y no queda ningún intento ni entrega. [Al montar](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:7756) se convierte la lectura fallida en 0. [Al entregar](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:8070) se limpia el mismo id válido. Una época desconocida debe impedir limpiar y permitir volver a leer.

## 3 · P1 · Descarte serializado con recuperación incompleta

Con Web Locks abrí el mismo examen recuperado en dos pestañas, alineé los clics sobre `#descartar-sesion` a un instante común 180 ms después y conté las llamadas nativas sin cambiar su resultado. En cinco pares por perfil, **10/10**, una sola pestaña retiró el borrador y escribió época 1. Pulsé 1 primero en la perdedora y después 2 en la ganadora. Solo esta última creó el nuevo examen y se recuperó el 2 al recargar. Ganaron ambas posiciones en distintos ensayos.

**Fallo de almacenamiento.** Abrir A y B en blanco, dejar B sin tocar, resolver [2,2] en A, recargar A y descartar. Fallar por separado en A la retirada de `borrador` o la escritura de `repaso.epoca`. Recargar A, elegir 1 desde la antigua B y volver a cargar A.

- Con la retirada fallida, el aviso pide reintentar pero el id ya figura en descartadas. [La lectura posterior](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:2589) elimina el borrador sin avanzar la época.
- Con la escritura fallida, [la retirada ya se ejecutó](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:2834). Tampoco hay avance de época.
- **4/4** veces B pudo crear y A recuperó su 1. En ambos controles sin excepción, B fue rechazada y no creó nada.

Hacer recuperables en conjunto la marca de descarte, la retirada y el cambio de época. El reintento debe terminar una sola renovación y las vistas antiguas deben seguir bloqueadas.

## 4 · P1 · Edición de T34 e identidad del borrador

**Reserva sin Web Locks.** Probé HTTP local con `ds13.test` resuelto a 127.0.0.1 solo para Chromium. Comprobé contexto no seguro y ausencia de `navigator.locks`. En ambos perfiles la entrega conservó [2,2] sin aplicar resultados al cambiar el titular justo antes de la última lectura, vencer el token al escribirlo o retrasar el temporizador de adquisición a 21.000 o 31.200 ms. Con reloj real, las dos esperas cortas rechazaron por plazo y las largas por caducidad. [Los controles de titularidad y tiempo](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:2750) funcionan en estas reproducciones.

**T34.** En `#/proyecto`, reservar `aprender.v1.bloqueo.t34` con un token ajeno, enviar `analisis.md` y `original`. A los 700 ms cambiar los campos editables a `nuevo.md` y `nuevo texto sin enviar`. Repetir en ambos perfiles.

| Fin de la espera | Resultado |
|---|---|
| Token ajeno durante 50 s | El rechazo a los 20.124 y 20.115 ms preserva ambos campos nuevos incluso al recargar. Sin historial. |
| Token ajeno durante 1,8 s, éxito posterior | La versión 1 contiene correctamente el envío original. **El formulario y el borrador vuelven también al original. Se pierde lo editado** en los dos perfiles, sin inyección de errores. |
| Mismo plazo breve y fallo al leer o escribir el historial | En los cuatro casos vuelve el original y tras recargar quedan los campos vacíos. |

[El manejador de fallo de coordinación](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:11041) toma los valores vigentes. [Las salidas de la operación protegida](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:11015) siguen usando los valores del clic. Mantener el envío original como versión y la edición posterior como borrador, o impedir que se edite durante el envío.

**Entrega sin id.** Fallar solo la primera escritura de la reserva de Repaso, elegir 2 y pulsar Entregar directamente tras recuperar la reserva. Aceptar la pregunta pendiente. En los dos perfiles observé el borrador, el registro pendiente del mismo id, el intento y la confirmación, en ese orden. Tras recargar quedan una tarjeta, actividad 1 y época 1.

Repetir haciendo fallar además la escritura de `borrador` durante Entregar. En ambos perfiles hay un registro completo y una calificación **sin borrador compartido al escribir el intento y sin avance de época**. [Escribir sesión](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:2804) guarda la copia privada e ignora el resultado de [escribir la compartida](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:218). [La comprobación previa a la entrega](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:8152) recibe éxito.

**Variante con cuota real y Web Locks.** Llenar el almacenamiento antes de la primera elección. Elegir 2, comprobar el aviso y la elección en la copia privada, retirar el relleno y pulsar Entregar. En ambos perfiles el examen se declara obsoleto y desaparece sin registro. Si la cuota se agota justo antes de la segunda elección, la copia privada tiene [2,2] y la compartida solo [2]. Al liberar espacio y entregar se atribuye el cambio a otra pestaña inexistente. Aceptando ambos avisos se registra 1/2. En esta última variante hay confirmación explícita de la pregunta en blanco. Propagar el fallo real de guardado y reintentar la edición local pendiente antes de sustituirla o calificarla.

## Revisión transversal

Contrasté las [correcciones declaradas](OLA-2-ASTRA-CORRECCIONES.md) y los antecedentes con la batería completa ejecutada en el candidato. Los resultados siguientes proceden de las puertas salvo donde indico la comprobación adicional.

| Antecedente | Controles favorables |
|---|---|
| [V5](REVISION-ASTRA-OLA2-V5.md) | Se conservan los cinco ids recientes en las dos variantes, sin reinserción al finalizar. Interactiva tiene salida tras agotar o acertar. Pasan los seis fallos de lectura de la copia de emergencia y el reintento íntegro. |
| [V6](REVISION-ASTRA-OLA2-V6.md) | Entrega única en ambos órdenes y simultánea, restauración de copia previa y confirmación o cancelación de cambio de modo. |
| [V7](REVISION-ASTRA-OLA2-V7.md) | Registros separados de T34 y Repaso, primera elección recuperada, borrador vacío editable y navegación sin sobrescribir respuestas remotas. |
| [V8](REVISION-ASTRA-OLA2-V8.md) | T34 atrasado, primeras elecciones compatibles, última opción explícita y protección de un examen posterior. |
| [V9](REVISION-ASTRA-OLA2-V9.md) | Versiones de T34 solapadas, migración cruzada, fusión de primeras elecciones, aviso de cambio y rechazo de colas incompatibles de dos y cinco preguntas. |
| [V10](REVISION-ASTRA-OLA2-V10.md) | Cambios durante el aviso, reinicio, validación y reintento de T34 sin edición intermedia, conservación del origen en migración y solapamiento breve sin Web Locks. |
| [V11](REVISION-ASTRA-OLA2-V11.md) | Lección durante la confirmación, descarte en el diálogo, dos reinicios, protección del registro migrado y rechazo de operaciones sin reserva. |

- **B1 queda abierto.** Pasan la transición ordinaria de Lección a Repaso, la seguridad declarada por id y los controles anteriores. Persisten los fallos de los apartados 1 a 4.
- **B2 y B3.** Pasan aislamiento de perfiles en Inicio, Proyectos y Progreso, validación y reversión de importaciones, cuota con 200 fichas y Plan de 0,5, 1 y 1,5 horas. En pruebas adicionales cambié a Pepe desde otra pestaña y forcé el aviso con cuota real. Descargué una copia de invitado y otra de Ana. Las seis claves de cada una coincidieron byte por byte con los valores de su perfil para progreso, SRS, preferencias, días, último e intentos. El historial global de T34 y el registro de Repaso quedan fuera de estas copias.
- **B4, B6 y B7.** Pasan SQL → Varianza → SQL, error tardío y CSV lento. Python devuelve el foco y admite reapertura, gestiona la excepción síncrona de Worker y termina trabajadores al salir. Pasan los controles de foco de importación, veredicto y paginación, estados y contraste. Avanzado anuncia 199 con expertos.
- **B5 y [D-055](F:/Proyectos/data-school/DECISIONES.md:138).** Contrasté la [tabla de la ficha](F:/Proyectos/ProyectoServidor/aprender-v2/contenido/f03/sql-select-y-filtros.md:100) con el [comprobador](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/v2/vistas/leccion.js:425). Ejecuté dos veces cada uno de los cinco editores en una página, diez resultados «listo». Antes y después, `WHERE ciudad IS NULL ORDER BY fecha, id` dio «Correcto» con Luis, fecha 2024-01-06, ciudad nula, ids 2 y 5 e importes 80 y 45,25. Pasan los rechazos de `= NULL`, orden inverso, columna omitida, cero filas, importe no numérico y fecha con sufijo.
- **[Rutas](F:/Proyectos/ProyectoServidor/aprender-v2/scripts/comprobar-rutas.mjs:207).** Con huecos, solo SQL aparece hecho en el tronco y solo Calidad de datos en Analista. Los primeros pendientes son Cómo estudiar y SQL subconsultas y CTE. Pasan coincidencia de botón y fila, desmarcado intermedio, dos pestañas y móvil.
- **Miniaturas.** Forcé la decodificación de las seis páginas y de los 63 detalles. Coinciden URL y ancho natural en 63/63 pares, con 50 recursos distintos y un mínimo de 683 px. P54, P58, P62 y P73 dieron 1029, 741, 914 y 1077 px.
- **467/465.** Idénticas rutas y bytes de las 467 fichas en ambos árboles. El [manifiesto](F:/Proyectos/ProyectoServidor/aprender-v2/.verificacion/manifiesto.json) contiene 981 ficheros distintos para 465 conceptos. Leí los 981 scripts de ambos árboles y comprobé la existencia de sus 981 salidas documentales. Al normalizar líneas, solo difieren dos tildes en un comentario de `sql-select-y-filtros--03.sql`. Sin evidencia ejecutada quedan `fuentes-y-canales` y `rutas-de-aprendizaje`. El validador cuenta 13 fases, 37 fichas en F11, 817 pares competencia-ficha, 1239 preguntas y 1499 bloques.

## Puertas, reproducibilidad y límites

**17/17 con código 0** sobre la extracción temporal corregida.

| Comando | Resultado |
|---|---|
| `npm run build` | 369 figuras, 23 conjuntos, inventario offline resellado |
| `node generar.mjs --validar` | 467/467 |
| `python -I F:/Proyectos/data-school/tools/cifras.py .` | 467/465 en ambos árboles y 63 ZIP |
| `npm test` | Sesión, API aislada 142/142 y 9 recursos HTTP |
| `npm run test:ola2-regresiones` | 384/384, 18 más que V12 |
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

Producto `v2/ola-1` en `c9bd503cc112265a95ba90d11a7e7249781cd3bf`, padre `8bb5c017aa4bf995f4a5a407b9dfbcb887165ae6`. Documentación `main` en `d1a9c8088a185a155f0a13b574b6bdde95f27383`. Revisé el diff de [aplicación](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js) y [regresiones](F:/Proyectos/ProyectoServidor/aprender-v2/scripts/comprobar-ola2-regresiones.mjs), 585 inserciones y 66 eliminaciones. Pasan `git diff --check 8bb5c01..c9bd503` y `git diff --check` en producto. El blob de la aplicación en Git, la extracción y la compilación coincide en `68d146c2e4d163699b5828b2eeeaa8695b419de2`.

Node 24.19.0, Python 3.12.10, Playwright 1.64.1 y Chromium 160.0.8195.19. La primera extracción con tar de Windows dejó inaccesible una figura con tilde. Reextraje el archivo de Git mediante Python con UTF-8 y repetí el build antes de ejecutar las puertas. Descarté una primera sonda de T34 que consumió la excepción al inspeccionar el historial y repetí la serie sin esa lectura. Las pruebas, el build y las sondas se ejecutaron fuera de los dos repositorios.

El despliegue comunicado es `data-school-site@9d515a0`. La revisión es local. No comprobé la publicación remota, otros motores, lectores de pantalla, la carga completa de Pyodide desde CDN ni la reejecución de los 981 scripts. Producto limpio. Único cambio documental de esta revisión, este informe. Sin cambios de código, commit, push ni despliegue.

## Avisos no bloqueantes y decisión

- «Examen ya entregado» sigue apareciendo también para vistas obsoletas sin calificación. Conviene distinguir las causas.
- Al rechazar por plazo o por excepción de verificación, [la liberación de la reserva](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:2756) puede quedar pendiente hasta que caduque el token propio.
- El build avisa de datos pendientes del titular. La concordancia técnica de las imágenes no resuelve la relación temática indirecta de P58 y P62.

**Decisión final · NO-GO.** Priorizar la recuperación de entregas parciales y el cálculo de SRS a partir de datos fiables. Para cerrar, incorporar los casos de pérdida y duplicación anteriores, verificar la época y la edición vigente también en los caminos de error y repetir las 17 puertas en verde.
