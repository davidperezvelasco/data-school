La ficha tiene bastante contenido; le falta convertirlo en un recorrido claro. Revisé código y catálogo: son **63 proyectos**, todos con aprendizajes, ruta, fases, hitos y rúbrica. No he editado archivos.

**(1) Qué comparten las referencias y qué falta aquí**

Mi lectura: hacen reconocible **qué aprenderás, qué harás y cómo sabrás que has terminado**. [roadmap.sh](https://roadmap.sh/) orienta por rol y habilidad; [Kaggle Learn](https://www.kaggle.com/learn) organiza microcursos; [Mode](https://www.thoughtspot.com/sql-tutorial/sql-select) conecta explicación, tabla y problema; [dbt Learn](https://learn.getdbt.com/catalog) estructura formación aplicada; [Zoomcamp](https://github.com/DataTalksClub/data-engineering-zoomcamp) culmina en un pipeline completo. No todos ofrecen el mismo seguimiento o certificación.

En [la ficha actual](/F:/Proyectos/ProyectoServidor/aprender/sitio/app.js:11438):

- El resultado aparece después de requisitos, herramientas y descargas; P20 tiene una excepción mucho más visual.
- Se duplican descarga inicial/«Código descargable» y plan de fases/hitos, sin explicar su relación.
- La ruta enumera conceptos, pero no muestra preparación personal ni siguiente paso.
- «Mi espacio de entrega» abre un formulario genérico, sin trasladar el proyecto elegido.
- La rúbrica compara textos por palabras presentes: eso no demuestra que el código o el análisis funcionen.

La profesionalidad vendría de **jerarquía, continuidad y evidencia comprobable**.

**(2) Plantilla propuesta: ocho bloques, en este orden**

| Bloque | Contenido y acción del usuario |
|---|---|
| 1. Encargo | Pregunta concreta, destinatario, rol, nivel y horas. Decidir si le interesa y pulsar «Empezar/Continuar». |
| 2. Resultado que construirás | Previsualización y entregables. Ampliar el ejemplo y entender qué debe producir. |
| 3. Preparación | Aprendizajes, requisitos orientativos y entorno. Abrir conceptos pendientes y comprobar instalación. |
| 4. Datos y materiales | Fuente, muestra, esquema, licencia, versión y starter. Explorar filas y descargar lo necesario. |
| 5. Plan de trabajo | Fases con hitos asociados y evidencia esperada. Entrar al siguiente paso y retomar el trabajo. |
| 6. Comprobación | Criterio de terminado, rúbrica y alcance de cada validador. Comprobar resultados y autoevaluar metodología. |
| 7. Mi entrega | Borrador vinculado al proyecto, archivos/evidencias e historial. Guardar, entregar y comparar versiones. |
| 8. Referencia y continuación | Solución separada, errores habituales y límites. Comparar después del intento y elegir siguiente proyecto. |

**(3) Mostrar la entrega antes de abrirla**

En cada tarjeta: miniatura legible del resultado y etiqueta «Panel», «Informe», «Pipeline» o «Modelo». En la ficha: versión ampliada inmediatamente bajo el encargo.

Usaría captura para dashboards; tabla HTML con unidades para SQL/análisis; diagrama de flujo más una salida comprobada para pipelines; gráfico de evaluación para modelos. Un notebook merece mostrar su conclusión, no una pantalla de código.

Cada previsualización debe indicar **«Ejemplo de referencia»**, dataset/versión y acceso al artefacto reproducible. La entrega del alumno debe identificarse aparte. Ya existe `SALIDAS_PAQUETES`: conviene aprovecharla, seleccionando resultados significativos en lugar de las primeras seis líneas.

**(4) Campos y migración**

Añadiría al [catálogo](/F:/Proyectos/ProyectoServidor/aprender/sitio/proyectos.js:72):

- `preguntaNegocio`, `destinatario`.
- `resultadoPreview: { tipo, recurso, alt, pie, artefactoRef }`.
- `artefactosEsperados: [{ tipo, formato, descripcion }]`.
- `entorno: { requisitos, preparacion, comandoInicio }`.
- Referencias explícitas fase → hitos → comprobaciones.
- `datasetVersion`, `revisionContenido`, `revisadoEn`.

Mantendría los campos existentes. Un adaptador derivaría la presentación desde `aprende`, `entregable`, `roadmap`, manifiestos y paquetes; un pequeño mapa por ID contendría excepciones editoriales. Generaría tablas/previews desde artefactos existentes y un informe de campos pendientes. Preguntas y capturas ausentes requieren revisión gradual, sin inventarlas. Conservaría IDs y progreso; el estado del alumno viviría separado del catálogo.

**(5) Esta tarde**

1. Reordenar la ficha y unificar descargas.
2. Subir la salida esperada al segundo bloque y añadir navegación por anclas.
3. Incorporar previews reales a tres proyectos representativos mediante el adaptador.

**No cabe esta tarde:** un recorrido completo de progreso y entregas por proyecto con validación fiable para los 63; exige persistencia, migración y pruebas de recuperación y reentrega.
