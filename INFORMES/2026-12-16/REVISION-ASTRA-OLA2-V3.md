# Auditoría final de Astra · Data School · Ola 2

**NO-GO para cerrar en `9379848`.** 16 de diciembre de 2026 · Rama `v2/ola-1` · Diff `0d7bf60..9379848` · Cuatro archivos revisados.

Pasan las **82 regresiones**, las demás puertas locales y los casos que bloquearon el cierre en el [informe V2](F:/Proyectos/data-school/INFORMES/2026-12-16/REVISION-ASTRA-OLA2-V2.md). La cuota real ya conserva las 200 fichas y D-055 rechaza los dos resultados falsos. Quedan **tres bloqueantes** en variantes que la batería no cubre. Dos se reproducen con los controles de la aplicación después de preparar las pestañas. El tercero afecta a la integridad de las copias.

| Caso | Veredicto | Evidencia decisiva |
|---|---|---|
| B1 · Persistencia | **Abierto · P0** | Declarar la seguridad tras responder borra el intento posterior de otra pestaña. Persiste al recargar. |
| B2 · Perfiles | **Abierto · P0** | Las dos descargas, Lección, Repaso e importación respetan Ana. Inicio muestra la ficha de Pepe y P20 registra en Pepe lo que hace Ana. |
| B3 · Restauración | **Abierto · P0** | Admite tarjetas incompletas que inutilizan la cola o la siguiente copia. Un fallo simulado al leer la instantánea provoca borrado antes de disponer de una copia íntegra. |
| B4 · Navegación | Cerrado | Fase tardía descartada y CSV abortado. Quedan 23 tarjetas. |
| B5 · D-055 | Cerrado | Resultado correcto aceptado y ambos contraejemplos rechazados con resultados reales del motor. |
| B6 · Python | Cerrado | Cierre, reapertura, ejecución real y desmontaje correctos. |
| B7 · Teclado | Cerrado en los casos pedidos | Foco visible en claro y oscuro. El error de cuota recibe el foco y conserva `role=status`. |

## B1 · Se pierde un intento al completar la seguridad declarada

**Lo corregido.** Comprobé la relectura en [anotarRespuesta](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:416), [marcar](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:535), [apuntarIntento](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:2855), [marcarLeido](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:2881) y [programar](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:3188). En dos páginas del mismo contexto, con Ana y con invitado, el Repaso abierto conservó los intentos y las tarjetas de Varianza y SQL. Con dos respuestas sucesivas a SQL #0 quedaron las opciones 2 y 1, un acierto, un fallo y dos respuestas en el día. Comparé los valores de las seis claves antes y después de recargar, sin reinicializar los datos en cada navegación.

**Reproducción bloqueante**, repetida con Ana e invitado, sin simultaneidad ni fallos inyectados.

1. Con SQL visto, abrir Repaso en A y activar «Preguntarme la seguridad». Abrir Repaso en B con el mismo perfil.
2. Elegir la primera opción de SQL #0 en A y dejar pendiente la seguridad. En B elegir la segunda opción de la misma pregunta y declarar `poco`.
3. En A comprobar que hay dos intentos y declarar `mucho`. Recargar A.

| Momento | Pares guardados de opción y seguridad en SQL #0 |
|---|---|
| Antes de completar A | `[[1,null],[2,"poco"]]` |
| Después de completar A y recargar | `[[1,"mucho"]]` |

La tarjeta SRS conserva un acierto y un fallo y el día suma dos. Solo queda un intento. Si B responde en la lección de Varianza en el intervalo, desaparece por completo `varianza-y-desviacion#0` del historial y sobrevive en SRS.

El [control de seguridad de Repaso](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:7716) modifica la última entrada de su mapa en memoria y lo serializa entero en la línea 7725. El [quiz heredado](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:6603) contiene el mismo patrón. **Para cerrar**, identificar el intento de cada respuesta, releer el mapa y actualizar únicamente ese intento. Elegir siempre el último después de releer asignaría la seguridad de A a la respuesta de B. Exigir en la prueba los dos pares correctos tras recargar y la conservación de las demás preguntas.

## B2 · El perfil sigue cambiando al navegar por Inicio y Proyectos

**Lo corregido.** Con dos pestañas reales, cambié `aprender.perfil` a Pepe desde B. En A, [Progreso](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/v2/vistas/progreso.js:26), [Lección](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/v2/vistas/leccion.js:60) y Repaso conservaron Ana hasta la recarga. Verifiqué el JSON ordinario y el de [emergencia](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:240) tras simular una cuota agotada. Ambos contenían exactamente los valores de progreso, SRS, preferencias, días, última ficha e intentos de Ana. Quedaron fuera Pepe, las claves globales y una clave señuelo también acabada en `.ana`.

Validé para Ana, cambié la clave compartida desde B y provoqué un fallo en la segunda escritura. Las doce cadenas de ambos perfiles quedaron idénticas. La importación posterior sustituyó solo las seis de Ana. Al simular un cambio del destino efectivo mediante `DataSchoolUI.perfilActivo` entre validación y confirmación, [la guarda](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/v2/vistas/progreso.js:302) rechazó la operación sin escribir y enfocó el aviso. Cambiar solo la clave compartida mantiene el destino de página. Recargar A adoptó Pepe.

**Reproducción bloqueante**, en contexto limpio y sin modificar la API de la página.

1. Preparar SQL como última ficha de Ana y Varianza como última de Pepe. Abrir Progreso en A con Ana. Desde B cambiar la clave compartida a Pepe y recargar B.
2. En A navegar a Inicio sin recargar. `DataSchoolUI.perfilActivo()` devuelve `ana`, pero «Continuar» enlaza a `#/c/varianza-y-desviacion`.
3. Entrar desde A en `#/proyectos/P20` **después** del cambio y marcar hecho el bloque 1. Abrir P20 en B. Pepe ve «1 de 8 bloques hechos». La clave `aprender.v1.proyectos.bloques.P20.pepe` comienza por `"hecho"` y la de Ana sigue ausente. Al volver a Progreso en A reaparecen «Perfil local ana» y SQL.

[Inicio](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/v2/vistas/portada.js:118) consulta el perfil compartido. [Proyecto](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/v2/vistas/proyecto-detalle.js:111) lo fija [al montar](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/v2/vistas/proyecto-detalle.js:663). La [regresión de Ola 1](F:/Proyectos/ProyectoServidor/aprender-v2/scripts/comprobar-ola1-regresiones.mjs:239) abre el proyecto antes de cambiar de perfil. **Para cerrar**, usar la identidad de página también en estas dos vistas y probar ambos órdenes de navegación. Los bloques de proyecto deben seguir fuera de la copia de seis claves.

## B3 · La cuota se recupera, pero hay copias que dañan el estudio

### Cuota, sustitución y verificación

Repetí la prueba V2 con una descarga de la propia interfaz. Las 40 fichas, 40 tarjetas y cinco intentos por tarjeta ocuparon respectivamente 2.369, 3.929 y 16.769 caracteres en las tres cadenas. El destino tenía 200 fichas, 14.985 caracteres de progreso y 5.227.240 de relleno ajeno. Agoté la cuota real de Chromium sin interceptar las operaciones de almacenamiento. Confirmé con Intro.

**Resultado correcto.** El aviso de conservación recibió el foco en `#progreso-estado`, con `role=status` y contorno sólido de 3 px. El destino siguió en **200/467**. Al recargar coincidieron las cadenas y ausencias de ambos perfiles y el relleno completo.

También probé seis valores previos distintos de los entrantes. Tras cada fallo aislado comparé las doce claves de Ana y Pepe después de recargar.

| Prueba adicional | Resultado |
|---|---|
| Excepción en cada una de las seis escrituras | 6/6 restauraciones exactas |
| Escritura omitida silenciosamente en cada posición | 6/6 detectadas y revertidas |
| Excepción en cada borrado al importar solo preferencias | 5/5 restauraciones exactas |
| Importación válida solo de preferencias | Una clave de Ana presente, cinco eliminadas y las seis de Pepe intactas |
| Fallo persistente al escribir SRS, incluida la recuperación | Quedó SRS ausente y el aviso reconoció la recuperación incompleta |

### Fallo bloqueante de validación

Probé los campos por separado. Se rechazan los booleanos de texto de V2, `repasoDia:"abc"`, `venc:"ayer"`, fechas imposibles, vencimientos con texto adicional, lecturas negativas, seis intentos, 61 días SRS y repeticiones fraccionarias. Las negativas enfocaron el aviso. La [batería agrupada](F:/Proyectos/ProyectoServidor/aprender-v2/scripts/comprobar-ola2-regresiones.mjs:340) puede detenerse en el primer campo inválido.

La siguiente copia se acepta en Ana. Contiene únicamente una ficha vista y una tarjeta vencida sin contadores.

```json
{
  "version": 1,
  "claves": {
    "aprender.v1.progreso.ana": "{\"sql-select-y-filtros\":{\"visto\":true}}",
    "aprender.v1.srs.ana": "{\"sql-select-y-filtros#0\":{\"venc\":\"2026-12-15\"}}"
  }
}
```

1. Confirmar, abrir Repaso y pulsar la primera opción de SQL #0 el 16 de diciembre. El contador inexistente se incrementa y se serializa como `"fallos":null`.
2. Volver a Progreso, exportar y seleccionar el archivo recién descargado. La aplicación rechaza **su propia copia** con «La copia tiene datos inválidos en aprender.v1.srs.ana.»

Otra variante con SQL visto, `{}` en cada una de sus dos tarjetas y `[{}]` como historial de la primera también se importa. Tras recargar, Progreso cuenta una respuesta inexistente y Repaso muestra cero pendientes. Pide marcar como vista una ficha que ya lo está. Una tarjeta sin vencimiento queda fuera tanto de las nuevas como de las vencidas.

Los [campos SRS](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/v2/vistas/progreso.js:205) y [del intento](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/v2/vistas/progreso.js:226) son opcionales incluso cuando los necesitan [la programación](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:3202) y [la cola](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:3254). También se admiten `practica.0.resuelto:"false"` con `ts:"ayer"`, `seguridadDeclarada:"false"`, `modoSesion:"foo"`, `repasoDia:0.3`, medio evento de actividad y días SRS duplicados. Véanse [progreso](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/v2/vistas/progreso.js:180), [preferencias y días](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/v2/vistas/progreso.js:248) y el [contrato F01](F:/Proyectos/ProyectoServidor/aprender-v2/especificaciones/producto-v2/contrato-f01-estados.md:73).

**Para cerrar**, rechazar antes de confirmar los registros que carecen de campos imprescindibles o normalizar explícitamente las variantes históricas compatibles. Probar importar, responder, exportar y volver a importar. Comprobar los campos anidados y las unidades enteras por separado.

### Fallo bloqueante de lectura previa

**Inyección de fallo, independiente de la cuota real.** Con las seis claves de Ana presentes, después de validar y antes de confirmar hice que una sola llamada a `getItem` de Ana lanzara una excepción. Dejé operativas las escrituras y los borrados. Repetí en cada posición de la instantánea. Fallando en la primera lectura desaparecieron las seis claves de Ana. Fallando en la segunda solo sobrevivió progreso. En las seis posiciones se perdieron respectivamente 6, 5, 4, 3, 2 y 1 claves tras recargar. Pepe permaneció intacto y el aviso reconoció el fallo.

La [lectura previa](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/v2/vistas/progreso.js:310) comparte el bloque de tratamiento de errores con la escritura. La [reversión](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/v2/vistas/progreso.js:320) borra las seis claves aunque todavía no se haya escrito nada y solo puede reponer las ya leídas. **Para cerrar**, abortar sin mutar cuando la instantánea esté incompleta. Limitar la liberación de espacio a las claves alteradas cuando ya comenzó la aplicación y verificar el estado final.

## B4 a B7 y avisos no bloqueantes

- **B4.** Instalé la interceptación antes de navegar y esperé la solicitud observada. Liberé F03 tras pintar Varianza. El título, la última ficha y Visto quedaron en Varianza. El CSV de ventas terminó con `net::ERR_ABORTED` y el catálogo conservó 23 tarjetas. Las pruebas de ida y vuelta y de error tardío pasaron.
- **B5.** El [comparador D-055](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/v2/vistas/leccion.js:444) exige números finitos y fecha de calendario completa. La referencia dio, en orden, 2 y 5, Luis, 80 y 45,25, 2024-01-06 y ciudad nula. El motor ejecutó y mostró las filas con importe `'error'` y fecha terminada en `xyz`. Ambas recibieron «aún no cumple». También rechazó importe convertido a texto, NaN, infinito y 2024-02-31. Aceptó la fecha ISO exacta y la referencia al repetir. La batería cubre orden, columnas, cero filas y ejemplos 1, 3 y 5.
- **B6.** Además del cierre interior, fallo del constructor y desmontaje de la batería, cerré desde el botón exterior con el trabajador activo. Quedaron cero trabajadores. Al reabrir, Pyodide ejecutó `print(2+2)` y devolvió 4. Al pasar a Temario quedaron cero trabajadores.
- **B7.** Probé Tab de Exportar a Importar e Intro en el quiz y la paginación. En claro y oscuro los tres controles o destinos mostraron contorno sólido de 3 px. El veredicto tiene `role=status`. La cancelación devuelve el foco y el fallo de cuota ya lo lleva al aviso.
- **Avisos.** Corregidos el próximo vencimiento de fichas sin marcar y la comprobación de Avanzado, con 199 conceptos. Persisten «1 respuestas» y «1 claves restauradas». En las pruebas de [fase](F:/Proyectos/ProyectoServidor/aprender-v2/scripts/comprobar-ola2-regresiones.mjs:465) y [CSV](F:/Proyectos/ProyectoServidor/aprender-v2/scripts/comprobar-ola2-regresiones.mjs:507) conviene interceptar antes de abrir la ruta y exigir que se observe la solicitud. La batería de SQL admite también un error del motor como rechazo. Conviene exigir las filas calculadas y el veredicto negativo.

## Contenido, puertas y alcance

Las rutas y los bytes de los **467 Markdown** coinciden entre archivo y producto. El portal cargado y [cifras.py](F:/Proyectos/data-school/tools/cifras.py) dan **467 conceptos y 465 con evidencia**. Los dos conceptuales son `fuentes-y-canales` y `rutas-de-aprendizaje`. El validador da 13 fases, 37 fichas en F11, 817 pares competencia-ficha, 1.239 preguntas y 1.499 bloques, 981 verificables.

| Puerta local | Resultado |
|---|---|
| `npm run test:ola2-regresiones` | **82/82** |
| `test:ola2`, `test:v2`, `test:ola1` | 40/40, 34/34, 23/23 |
| `test:sql`, `test:offline` | 24/24 y 100/100 con corte real de servidor |
| `test:tipografia`, `test:usabilidad`, `test:interfaz` | 69/69, 131/131, 21/21 |
| Batería de `test:estados` | 38/38, resumen capturado en memoria para conservar el JSON versionado |
| `node scripts/comprobar-portada.mjs` | 48/48 |
| `npm test` | Verde, sesión, API aislada y 9 recursos HTTP |
| `node generar.mjs --validar` y `tools/cifras.py` | 467/467 válidos y paridad 467/465 |
| `git diff --check 0d7bf60..9379848` | Salida 0 |

**Alcance.** Node 24.19.0, Playwright y Chromium sin interfaz en contextos efímeros y servidores de prueba locales. Usé la distribución existente. Verifiqué la igualdad de los scripts revisados con sus copias servidas y la inclusión exacta del monolito en el paquete. Las simulaciones se limitaron a los contextos de prueba. No reconstruí ni modifiqué el producto, ni hice commit, push o despliegue. No repetí los 981 scripts ni certifiqué la visualización de sus salidas, otros motores o lectores de pantalla.

**Condición de GO.** Conservar cada intento al declarar la seguridad, mantener la identidad de página al navegar a Inicio y Proyectos, garantizar que las copias aceptadas sigan siendo utilizables y abortar sin borrar si falla la lectura inicial. Incorporar estas reproducciones a la batería y repetir las puertas.
