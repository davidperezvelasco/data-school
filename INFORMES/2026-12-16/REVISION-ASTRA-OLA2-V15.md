# Data School · Verificación independiente de Astra · Ola 2 · V15

**18 de diciembre de 2026 · NO-GO para cerrar la Ola 2 en `2efffe2`.** Pasan las **17 puertas** y las **443 regresiones**. Hay **siete bloqueantes, tres P0 y cuatro P1**, agrupados por la operación que requiere corrección. Los siete casos originales de [V14](REVISION-ASTRA-OLA2-V14.md) pasan en ambos perfiles. Al combinar acciones admitidas por la interfaz con cuota real, aún se pierde historial, se vuelve a programar una tarjeta y se altera una copia recién restaurada. Siguen abiertos B1 y la coordinación de B3 con Repaso.

| Frente de V14 | Resultado en el candidato | Qué impide cerrar |
|---|---|---|
| 1 · Cinco intentos | Pasan el segundo intento fallido y la cuota con margen 900. También pasan los cortes previos a la tarjeta si se conserva alguna prueba. | Puede desaparecer la última prueba de aplicación o fallar su lectura (§1). |
| 2 · Heredado sin id | Una sola calificación con el paquete publicado anterior. Si falla la asignación o su comprobación se aplaza la entrega. | Cambiar de modo antes de asignar el id omite la confirmación y deja vigente el examen (§4). |
| 3 · Cambios tras el corte | Se bloquean las elecciones de ambas preguntas y se recupera el detalle original. | Un reinicio desde otra vista o la importación de una copia dejan el diario descoordinado (§2–3). |
| 4 · Vista antigua en blanco | Rechazo tras una o dos lecturas fallidas al montar. No se crea examen ni se califica. | El caso en blanco queda corregido. Una copia privada sin época puede cruzar el mismo descarte (§7). |
| 5 · Descarte | Pasan retirada y marca fallidas juntas, y la cuarta lectura fallida de V14. B no califica en esas pruebas. | El cambio de modo ignora el fallo de descarte. La quinta lectura y la verificación doble de época exponen otros fallos (§4–5). |
| 6 · T34 | El borrador sobrevive al desmontaje con y sin Web Locks en condiciones normales. | Una lectura fallida permite sobrescribir el texto guardado (§6). |
| 7 · Primera elección privada | Se recupera y entrega una vez, tanto liberando cuota antes de recargar como después. | Una lectura fallida borra la única copia o permite recuperar una obsoleta, según cuándo falle (§7). |

## Entorno y preparación reproducible

Realicé las sondas de los siete apartados en **invitado y Ana**, en contextos nuevos de Chromium, con HTTP en `127.0.0.1`, service worker bloqueado y Web Locks salvo indicación. A y B son pestañas del mismo contexto. En invitado falta `aprender.perfil`. En Ana vale `ana`. Las claves abreviadas llevan el prefijo `aprender.v1.` y, para Ana, el sufijo `.ana`. T34 usa claves globales. Los ejemplos de ids muestran los seis últimos caracteres del UUID.

- En `#/repaso` partí de `progreso = {"sql-select-y-filtros":{"visto":true}}` y `pref = {"repasoDia":20,"objetivoDia":20,"modoRespuesta":"diferida"}`. Para [2,2], elegir 2, Siguiente pregunta, 2. Verificar el id y las respuestas en `borrador`. #0 y #1 son las preguntas de esa ficha. El registro es `repaso.entregas` y la copia privada es `sessionStorage["aprender.v1.sesion" + sufijo]`.
- **Cuota real.** Buscar por bisección entre 0 y 6 000 000 el máximo M que admite `localStorage.setItem("aux.relleno", "x".repeat(n))`. Margen N significa dejar M − N caracteres. Liberar significa retirar solo `aux.relleno`. Recalcular M en cada llenado. Las cifras dependen del navegador. Antes de continuar, contrastar el estado persistido que se indica en cada caso.
- **Corte de referencia.** Con margen 900, pulsar Entregar y esperar el aviso. Quedan el registro pendiente [2,2], el intento y la tarjeta de #0, sin #1 ni actividad. El diario `repaso.efectos` acredita el intento de #0. Con margen 600 quedan el registro y ese intento, sin tarjeta ni diario. Liberar antes de continuar. En las variantes inyectadas lancé una excepción solo en el método, clave y ordinal indicados, delegando el resto a los métodos nativos. Los casos de cuota pura no interceptan el almacenamiento.

## 1 · P0 · La última prueba de un intento expulsado puede perderse o ignorarse

1. Preparar [2,2] en A. Abrir cinco pestañas en `#/c/sql-select-y-filtros` y esperar sus cuestionarios antes de entregar. Provocar el corte con margen **600** y liberar.
2. En las cuatro primeras lecciones pulsar la primera opción de #0, por orden. Recalcular M y dejar **5** caracteres libres. Contestar igual en la quinta. Retirar el relleno. La lista se ha recortado y la tarjeta refleja cinco fallos. Faltan `repaso.efectos` y `repaso.intentos.aplicados`.
3. Recargar A dos veces. La entrega sigue pendiente. Pulsar Entregar y recargar dos veces más. Se confirma 2/2, con actividad 2. Se reinserta el intento del examen y se pierde el primero de los cinco de Lección.

| Perfil | M inicial y M antes del quinto clic | Cinco ids antes del reintento | Después del reintento y de recargar |
|---|---|---|---|
| Invitado | 5 219 921 y 5 218 443 | d2b4e2, 6af1b5, 5dffb7, 62d0fe, 838723 | 6af1b5, 5dffb7, 62d0fe, 838723, examen c21c65 |
| Ana | 5 219 955 y 5 218 465 | f2248f, 1de89e, befa51, 795d95, 87c3f0 | 1de89e, befa51, 795d95, 87c3f0, examen abbd90 |

**6/6 pérdidas en tres variantes.** Además de cuota pura, repetí sin el segundo llenado y fallando solo el primer `setItem(repaso.intentos.aplicados)` de la quinta lección. El resultado fue idéntico. En la tercera variante sí se guardó la prueba. Falló únicamente su segundo `getItem` al arrancar A. La primera lectura localizó el efecto, la segunda lo dio por ausente y la recuperación automática ya desplazó el primer id, sin pulsar Entregar.

[Lección recorta y escribe antes de guardar la prueba](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/v2/vistas/leccion.js:199). [Su escritura silencia el error](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/v2/vistas/leccion.js:79). El diario inicial [puede no caber](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:2902). [Una excepción al leer la prueba devuelve un mapa vacío](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:2800) y [la recuperación reinserta](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:2886). Conservar una prueba verificable hasta el cierre, antes de perder la última referencia. Ante una lectura incierta, aplazar la decisión de reinsertar.

## 2 · P0 · Reiniciar desde B durante una entrega parcial duplica SRS y pierde actividad

1. Crear [2,2] en A y abrir B en Repaso con ese mismo id y el botón Empezar de cero. Cortar A con margen **900** y liberar. Dejar A abierta sin recargar.
2. Pulsar Empezar de cero en B. La época avanza a 1 y desaparecen el borrador y los efectos del diario. El registro de A sigue pendiente y la tarjeta #0 ya cuenta un acierto.
3. En B contestar [2,2] y entregar. Se crea otro id. Antes de recargar hay dos aciertos en #0 y uno en #1. B ha sustituido `ultimaEntrega` en #0.
4. Recargar A dos veces. Persisten **dos entregas completas de 2/2, cuatro intentos, tres aciertos en #0, dos en #1 y actividad 2**. Los pares de ids A/B fueron cc405e / 41f170 en invitado y d16cf2 / f102bc en Ana. Con cuatro respuestas calificadas deberían constar cuatro unidades de actividad y dos aciertos por tarjeta.

Reproduje el mismo resultado fallando solo el segundo `setItem(intentos)` de A, aun cuando el diario sí acreditaba la tarjeta. Con margen 600 quedan dos aciertos por tarjeta pero actividad 2 para cuatro respuestas. Si tras el corte de 900 B solo contesta 1 en #0 y acepta el blanco, quedan tres intentos, actividad 2 y dos aciertos más un fallo en #0 para dos intentos de esa pregunta. **8/8 inconsistencias** entre las cuatro variantes.

[Empezar de cero](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:8819) permite retirar un examen ya comprometido. [La limpieza](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:3288) borra sus pruebas y [el arranque](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:2980) aún resuelve el pendiente. [La tarjeta](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:2916) solo conserva la marca de B. El [máximo entre actividad actual y base más respuestas](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:2948) absorbe la actividad de la otra sesión. Excluir reinicios de una entrega con efectos hasta resolverla y contabilizar la aportación de cada id una sola vez. El cambio de modo también ofrece descartar tras el corte y luego completa el examen al repintar, en ambos perfiles.

## 3 · P0 · Una copia válida restaurada durante la entrega deja una calificación incompleta

1. Abrir B en `#/progreso` antes del corte. Crear [2,2] en A y exportar desde B. La descarga auténtica contiene las dos claves presentes, progreso y preferencias.
2. Cortar A con margen 900 y liberar. En la vista B ya abierta seleccionar esa descarga y confirmar la importación. Verificar «2 claves restauradas». No hay intentos, tarjetas ni actividad. Siguen el registro pendiente y el diario de A.
3. Recargar A dos veces. Aparece un registro completo con dos aciertos y actividad 2. **Solo existe el intento de #1**. Hay una tarjeta por pregunta. Id 5c7230 en invitado y c04b45 en Ana.
4. Repetir con el fallo del segundo `setItem(intentos)`. Ahora el diario también acredita la primera tarjeta. **Faltan tanto el intento como la tarjeta de #0**, con la misma calificación de 2/2.

**4/4 restauraciones alteradas tras recargar.** Como control, al importar después de una entrega completa los dos perfiles conservan la copia restaurada sin intentos, tarjetas ni actividad y sin reabrir el examen. [Progreso sustituye las claves de estudio](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/v2/vistas/progreso.js:321) y [anuncia éxito](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/v2/vistas/progreso.js:372). La [recuperación](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:2992) confía en pruebas de un estado que la importación ya sustituyó. Coordinar la confirmación de importación con Repaso en el perfil destino. Resolver primero el pendiente o aplazar la restauración con aviso, y comprobar que la copia aceptada sigue íntegra tras recargar. Mantener los diarios fuera del fichero exportado.

## 4 · P1 · Cambiar de modo puede dejar calificable el examen que debía descartarse

**Con id y cuota real.** Crear [2,2], recargar A y abrir B sobre ese id. Dejar margen **35**. En A seleccionar Inmediata y aceptar el aviso de que se descartan las dos respuestas. Verificar que tanto la pantalla como `pref.modoRespuesta` pasan a inmediata. La época sigue a cero, quedan las dos copias y no existe entrada de descarte. Liberar y pulsar Entregar en B. **2/2 calificaciones del mismo id**, b36776 y 8758e2, con dos intentos, dos tarjetas y actividad 2 tras dos recargas. Sin rellenar, en ambos perfiles se retira el borrador, avanza la época y B es rechazada.

**Heredado, sin fallos ni cuota.** Crear [2,2] con el paquete anterior indicado en los controles de V14, cerrar la creadora y abrir A y B con el candidato. En A elegir Inmediata. **No se pide confirmación**. La lista de descartadas recibe un id privado, pero el borrador sin id permanece y la época no cambia. B entrega con 2/2 en ambos perfiles, ids 017f67 y a975cc. Repetí con margen 35 y B también calificó.

[Al montar se crea un id local](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:8180). [El selector busca ese id](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:14835) y no encuentra el borrador heredado. Si el id sí coincide, [ignora el resultado de la limpieza](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:14864) y [persiste el modo](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:14875) aunque [no quepa el diario](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:3244). Vincular la confirmación al borrador vigente también al migrar, comprobar la retirada bajo reserva y cancelar el cambio con aviso si no se puede garantizar.

## 5 · P1 · La renovación puede avanzar dos contadores o rechazar a la propia vista reiniciada

Crear [2,2], recargar A y abrir B. Contar los `getItem(repaso.epoca)` de A desde Empezar de cero, sin otras lecturas de prueba antes del clic. La cuarta lectura de la [regresión añadida](F:/Proyectos/ProyectoServidor/aprender-v2/scripts/comprobar-ola2-regresiones.mjs:3844) ahora comprueba la escritura principal. La lectura que actualiza la vista se ha desplazado.

| Excepción en A | Resultado en invitado y Ana |
|---|---|
| Solo cuarta lectura | Reintenta, queda `1\|0`, se retira el examen y B no califica. |
| Solo quinta lectura | Queda `1\|0` y la interfaz vuelve a la primera pregunta. Elegir 1 en la propia A da «Este examen ya se entregó o dejó de estar vigente». No guarda la elección. B también queda bloqueada. |
| Cuarta y quinta lecturas | La escritura principal ya ha tenido éxito. También se escribe la alternativa. Tras un único clic, Entregar en B y dos recargas quedan **`1\|1`** y una sola marca de descarte. B no califica. |

En la última fila conté dos incrementos físicos, sin observar dos exámenes calificados. [La alternativa](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:2738) se activa también al no poder verificar una escritura que sí ocurrió. En la segunda fila [el manejador conserva la época antigua](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:8846) y [la primera elección se rechaza](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:8271). Devolver al manejador la generación verificada por el descarte. Si la escritura se hizo y falta confirmarla, reconciliarla antes de avanzar otro contador.

**Controles del diario.** Fallar juntos `removeItem(borrador)` y `setItem(repaso.descartadas)` deja el id cubierto por `repaso.descarte`. Intentar entregar en B antes de recargar A completa la limpieza sin calificar ni volver a renovar. También pasan la retirada fallida sola y la alternativa por excepción de escritura principal. Si fallan ambas escrituras de época o la primera escritura del diario, Empezar de cero avisa de fallo y sigue vigente el examen original. El cambio de modo del §4 no comunica ese fallo.

## 6 · P1 · T34 sobrescribe el borrador más reciente cuando falla su lectura

1. Abrir `#/proyecto` y retener `navigator.locks.request("aprender.v1.t34", …)` con una promesa controlada. Enviar `analisis.md` con texto `original`. Unos 700 ms después cambiar a `nuevo.md` y `nuevo texto sin enviar`. Pulsar Guardar borrador y comprobar `#/proyecto/guardado` y ambos valores en `aprender.v1.entrega-borrador`.
2. Ir a `#/temario` y esperar a que desaparezca `#form-proyecto`. Desde ese momento hacer fallar **solo la primera lectura** de `aprender.v1.entrega-borrador`. Liberar la reserva. Esperar `#/proyecto/entregado`, inspeccionar ambas claves y recargar.
3. Repetir sin Web Locks, con `navigator.locks` no disponible y `aprender.v1.bloqueo.t34 = {token:"ajeno",expira:Date.now()+2400}` antes de enviar. Guardar y navegar antes del vencimiento.

**4/4 pérdidas** entre ambos perfiles y reservas. La versión 1 es la original, como corresponde. El borrador también vuelve a `analisis.md` y `original` con un sello posterior. Recargar muestra los campos antiguos. **4/4 controles sin la excepción** mantienen la versión original y el borrador nuevo, incluido su sello.

[La lectura devuelve `undefined`](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:11522), [la comparación responde que no hay edición nueva](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:11533) y [la salida de éxito sobrescribe](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:11614). Reintentar la lectura y preservar el borrador existente mientras no se pueda comprobar qué revisión es posterior.

## 7 · P1 · La época desconocida borra una copia privada vigente o admite una obsoleta

**Pérdida al recargar.** En A llenar hasta M, elegir 2 por primera vez y verificar el aviso, la ausencia de `borrador` y la copia privada con [2], id, `sinCompartir:true` y época `0|0`. Liberar. Al recargar esa pestaña fallar solo el primer `getItem(repaso.epoca)`. En **2/2** se elimina la única copia, ids 6e0341 y 38e965. No hay elección, registro ni descarte. La época real no cambió. [La comprobación de la sesión](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:3172) decide eliminarla antes del [reintento de montaje](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:8220).

**Recuperación obsoleta.** Repetir el llenado, esta vez fallando solo el **segundo** `getItem(repaso.epoca)` desde el primer clic en 2. La reserva comprobó la época, pero [al escribir la copia se vuelve a leer](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:3198). Verificar `sinCompartir:true` y `epoca:null`. Liberar. En B crear [2,2], recargar y pulsar Empezar de cero. Verificar época 1 sin borrador. Recargar A con métodos nativos, pulsar Entregar y aceptar la pregunta en blanco. **2/2** recuperan y califican la elección anterior al reinicio, ids 3a8d87 y 6a2aba. Quedan un intento, una tarjeta, actividad 1 y época 2. [La comparación omite la diferencia si la época privada es nula](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:3173).

**Controles.** Sin las excepciones, liberar antes o después de recargar conserva y entrega el id una sola vez en 4/4. Si falla la segunda elección, [2,2] también sobrevive en ambos perfiles. Con época conocida, tras el descarte de B no reaparece la copia de A. Si B mantiene otro id vigente, prevalece ese borrador. Guardar la época ya verificada bajo reserva. Ante incertidumbre, conservar la copia aparte y bloquear la calificación hasta comprobar su vigencia.

## Controles adicionales de los siete frentes de V14

- **Historial.** Con las cinco lecciones del §1 comparé los ids completos y su orden antes y después de dos recargas. Pasaron **10/10** entre margen 900, segundo intento fallido, primera escritura SRS fallida, margen 700 sin tarjeta pero con diario y margen 600 sin tarjeta ni diario pero con prueba de expulsión. Quedaron en #0 un acierto y cinco fallos, en #1 un intento, una entrega completa y actividad 2.
- **Identidad heredada.** En la pestaña creadora serví únicamente `assets/paquete.js` de la [publicación anterior `d4b50af`](https://github.com/davidperezvelasco/data-school-site/commit/d4b50afb460fb46030e79e8bec4849500d42d565). Comprobé que se solicitó ese paquete, blob `284634b713397e4bada844260155aab252cecf35`, y contiene exactamente una vez los bytes de `sitio/app.js` de `2d2931a`. Generó [2,2] sin id ni revisión. Cerré la creadora y abrí A y B con el candidato antes de entregar. Corté A al segundo intento o con margen 960 para incluir el coste del id, liberé y entregué en B. B rechaza su id local distinto. Tras dos recargas queda un solo id, un intento y un acierto por pregunta y actividad 2 en **4/4**. Pasaron también **2/2** con el id quitado expresamente al borrador actual y **4/4** con id intacto.
- **Asignación fallida.** En la [asignación bajo reserva](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:8543) probé margen cero, fallo del primer `setItem(borrador)` y fallo del segundo `getItem(borrador)` posterior a escribir la identidad. En los dos primeros se conserva el original sin id. En el tercero ya hay id persistido. En **6/6** se conserva [2,2], se avisa sin registro ni intentos y reintentar en A completa una vez.
- **Edición congelada.** Intenté cambiar #1 a 1 y recargar, o volver a #0, elegir 1 y reintentar. Repetí con márgenes 900 y 600 y con la segunda escritura de intentos fallida. **12/12** conservan [2,2], rechazan el cambio y terminan 2/2 sin discrepancias. Se comprueban [la negativa del editor](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:8924) y [el detalle congelado](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:8403).
- **Vista en blanco.** Abrí A y B sin responder, fallando solo en B la primera lectura de época o las dos primeras. Completé A, recargué, descarté, recargué y elegí 1 en la B antigua. En **4/4** no se creó borrador ni se calificó. Con dos fallos se pide recargar y tampoco se admite Entregar. Las variantes de descarte, T34 y copia privada se detallan en §5–7.
- **Interrupciones sin trabajo intermedio.** Capturé el estado real de `localStorage` después de cada una de las 19 mutaciones de una entrega correcta por perfil. Reproduje cada estado en un contexto nuevo sin sesión privada, abrí Repaso, entregué si seguía pendiente y recargué dos veces. **38/38** con una entrega completa, un intento y un acierto por pregunta, actividad 2, sin borrador, época 1 y una marca. Solo el corte tras el primer registro, antes del primer efecto, necesitó el clic. Se incluyen escrituras y limpieza de ambos diarios. Son capturas reproducidas, sin matar Chromium.

## Revisión transversal

Contrasté las [correcciones declaradas](OLA-2-ASTRA-CORRECCIONES.md) con las regresiones ejecutadas en el candidato. Los controles históricos de la tabla proceden de las puertas. Las pruebas adicionales se describen por separado.

| Antecedente | Qué pasó y qué queda acotado |
|---|---|
| [V5](REVISION-ASTRA-OLA2-V5.md) | Cierre ordinario y seguridad conservan los cinco ids. Interactiva sale al acertar o agotar. Rutas y copia de emergencia pasan. La recuperación diferida del §1 tiene otra vía de recorte. |
| [V6](REVISION-ASTRA-OLA2-V6.md) | Entrega única con id en ambos órdenes y simultánea. Restaurar después de completar y cambiar de modo con espacio e identidad funcionan. Límites en §3–4. |
| [V7](REVISION-ASTRA-OLA2-V7.md) | Separación de T34 y Repaso, primera elección, borrador vacío y navegación con edición ajena. |
| [V8](REVISION-ASTRA-OLA2-V8.md) | T34 atrasado, migración, primeras elecciones compatibles y protección de un examen posterior. |
| [V9](REVISION-ASTRA-OLA2-V9.md) | Envíos solapados, migración cruzada, fusión, revisión remota y rechazo de colas distintas. |
| [V10](REVISION-ASTRA-OLA2-V10.md) | Cambios durante el aviso, reintento T34 y coordinación sin Web Locks. |
| [V11](REVISION-ASTRA-OLA2-V11.md) | Lección y descarte durante el diálogo, dos reinicios, registro migrado y operaciones sin reserva. |
| [V12](REVISION-ASTRA-OLA2-V12.md) | Cuota parcial, primeras lecturas, reserva caducada y descartes simultáneos. |
| [V13](REVISION-ASTRA-OLA2-V13.md) | Segunda lectura SRS conserva cuatro aciertos, un fallo, cuatro repeticiones e intervalo 13. Pasan época con borrador vigente y edición T34 montada. |
| [V14](REVISION-ASTRA-OLA2-V14.md) | Pasan las 50 comprobaciones añadidas desde [la primera de las siete series](F:/Proyectos/ProyectoServidor/aprender-v2/scripts/comprobar-ola2-regresiones.mjs:3584). Las variantes de §1–7 amplían esos casos. |

- **B1.** Pasan Lección → Repaso, escrituras ordinarias en dos pestañas y seguridad por id. Fallan los cruces de recuperación, reinicio y descarte descritos arriba.
- **B2 y B3.** Pasan aislamiento Ana/Pepe en Inicio, Proyectos y Progreso, destino y confirmación de importación, rechazo de tipos y fechas inválidos, reversión con cuota real y 200 fichas, seis fallos de lectura de emergencia, reimportación y Plan de 0,5, 1 y 1,5 horas. En una sonda independiente cambié a Pepe desde B tras el corte de A y descargué la copia de emergencia desde A. En invitado y Ana coincidieron byte por byte las cuatro claves presentes de las seis permitidas, progreso, SRS, preferencias e intentos. No se incluyeron los diarios, otras identidades ni T34. La restauración durante el pendiente falla en §3.
- **B4, B6 y B7.** Pasan SQL → Varianza → SQL, fase con error tardío y CSV lento. Python recupera foco, permite reabrir, trata la excepción síncrona de Worker y termina trabajadores al salir. Pasan foco de importación, veredicto, paginación, estados y contraste. Avanzado suma 199 con expertos.
- **B5 y [D-055](F:/Proyectos/data-school/DECISIONES.md:138).** Coinciden la [ficha](F:/Proyectos/ProyectoServidor/aprender-v2/contenido/f03/sql-select-y-filtros.md:100) y el [ejercicio](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/v2/vistas/leccion.js:443). Ejecuté dos veces los cinco editores en una página, 10/10 en estado `listo`. Antes y después, `SELECT id, cliente, importe, fecha, ciudad FROM pedidos WHERE ciudad IS NULL ORDER BY fecha, id` dio Correcto con Luis, fecha 2024-01-06, ciudad nula, ids 2 y 5 e importes 80 y 45,25. La puerta rechaza `= NULL`, orden inverso, columna omitida, cero filas, importe no numérico y fecha con sufijo.
- **[Rutas](F:/Proyectos/ProyectoServidor/aprender-v2/scripts/comprobar-rutas.mjs:224).** Con huecos solo se marcan SQL en el tronco y Calidad de datos en Analista. Siguen Cómo estudiar y SQL subconsultas y CTE. Pasan botón, fila destacada, desmarcado intermedio, perfiles simultáneos y móvil.
- **Miniaturas.** Forcé la decodificación de las seis páginas y de los 63 detalles. Coinciden URL y ancho natural en 63/63 pares, con 50 recursos distintos y un mínimo de 683 px. P54, P58, P62 y P73 dieron 1029, 741, 914 y 1077 px.
- **Contenido.** Las 467 fichas de F00–F12 coinciden por ruta y bytes. El [manifiesto](F:/Proyectos/ProyectoServidor/aprender-v2/.verificacion/manifiesto.json) contiene 981 ficheros distintos para 465 conceptos. Existen los scripts en ambos árboles y sus 981 salidas documentales. Solo difieren dos tildes en el comentario de [SQL, línea 16](F:/Proyectos/ProyectoServidor/aprender-v2/.verificacion/sql-select-y-filtros--03.sql:16) al comparar por líneas. Quedan sin evidencia ejecutada `fuentes-y-canales` y `rutas-de-aprendizaje`. El validador cuenta 13 fases, 37 fichas en F11, 817 pares competencia-ficha, 1239 preguntas y 1499 bloques. Los 63 ZIP compilados pasan la lectura y verificación CRC de todas las entradas.

## Puertas y reproducibilidad

**17/17 con código de salida 0** sobre la extracción temporal. Node 24.19.0, Python 3.12.10, Playwright 1.64.1 y Chromium 160.0.8195.19. Extraje `git archive 2efffe2` con Python y UTF-8 fuera de ambos repositorios. Usé las dependencias instaladas del producto a través de un enlace en el padre temporal. Las puertas regeneraron sus artefactos en la extracción.

| Comando | Resultado |
|---|---|
| `npm run build` | 369 figuras, 23 conjuntos, inventario offline resellado |
| `node generar.mjs --validar` | 467/467 |
| `python -I F:/Proyectos/data-school/tools/cifras.py .` | 467/465 en ambos árboles y 63 ZIP |
| `npm test` | Sesión, API aislada 142/142 y 9 recursos HTTP |
| `npm run test:ola2-regresiones` | 443/443 |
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

Producto `v2/ola-1` y rama remota en `2efffe28726f1c0096c4b236859479b1bc34dc6f`, padre `b61b174820fea4dcc0b8bd5ae56a51c4b876035a`. Documentación `main` en `515ad3b27da2ed5229b604dfa9341e220cf00ce9`. Revisé el diff de los tres ficheros, 1025 inserciones y 115 eliminaciones. Pasan `git diff --check b61b174..2efffe2` y `git diff --check`. El producto permanece limpio. Este informe es el único cambio documental de la revisión. Sin commit, push ni despliegue.

## Publicación comprobada en lectura

La rama remota `main` del [sitio publicado](https://davidperezvelasco.github.io/data-school-site/) apunta a [`7634ff6102784468229ec20fad334e015db54279`](https://github.com/davidperezvelasco/data-school-site/commit/7634ff6102784468229ec20fad334e015db54279). Los controles `build`, `report-build-status` y `deploy` terminaron en `success` para ese SHA. Contrasté el árbol Git de ese commit en el repositorio local de publicación con la salida del [proceso de compilación](F:/Proyectos/ProyectoServidor/aprender-v2/scripts/publicar-github-pages.ps1:19).

| Fichero | Blob Git | Coincidencias |
|---|---|---|
| [Aplicación](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js) | `9fb87c56c1bebff03023537f6a7ac530fb9c95e6` | Git, árbol local, extracción, compilación, publicación y [Pages](https://davidperezvelasco.github.io/data-school-site/assets/app.js) |
| [Lección](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/v2/vistas/leccion.js) | `72f7125b69d0a7fee083d71356109cbdea657080` | Git, árbol local, extracción, compilación, publicación y [Pages](https://davidperezvelasco.github.io/data-school-site/v2/vistas/leccion.js) |
| [Regresiones](F:/Proyectos/ProyectoServidor/aprender-v2/scripts/comprobar-ola2-regresiones.mjs) | `2df9a4893360cd78e62c74698d00f9a136939c53` | Git, árbol local y extracción ejecutada |
| [Paquete cargado por el índice](F:/Proyectos/ProyectoServidor/aprender-v2/web/index.html:152) | `221a2f511bb5866a5d0bdc903ad60d8d231597ef` | Compilación limpia, publicación y [Pages](https://davidperezvelasco.github.io/data-school-site/assets/paquete.js). Contiene una vez los bytes de la aplicación |

Los **583/583** archivos locales de `web/` coinciden con el commit publicado, que añade `.gitattributes`, `.nojekyll` y `README.md`. El build del archivo Git coincide en **577/583**. Las hojas de estilo de Lección, Progreso, Rutas y Temario coinciden al normalizar CRLF a LF. Cambian también `datos/offline.js` y `arbol-servicio.js`. Los inventarios difieren en esas cuatro entradas y la versión. Comprobé los 473 SHA-256 de cada árbol. Descargué de Pages los tres JavaScript de la tabla, el índice, el inventario y el service worker. Los seis dieron HTTP 200 y el blob del commit publicado. La publicación corresponde al candidato con la salvedad de finales de línea descrita.

## Avisos no bloqueantes y decisión

- La [prueba de segunda lectura SRS](F:/Proyectos/ProyectoServidor/aprender-v2/scripts/comprobar-ola2-regresiones.mjs:3385) sigue esperando el vencimiento fijo 2026-12-31. Conviene fijar el reloj o calcular la fecha esperada desde el día de la prueba.
- La compilación avisa de datos pendientes del titular. La verificación técnica de miniaturas deja abierta la adecuación temática de P58 y P62.
- No se probaron otros motores, lectores de pantalla, la carga completa de Pyodide desde CDN ni la reejecución de los 981 scripts. La comparación completa del sitio se hizo contra el árbol publicado, con seis descargas directas de la CDN.

**Decisión final · NO-GO.** Priorizar la prueba de expulsión, la exclusión de reinicios mientras haya efectos aplicados y la coordinación con la restauración de copias. Cubrir después el cambio de modo, la renovación de época, la comparación de revisiones de T34 y la validación de la copia privada. Incorporar las variantes de §1–7 en ambos perfiles, verificar el estado persistido después de recargar y repetir las 17 puertas sobre el siguiente candidato.
