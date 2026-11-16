# Cómo están hechos los portales de estudio de datos que funcionan

Investigación hecha el 2026-11-16 para tomar decisiones sobre Data School. No es una lista de
enlaces: es lo que copio de cada uno y lo que descarto.

## 1 · Los seis portales mirados

| Portal | Qué es | Cómo estructura el estudio | Cómo presenta los proyectos |
|---|---|---|---|
| [Data Engineering Zoomcamp](https://github.com/DataTalksClub/data-engineering-zoomcamp) | Curso gratuito de 9 semanas | Módulos semanales con dataset, vídeo, deberes y un proyecto final | El proyecto final es el examen: pipeline completo, revisión por pares y certificado |
| [roadmap.sh](https://roadmap.sh/roadmaps) | 99 rutas por rol y por tecnología | Rutas visuales por rol (data engineer, analista, AI) y por skill (SQL, Python); cada nodo abre recursos y se marca como hecho | No presenta proyectos: presenta el mapa de lo que hay que saber |
| [Kaggle Learn](https://www.kaggle.com/learn) | Micro-cursos | Lecciones cortas + ejercicio en cuaderno, con certificado por curso | El proyecto es la competición o el cuaderno público |
| [Mode SQL Tutorial](https://app.mode.com/tutorial) | Tutorial de SQL | Cada lección tiene su dataset y problemas de práctica | Los problemas se resuelven en el editor, con el resultado a la vista |
| [dbt Learn](https://learn.getdbt.com/) | Formación de la herramienta | Curso con proyecto real sobre un almacén de datos | El entregable es un proyecto dbt funcionando, con tests y documentación |
| [Made With ML](https://madewithml.com/) | Curso de ML de producción | Lecciones + proyecto guiado de extremo a extremo | Un proyecto largo, con hitos y despliegue |

## 2 · Lo que comparten los que funcionan

1. **Una ruta antes que un catálogo.** Siempre hay un camino recomendado («empieza aquí») y el
   catálogo completo queda detrás. Nadie abre con 63 opciones.
2. **Unidad pequeña y práctica inmediata.** Lección de 10–20 minutos con su dataset y su ejercicio.
   La práctica no es un extra al final; va dentro de la lección.
3. **Un proyecto final que se enseña.** No es «haz esto y ya»: se entrega, se revisa y se publica.
   Zoomcamp lo llama proyecto final y le pone revisión por pares; dbt, proyecto dbt; Made With ML,
   despliegue.
4. **Estado visible.** Progreso por lección y por ruta, con «continuar donde lo dejaste». roadmap.sh
   marca nodos; Zoomcamp tiene deberes puntuados y clasificación.
5. **Prerrequisitos explícitos.** «Para quién es» y «qué necesitas saber» aparecen antes del
   temario, no después.
6. **Comunidad o, al menos, una forma de preguntar.** Slack, foro, revisión por pares.
7. **Certificado o evidencia.** No por el papel, sino porque obliga a definir «terminado».

## 3 · Lo que descarto

- **Vídeo como formato principal.** Data School es texto y código; el vídeo envejece y no se puede
  buscar.
- **Certificados propios sin examen.** Sin revisión, un certificado no vale nada; mejor evidencia
  (proyecto publicado, captura, repositorio).
- **Cohortes con fechas.** David estudia cuando puede; una fecha impuesta añade ansiedad y no
  mejora el aprendizaje.
- **Competir por volumen de cursos.** 63 proyectos y 459 fichas ya son demasiado para el escaparate;
  el problema no es tener poco, es no saber qué elegir.

## 4 · Consecuencias para Data School

1. **Portada con dos entradas**: «quiero empezar» (ruta recomendada) y «continuar» (lo que dejaste).
   El catálogo entero, detrás.
2. **El proyecto es la unidad de entrega**, no la ficha: pregunta, preparación, pasos, comprobación,
   ampliación y resultado visible. El proyecto debe poder enseñarse a alguien.
3. **Cada proyecto declara**: para quién es, qué hay que saber antes, cuánto tarda, qué se entrega y
   cómo se comprueba. Sin eso no entra en el catálogo.
4. **Temario en lecciones cortas** con un ejercicio por lección y su dataset.
5. **Un «terminado» por pieza**: criterio observable, no «leer y ya».
6. **Menos escaparate y más recorrido**: tres proyectos de entrada bien hechos valen más que 63
   listados.
