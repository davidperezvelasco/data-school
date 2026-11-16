He revisado código, manifiesto y capturas, sin editar. Hay 23 conjuntos y sus checksums coinciden con los CSV locales.

1. **Qué le falta a la ficha**

La base existe: descarga, columnas con tipos/unidades, proyectos enlazados por `datos` y checksum. El orden recomendado sería:

- **Presentación:** título, propósito, qué representa una fila y aviso visible de datos sintéticos.
- **Descarga:** CSV, nombre, tamaño y formato junto al botón; indicar codificación y separador.
- **Muestra real:** primeras 5–10 filas del CSV, con desplazamiento horizontal y número total de registros.
- **Diccionario:** añadir significado de cada columna, valores/categorías posibles, nulos y claves. Por ejemplo, explicar qué significa `parada=1` y cómo afecta al tiempo de vuelta.
- **Calidad y límites:** ausencias, duplicados o anomalías esperadas; qué análisis permite el conjunto y qué conclusiones exceden sus supuestos.
- **Proyectos que lo usan:** título, nivel, objetivo breve y acceso directo; destacar uno para empezar.
- **Procedencia y reproducibilidad:** generador, semilla concreta, versión del conjunto, licencia enlazada con explicación breve y SHA-256 completo copiable.

Parte requiere ampliar el manifiesto: actualmente no declara tamaño, semilla individual, advertencias ni descripción semántica de columnas. Su `version: 1` global no identifica por sí sola una revisión de cada conjunto.

2. **Listado: sí necesita filtros ligeros**

Con 23 tarjetas, añadiría búsqueda por título, descripción y columnas; filtro por **tema** —negocio, deportes, finanzas, energía, texto/imágenes— y por **ruta de los proyectos asociados**.

Mantendría una única rejilla, contador de resultados y «Limpiar filtros». No priorizaría licencia u origen: los 23 comparten CC0-1.0 y origen sintético. Evitaría paginación por ahora.

3. **Tres mejoras de menos de una hora cada una**

- **Corregir la promesa del encabezado y mostrar “0 proyectos”**: `encuestas-satisfaccion` y `algoritmos-tiempos` no tienen consumidores enlazados, aunque el texto afirma que todos los tienen. **15–25 min.**
- **Añadir búsqueda textual con contador y estado sin resultados**, aprovechando los metadatos actuales. **35–55 min.**
- **Crear un bloque de procedencia:** generador ya declarado, licencia enlazada y checksum copiable, con confirmación accesible. **30–45 min.**

4. **Siguiente paso: seis proyectos de referencia revisados**

Conectan estos datos con una pregunta, un método reproducible y un resultado evaluable; hacen útil el catálogo inmediatamente.  
Revisar seis recorridos completos aportará ejemplos fiables y revelará carencias concretas que después podrán resolver las lecciones cortas.
