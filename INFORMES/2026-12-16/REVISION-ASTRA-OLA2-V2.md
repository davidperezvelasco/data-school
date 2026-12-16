# Reauditoría de Astra · Data School · Ola 2

**NO-GO para cerrar la Ola 2 en `0d7bf60`.** 16 de diciembre de 2026 · Rama `v2/ola-1` · Comparación `73aac16..0d7bf60`.

Las 60 regresiones pasan. Quedan **cuatro bloqueantes**. Repaso puede borrar intentos guardados en otra pestaña, dos rutas de copia pueden exponer datos de otro perfil, una restauración fallida puede perder progreso y D-055 aprueba resultados falsos. Con una copia descargada desde la propia interfaz y la cuota real de Chromium, el perfil pasó de **200 a 40 fichas vistas** pese al mensaje de que se había conservado el estado anterior.

| Caso | Veredicto | Evidencia decisiva |
|---|---|---|
| B1 · Persistencia | **Abierto · P0** | Una pestaña funciona. Dos pestañas del mismo perfil pierden intentos y SRS. |
| B2 · Perfiles | **Abierto · P0** | La copia ordinaria con perfil estable está acotada. El aviso de cuota exporta también a terceros. Un cambio de perfil deja la vista y el archivo en desacuerdo. |
| B3 · Restauración | **Abierto · P0** | Pérdida persistente con cuota real y aceptación de campos internos inválidos. |
| B4 · Navegación | Cerrado | La fase tardía deja operativa la ficha correcta. El CSV se cancela y quedan 23 tarjetas. |
| B5 · SQL | **Abierto · P1** | Diez ejecuciones de ejemplos correctas. El comprobador acepta importes no numéricos y fechas con texto sobrante. |
| B6 · Python | Cerrado | Cierre, reapertura, ejecución real, excepción del constructor y desmontaje correctos. |
| B7 · Teclado | Cerrado en las tres reproducciones | Anillos visibles, veredicto con foco y paginación operativa en claro y oscuro. Queda un aviso en la rama de error de B3. |

## Bloqueantes y pruebas de cierre

### B1 · Repaso abierto antes de la escritura de otra pestaña

[Refresco en el monolito](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:275) · [render](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:8839) · [intentos](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:2858) · [SRS](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:3210).

1. En un contexto limpio, marcar SQL como visto y abrir `#/repaso` en A. Dejar la primera pregunta sin contestar.
2. En B, del mismo contexto, abrir Varianza, contestar la primera pregunta y marcar Visto. Verificar en ambos mapas la entrada `varianza-y-desviacion#0`.
3. Contestar en A sin recargar. En ambos mapas quedó solo `sql-select-y-filtros#0`. Repetido con invitado y con Ana. Las respuestas fueron sucesivas, sin simultaneidad.

El refresco al renderizar y el aviso de la lección actualizan la ventana que los ejecuta. Repaso ya montado sigue serializando sus mapas anteriores. En una misma pestaña verifiqué ambos sentidos y la recarga con y sin sufijo. Una importación con una tarjeta vencida y otra futura propuso solo la vencida sin recargar y conservó la futura al responder.

**Para cerrar**, actualizar los mapas del perfil correcto antes de modificar la pregunta y evitar la sustitución de cambios ajenos. Probar dos páginas del mismo contexto, con tarjetas distintas y con dos respuestas a la misma pregunta. Comprobar valores y longitudes tras recargar.

### B2 · La copia de emergencia y el cambio de perfil eluden el aislamiento

[Copia del aviso de guardado](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:229) · [perfil fijado al inicio](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:127) · [exportación v2](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/v2/vistas/progreso.js:140) · [confirmación](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/v2/vistas/progreso.js:297).

- **Descarga de emergencia.** Con Ana activa, progreso de Ana y Pepe y una cola global, simulé un fallo de cuota al guardar el intento de Repaso de Ana. Pulsé «Descargar copia» en el aviso. El JSON contenía `aprender.v1.progreso.pepe`, `aprender.perfil`, `aprender.v1.cola`, `aprender.v1.manifiesto` y `aprender.v2.copia`, entre otras. Esta ruta heredada sigue recorriendo todo el prefijo. La descarga requiere un clic y no observé envío automático.
- **Cambio de perfil.** Abrí Progreso en A con Ana y SQL visto. En B cambié la clave local de perfil a Pepe, con Varianza vista. A seguía mostrando «Perfil local ana», pero descargó el progreso de Pepe. En A la lección escribió Varianza en Pepe y Repaso presentó SQL y escribió en Ana. El cambio se indujo directamente en el almacenamiento compartido.
- **Confirmación pendiente.** Validé una copia de Pepe, cambié a Ana desde B y confirmé en A con un fallo simulado en la segunda escritura. La instantánea para revertir se tomó de Ana y se escribió sobre Pepe. El progreso de Pepe cambió de Varianza a Embeddings pese al aviso de reversión.

La ruta ordinaria con perfil estable sí restringe las seis bases, excluye claves ajenas, identifica el destino y permite cancelar antes de escribir. **Para cerrar**, compartir esa lista con la descarga de emergencia, sincronizar la identidad en todas las vistas e invalidar una confirmación si cambia el destino. Exigir que la pantalla, la copia, las escrituras y la reversión utilicen el mismo perfil.

### B3 · La reversión falla con cuota real y el validador admite datos corruptos

[Validación de contenido](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/v2/vistas/progreso.js:165) · [aplicación y reversión](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/v2/vistas/progreso.js:213) · [lectura del vencimiento](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:5479).

**Reproducción con cuota real**, en un contexto desechable y sin interceptar las escrituras de Chromium.

1. Preparar 40 fichas vistas, 40 tarjetas y cinco intentos por tarjeta. Descargar desde Progreso. Las tres cadenas de progreso, SRS e intentos midieron 2.369, 3.929 y 16.769 caracteres.
2. En el destino dejar 200 fichas vistas, con 14.985 caracteres de progreso y sin SRS ni intentos. Llenar el espacio restante con una clave auxiliar ajena a la copia hasta el máximo admitido. En esta ejecución cupieron 5.227.693 caracteres de relleno. Recargar y verificar 200/467.
3. Importar el archivo descargado y confirmar. Apareció «No se pudo guardar la copia en este navegador; se conservó el estado anterior». Al recargar quedaron **40/467**, sin SRS ni intentos. En otra prueba con una copia de una ficha quedaron **1/467**.

Reducir progreso libera espacio para introducir SRS. Al fallar intentos, el bucle intenta recuperar el progreso grande antes de retirar el nuevo SRS. Esa escritura tampoco cabe, el error se ignora y el bucle retira SRS después. Nunca vuelve a recuperar el progreso. La prueba de fallo único en la segunda escritura pasa, pero no ejerce esta secuencia.

**Validación interna.** Se rechazaron la versión 55, el progreso nulo y las claves de otro perfil. Salir de la vista durante una lectura retardada y volver no abrió una confirmación antigua. En cambio, la siguiente copia de invitado se confirmó y se anunció como importada.

```json
{
  "version": 1,
  "claves": {
    "aprender.v1.progreso": "{\"sql-select-y-filtros\":{\"visto\":\"false\",\"dominado\":\"false\"}}",
    "aprender.v1.intentos": "{\"sql-select-y-filtros#0\":[{\"correcta\":\"false\"}]}",
    "aprender.v1.srs": "{\"sql-select-y-filtros#0\":{\"venc\":\"no-es-fecha\"}}",
    "aprender.v1.pref": "{\"repasoDia\":\"abc\"}"
  }
}
```

Progreso contó una ficha vista y dominada y un 100 % de aciertos. Con progreso vacío y un vencimiento «ayer», Repaso mostró «La siguiente vence el ayer». El campo de vencimiento se intercala en el HTML sin escape. Debe validarse como fecha y mostrarse como texto.

**Para cerrar**, comprobar tipos y rangos de los campos consumidos, fechas válidas y límites del historial. Revertir primero las escrituras que ocupan espacio nuevo, recuperar los valores originales y verificar todas las claves antes de afirmar que se conservaron. Probar el fallo en cada posición con valores previos distintos, cuota real y comparación exacta tras recargar. Definir también qué ocurre con claves ausentes del archivo. Hoy se conservan aunque el diálogo anuncia sustitución del estudio del perfil.

### B5 · El comprobador acepta valores diferentes de la referencia

[D-055](F:/Proyectos/data-school/DECISIONES.md:138) · [comparador](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/v2/vistas/leccion.js:441) · [limpieza de tablas](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/v2/sql/motor-sql.js:289).

Ejecuté los cinco ejemplos en orden dos veces en una misma pestaña. Los diez terminaron en estado `listo`, con 2, 1, 2, 3 y 1 filas en cada vuelta. La consulta correcta devolvió 2 y 5, Luis, 80 y 45,25, fecha 2024-01-06 y ciudad nula. Se rechazaron `= NULL`, `AND 1=0`, la columna omitida, el orden inverso, sumar uno al importe y la cadena «NULL» como ciudad.

El motor real dio «Correcto» para cada una de estas consultas por separado.

```sql
SELECT id, cliente, 'error' AS importe, fecha, ciudad
FROM pedidos WHERE ciudad IS NULL ORDER BY fecha, id;

SELECT id, cliente, importe, CAST(fecha AS VARCHAR) || 'xyz' AS fecha, ciudad
FROM pedidos WHERE ciudad IS NULL ORDER BY fecha, id;
```

La tabla mostraba dos importes «error» en el primer caso y dos fechas «2024-01-06xyz» en el segundo. La conversión numérica produce `NaN` y la comparación de distancia con el umbral devuelve falso. La fecha solo se compara hasta el décimo carácter. **Para cerrar**, exigir importes finitos y comparar fechas completas en formatos válidos. Incorporar ambos contraejemplos a la batería.

## Reproducciones cerradas y avisos

- **B4.** Retuve la petición de SQL hasta que Varianza estuvo visible y luego la liberé. El título, la última ficha y la acción Visto correspondieron a Varianza. La batería cubre también A → B → A y error tardío. En ventas comprobé la señal de aborto de la descarga al volver al catálogo. Al forzar un fallo del CSV, quedaron cuatro filas de diccionario y el reintento mostró las cinco filas de muestra. La [lección](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/v2/vistas/leccion.js:544) comparte la carga por script y descarta respuestas obsoletas. En [datasets](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/v2/vistas/datasets.js:185) se cancela el CSV. La petición del catálogo sigue protegida por el montaje al pintar, sin cancelación física.
- **B6.** La batería cubre el cierre interior durante la carga, el foco, el fallo síncrono de creación y la salida con un trabajador activo. También cerré desde el botón exterior durante la ejecución. Quedaron cero trabajadores y el editor volvió habilitado. Al reabrir, `print(2+2)` dio 4 con Pyodide real. Tras pasar a Temario quedaron cero trabajadores. [Cierre](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/v2/python/bloque-python.js:101) y [desmontaje](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/v2/vistas/leccion.js:576).
- **B7.** Con Tab desde Exportar llegué al botón Importar. Intro en la primera opción enfocó el veredicto textual con `role=status`. Intro en Siguiente mantuvo el foco en la paginación. Los tres controles mostraron contorno sólido de 3 px en claro y oscuro. Cancelar devolvió el foco a Importar. En el fallo de cuota el foco cayó en `BODY` al retirar la confirmación. Conviene enfocar el aviso también en esa rama. [Importación](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/v2/vistas/progreso.js:300), [quiz](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/v2/vistas/leccion.js:235) y [paginación](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/v2/vistas/temario.js:256).
- **P1 resuelto.** Dominado activa Visto y desmarcar Visto limpia ambos. Coinciden los valores guardados y los dos estados accesibles.
- **P1 pendiente.** Con la ficha sin marcar y la tarjeta vencida el 15 de diciembre, el día 16 Repaso mostró cero pendientes y anunció el día 15 como siguiente vencimiento. [La cola exige Visto](F:/Proyectos/ProyectoServidor/aprender-v2/sitio/app.js:3241). Explicar el requisito y calcular la fecha sobre las tarjetas elegibles.
- **P2 resueltos.** Aparece «Última ficha abierta», el invitado se identifica correctamente y al regresar a Varianza hay un solo panel sin conexión. Avanzado devuelve **199** conceptos, 159 avanzados y 40 expertos. El botón pasa a `aria-pressed=true` y vuelve a falso al limpiar. El [informe de correcciones](F:/Proyectos/data-school/INFORMES/2026-12-16/OLA-2-ASTRA-CORRECCIONES.md:17) y la [aserción](F:/Proyectos/ProyectoServidor/aprender-v2/scripts/comprobar-ola2-regresiones.mjs:414) conservan 198. La expresión acepta la mera palabra «Avanzado». Conviene verificar el total contra catálogo y resumen.
- **P2 pendientes.** La navegación SQL ya enlaza hacia atrás con Ficheros y el índice prescinde del signo decorativo. Hacia delante ofrece Agregaciones en lugar de Uniones de la [maqueta](F:/Proyectos/data-school/INFORMES/2026-12-14/MAQUETAS/03-leccion.md:69). Persiste «1 respuestas». El alcance de Buscar y el filtro de datasets del informe inicial siguen fuera de estas correcciones.

## Paridad de F11 y puertas

Comparé las 467 fichas de las 13 fases entre archivo y producto. Coinciden las rutas y el contenido íntegro de los 467 Markdown. El [recuento del archivo](F:/Proyectos/data-school/tools/cifras.py:22), el manifiesto y el portal dan 465 conceptos con evidencia. Los dos conceptuales son `fuentes-y-canales` y `rutas-de-aprendizaje`. Hay 981 scripts del manifiesto presentes y 981 salidas correspondientes en el archivo.

F11 queda en 37 fichas. Las tres altas tienen dos scripts idénticos a los del archivo y tres preguntas cada una en la web. Las tres figuran en Ingeniería de datos y Algoritmos y software. No encontré referencias a fichas ausentes ni fichas sin competencia. El validador contó 817 pares, 1.239 preguntas y 1.499 bloques, 981 verificables. El desglose de niveles es 81 / 187 / 159 / 40.

**Límite de la evidencia.** El [generador](F:/Proyectos/ProyectoServidor/aprender-v2/generar.mjs:1123) calcula el indicador a partir de bloques marcados como verificables. Las seis salidas nuevas existen en el archivo. La carpeta de salidas del producto local está vacía y el paquete de F11 no contiene paneles de salida real. El recuento 465/467 no certifica que esas salidas se vean en la web. No repetí la ejecución de los 981 scripts.

| Puerta local | Resultado |
|---|---|
| `npm run test:ola2-regresiones` | **60/60** |
| `test:ola2`, `test:v2`, `test:ola1` | 40/40, 34/34, 23/23 |
| `test:sql`, `test:offline` | 24/24 y 100 correctas, con corte del servidor |
| `test:tipografia`, `test:usabilidad`, `test:interfaz` | 69/69, 131/131, 21/21 |
| Batería de `test:estados` | 38/38, salida JSON capturada en memoria para conservar el fichero versionado |
| `node scripts/comprobar-portada.mjs` | 48/48 |
| `npm test` | Verde, sesión, API aislada y 9 recursos HTTP |
| `node generar.mjs --validar` y `tools/cifras.py` | 467/467 válidos y paridad 467/465 |
| `git diff --check 73aac16..0d7bf60` | Tres avisos de línea vacía adicional al final de las fichas nuevas |

**Método y límites.** Revisé el diff de 28 archivos y repetí las pruebas en localhost con Node 24.19.0, Playwright y Chromium sin interfaz en contextos efímeros. Usé la distribución ya generada. Verifiqué la igualdad de los JS y CSS v2 modificados con la distribución y la inclusión exacta de los dos scripts principales en el paquete. No reconstruí, publiqué ni modifiqué el producto. No certifico lectores de pantalla, otros motores ni el despliegue. En la puerta SQL el primer clic en frío tardó 1.613 ms y la consulta 29,9 ms. La repetición tardó 51 ms. Es una muestra local.

**Condición de GO.** Cerrar B1, B2, B3 y B5 con las reproducciones anteriores y repetir las puertas. Priorizar la pérdida de datos y la separación de perfiles. Para las carreras de navegación, instalar la interceptación antes de abrir la ruta y esperar la petición observada. En la [prueba de fase](F:/Proyectos/ProyectoServidor/aprender-v2/scripts/comprobar-ola2-regresiones.mjs:224) y la [de ventas](F:/Proyectos/ProyectoServidor/aprender-v2/scripts/comprobar-ola2-regresiones.mjs:266) puede instalarse demasiado tarde.
