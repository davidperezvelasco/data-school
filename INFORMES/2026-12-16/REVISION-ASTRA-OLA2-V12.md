# Data School · Verificación independiente de Astra · Ola 2 · V12

**18 de diciembre de 2026 · NO-GO para cerrar la Ola 2 en `8bb5c01`.** Pasan las 17 puertas y las 366 regresiones. Con cuota real y una sola pestaña, Repaso da por entregado un examen de dos aciertos, retira el borrador y deja cero o un intento según el espacio disponible. Liberar espacio y recargar no recupera lo perdido. Reproducido en invitado y Ana, con Web Locks y sin interceptar las operaciones de almacenamiento. Basta para mantener abierto B1.

| Frente de [V11](REVISION-ASTRA-OLA2-V11.md) | Resultado en V12 |
|---|---|
| 1 · Confirmaciones | **Pasa la reproducción original.** Sin bloqueo durante el diálogo. Se conservan Lección, descartes completados y cambios sucesivos. Una lectura fallida todavía puede borrar el borrador o datos de estudio. |
| 2 · Época e identidad | **Pasan los dos órdenes secuenciales.** Con clics simultáneos ambas vistas se atribuyen la misma retirada y renuevan su época. |
| 3 · Registro y reintento | **Pasan 12/12 fallos aislados del registro.** Fallan la cuota tras escribir el registro y la recuperación si también falla la reversión. |
| 4 · Sin Web Locks | **Pasan la espera ordinaria, las excepciones y el cambio de token.** Se admite una reserva caducada. Se pierde texto escrito en T34 mientras espera. Tras fallar la primera reserva, Entregar puede omitir el registro. |

## 1 · P0 · Se confirma una entrega incompleta con cuota real

**Preparación común.** Chromium, contexto nuevo por prueba, sin service worker. Antes de abrir `#/repaso`, dejar ausente `aprender.perfil` o fijarlo a `ana`. Usar sufijo vacío o `.ana` en las claves de estudio. Fijar `aprender.v2.esquema` a `{"version":2}`, `aprender.v1.progreso` a `{"sql-select-y-filtros":{"visto":true}}` y `aprender.v1.pref` a `{"repasoDia":20,"objetivoDia":20,"modoRespuesta":"diferida"}`. Elegir 2 en ambas preguntas. Comprobar el id y las dos respuestas de `aprender.v1.borrador`.

1. Antes de pulsar «Entregar el examen», buscar el máximo de caracteres ASCII que admite una clave auxiliar. En un contexto desechable usé lo siguiente, variando `libres` por ensayo.

```js
const libres = 220
let lo = 0, hi = 6000000
while (lo + 1 < hi) {
  const mid = (lo + hi) >> 1
  try {
    localStorage.setItem("aux.relleno", "x".repeat(mid))
    lo = mid
  } catch { hi = mid }
}
localStorage.setItem("aux.relleno", "x".repeat(lo - libres))
```

2. Entregar. Leer el resumen, el registro, el borrador, intentos, SRS y días. Quitar solo `aux.relleno`, recargar y comprobar de nuevo. Los márgenes son diferencias respecto al máximo del ensayo, no una estimación universal de bytes.

| Margen | Pantalla y registro | Estado persistente en ambos perfiles |
|---|---|---|
| 0 | Rechazo explícito, sin registro | Mismo borrador. Tras liberar espacio y reintentar, dos intentos y dos tarjetas. |
| 220 | «2 de 2 respondidas · 2 correctas», registro 2/2 y aviso general de guardado | **0 intentos, 0 tarjetas**, actividad 2, sin borrador. |
| 580 | Mismo resultado y aviso | **1 intento y 1 tarjeta**, solo SQL #0, actividad 2, sin borrador. |
| 1.050 y 1.800 | 2/2 | Dos intentos y dos tarjetas. |

Los dos márgenes intermedios fallaron en las dos series de cada perfil, **8/8 pérdidas**. En la segunda serie los ids terminaban en `f037c9` y `4d63d7` con 220, y `fda46f` y `646e4d` con 580. La copia de emergencia abarca los valores persistidos de seis claves. No incluye el examen retirado.

**Causa.** [Registrar la entrega](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:7984) precede ahora a los efectos del estudio. [Escribir](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:218) informa del error, pero [apuntarIntento](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:3156) y [programar](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:3516) ignoran el resultado. [El cierre](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:8004) retira el borrador incluso después de fallar esas escrituras. El aviso general es real, pero el alumno ya no puede reintentar esa entrega.

**Para cerrar.** Tratar registro, intentos, tarjetas, actividad y retirada como una operación recuperable. Verificar los efectos antes de marcar la entrega definitiva. Si algo falla, conservar las elecciones y permitir un reintento idempotente por sesión y pregunta. Comprobar tras recargar que también se preservan los datos anteriores. Incluir márgenes donde cabe el registro y solo parte del resto.

## 2 · P1 · Lecturas fallidas y reversión incompleta

**Una excepción basta.** Repetí la preparación con espacio libre y una respuesta en B desde `#/c/varianza-y-desviacion`. Antes de entregar en A comprobé que Varianza #0 estaba en intentos y SRS. En cada ensayo hice fallar solo el primer `getItem` de la clave indicada desde el clic, delegando el resto al método nativo. Comprobé los datos desde B tras recargar. Los cuatro casos se repiten en los dos perfiles.

| Clave de `aprender.v1.` con su sufijo | Resultado |
|---|---|
| `borrador` | El examen pendiente con [2,2] desaparece sin registro ni intentos SQL. La época pasa a 1. |
| `repaso.epoca` | Tras reiniciar una vez y contestar de nuevo, la lectura devuelve 0 por defecto. Se borra el examen vigente y la época pasa de 1 a 2. |
| `intentos` | Entrega 2/2. Desaparece el intento de Varianza. Su tarjeta sigue ahí. |
| `srs` | Entrega 2/2. Desaparece la tarjeta de Varianza. Su intento sigue ahí. |

[Leer el borrador](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:2583) transforma el error en ausencia y [leer la época](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:2661) en cero. [La invalidación](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:7906) vuelve a leer al limpiar y entonces sí encuentra y elimina el id correcto. Para los mapas de estudio, [leer](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:206) devuelve el objeto vacío que luego sustituye al real. No debería autorizarse una escritura destructiva si falta una lectura fiable.

**Control del registro de Repaso.** Precargué `nueva` en `repaso.entregas`, con y sin `legado` en `entregas`, como en V11. En cada combinación fallé por separado la última lectura previa a escribir, la escritura o la relectura de verificación. Para la primera prueba usé la lectura sexta en invitado y cuarta en Ana con legado, segunda sin él. En las **12 combinaciones** se conservaron el mapa previo y el id pendiente sin intentos. Tras recargar, un clic añadió una entrega y exactamente un intento por pregunta. El cambio de [lector](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:2640) sí protege frente al fallo original.

**Fallo doble inyectado.** Tras dejar pasar el primer `setItem` del registro, lanzar en el `getItem` de comprobación y en el siguiente `setItem` que intenta restaurar el mapa anterior. En **4/4** casos la interfaz dice que el examen sigue pendiente. El registro conserva el id nuevo sin intentos. Al recargar [la recuperación lo da por entregado](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:7638) y borra el borrador. Ejemplo en invitado con legado, id terminado en `41d71c`. [El error de reversión se ignora](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:2706). Distinguir una entrega en curso de una confirmada y resolver la primera antes de retirar la copia recuperable.

## 3 · P1 · Dos descartes simultáneos renuevan ambas vistas

**Controles favorables.** Repetí en invitado y Ana cuatro situaciones con la vista obsoleta actuando antes y después de la primera elección válida. Probé dos reinicios sucesivos con id privado, dos botones antiguos sobre el mismo id, entrega desde el primer reinicio y entrega desde una vista originalmente en blanco. En **16/16** casos la vista antigua se rechazó, la vigente recuperó el 2 al recargar y terminó 2/2. Funcionan los controles de [creación](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:7761) y [entrega](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:7906) cuando los descartes ya han concluido.

**Solapamiento real con Web Locks.** Guardar una respuesta en A, recargar y abrir B sobre el mismo examen. Esperar que ambas muestren «Empezar de cero». Para alinear los clics pasé el mismo instante objetivo, 150 ms en el futuro, a ambas páginas en paralelo. Cada una espera hasta los últimos 24 ms y pulsa `document.querySelector("#descartar-sesion").click()` cuando `Date.now()` alcanza el objetivo. Después de 100 ms elegir 1 en A y luego 2 en B.

- Primero repetí el solapamiento sin sondas. Después registré en ambas páginas las llamadas a `removeItem` del borrador y `setItem` de la época, sin modificar sus argumentos ni resultados.
- **12/12 pares instrumentados, seis por perfil.** Las dos páginas invocan la retirada del mismo borrador y las dos escriben época 1. A crea con 1, B rechaza el 2 y queda 1. La evidencia de la doble renovación son las dos trazas. Que gane A por sí solo también sería compatible con un único descarte válido.

[El botón](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:8154) llama a [limpiarSesionRepaso](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:2799) fuera de la exclusión de Repaso. La función compara una lectura previa y devuelve éxito incluso si falla la eliminación. No verifica la retirada ni el avance de época. Serializar con el guardado y la entrega, volver a comprobar id y época dentro del bloqueo y renovar únicamente la vista que completó la retirada. Añadir una prueba de clics coincidentes, además de ambos órdenes secuenciales.

## 4 · P1 condicionado al entorno · Reserva caducada y trabajo recuperable

Usé HTTP local con `ds12.test` resuelto a 127.0.0.1 solo para Chromium. Comprobé contexto no seguro y ausencia de Web Locks. No extrapolo esas condiciones al sitio HTTPS.

**Lo que pasa.** Probé la primera elección, la entrega completa y T34 en ambos perfiles. Para cada operación mantuve un token ajeno vigente durante toda la espera, provoqué por separado errores de lectura, escritura y comprobación, y sustituí el token antes de la última lectura de titularidad. En las 30 pruebas se bloqueó la escritura protegida y se pudo reintentar tras retirar el obstáculo y liberar la reserva de prueba. Las seis esperas reales terminaron entre 20.158 y 20.454 ms. Dos pestañas con escritura de reserva fallida conservaron A1 y B1 en sus formularios y, al reenviar, produjeron ambas versiones. Al volver a pulsar las dos elecciones de Repaso se fusionaron en un solo id y dieron 2/2.

**Lo que falla.**

1. **Caducidad.** [La reserva](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:2710) pone un límite de espera de 20 s y una vigencia de 30 s. Después de [esperar 35–54 ms](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:2727), las dos lecturas solo comparan el token. Para simular una suspensión retrasé ese temporizador a 31.200 ms, con reloj y almacenamiento nativos. Los dos perfiles confirmaron 2/2 con la reserva ya vencida, ids terminados en `vosget` y `zboql1`. Por separado, forzar únicamente `expira = Date.now() - 1` al reservar también permitió la primera elección, la entrega y T34 en los dos perfiles. Se demuestra ejecución fuera de plazo, sin afirmar que hubiera otro titular simultáneo en esos ensayos. Verificar token, caducidad y plazo antes de ejecutar. Si se perdió la garantía, rechazar la operación conservando la edición.
2. **T34 pierde una edición durante la espera.** En `#/proyecto` introducir `analisis.md` y `original`. Reservar `aprender.v1.bloqueo.t34` con otro token válido 50 s. Enviar y, 700 ms después, sustituir el texto por `nuevo texto no enviado`. El campo es editable. Al agotarse la espera se recupera `original` y desaparece el texto nuevo en ambos perfiles. Tras recargar, el campo queda vacío. No se creó historial. [El manejador](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:10851) repone la captura del envío. Preservar el valor vigente al resolver la espera o impedir ediciones mientras el formulario esté ocupado.
3. **Entrega sin id.** Hacer fallar solo la primera escritura de `aprender.v1.bloqueo.repaso` del perfil, elegir 2 y comprobar el aviso y la ausencia de borrador. Recuperar la reserva y pulsar directamente Entregar, aceptando la pregunta pendiente. Tras recargar hay un intento, una tarjeta y actividad 1, pero ningún registro de entrega ni avance de época, en ambos perfiles. [El registro se omite si falta el id](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:7983). Asegurar la identidad y persistencia de la elección antes de calificarla, también por esa vía.

## Confirmaciones y revisión transversal

**Diálogos de Repaso.** El [bucle de entrega](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:7882) sale del bloqueo para confirmar, cede el turno y, tras aceptar, espera de nuevo antes de releer registro, época, id, modo, huella y opciones. Lo comprobé en ambos perfiles.

- A deja pendiente la segunda de SQL. Durante el aviso, B responde Varianza. La consulta de Web Locks desde B no muestra ningún bloqueo retenido. Aceptar conserva los dos intentos y las dos tarjetas tras recargar. Cancelar deja solo Varianza y el borrador de SQL.
- Si B descarta, A no deja registro, intento ni actividad. Si B empieza otro examen con 1, sobrevive el nuevo id con 1. El contenedor de aviso también se llama `repaso-entregado`, así que comprobé los mapas y el mensaje específico.
- Si B completa la segunda con 2 y durante el nuevo diálogo la cambia a 1, A vuelve a preguntar. Aceptar registra [2,1] y un acierto. Cancelar conserva [2,1] sin intentos. El control de cola incompatible de dos frente a cinco preguntas sigue verde.
- En HTTP sin Web Locks, B guardó la segunda respuesta sin reserva de A durante el diálogo. Tras 31.292 ms en invitado y 31.289 ms en Ana, A pidió confirmación del cambio. La recarga mostró una entrega 2/2 con dos intentos, dos tarjetas y actividad 2. El fallo de caducidad del apartado 4 se produce durante la adquisición, no durante este diálogo.

| Antecedente | Evidencia en el candidato |
|---|---|
| [V5](REVISION-ASTRA-OLA2-V5.md) | Siguen los cinco ids recientes en las dos variantes, sin reinserción al terminar. Interactiva tiene salida tras agotar o acertar tras fallo. Pasan las seis lecturas fallidas de emergencia y el reintento íntegro. |
| [V6](REVISION-ASTRA-OLA2-V6.md) | Con Web Locks pasan ambos órdenes y la entrega simultánea, restauración de copia previa y cancelar o aceptar el cambio de modo. |
| [V7](REVISION-ASTRA-OLA2-V7.md) | Claves separadas de T34 y Repaso. La primera elección sobrevive a recargar, un borrador vacío no bloquea la siguiente y navegar no pisa la edición remota. |
| [V8](REVISION-ASTRA-OLA2-V8.md) | Pasan T34 atrasado, primeras elecciones compatibles, última opción explícita y protección de un examen posterior. Repetí 51 descartes por perfil. Quedan 50 marcas, la inicial ha salido y A recarga limpia y editable. |
| [V9](REVISION-ASTRA-OLA2-V9.md) | Pasan versiones simultáneas de T34 con Web Locks, migración cruzada, fusión de elecciones, aviso de cambio y protección de la cola de cinco. |
| [V10](REVISION-ASTRA-OLA2-V10.md) | Pasan el aviso de respuesta nueva, el reinicio simple, el rechazo por nombre y lectura en T34, la preservación del origen en migración y el solapamiento breve sin Web Locks. Los límites de esas garantías figuran arriba. |

### B1–B7, Rutas y material

- **B1 queda abierto** por los apartados 1–3. Pasan la transición ordinaria Lección → Repaso, la seguridad declarada por id y los controles anteriores.
- **B2 y B3.** Descargué las copias de invitado y Ana después de cambiar a Pepe desde otra pestaña. Cada una coincidió exactamente con los seis valores de su perfil, `progreso`, `srs`, `pref`, `dias`, `ultimo` e `intentos`. Pasan la escritura de Lección en el perfil de carga, la validación, confirmación y reversión de importación, la cuota real con 200 fichas y Plan de 0,5, 1 y 1,5 horas. T34 sigue siendo global y tanto su historial como el registro de entregas quedan fuera de la copia.
- **B4, B6 y B7.** Pasan SQL → Varianza → SQL, error tardío y CSV lento. Python devuelve el foco al cerrar y permite reabrir, se recupera del fallo síncrono de Worker y termina trabajadores al salir. Pasan foco en importación, veredicto y paginación, estados y contraste. Avanzado anuncia 199 con expertos.
- **B5 y [D-055](F:/Proyectos/data-school/DECISIONES.md:138).** Contrasté la [ficha](F:/Proyectos/ProyectoServidor/aprender-v2/contenido/f03/sql-select-y-filtros.md:100) y el [comprobador](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/v2/vistas/leccion.js:425). Ejecuté dos veces cada uno de los cinco editores en la misma página, diez resultados «listo». Antes y después, `WHERE ciudad IS NULL ORDER BY fecha, id` devolvió «Correcto», Luis, fecha 2024-01-06, ciudad nula, ids 2 y 5 e importes 80 y 45,25. La batería rechazó `= NULL`, orden inverso, columna omitida, cero filas, importe no numérico y fecha con sufijo.
- **[Rutas](F:/Proyectos/ProyectoServidor/aprender-v2/scripts/comprobar-rutas.mjs:207).** Con huecos, solo SQL figura hecho en el tronco (1/14) y solo Calidad de datos en Analista (1/6). Los primeros pendientes son `como-estudiar` y `sql-subconsultas-y-cte`. Coinciden botón y fila destacada. Pasan desmarcado intermedio, perfiles y móvil.
- **Miniaturas.** Forcé la decodificación en seis páginas y 63 detalles. Coinciden URL y ancho natural en 63/63 pares, con 50 recursos distintos y un mínimo de 683 px. P54, P58, P62 y P73 dieron 1.029, 741, 914 y 1.077 px.
- **467/465.** Rutas y bytes idénticos en las 467 fichas de ambos árboles. El [manifiesto](F:/Proyectos/ProyectoServidor/aprender-v2/.verificacion/manifiesto.json) contiene 981 ficheros distintos para 465 conceptos. Existen los 981 scripts en ambos árboles y 981 salidas en el archivo documental. Al ignorar finales de línea solo cambian dos tildes en un comentario de `sql-select-y-filtros--03.sql`. Sin evidencia ejecutada quedan `fuentes-y-canales` y `rutas-de-aprendizaje`. El validador cuenta 13 fases, 37 fichas en F11, 817 pares competencia-ficha, 1.239 preguntas y 1.499 bloques.

## Puertas y alcance

**17/17 con código 0** sobre la compilación terminada. Descarté una ejecución prematura de `npm test` que pidió ejecutar primero el setup mientras el build seguía en curso. Repetida tras el build, pasó completa.

| Comando | Resultado |
|---|---|
| `npm run build` | 369 figuras, 23 conjuntos, inventario offline resellado |
| `node generar.mjs --validar` | 467/467 |
| `python -I F:/Proyectos/data-school/tools/cifras.py .` | 467/465 en ambos árboles y 63 ZIP |
| `npm test` | Sesión, API aislada 142/142 y 9 recursos HTTP |
| `npm run test:ola2-regresiones` | 366/366, 15 más que V11 |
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

**Base y método.** Producto `v2/ola-1` en `8bb5c017aa4bf995f4a5a407b9dfbcb887165ae6`, padre `1c102ca438dcf3310d0d6e7ab52c916b23391216`. Documentación `main` en `11ce167c2a58eb3b9da58917b7dc773e00ab7ff2`. Revisé [las correcciones declaradas](OLA-2-ASTRA-CORRECCIONES.md), las revisiones anteriores y el diff de [aplicación](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js) y [regresiones](F:/Proyectos/ProyectoServidor/aprender-v2/scripts/comprobar-ola2-regresiones.mjs), 553 inserciones y 156 eliminaciones. Pasan `git diff --check 1c102ca..8bb5c01` y `git diff --check` en producto.

Extracción temporal de Git con Python 3.12.10, Node 24.19.0, Playwright 1.64.1 y Chromium 160.0.8195.19. El blob de la aplicación coincide con Git y el archivo generado. El paquete contiene esos mismos bytes. Las sondas y datos de prueba se limitaron a la copia temporal y contextos desechables. En la primera serie de cuota y diálogo largo una espera de opciones agotó su plazo cuando ya no quedaban preguntas. Repetí esos casos leyendo almacenamiento tras recargar, sin exigir opciones después de una entrega completa.

**Límites.** El despliegue comunicado es `data-school-site@4a5b9b1`. Verificación local, sin comprobar la publicación remota, otros motores, lectores de pantalla, carga completa de Pyodide desde CDN ni reejecución de los 981 scripts de contenido. Producto limpio. Sin cambios de código, commit, push ni despliegue.

## Avisos no bloqueantes y decisión

- [«Examen ya entregado»](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:7828) también encabeza avisos de descarte y caducidad. Conviene distinguirlos. Si cambian varias respuestas, la confirmación solo enfoca la primera diferencia.
- La excepción de comprobación de la reserva puede dejar el token propio hasta caducar. El reintento inmediato podría tener que esperar. En las pruebas de recuperación liberé explícitamente la reserva.
- El build avisa de datos pendientes del titular. La coincidencia técnica de las miniaturas no resuelve la relación temática indirecta de P58 y P62.

**Recomendación de cierre.** Mantener abierta la Ola 2. Priorizar el caso de cuota de una sola pestaña. Incorporar los fallos de lectura y reversión, el descarte simultáneo y la reserva vencida con edición pendiente a las regresiones. Repetir en ambos perfiles, verificando el estado después de recargar y reintentar, y conservar las 17 puertas en verde.
