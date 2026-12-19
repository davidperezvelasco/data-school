# Ola 2: correcciones de la auditoría Astra y contenido de cierre (2026-12-16)

Commits del producto: `0d7bf60` (primera corrección), `9379848` (segunda ronda), `cb0bd80` (tercera ronda), `d7f45ce` (cierre de V4), `2d2931a` (cierre de V5) y `557d433` (cierre de V6), sobre `73aac16`, rama `v2/ola-1`, worktree `F:\Proyectos\ProyectoServidor\aprender-v2`.
Informe de la primera auditoría: [`REVISION-ASTRA-OLA2.md`](REVISION-ASTRA-OLA2.md) (NO-GO con 7 bloqueantes).
Re-auditoría intermedia: [`REVISION-ASTRA-OLA2-V2.md`](REVISION-ASTRA-OLA2-V2.md) (B4, B6 y B7 cerrados; quedaban B1, B2, B3 y B5).
Auditoría V3: [`REVISION-ASTRA-OLA2-V3.md`](REVISION-ASTRA-OLA2-V3.md) (B4–B7 cerrados; quedaban B1 seguridad, B2 Inicio/Proyectos y B3 integridad de copias).
Auditoría V4: [`REVISION-ASTRA-OLA2-V4.md`](REVISION-ASTRA-OLA2-V4.md) (B2 y B4–B7 cerrados; quedaban B1 historial lleno y B3 horas del Plan).
Verificación V5 sobre `41e1cfc`: [`REVISION-ASTRA-OLA2-V5.md`](REVISION-ASTRA-OLA2-V5.md) (**NO-GO** con 4 bloqueantes: duplicación al terminar Repaso, modo interactivo sin salida, vistos fuera de orden en Rutas y copia de emergencia truncada ante fallo de lectura). El primer intento de V5 sobre `d7f45ce` había quedado interrumpido por el límite de uso de Astra; el reintento tras la cuota emitió el informe completo.
Correcciones de V5 en `2d2931a`, desplegadas en `data-school-site@d4b50af`.
Verificación V6 sobre `2d2931a`: [`REVISION-ASTRA-OLA2-V6.md`](REVISION-ASTRA-OLA2-V6.md) (**NO-GO** con 3 bloqueantes en Repaso diferido: doble entrega desde dos pestañas, examen entregado que reaparece tras restaurar una copia y cambio de modo que borra sin confirmar). Los cuatro bloqueantes de V5 quedaron confirmados como corregidos.
Correcciones de V6 en `557d433`, desplegadas en `data-school-site@fc58daa`; verificación V7 lanzada sobre ese commit.

## Bloqueantes corregidos (tabla Before | After | Why)

| Before | After | Why |
|---|---|---|
| B1: Repaso (monolito) escribía `srs`/`intentos` desde su copia de memoria y borraba lo guardado por la lección v2 | `app.js` relee el estado de estudio al renderizar y antes de que las vistas v2 notifiquen cambios (`DataSchoolUI.refrescarAprendizaje`); la lección y la importación llaman a ese refresco | Las dos vistas comparten el mismo almacén del perfil sin pisarse; probado en ambos sentidos y tras recargar |
| B2: exportar incluía claves de otros perfiles, colas, manifiesto y `aprender.perfil`; importar aceptaba cambiarlas | La copia contiene solo las 6 claves de estudio del perfil activo (`progreso`, `srs`, `pref`, `dias`, `ultimo`, `intentos`), con sufijo del perfil; la importación muestra el destino y pide confirmación en la propia página | Evita filtrar datos de Pepe o configuraciones ajenas y evita cambiar de perfil sin querer; probado con Ana/Pepe y claves globales |
| B3: una copia `{"version":55,...}` o con `"null"` se anunciaba como importada y rompía las fichas; no había rollback | `validarCopia` exige versión 1, claves del perfil activo, cadenas JSON válidas y formas correctas; `aplicarCopia` verifica la escritura y revierte todas las claves si falla (incluida cuota agotada en la segunda escritura) | Una copia inválida no altera el estado ni deja una restauración a medias; probado con versión, null, clave ajena y cuota |
| B4: una fase o CSV lento sustituía la ficha/catálogo actual | La lección y datasets usan un token por montaje comprobado en éxito y error; datasets aborta el fetch anterior al desmontar/montar | Las respuestas viejas no pueden escribir sobre la ruta visible; probado A→B, A→B→A, error tardío y CSV lento |
| B5: los cinco bloques SQL creaban `pedidos` en la misma conexión y fallaban con «table already exists»; faltaba comprobador D-055 | `motor-sql.js` detecta las tablas creadas por cada bloque y hace `DROP TABLE IF EXISTS` antes de ejecutarlo (sin tocar tablas registradas de datasets); la lección SQL incluye ejercicio que ejecuta la consulta en DuckDB-WASM y compara columnas, filas, valores, nulos y orden contra las filas 2 y 5 | Los cinco ejemplos se ejecutan en orden y repetidos; el ejercicio acepta la consulta correcta y rechaza `= NULL`, `AND 1=0`, columna omitida y desempate invertido; probado con el motor real |
| B6: cerrar el panel Python durante la ejecución dejaba el botón deshabilitado; al salir quedaban workers vivos; `new Worker` síncrono sin capturar | Cerrar y ocultar comparten `cerrarPanel`, resetean estado/botón y devuelven el foco; `new Worker`/`postMessage` están protegidos; `desmontar` y cada remontaje llaman a `BloquePython.limpiar()` terminando workers y timers | No quedan editores bloqueados ni trabajadores huérfanos; probado cierre en ejecución, excepción de `new Worker`, reapertura y salida a Temario con cierre de worker |
| B7: el foco de importación era invisible; corregir el quiz dejaba el foco en `body`; paginar el temario lo perdía | Importar es un botón real que abre el selector; el quiz crea un veredicto textual con `role=status` y foco; la paginación restaura el foco en el botón equivalente; `Avanzado` actualiza `aria-pressed` y aclara que incluye 40 expertos (198) | Navegación por teclado comprensible y estados accesibles; probado con teclado y foco real |

También se corrigieron los avisos P1/P2: `Dominado` implica `Visto` y ambos botones se sincronizan; «Última ficha abierta» deserializa el JSON de `ultimo`; el panel de material sin conexión es único; el perfil vacío se rotula «invitado» (no «local local»); `datasets` mantiene diccionario/descarga si falla el CSV y permite reintentar la vista previa.

### Segunda ronda sobre `9379848` (cierre de la re-auditoría)

| Before | After | Why |
|---|---|---|
| B1: Repaso abierto en una pestaña pisaba lo guardado por otra pestaña del mismo perfil | `programar`, `apuntarIntento`, `anotarRespuesta`, `marcar` y `marcarLeido` releen el mapa actual antes de modificarlo; dos respuestas a la misma pregunta se añaden a la lista existente | Las dos pestañas comparten almacén sin sustituir cambios ajenos; probado con tarjetas distintas, misma pregunta y recarga |
| B2: la copia de emergencia del aviso recorría todo `aprender.*`; cambiar `aprender.perfil` en otra pestaña desalineaba pantalla/copia/escritura | La copia de emergencia usa la lista estricta de 6 claves de estudio del perfil; las vistas v2 usan el perfil fijado de la página (`DataSchoolUI.perfilActivo`), y la importación comprueba que el perfil destino no cambió | Pantalla, copia, escrituras y reversión usan el mismo perfil; Ana y Pepe quedan aislados también en la copia de emergencia |
| B3: con cuota real, revertir intentos fallaba y dejaba 40/200 fichas; el validador admitía booleanos como texto, fechas falsas y prefs corruptas | Validación estricta de tipos/rangos/fechas de todos los campos consumidos; la importación sustituye las 6 claves (elimina las ausentes), libera espacio y restaura el estado previo verificando todas las claves; si no se conserva, el mensaje lo dice; el aviso recibe el foco | Probado con la cuota real de Chromium: la copia que no cabe conserva 200/200 fichas y todas las claves exactas; copias con `visto:"false"`, `correcta:"false"`, `venc:"no-es-fecha"` y `repasoDia:"abc"` se rechazan |
| B5: el comparador aceptaba `importe = 'error'` y fechas con sufijo | El comparador exige `id`/`importe` numéricos finitos, fecha ISO válida completa y comparación exacta de columnas, filas, nulos y orden | Rechaza los dos contraejemplos y mantiene la aceptación de la consulta correcta D-055 |
| P1: Repaso anunciaba una tarjeta vencida de una ficha no vista como «próxima» | La próxima fecha se calcula solo sobre tarjetas elegibles (ficha vista y no aplazada) y se escapa; si no hay elegibles se explica que hay que marcar Visto | La cola y la fecha de próxima vencimiento usan el mismo criterio; texto escapado |
| P2: la medición de Avanzado decía 198 en el informe y la prueba aceptaba cualquier texto | El total real es **199** (159 avanzados + 40 expertos) y la prueba lo verifica contra `PORTAL.conceptos` y el resumen | Se corrige la cifra y se evita una aserción laxa |

### Tercera ronda sobre `cb0bd80` (cierre de V3)

| Before | After | Why |
|---|---|---|
| B1: declarar la seguridad en Repaso actualizaba el último intento del mapa en memoria y, si otra pestaña había respondido la misma pregunta, borraba su intento | Cada intento nuevo lleva `id`; `Respuestas` guarda `intentoId`; al declarar seguridad se relee `intentos` y se actualiza solo el intento con ese id (con respaldo por coincidencia para datos antiguos), tanto en Repaso como en el quiz heredado | El par de seguridad de A se aplica a la respuesta de A y el de B se conserva; probado con dos pestañas y recarga |
| B2: Inicio leía `aprender.perfil` de localStorage y la ficha de proyecto lo capturaba al montar con la clave compartida; tras cambiarla en otra pestaña, A mostraba/guardaba a Pepe | `portada.js` y `proyecto-detalle.js` usan `DataSchoolUI.perfilActivo` (perfil fijado al cargar la página), igual que Progreso, Lección y Repaso | A sigue en Ana en Inicio y Proyectos tras el cambio en B; los bloques de proyecto siguen separados y fuera de la copia de seis claves |
| B3: se admitían tarjetas SRS incompletas, intentos `{}`/`[{}]`, práctica y preferencias con tipos falsos, días fraccionarios y días SRS duplicados; el resultado podía romper la cola o invalidar una copia propia | Validación estricta de campos obligatorios y tipos: SRS completo (`venc` fecha real, `ef`, `iv`, `reps`, `aciertos`, `fallos`, días únicos ≤60), intentos completos (fecha, elegida, correcta booleana, seguro, segundos), práctica anidada, preferencias enteras/booleanas/modos válidos, días enteros; `programar` normaliza contadores defensivamente | Las copias aceptadas siguen siendo utilizables: el ciclo importar → responder → exportar → reimportar pasa; todos los contraejemplos de V3 se rechazan |
| B3: si fallaba una lectura de `getItem` durante la instantánea previa, el bloque `catch` borraba las claves ya leídas y dejaba el perfil sin datos | La instantánea se lee en un `try` separado: si falla, se aborta sin mutar nada. El rollback solo libera/restaura las claves alteradas y verifica todas al final | Un fallo de lectura en cualquiera de las 6 posiciones no borra ninguna clave; probado con fallo inyectado en cada posición |

### Cuarta ronda sobre `d7f45ce` (cierre de V4)

| Before | After | Why |
|---|---|---|
| B1: si el intento pendiente de seguridad ya salió del historial de cinco, el respaldo por opción cambiaba el último intento ajeno o añadía uno nuevo y expulsaba uno reciente | Si hay `idIntento`, se actualiza exclusivamente la coincidencia exacta; si no existe, no se toca el mapa de intentos (se conservan los cinco recientes). Se elimina la inferencia por opción y la recreación. La lección v2 añade `id` a sus intentos y el quiz heredado deja de programar dos veces al pedir seguridad | Dos pestañas con la misma pregunta y cinco respuestas en B no alteran ni expulsan los cinco registros recientes al declarar A; probado con opción 1 y opción 2 |
| B3: la validación de `pref` exigía entero a `horasDia`, pero el Plan ofrece 0,5 y 1,5 h | `horasDia` se valida aparte como número positivo finito; los contadores siguen siendo enteros. Se corrigen los plurales de «1 respuesta» y «1 clave restaurada» | Las copias con 0,5 / 1 / 1,5 h se exportan e reimportan sin rechazo; probado con descarga y restauración real |

### Quinta ronda sobre `41e1cfc` (cierre de V5)

| Before | After | Why |
|---|---|---|
| B1: «Terminar la sesión» en Repaso volvía a llamar a `apuntarIntento`, incrementaba aciertos y programaba otra vez en inmediata e interactiva; con el historial lleno reinsertaba la respuesta expulsada | `cerrarSesion` separa el cierre: en diferida corrige y registra las respuestas una sola vez; en inmediata e interactiva solo calcula el resumen y programa una vez las respuestas con seguridad omitida. Cada respuesta guarda `programada` y conserva su `intentoId` | Dos aciertos siguen siendo dos intentos, intervalo de un día, actividad 2 y resumen 2/2; los cinco intentos recientes de otra pestaña quedan intactos también al terminar y recargar |
| B1: el modo interactivo programaba la tarjeta en cada fallo y, al agotar intentos, deshabilitaba las opciones sin ofrecer salida; al acertar seguían visibles «Probar otra vez», «Pedir una pista» y el contador caducado | Los fallos intermedios quedan en el historial como intentos reales pero no programan; la tarjeta se actualiza una sola vez con el acierto o el agotamiento. Al agotar o acertar se revela, se retiran los controles caducados y aparece «Siguiente pregunta» / «Terminar la sesión»; con seguridad, el acierto espera a declararla | Tres fallos, fallo y acierto y agotamiento con pista (con y sin seguridad) llegan a la segunda pregunta y al resumen sin duplicar tarjetas ni eventos diarios |
| Rutas: las listas recibían solo el número de hechos y marcaban por posición, asignando los vistos fuera de orden a otros conceptos | `derivar` entrega el mapa de identificadores vistos y `renderSecuencia` marca cada fila por pertenencia y destaca el primer pendiente real de cada tramo | Perfiles con huecos, desmarcado intermedio y dos pestañas muestran marcas, fila destacada y botón principal coherentes con el perfil |
| B3: una lectura fallida durante la copia de emergencia se capturaba y se descargaba una copia parcial que al importarse borraba las claves ausentes | Una lectura fallida cancela la descarga, muestra el error y deja reintentar; solo se descarga una copia con al menos una clave leída y las seis leídas intactas | Inyectando fallo en cada una de las seis lecturas no hay descarga, el aviso explica el fallo y las claves no cambian; el reintento produce una copia completa importable. Los perfiles parciales legítimos siguen exportándose |
| Avisos no bloqueantes: concordancia «1 respuesta de quiz registradas»; pendientes de diferida contados con `correcta` booleana; restos de estados de ejemplo en Rutas; intercepciones y aserciones SQL laxas en las pruebas; descripción de `package.json` con 459 fichas | Se corrige la concordancia y el aviso de emergencia describe las seis claves; los pendientes de diferida cuentan elecciones presentes (`elegidaEnBorrador`) y la sesión guardada también; se retiran `ESTADOS` y `estadoPorId`; las pruebas instalan rutas antes de abrir, exigen solicitud observada y resultado SQL negativo; `package.json` declara 467 fichas | Se mantiene la compatibilidad de perfiles parciales y las puertas pasan con aserciones más estrictas |

### Sexta ronda sobre `2d2931a` (cierre de V6)

| Before | After | Why |
|---|---|---|
| B1: dos pestañas podían entregar el mismo borrador diferido; la segunda volvía a crear intentos y reprogramar tarjetas | Cada borrador compartido tiene un `id` estable; entregar se serializa por perfil con Web Locks, se comprueba el registro de entregas y la vigencia del borrador, se retira el borrador al entregar y una segunda entrega avisa sin duplicar. El registro de entregas es una clave interna separada, fuera de las seis claves exportables | Invitado y Ana, en ambos órdenes y en entrega casi simultánea: permanecen dos intentos, un acierto e intervalo de un día por tarjeta y actividad 2; una sesión legítima posterior con la misma cola se entrega bien |
| B1/B3: tras restaurar una copia previa reaparecía el examen entregado, bloqueando preguntas pendientes | El borrador se retira al entregar (`limpiarSesionRepaso`), el registro de entregas se consulta al buscar trabajo pendiente y los registros `entregado:true` de versiones anteriores se descartan; el aviso de sesión a medias y el de descartada se pintan dentro de la pregunta y ya no se borran al repintar | Tras importar la copia previa aparecen dos preguntas contestables sin selecciones antiguas ni tarjetas, también al recargar, y la reanudación de un borrador genuino conserva sus botones |
| B1: cambiar de modo borraba las respuestas diferidas sin confirmar porque se contaban con `respondida` (que exige `correcta` booleana) | El cambio de modo cuenta elecciones presentes con `elegidaEnBorrador` y pide confirmación con el número real; el selector explica el efecto | Cancelar conserva modo, selección y continuación tras recargar; aceptar descarta el borrador y cambia el modo; probado con una y dos elecciones hacia inmediata e interactiva |
| Avisos V6: `aria-pressed` viejo en interactiva, contador de intentos «se han agotado · acertada», preámbulo y pie de diferida desincronizados, confirmación «Quedan 1 pregunta» | La selección se actualiza al revelar, el contador prioriza «acertada», preámbulo y pie comparten el contador con singular correcto y la confirmación dice «Queda 1 pregunta» | Regresiones añadidas y comprobaciones exactas de resumen e identificadores |

## Contenido integrado (Ember)

Los 3 conceptos que faltaban entran en `f11` con fase, prerrequisitos y 6 bloques Python ejecutados:

- `redes-privadas-y-vpn` (intermedio, `de`, `alg`), `exponer-un-homelab` (avanzado) y `dorking-y-exposicion-de-ficheros` (intermedio).
- Archivo: `conceptos/f11/`, `conceptos/verificacion/*.py`, `salidas/*.txt`, `INDICE.md`, `INDICE-LECTURA.md`, `README.md`, `AGENTE.md`.
- Producto: `contenido/f11/`, `.verificacion/*.py`, `.verificacion/manifiesto.json`, `CONTENIDO-TEMARIO.md`, `contenido/competencias.json` y textos de cifras.
- `node generar.mjs --validar`: **467 de 467 conceptos del temario**, 0 errores; `python tools/cifras.py F:\Proyectos\ProyectoServidor\aprender-v2`: 467 en archivo y producto, 465 con evidencia en ambos, 2 conceptuales.
- Los 6 scripts se ejecutaron de nuevo y coinciden con sus salidas. Las puertas de portada/OLA 2 se actualizaron a 467/465 y 81/187/159/40.

## Otras tareas cerradas

- **Licencias (D-056):** `INFORMES/2026-12-16/LICENCIAS-CANDIDATOS.md`; las 4 propuestas quedan cerradas en `proyectos/guardados-clasificacion.json` (0 `propuesta:`).
- **RAG de Inforepositorios:** consultas documentadas en `INFORMES/2026-12-16/RAG-CONSULTAS.md`; sin candidato útil para Pyodide, con referencias para repaso, homelab/VPN y búsqueda local.
- **D-055:** ya integrado en `73aac16`; el comprobador de la lección SQL ahora lo ejerce en el navegador.

## Puertas ejecutadas sobre el estado corregido (`557d433`)

| Puerta | Resultado |
|---|---|
| `npm run test:ola2-regresiones` | **276/276** (B1–B7, P1/P2, V5 y V6: entrega única diferida, dos pestañas, simultánea, copia restaurada, cambio de modo, repaso, interactiva, rutas y emergencia; cuota real y horas del Plan) |
| `npm run test:ola2` | 40/40 |
| `npm run test:v2` | 34/34 |
| `npm run test:ola1` | 23/23 |
| `npm run test:tipografia` | 69/69 |
| `npm run test:usabilidad` | 131/131 |
| `npm run test:interfaz` | 21/21 |
| `npm run test:estados` | 38/38 |
| `npm run test:sql` | 24/24 |
| `npm run test:offline` | 100 comprobaciones (`OFFLINE CORRECTO`) |
| `scripts/comprobar-portada.mjs` | 48/48 |
| `scripts/comprobar-rutas.mjs` | 131/131 (huecos, desmarcado intermedio y dos pestañas) |
| `scripts/comprobar-proyectos.mjs` | 87/87 |
| `npm test` | verde (smoke de sesión, API aislada y recursos) |
| `node generar.mjs --validar` | Contenido válido (467/467) |

Nota: `docs/revision-ui/estados-2026-11-13.json` se restaura tras `test:estados` antes de commitear.

## Límites

- Pyodide sigue cargándose desde CDN bajo demanda (requiere conexión la primera vez; no vendorizado).
- El brief por convertir en ficha y las mejoras no bloqueantes de Rutas/rendimiento/lector de pantalla siguen anotados en `BACKLOG.md`.
- La verificación V5–V12 dieron **NO-GO** sucesivos; V13 **NO-GO** sobre `c9bd503` (recuperación incompleta de entregas parciales, segunda lectura SRS y época al montar, descarte con fallo de almacenamiento y edición T34 durante espera exitosa). Todos corregidos en `b61b174` con recuperación idempotente por sesión/pregunta, lecturas precargadas, descarte y época duales y conservación de la edición; 393/393 regresiones y todas las puertas en verde. V14 **NO-GO** sobre `b61b174` (7 bloqueantes: expulsión de un intento reciente al recuperar, doble calificación de un examen heredado sin id, edición aceptada tras corte perdida o bloqueante, vista antigua sin época que crea examen, descarte con lectura final o marca fallida, T34 sobrescrito al desmontar el formulario y primera elección privada perdida al recargar). Todos corregidos en `2efffe2` con diario de efectos y de intentos expulsados, identidad compartida verificada bajo la reserva, entrega pendiente congelada, revalidación de época, descarte idempotente con diario, conservación del borrador más nuevo de T34 y copia privada pendiente de compartir; 443/443 regresiones y todas las puertas en verde. Verificación V15 lanzada sobre `2efffe2`.
- V15 **NO-GO** sobre `2efffe2` (7 bloqueantes: pérdida o lectura incierta de la última prueba de un intento expulsado, reinicio desde otra vista durante una entrega parcial que duplica SRS y pierde actividad, importación de copia durante la entrega que deja calificación incompleta, cambio de modo que ignora el fallo de descarte o no reconoce el borrador heredado, doble avance o rechazo de la propia vista reiniciada al fallar lecturas de época, T34 que sobrescribe el borrador más reciente si falla su lectura y copia privada sin época que se borra o recupera obsoleta). Todos corregidos en `6df3e8e` con prueba de efectos embebida en el registro pendiente, resolución de entregas pendientes antes de reiniciar o cambiar de modo, preparación de importación coordinada con Repaso, renovación de época reconciliada y devuelta al manejador, lectura reintentada en T34 y época verificada en la copia privada; 497/497 regresiones y todas las puertas en verde. Verificación V16 lanzada sobre `6df3e8e`.
- **Publicación:** `6df3e8e` subido a `origin/v2/ola-1`; `scripts/publicar-github-pages.ps1` desplegó `data-school-site@090cb26` y GitHub Pages terminó en `success` (`https://davidperezvelasco.github.io/data-school-site/`). El script sigue mostrando el aviso inocuo `fatal: unable to stat 'README.md'`.
- **Cierre de pendientes (2026-12-16):** brief I-04 convertido en ficha P74 en `proyectos/fichas-guardados/` (5 pasos ejecutables, rúbrica y RAG; puerta P74 OK, 72 comprobaciones; no dado de alta en el portal); Rutas lee el avance real del perfil local (119/119 en `comprobar-rutas`); revisadas las 63 miniaturas de proyectos (todas existen) y corregidas las correspondencias de P54, P58, P62 y P73. Deuda conocida: la puerta `--lote guardados` con catálogo compara los P66–P70 del lote con proyectos P66–P70 ya registrados en el portal con otros títulos (colisión histórica); P74 pasa por formato. `comprobar-rutas` 119/119 y `comprobar-proyectos` 87/87.
