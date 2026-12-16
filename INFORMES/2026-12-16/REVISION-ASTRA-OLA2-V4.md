# Auditoría de cierre de Astra · Ola 2 · V4

**NO-GO en `cb0bd80`.** 16 de diciembre de 2026 · Rama `v2/ola-1` · Diff `9379848..cb0bd80` · 5 archivos, 274 inserciones y 34 eliminaciones.

Pasan las **94/94 regresiones** y las demás puertas ejecutadas. Se han corregido las reproducciones concretas de [V3](F:/Proyectos/data-school/INFORMES/2026-12-16/REVISION-ASTRA-OLA2-V3.md). Dos casos adicionales impiden cerrar. **B1** permite atribuir a otra respuesta una declaración de seguridad o expulsar un intento reciente. **B3** impide recuperar una copia creada con dos duraciones que ofrece el Plan. Ambos fallos se reproducen con los controles de la aplicación.

| Caso | Dictamen | Evidencia |
|---|---|---|
| B1 · Intentos | **Bloqueante** | La identificación funciona mientras se conserva el intento. Al salir de los últimos cinco, la operación pendiente modifica datos ajenos o crea un intento nuevo. |
| B2 · Perfiles | Cerrado | Inicio, P20 y las descargas distinguen a Ana de Pepe. Restaurar las seis claves preserva los bloques de ambos. |
| B3 · Copias | **Bloqueante** | La validación y la recuperación corrigen V3. El validador nuevo rechaza las copias con 0,5 o 1,5 horas diarias. |
| B4 a B7 | Cerrados en el alcance revisado | Navegación tardía, SQL, ciclo del trabajador Python y foco en verde. |

## B1 · Una declaración pendiente puede cambiar el intento de otra pestaña

**Prueba de V3 superada.** Abrí dos pestañas del mismo perfil con SQL visto y seguridad activada. A eligió 1 en SQL #0. B eligió 2, declaró `poco` y respondió además en Varianza. A declaró `mucho`. Tras recargar, el mapa íntegro coincidió con el anterior cambiando únicamente la seguridad de A. Quedaron `[[1,"mucho"],[2,"poco"]]` con dos identificadores distintos y Varianza intacta. Repetí en Repaso con Ana e invitado y en el quiz heredado con Ana. Para llegar a este último desactivé la delegación de Lección mediante `V2_ACTIVAS` solo en el contexto de prueba.

**Reproducción bloqueante.** No requiere escrituras simultáneas, excepciones de almacenamiento ni manipular el historial.

1. Abrir Repaso en A y B con el mismo perfil, SQL visto y «Preguntarme la seguridad» activado. Elegir la opción 1 de SQL #0 en A y dejar pendiente la seguridad.
2. En B elegir también 1 y dejar pendiente la seguridad. Recargar B y repetir hasta acumular cinco respuestas de B. El límite de cinco ya ha excluido el identificador de A.
3. En A declarar `mucho`, recargar y comparar los cinco identificadores y sus valores de `seguro`.

| Variante | Antes de declarar en A | Resultado persistido |
|---|---|---|
| Repaso, misma opción | A era `133f7c29`. El último de B era `1a263019` con `null`. | `1a263019` pasa a `mucho` sin que B lo declare. |
| Quiz heredado, misma opción | A era `93ed0d34`. El último de B era `d3cfff07` con `null`. | `d3cfff07` pasa a `mucho`. |
| Repaso, B elige 2 las cinco veces | A era `591c9d2d`. El primero conservado de B era `94768668`. | Desaparece `94768668` y se añade `ddfadceb` con opción 1 y `mucho`. |

Los identificadores se muestran abreviados. [Repaso](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:7753) y [quiz heredado](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:6624) buscan por opción, acierto y seguridad nula incluso cuando disponen de un identificador que ya no existe. Si la búsqueda falla, insertan otro registro y recortan a cinco. La [regresión añadida](F:/Proyectos/ProyectoServidor/aprender-v2/scripts/comprobar-ola2-regresiones.mjs:237) solo llega a dos respuestas.

**Criterio de cierre.** Si hay identificador, actualizar exclusivamente su coincidencia exacta. Si ya salió del historial, conservar intactos los cinco registros recientes. No inferir identidad por la opción ni recrear el intento. Probar ambas opciones y las dos vistas después de recargar. [La Lección v2](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/v2/vistas/leccion.js:175) sigue creando intentos sin `id`, confirmado en la descarga de Varianza. Para cumplir «cada intento nuevo tiene id», incluir este escritor y mantener la compatibilidad con los históricos sin identificador.

## B3 · Se rechaza una copia válida creada desde el Plan

**Reproducción bloqueante con invitado desde un contexto vacío y también con Ana.**

1. En `#/plan` elegir 0,5 horas diarias. Abrir Varianza, contestar una pregunta y entrar en Progreso.
2. Exportar y seleccionar el mismo archivo en «Importar copia», sin editarlo. Repetir con 1,5 y con 1 hora.
3. Con 0,5 y 1,5 se rechaza antes de confirmar. En invitado se lee «La copia tiene datos inválidos en aprender.v1.pref.» y en Ana se señala `aprender.v1.pref.ana`. Con 1 hora la confirmación y la restauración funcionan en ambos perfiles.

La preferencia exportada para invitado fue `{"tema":"auto","repasoDia":20,"objetivoDia":20,"horasDia":0.5}`. El [selector del Plan](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:5632) ofrece 0,5 y 1,5 y [guarda el número elegido](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:13415). [La nueva validación](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/v2/vistas/progreso.js:263) incluye `horasDia` entre los contadores enteros positivos. Una sola preferencia bloquea la recuperación de todo el perfil.

**Criterio de cierre.** Validar la duración por separado y aceptar al menos todas las opciones que guarda el Plan. Mantener enteros los recuentos. Añadir a la batería la descarga y restauración real para 0,5, 1,5 y un valor entero de control.

### Integridad de copias que sí queda comprobada

- **49 casos independientes** por el selector de archivos, con 46 rechazos y 3 controles válidos. Retiré por separado cada uno de los seis campos obligatorios de tarjeta y los cinco de intento. Probé tarjetas vacías y parciales, fechas imposibles, tipos y rangos, días repetidos, listas vacías, intentos incompletos, id numérico, práctica anidada, preferencias, modos y actividad fraccionaria. Se admiten un intento histórico sin id, una tarjeta completa y práctica válida. Las claves de otros perfiles y ajenas al conjunto de seis se rechazan en la batería.
- **Ciclo completo.** Importé tres claves con SQL visto, una tarjeta vencida completa y un intento histórico sin id. Respondí en Repaso, exporté y reimporté cuatro claves. Sobrevivieron el intento antiguo y el nuevo con id, un acierto y un fallo. La [prueba incluida](F:/Proyectos/ProyectoServidor/aprender-v2/scripts/comprobar-ola2-regresiones.mjs:373) empieza directamente por responder.
- **23 fallos inyectados tras validar**, con doce valores de Ana y Pepe y una copia entrante distinta. Registré las operaciones sobre las claves de Ana. En las seis posiciones de lectura previa hubo cero escrituras y cero borrados. En las seis escrituras y los cinco borrados con excepción solo se revirtieron operaciones anteriores completadas. Las seis escrituras omitidas silenciosamente también se detectaron y revirtieron. Las doce cadenas coincidieron tras cada caso y al recargar al final. Véase [aplicación de la copia](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/v2/vistas/progreso.js:327).
- **Cuota real.** La batería mantuvo las 200 fichas al agotar Chromium, conservó los datos comprobados y enfocó el aviso. La recarga mantuvo las 200 fichas.

## B2 y B4 a B7

- **B2.** Tras cambiar `aprender.perfil` en B y recargar solo B, [Inicio](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/v2/vistas/portada.js:118) ofreció SQL en A y Varianza en B. Abrí [P20](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/v2/vistas/proyecto-detalle.js:111) después del cambio en ambas pestañas. El bloque 1 quedó hecho solo para Ana y el 2 solo para Pepe. Cada descarga contenía exactamente progreso, SRS, preferencias, días, última ficha e intentos con su sufijo. Restauré Ana y las dos cadenas de bloques permanecieron idénticas. Ola 1 cubre el proyecto abierto antes del cambio.
- **B4.** Intercepté antes de navegar y esperé las peticiones. Al liberar F03 tras el cambio quedaron el título y la última ficha de Varianza. El CSV de ventas terminó con `net::ERR_ABORTED` y quedaron 23 tarjetas. Pasaron también la ida y vuelta y el error tardío.
- **B5.** Comprobé con DuckDB las dos filas reales de D-055, ids 2 y 5, Luis, importes 80 y 45,25, fecha 2024-01-06 y ciudad nula. La referencia recibió «Correcto». Las variantes con importe `'error'` y fecha terminada en `xyz` produjeron filas y recibieron «aún no cumple». La batería cubrió también orden, columnas, cero filas y los bloques 1, 3 y 5.
- **B6 y B7.** Pasaron cierre y reapertura de Python, fallo del constructor y terminación al salir de la ficha. También el foco del veredicto, paginación, cancelación y error de cuota. La puerta de estados dio 38/38.

## Avisos no bloqueantes para este diff

- El quiz heredado ya programaba dos veces al pedir seguridad, [al responder](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:6582) y [al declararla](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:6636). Medí dos aciertos y dos fallos para un acierto y un fallo reales. Repaso registró uno de cada. Conviene corregir este comportamiento previo si se mantiene la vista alternativa.
- Conviene instalar las interceptaciones de [F03](F:/Proyectos/ProyectoServidor/aprender-v2/scripts/comprobar-ola2-regresiones.mjs:631) y [CSV](F:/Proyectos/ProyectoServidor/aprender-v2/scripts/comprobar-ola2-regresiones.mjs:673) antes de abrir la ruta y exigir que se observe cada petición. En [SQL](F:/Proyectos/ProyectoServidor/aprender-v2/scripts/comprobar-ola2-regresiones.mjs:713) la prueba admite también un error del motor como rechazo. Las comprobaciones independientes anteriores eliminan esa ambigüedad para esta revisión.
- Persisten los plurales [«1 respuestas»](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/v2/vistas/progreso.js:135) y [«1 claves restauradas»](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/v2/vistas/progreso.js:370).

## Puertas y alcance

| Puerta local | Resultado |
|---|---|
| `npm run test:ola2-regresiones` | **94/94** |
| `test:ola2`, `test:v2`, `test:ola1` | 40/40, 34/34, 23/23 |
| `test:sql`, `test:offline` | 24/24 y 100/100 con corte real de servidor |
| `test:tipografia`, `test:usabilidad`, `test:interfaz` | 69/69, 131/131, 21/21 |
| `test:estados` | 38/38. Capturé el resumen en memoria para conservar el JSON versionado. |
| `node scripts/comprobar-portada.mjs` | 48/48 |
| `npm test` | Sesión, API aislada y 9 recursos HTTP en verde |
| `node generar.mjs --validar` y [cifras.py](F:/Proyectos/data-school/tools/cifras.py) | 467 conceptos, 465 con evidencia |
| `git diff --check 9379848..cb0bd80` | Salida 0 |

Los 467 Markdown coinciden en ruta relativa y bytes entre archivo y producto. Solo `fuentes-y-canales` y `rutas-de-aprendizaje` carecen de evidencia ejecutada. El validador cuenta 13 fases, 37 fichas en F11, 817 pares competencia-ficha, 1.239 preguntas y 1.499 bloques, 981 verificables.

Node 24.19.0, Playwright y Chromium sin interfaz, con contextos efímeros y servidores de prueba locales. Usé la distribución existente y comprobé la inclusión íntegra del monolito en el paquete y de las vistas revisadas en los archivos servidos. No reconstruí el producto ni repetí los 981 scripts. El alcance no certifica otros navegadores ni lectores de pantalla. El repositorio de producto permaneció limpio en `cb0bd80b341759f4d499d1a588c9c1b3c9f63a92`. Sin cambios de código, commit, push ni despliegue.
