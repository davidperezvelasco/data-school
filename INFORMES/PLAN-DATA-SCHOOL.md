# Data School: plan de producto y contenido (investigación + Codex)

Fecha: 2026-11-16. Fuentes: revisión del sitio y del catálogo, investigación de seis portales
(`INFORMES/INVESTIGACION-PORTALES.md`) y tres consultas a Codex
(`CODEX-ESTRATEGIA-DATA-SCHOOL.md`, `CODEX-PROYECTOS-PLAN.md`, `CODEX-PROYECTOS-PROFESIONAL.md`,
`CODEX-PROYECTOS-REVISION.md`, `CODEX-PROYECTOS-VERIFICACION.md`).

## 1 · Qué es Data School

Plataforma de autoestudio en español para aprender datos e ingeniería con explicaciones, práctica y
proyectos reproducibles. **No** es una titulación, ni formación tutorizada, ni una promesa de empleo.
El valor está en conectar lo que estudias con resultados que puedes comprobar y explicar.

## 2 · Arquitectura de información (seis secciones)

| Sección | Función | Estado |
|---|---|---|
| **Inicio** | Propuesta + dos entradas: «Empieza aquí» y «Continúa» | Existe; falta separar las dos entradas |
| **Rutas** | Recorridos por objetivo, con requisitos, dedicación y proyecto final | Existe a medias (rutas BI, ML) |
| **Temario** | Temas, lecciones, preguntas y laboratorios | Existe (459 fichas), sin lecciones cortas ni preguntas |
| **Proyectos** | Elegir, descargar, resolver hitos, comprobar entrega | **Rediseñado**: tarjetas, colecciones, filtros, paginación |
| **Casos resueltos** | Problemas completos con decisiones, resultados y límites | Existe (finanzas, F1, fútbol) en cuatro apartados |
| **Mi estudio** | Pendiente, repaso, notas, favoritos, evidencias | Existe parcialmente |

Búsqueda global transversal; datasets con ficha propia.

## 3 · Modelo de contenido

- **Tema** agrupa lecciones y declara relaciones.
- **Lección**: objetivo observable + explicación + ejemplo + práctica.
- **Pregunta**: evalúa un objetivo, con respuesta y explicación.
- **Proyecto**: problema abierto con entregable, requisitos y rúbrica.
- **Caso**: resolución argumentada, se entiende sola.
- **Dataset**: procedencia, licencia, diccionario, versión y advertencias.
- **Ruta**: ordena lecciones y proyectos hacia un resultado.

IDs estables y relaciones por referencia; el contenido no se duplica entre rutas.

## 4 · Plantilla de proyecto (aplicada)

Ocho bloques, en este orden, ya en la ficha:

1. **El encargo** (pregunta, rol, nivel, horas, qué se entrega).
2. **El resultado que vas a construir** (salida de ejemplo, panel o tabla).
3. **Preparación** (ruta de aprendizaje, lo que hay que saber, herramientas).
4. **Datos y materiales** (fuente, muestra, licencia, starter y descarga).
5. **Plan de trabajo** (fases e hitos con evidencia esperada).
6. **Comprobación** (criterio de terminado y rúbrica).
7. **Tu entrega** (starter y espacio de entrega).
8. **Referencia y continuación** (qué mejora al corregir, error típico, siguientes pasos).

Pendiente: miniatura del resultado en la tarjeta del catálogo (captura, tabla o diagrama) y campos
nuevos `preguntaNegocio`, `destinatario`, `resultadoPreview`, `artefactosEsperados`, `entorno`.

## 5 · Sistema visual

Serif para títulos, sans para lectura, monoespaciada para código; fondo papel, tinta y verde de
acción; escala 14/16/18/24/32/40; espaciado 4–64; estados con texto además de color. Quitar
estadísticas decorativas, etiquetas redundantes y tarjetas dentro de artículos.

## 6 · Calidad antes de publicar (lista de control)

Objetivo y público explícitos; exactitud revisada; código ejecutado con resultados coherentes;
preguntas sin ambigüedad; datos trazables con licencia y límites; proyecto realizable con los
materiales y rúbrica aplicable; enlaces y descargas funcionando; lectura móvil y teclado; sin
promesas de dominio por visitas. Lo incompleto queda como borrador, fuera de los recorridos.

## 7 · Plan de 30 días

- **Días 1–7:** inventariar 63 proyectos y 459 fichas con tipo, nivel, objetivo y estado; diez
  problemas prioritarios.
- **Días 8–14:** congelar plantillas (lección, proyecto, caso) y dos rutas completas reutilizando
  contenido.
- **Días 15–23:** seis proyectos de referencia, doce lecciones, tres casos y tres datasets con
  revisión completa y evidencia de ejecución.
- **Días 24–30:** probar con cinco personas el recorrido elegir → estudiar → resolver → comprobar;
  corregir bloqueos y publicar el informe.

## 8 · Hecho en esta tanda

- Página de proyectos: tarjetas, seis colecciones, filtros con recuento cruzado, paginación y URL.
- Ficha de proyecto: ocho bloques con jerarquía correcta y acciones al principio.
- Casos de datos: cuatro apartados, tono humano y código plegado.
- Dos revisiones de Codex aplicadas y una verificación con recorridos comprobados en navegador.
