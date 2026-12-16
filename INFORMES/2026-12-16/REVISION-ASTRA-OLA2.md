# Revisión independiente de Astra · Data School · Ola 2

16 de diciembre de 2026 · **NO-GO** para cerrar la Ola 2 en `73aac16`.

La ruta de estudio puede **borrar intentos ya guardados**. La exportación de un perfil incluye datos de otros perfiles y la importación puede inutilizar las fichas. También he reproducido sustituciones de contenido tras navegar, colisiones entre ejemplos SQL y un bloqueo del editor Python. Las diez baterías de integración pasan. Ninguna recorre la secuencia completa que pierde los intentos.

## Alcance y método

Revisé los 23 archivos del diff `ff3112e..73aac16` en la rama `v2/ola-1` del producto. Contrasté el resultado con [ESPECIFICACION-v2.md](F:/Proyectos/data-school/ESPECIFICACION-v2.md), [OLA-2-INTEGRACION.md](F:/Proyectos/data-school/INFORMES/2026-12-16/OLA-2-INTEGRACION.md), [sitio/v2/vistas/README.md:17](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/v2/vistas/README.md:17), [D-055](F:/Proyectos/data-school/DECISIONES.md:138) y las notas de las maquetas. Distingo los mínimos de la especificación de las diferencias adicionales respecto a las maquetas.

Ejecuté las pruebas en localhost con Node 24.19.0, Playwright y Chromium sin interfaz, con perfiles efímeros y el sitio ya generado de 464 conceptos. Comprobé que los JS y CSS modificados de v2 coincidían byte a byte con la distribución local. No reconstruí el sitio ni comprobé el despliegue remoto `data-school-site@6db90a7`. Al terminar aparecieron cambios concurrentes de tres conceptos de F11 y su verificación, ajenos al diff. No los modifiqué ni los cuento en esta revisión.

## Bloqueantes por prioridad

### B1 · P0 · Repaso sobrescribe los intentos y las tarjetas recién guardados

**Código** · [sitio/v2/vistas/leccion.js:146](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/v2/vistas/leccion.js:146) y [sitio/v2/vistas/leccion.js:166](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/v2/vistas/leccion.js:166) escriben directamente en el almacenamiento. [sitio/app.js:248](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:248) y [sitio/app.js:264](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:264) leen el estado al arrancar. [sitio/app.js:2842](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:2842) y [sitio/app.js:3194](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:3194) vuelven a escribir los mapas enteros desde memoria.

1. En un perfil de prueba, guardar `aprender.perfil=ana` y `aprender.v1.progreso.ana={"sql-select-y-filtros":{"visto":true}}`. Recargar para arrancar con ese estado.
2. En `#/c/varianza-y-desviacion`, responder la primera pregunta y marcar la ficha como vista. Comprobar que `varianza-y-desviacion#0` existe en `aprender.v1.intentos.ana` y `aprender.v1.srs.ana`.
3. Ir a `#/repaso` sin recargar y responder la primera pregunta SQL. En ambos mapas quedó **solo** `sql-select-y-filtros#0`. Desaparecieron el intento y la programación de Varianza.

Con el perfil vacío, tras responder y marcar Varianza, Repaso muestra cero pendientes. Al recargar aparecen dos preguntas nuevas. Tras una importación real observé cero antes de recargar y cuatro después. El monolito también fija el perfil al arrancar en [sitio/app.js:127](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:127), mientras v2 lo relee en cada acción.

**Cierre** · Unificar el estado activo y la escritura de intentos, SRS y progreso. Al importar o cambiar de perfil, actualizar también el consumidor de Repaso antes de permitir nuevas respuestas. Probar ambos sentidos sin recargar y comprobar la persistencia tras recargar, con y sin sufijo.

### B2 · P0 · La copia de Ana contiene datos de Pepe y permite sobrescribirlos

**Código** · [sitio/v2/vistas/progreso.js:96](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/v2/vistas/progreso.js:96), [sitio/v2/vistas/progreso.js:109](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/v2/vistas/progreso.js:109), [sitio/v2/vistas/progreso.js:120](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/v2/vistas/progreso.js:120) y [sitio/v2/vistas/progreso.js:151](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/v2/vistas/progreso.js:151).

Con Ana activa y progreso local de Ana y Pepe, pulsar «Exportar mis datos». En el JSON descargado encontré `aprender.v1.progreso.pepe`, además de los datos de Ana, `aprender.v1.cola`, `aprender.v1.manifiesto` y una marca de migración. El filtro por prefijo admite todos los perfiles y datos auxiliares. La importación acepta esas mismas claves y puede cambiar `aprender.perfil` sin confirmar. El riesgo se materializa al compartir el archivo o restaurarlo en un navegador compartido. No observé envío automático a un servidor.

**Cierre** · Definir las claves educativas del perfil seleccionado, separar las globales y excluir colas, cachés y terceros. Mostrar el destino y pedir confirmación antes de sustituirlo. Exportar Ana, cambiar el progreso de Pepe, restaurar Ana y verificar que Pepe queda intacto.

### B3 · P1 · Una copia inválida rompe la lectura y puede dejar una restauración parcial

**Código** · [sitio/v2/vistas/progreso.js:142](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/v2/vistas/progreso.js:142), [sitio/v2/vistas/progreso.js:177](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/v2/vistas/progreso.js:177), [sitio/v2/vistas/progreso.js:46](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/v2/vistas/progreso.js:46) y [sitio/v2/vistas/leccion.js:260](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/v2/vistas/leccion.js:260).

En un contexto vacío importar este archivo.

```json
{"version":55,"claves":{"aprender.v1.progreso":"null"}}
```

La interfaz anunció «Copia importada: 1 claves restauradas». El repintado lanzó `Cannot read properties of null (reading 'como-estudiar')`. Al abrir Varianza apareció un error de contenido con el mismo origen. Reintentar la descarga no corrige el progreso. El bucle también escribe una clave cada vez sin reversión si se agota la cuota. Este último caso se deduce del código.

**Cierre** · Validar versión, claves, tipos y contenido de todos los valores antes de escribir. Conservar y restaurar el estado anterior si falla la operación. Rechazar copias vacías o corruptas sin anunciar éxito. Probar cuota agotada en la segunda escritura y navegación durante la lectura del archivo.

### B4 · P1 · Una respuesta antigua sustituye la ficha o el catálogo actual

**Código** · [sitio/v2/vistas/leccion.js:334](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/v2/vistas/leccion.js:334), [sitio/v2/vistas/leccion.js:344](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/v2/vistas/leccion.js:344), [sitio/v2/vistas/leccion.js:364](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/v2/vistas/leccion.js:364), [sitio/v2/vistas/datasets.js:142](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/v2/vistas/datasets.js:142) y [sitio/v2/vistas/datasets.js:157](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/v2/vistas/datasets.js:157).

- Con el service worker bloqueado y la caché vacía, retrasar `datos/fase-f03.js` 1.450 ms. Abrir SQL y, mientras espera, Varianza. Aparece Varianza y después «SQL: consultas y filtros» bajo la URL de Varianza. Sus botones actúan sobre la ficha antigua.
- Retrasar `ventas-mensuales.csv` 1.350 ms. Abrir el detalle y volver a `#/datasets` antes de recibirlo. El catálogo se convierte en «Ventas mensuales por tienda» sin cambiar la URL.

La bandera compartida `vivo` vuelve a ser verdadera al montar el segundo destino. El registro protege la carga del módulo, pero este arranca promesas internas que sobreviven al montaje.

**Cierre** · Identificar cada montaje y comprobarlo en las ramas de éxito y error. Cancelar las peticiones que lo permitan. Verificar A → B, A → B → A, error tardío y que la acción posterior escribe sobre el destino visible.

### B5 · P1 · La lección SQL falla al ejecutar sus ejemplos en la misma sesión y falta el comprobador de D-055

**Código** · [contenido/f03/sql-select-y-filtros.md:132](F:/Proyectos/ProyectoServidor/aprender-v2/contenido/f03/sql-select-y-filtros.md:132), [contenido/f03/sql-select-y-filtros.md:165](F:/Proyectos/ProyectoServidor/aprender-v2/contenido/f03/sql-select-y-filtros.md:165), [contenido/f03/sql-select-y-filtros.md:197](F:/Proyectos/ProyectoServidor/aprender-v2/contenido/f03/sql-select-y-filtros.md:197), [sitio/v2/vistas/leccion.js:356](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/v2/vistas/leccion.js:356), [sitio/v2/sql/bloque-sql.js:311](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/v2/sql/bloque-sql.js:311) y [sitio/v2/sql/motor-sql.js:278](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/v2/sql/motor-sql.js:278).

En `#/c/sql-select-y-filtros` ejecutar sin editar el primer bloque y luego el tercero y el quinto. El primero devuelve los pedidos 3 y 1. Los otros dos fallan con `Catalog Error: Table with name "pedidos" already exists!`. Hay cinco ejemplos independientes con `CREATE TABLE pedidos` y una conexión compartida. El motor y el contenido ya existían, pero la integración de la vista no resuelve el conflicto.

Además, los cinco editores son libres. Falta el ejercicio que evalúa la consulta sobre las cinco columnas y distingue el orden 2, 5 de 5, 2 según [D-055](F:/Proyectos/data-school/DECISIONES.md:138) y [M-05](F:/Proyectos/data-school/INFORMES/2026-12-14/MAQUETAS/03-leccion.md:53). La corrección del dato sí está presente.

**Cierre** · Aislar el estado de cada ejemplo y permitir repetirlo. Ejecutar los cinco en orden y dos veces en una sola pestaña. Comprobar el resultado real del ejercicio, incluidos nombres de columnas, filas, valores, nulos y desempate. Rechazar una columna omitida, `AND 1=0` y orden inverso.

### B6 · P1 · Cerrar durante la ejecución inutiliza el editor y salir deja trabajadores activos

**Código** · [sitio/v2/python/bloque-python.js:72](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/v2/python/bloque-python.js:72), [sitio/v2/python/bloque-python.js:112](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/v2/python/bloque-python.js:112), [sitio/v2/python/bloque-python.js:128](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/v2/python/bloque-python.js:128), [sitio/v2/python/bloque-python.js:155](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/v2/python/bloque-python.js:155) y [sitio/v2/vistas/leccion.js:379](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/v2/vistas/leccion.js:379).

En Varianza, abrir Python, pulsar «Ejecutar», cerrar mientras descarga y volver a abrir. Quedan cero trabajadores, el botón deshabilitado y «Descargando el intérprete y ejecutando…» indefinidamente. El cierre cancela el reloj y evita que se reactive el botón. El botón exterior solo alterna la visibilidad. Tras completar el ejemplo NumPy y navegar a Temario seguía vivo un trabajador. Tras volver, ejecutar y salir otra vez observé dos trabajadores activos en Progreso. La observación demuestra que sobreviven a la navegación, sin establecer cuánto tarda el navegador en liberarlos.

**Cierre** · Restablecer el estado y devolver el foco al cerrar, unificar las dos vías de ocultación y liberar trabajadores y temporizadores al desmontar. Cubrir también la excepción síncrona de `new Worker`, que ocurre antes de instalar el reloj.

### B7 · P1 · El foco de importación es invisible y la corrección del quiz pierde el foco

**Código** · [sitio/v2/vistas/progreso.js:112](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/v2/vistas/progreso.js:112), [sitio/v2/vistas/progreso.css:13](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/v2/vistas/progreso.css:13), [sitio/v2/vistas/leccion.js:203](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/v2/vistas/leccion.js:203) y [sitio/v2/vistas/temario.js:198](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/v2/vistas/temario.js:198).

Pulsar Tab desde «Exportar mis datos». El foco llega a un archivo recortado a `rect(0px, 0px, 0px, 0px)` y la etiqueta visible carece de contorno. En la primera opción del quiz, pulsar Intro. Se deshabilitan todas las opciones, el foco pasa a `BODY` y la explicación aparece sin un veredicto textual anunciado. Al activar «Siguiente» en la paginación del temario también se pierde el foco al reemplazar los botones.

**Cierre** · Hacer visible el foco en el control de importación, anunciar el resultado del quiz y llevar el foco a un destino útil. Conservar o restaurar el foco al paginar. Verificar la navegación completa con teclado en ambos temas. Es un criterio expreso del apartado 5.

## Avisos y diferencias con las maquetas

| Prioridad | Evidencia y reproducción | Resultado y recomendación |
|---|---|---|
| P1 | [sitio/v2/vistas/leccion.js:149](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/v2/vistas/leccion.js:149) y [sitio/app.js:3225](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:3225). Responder SQL sin marcar visto, adelantar el vencimiento de la tarjeta al día anterior y recargar Repaso. | La tarjeta existe, pero queda excluida. Repaso indica cero pendientes y anuncia como próxima una fecha pasada. La regla de «visto» es previa. Aclarar al alumno el requisito o hacer elegibles las preguntas ya contestadas. |
| P1 | [sitio/v2/vistas/leccion.js:97](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/v2/vistas/leccion.js:97) y [sitio/v2/vistas/leccion.js:235](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/v2/vistas/leccion.js:235). Marcar Dominado desde cero y después activar Visto. | El primer clic guarda también visto, pero queda «Marcar como visto». El siguiente puede dejar `dominado=true` y `visto=false`. Progreso lo cuenta y Repaso lo excluye. Sincronizar ambos controles y sus estados accesibles. |
| P2 | [sitio/v2/vistas/leccion.js:342](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/v2/vistas/leccion.js:342) y [sitio/v2/vistas/progreso.js:76](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/v2/vistas/progreso.js:76). Abrir Varianza y entrar en Progreso. | Falta «Última ficha abierta». Se escribe JSON y se compara la cadena con comillas contra los identificadores. Portada la deserializa en [sitio/v2/vistas/portada.js:124](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/v2/vistas/portada.js:124). |
| P2 | [sitio/v2/vistas/leccion.js:361](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/v2/vistas/leccion.js:361) y [sitio/app.js:8841](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:8841). Abrir Varianza, volver a Temario y entrar otra vez en la misma ficha. | Con la fase ya resuelta aparecen **dos** paneles de material sin conexión. Dar la responsabilidad de conexión a un solo lugar y comprobar que el panel sea único también tras reintentos. |
| P2 | [sitio/v2/vistas/temario.js:61](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/v2/vistas/temario.js:61), [sitio/v2/vistas/temario.js:84](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/v2/vistas/temario.js:84) y [sitio/v2/vistas/temario.js:225](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/v2/vistas/temario.js:225). Pulsar «Ver Avanzado». | La tarjeta destaca 158 y el filtro devuelve 198 por los 40 expertos. Aclarar el total y distinguir el subgrupo. El botón conserva `aria-pressed=false` incluso con el radio activado. Recalcularlo al cambiar o limpiar filtros. |
| P2 | [sitio/v2/vistas/leccion.js:81](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/v2/vistas/leccion.js:81) y [sitio/v2/vistas/leccion.js:279](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/v2/vistas/leccion.js:279). Abrir SQL en escritorio. | La navegación usa orden alfabético dentro de la fase. Ofrece Modelado y Subconsultas en vez de Ficheros y Uniones, según la [secuencia de la maqueta](F:/Proyectos/data-school/INFORMES/2026-12-14/MAQUETAS/03-leccion.md:69). El índice mantiene «§1», «§2» y siguientes, prohibidos por el apartado 5. El elemento de navegación sí está libre de h2. |
| P2 | [sitio/v2/vistas/buscar.js:59](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/v2/vistas/buscar.js:59) y [sitio/v2/vistas/buscar.js:83](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/v2/vistas/buscar.js:83). Buscar «sql» y luego «luz». | Para «sql» se anuncian 33 conceptos, 1 laboratorio y 1 proyecto. Solo se puede acceder a los 12 primeros conceptos desde ese resultado. Para «luz» aparecen 4 conceptos y 3 proyectos. Faltan casos y datos previstos por [M-14](F:/Proyectos/data-school/INFORMES/2026-12-14/MAQUETAS/10-buscar.md:26). Añadir acceso al resto y definir o ampliar el alcance. |
| P2 | [sitio/v2/vistas/datasets.js:68](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/v2/vistas/datasets.js:68), [sitio/v2/vistas/datasets.js:133](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/v2/vistas/datasets.js:133) y [sitio/v2/vistas/datasets.js:157](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/v2/vistas/datasets.js:157). Abrir el catálogo y una ficha con CSV sin guardar, sin red. | La introducción dice «reales o sintéticos» para los 23 sintéticos. Falta el filtro de la [maqueta 09](F:/Proyectos/data-school/INFORMES/2026-12-14/MAQUETAS/09-datasets.md:7). Si falla el CSV se pierde incluso el diccionario disponible en el catálogo. Separar el fallo de la vista previa y permitir reintentar. |
| P2 | [sitio/v2/vistas/progreso.js:85](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/v2/vistas/progreso.js:85), [sitio/v2/vistas/progreso.js:90](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/v2/vistas/progreso.js:90), [sitio/v2/vistas/progreso.js:101](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/v2/vistas/progreso.js:101) y [sitio/v2/vistas/rutas.js:6](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/v2/vistas/rutas.js:6). Responder una vez y comparar Progreso con Rutas. | Aparecen «Perfil local local», «1 respuestas» e identificadores como «analista-de-datos». El recuento refleja los últimos cinco registros por pregunta y se presenta como total. Rutas sigue con el ejemplo etiquetado de Ola 1. La secuencia se duplica en [sitio/v2/ruteo.js:76](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/v2/ruteo.js:76). Compartir datos del perfil y de la ruta. |
| P3 | [sitio/v2/vistas/temario.css:17](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/v2/vistas/temario.css:17), [sitio/v2/vistas/temario.css:29](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/v2/vistas/temario.css:29) y [sitio/estilo.css:2140](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/estilo.css:2140). Inspeccionar las alturas al desplegar los controles. | Los filtros de nivel y salida miden 40 px y los botones del índice de escritorio 32 px. Mejorar el área de interacción. El mínimo explícito de 44 × 44 se refiere a la barra móvil, que sí lo supera. |

## Evidencia favorable y límites de la comprobación

**Vistas y rutas.** Los cinco módulos registran montaje y desmontaje, usan hojas por vista y entran por defecto, incluido el detalle de datos. Se conserva la caída al monolito al fallar el montaje síncrono. El paso a Glosario de [scripts/comprobar-v2.mjs:90](F:/Proyectos/ProyectoServidor/aprender-v2/scripts/comprobar-v2.mjs:90) y [scripts/comprobar-ola1-regresiones.mjs:61](F:/Proyectos/ProyectoServidor/aprender-v2/scripts/comprobar-ola1-regresiones.mjs:61) sigue probando la salida a una vista antigua. No cubre las carreras internas de B4. Temario identifica correctamente los dos conceptos sin código y los cuatro recuentos. Recorrí los 23 detalles, todos con cinco filas, diccionario del tamaño declarado y editor SQL montado. La consulta inicial de ventas devolvió diez filas. Buscar difiere la carga del índice hasta el foco y recuperó 535 recursos al volver a enfocar tras un fallo de red.

**Python.** En contexto limpio con service worker bloqueado observé cero solicitudes del CDN, cero bytes de Pyodide y cero trabajadores al entrar y al abrir el panel. Tras ejecutar, un trabajador pidió Pyodide 0.27.7. `print(2+2)` devolvió 4 en 3.756 ms. El ejemplo original cargó NumPy y devolvió varianza 2,9167 y desviación 1,7078. `1/0` devolvió `ZeroDivisionError`. Un bucle sin fin se detuvo a los 45.107 ms. La ejecución siguiente devolvió 6. El bloqueo explícito del CDN mostró el error previsto. [sitio/v2/python/python-worker.js:12](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/v2/python/python-worker.js:12) y [sitio/v2/python/bloque-python.js:120](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/v2/python/bloque-python.js:120). El modo sin red simulado de Chromium con service worker no aisló de forma fiable la descarga del trabajador externo. No certifico Pyodide sin red ni una descarga física en móvil.

**D-055.** Comparé [la ficha del archivo](F:/Proyectos/data-school/conceptos/f03/sql-select-y-filtros.md:103) con [contenido/f03/sql-select-y-filtros.md:103](F:/Proyectos/ProyectoServidor/aprender-v2/contenido/f03/sql-select-y-filtros.md:103) y los cinco pares de SQL. La ficha y cuatro scripts son idénticos en bytes. El tercero difiere únicamente en las tildes del comentario de la [copia del archivo](F:/Proyectos/data-school/conceptos/verificacion/sql-select-y-filtros--03.sql:16) frente a [.verificacion/sql-select-y-filtros--03.sql:16](F:/Proyectos/ProyectoServidor/aprender-v2/.verificacion/sql-select-y-filtros--03.sql:16). Ejecuté las dos series con DuckDB 1.5.6 en memoria, una base nueva por script, comprobando cada sentencia. Paridad funcional completa. La fila 5 tiene fecha 2024-01-06. Al filtrar ciudad nula, ordenar por fecha e id devuelve 2, 5 e invertir el desempate devuelve 5, 2. El agregado del día 6 da tres pedidos y 325,25. El aislamiento de estas pruebas explica por qué no detectan B5.

**Progreso.** El recorrido real exportar → vaciar almacenamiento → recargar → importar devolvió los mismos valores para todas las claves del archivo descargado. Los contadores se repintaron y Repaso solo se actualizó tras otra recarga. La condición de restauración se cumple para los bytes de la copia y falla para el estado de uso inmediato. Los riesgos de mezcla y validación se detallan en B1–B3.

**Sin conexión y rendimiento.** [scripts/generar-offline.mjs:25](F:/Proyectos/ProyectoServidor/aprender-v2/scripts/generar-offline.mjs:25) incluye los dos scripts locales de Python, 7.387 bytes en total. El inventario base suma 76 entradas y 4.493.472 bytes de archivos locales, incluido el propio inventario. Verifiqué las huellas de las 75 entradas con hash en el manifiesto del cliente. La instalación solicitó ambos scripts locales sin traer Pyodide, el índice ni DuckDB-WASM. Una lección visitada se pudo recargar sin conexión y el catálogo mostró 23 conjuntos. Un CSV nunca visitado dio un error recuperable al volver al catálogo. La política de [sitio/worker.js:29](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/worker.js:29) excluye el CDN.

En una carga local de portada, Resource Timing registró 2.596.290 bytes de recursos de página y 9.948 de navegación. El tamaño del inventario y los bytes de red miden cosas distintas y no deben sumarse. No extrapolo esas cifras a Pages ni al presupuesto histórico de 509,6 KB. La puerta SQL midió 3.236 ms al primer clic, 48,6 ms en la consulta y 59 ms al repetir. [scripts/comprobar-sql.mjs:201](F:/Proyectos/ProyectoServidor/aprender-v2/scripts/comprobar-sql.mjs:201) aplica el umbral de 1,5 s solo a la consulta con el motor arrancado. El tiempo total en frío superó el objetivo en esta muestra. Falta separar y medir ambos tiempos en condiciones de publicación.

**Accesibilidad.** Comprobé Temario, Varianza, catálogo y detalle de ventas, Progreso y búsqueda con resultados en 1280 × 900 y 390 × 844, claro y oscuro. Sin desbordamiento horizontal de página. Cabecera de 60 px, cuatro destinos móviles de unos 98 × 56 px y sin contorno sobre el principal. En la muestra de texto visible, con fondos compuestos por transparencia, los mínimos fueron 4,96:1 en claro y 5,37:1 en oscuro. El borde del buscador dio 3,48:1 en claro y 4,47:1 en oscuro frente a las superficies medidas. No detecté superficies blancas fijas visibles en oscuro. Estas sondas no cubren todos los estados, imágenes, lectores de pantalla, Safari, Firefox ni dispositivos físicos.

## Puertas ejecutadas y pruebas que faltan

| Batería | Resultado local |
|---|---|
| `npm test` | Verde, sesión, API aislada y 9 recursos HTTP |
| `test:v2`, `test:ola1`, `test:ola2` | 34/34, 23/23, 40/40 |
| `test:sql`, `test:offline` | 24/24 y 100 comprobaciones correctas |
| `test:tipografia`, `test:usabilidad`, `test:interfaz` | Verde, 131/131 y 21/21, respectivamente |
| Batería de `test:estados` | 38/38. Ejecuté [_comprobar-estados-ui.mjs:251](F:/Proyectos/ProyectoServidor/aprender-v2/_comprobar-estados-ui.mjs:251) con servidor local y capturé en memoria la salida JSON para preservar el fichero versionado. Cubre sobre todo Proyectos. |

1. [scripts/comprobar-ola2.mjs:97](F:/Proyectos/ProyectoServidor/aprender-v2/scripts/comprobar-ola2.mjs:97) comprueba la existencia de claves. Añadir la secuencia completa de B1, una tarjeta vencida, una futura y dos perfiles. Verificar los valores tras responder desde ambas vistas.
2. [scripts/comprobar-ola2.mjs:156](F:/Proyectos/ProyectoServidor/aprender-v2/scripts/comprobar-ola2.mjs:156) comprueba el nombre de descarga e importa una copia fabricada. Usar los bytes descargados, vaciar el almacenamiento, restaurar, navegar a Repaso y comprobar el aislamiento y los errores de B2 y B3.
3. [scripts/comprobar-ola2.mjs:110](F:/Proyectos/ProyectoServidor/aprender-v2/scripts/comprobar-ola2.mjs:110) aborta el CDN y comprueba el aviso. Añadir reintento efectivo, ejecución real, excepción del intérprete, límite de tiempo, cierre y desmontaje. Observar las peticiones del contexto y del service worker además de las de la página.
4. [scripts/comprobar-ola2.mjs:131](F:/Proyectos/ProyectoServidor/aprender-v2/scripts/comprobar-ola2.mjs:131) comprueba el montaje de SQL. Añadir ejecución secuencial de los bloques de D-055 y verificación de resultados, peticiones lentas de B4 y unicidad del panel sin conexión.
5. [scripts/comprobar-ola2.mjs:48](F:/Proyectos/ProyectoServidor/aprender-v2/scripts/comprobar-ola2.mjs:48) usa escritorio. Añadir teclado, foco tras cambios del DOM, estados accesibles, cadenas de interfaz, temas y ancho móvil. En búsqueda verificar también acceso al último resultado y recuperación tras error.

**Condición de GO** · Corregir B1–B7 y repetir sus reproducciones con las puertas existentes. La prioridad inmediata es preservar los datos de estudio y separar los perfiles. Esta revisión no ejecutó cambios de producto, commits, publicación ni despliegue.
