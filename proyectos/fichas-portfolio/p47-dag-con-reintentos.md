# P47 · Orquestación de flujos: un DAG con reintentos y auditoría

| Campo | Valor |
| --- | --- |
| ID | P47 |
| Ruta | datos |
| Nivel | avanzado |
| Roles | ingeniero de datos, ingeniero de IA |
| Tiempo | 12 h |
| Dataset local | `eventos-app` (2000 filas × 6 columnas, CC0-1.0; la copia local no está en `datasets/csv/`) |
| API real | Ninguna: solo el CSV local |
| Entregable | repo con el DAG, los reintentos y el registro de auditoría |

## Qué demuestra

Que sabes describir un flujo como un grafo con dependencias explícitas, en vez de encadenar scripts con
`&&`. Que un fallo reintenta con espera creciente y queda registrado, que cada ejecución deja auditoría
de qué tarea corrió, cuándo y con qué resultado, y que repetir el flujo no duplica filas. Es la ficha de
orquestación del portfolio: el trabajo que se hace cuando el pipeline tiene que aguantar un martes.

## Enunciado

El CSV trae 2000 eventos de una app sintética: 500 usuarios con cuatro eventos cada uno, con fecha,
tipo de evento, canal, minutos de sesión y plan. Define un **DAG de tres tareas** —validar, agregar y
publicar— con dependencias explícitas y sin ciclos, y ejecútalo de forma que cada tarea deje su marca de
auditoría. Añade reintentos con **backoff exponencial** y un máximo de intentos, registrando la espera
aplicada y el error que la motivó. Por último, ejecuta el flujo dos veces y demuestra que el total de
filas de la tabla publicada no cambia.

La dificultad está en la idempotencia y en la observabilidad, no en agregar eventos. La clave natural del
CSV es `(usuario_id, fecha)` y no se repite; la tabla publicada se escribe por clave. La auditoría no es
un log de texto: guarda tarea, hora, resultado y número de filas para reconstruir qué pasó. Y el
reintento tiene que poder probarse sin esperar minutos reales: el reloj se inyecta o el backoff se
ejecuta en modo declarado, para que la prueba sea reproducible.

Lo local es de práctica: el CSV es sintético, con semilla fija y CC0-1.0, y no hay usuarios reales ni
producto detrás. Este proyecto no tiene API: **solo el CSV local**, y así se declara en la cabecera. La
versión real orquestaría contra una fuente externa; aquí el grafo, los reintentos y la auditoría se
demuestran sobre el fichero.

## Datos y preparación

- **Dataset:** `eventos-app` — **2000 filas** y **6 columnas** (`usuario_id`, `fecha`, `evento`,
  `canal`, `minutos_sesion`, `plan`); sintético, semilla 20261111 y CC0-1.0. La copia local no está en
  `datasets/csv/`: las cifras vienen de la ficha del dataset del portal
  (`docs/fichas-proyecto/eventos-app.md`, solo lectura) y no se enlaza un CSV que no existe.
- **Estructura:** 2000 filas = 500 usuarios × 4 eventos exactos; `usuario_id` de `U0001` a `U0500`, sin
  nulos. La clave natural `(usuario_id, fecha)` no se repite: 0 pares duplicados.
- **Calendario:** fechas del 2026-01-02 al 2026-02-02 (32 días distintos). El primer evento de cada
  usuario cae entre el 2 y el 11 de enero; no hay fecha de alta separada.
- **Eventos:** `visita` 851, `registro` 462, `abandono` 322, `activacion` 291 y `compra` 74. Cada usuario
  tiene como máximo un `registro`, una `activacion` y una `compra`; `visita` y `abandono` pueden
  repetirse. `abandono` es una etiqueta de evento, no una baja con fecha.
- **Cohortes (canal):** 238 orgánicos, 197 de pago y 65 referidos. El canal lo asigna el generador, no es
  una intervención de producto.
- **Agregado esperado:** embudo por cohorte con usuarios únicos — orgánico 238 → 220 → 156 → 53
  (**22,3 %**), pago 197 → 179 → 90 → 9 (**4,6 %**), referido 65 → 63 → 45 → 12 (**18,5 %**). El paso que
  más gente pierde es activación en las tres cohortes.
- **Lo que no hay:** identificador de sesión, campaña, dispositivo, importe de compra, fecha de baja real
  ni asignación aleatoria. No es un log completo: son cuatro filas por usuario.
- **Sin API:** este proyecto no tiene fuente externa asignada. **Solo el CSV local**; no se inventa una
  API ni se enlaza un CSV que no está copiado.

## Código y lecciones por paso

El proyecto completo está en
[`p47-dag-con-reintentos/codigo/`](../p47-dag-con-reintentos/codigo/README.md) y se descarga entero en
[`p47-dag-con-reintentos-codigo.zip`](../p47-dag-con-reintentos/p47-dag-con-reintentos-codigo.zip). El
README trae instalación, ejecución, verificación y los fallos típicos; `python verificar.py` deja el
proyecto en verde con **25 comprobaciones** y la salida real está en `resultados/ejemplo-salida.txt`.
El código no descarga nada: el CSV de 2000 eventos viaja en `datos-ejemplo/` con su sha256.

| Paso del código | Qué hace | Lección del temario |
| --- | --- | --- |
| 1 · Calcular el backoff | Espera creciente: 0,1 s, 0,2 s, 0,4 s | [Idempotencia y reintentos](../../conceptos/f04/idempotencia-y-reintentos.md) |
| 2 · Ejecutar con reintentos | Distinguir error transitorio de permanente | [Idempotencia y reintentos](../../conceptos/f04/idempotencia-y-reintentos.md) |
| 3 · Validar el crudo | 2000 filas, 500 usuarios, clave única | [Contratos de datos](../../conceptos/f04/contratos-de-datos.md) |
| 4 · Agregar el embudo | Usuarios únicos por cohorte y paso | [Pandas: agrupaciones y joins](../../conceptos/f03/pandas-agrupaciones-y-joins.md) |
| 5 · Publicar por clave | Idempotencia de verdad: misma clave, mismo valor | [Idempotencia y reintentos](../../conceptos/f04/idempotencia-y-reintentos.md) |
| 6 · Cargar el CSV | Entrada local y ejemplo reproducible | [ETL frente a ELT](../../conceptos/f04/etl-vs-elt.md) |
| 7 · Orden topológico | Dependencias explícitas y detección de ciclos | [Orquestación y DAG](../../conceptos/f04/orquestacion-y-dag.md) |
| 8 · Auditar la ejecución | Tarea, hora, resultado, filas e intentos | [Observabilidad de datos](../../conceptos/f04/observabilidad-de-datos.md) |
| 9 · Repetir sin duplicar | Comparar claves y contenido, no solo filas | [Reconciliación y pruebas](../../conceptos/f04/reconciliacion-y-pruebas.md) |
| 10 · Verificador offline | Comprobar sin red y sin escribir | [Testing con pytest](../../conceptos/f03/testing-con-pytest.md) |

## Roadmap de 3 fases

| Fase | Objetivo | Entregable |
| --- | --- | --- |
| 1 · DAG | definir tres tareas y sus dependencias | grafo con el orden declarado |
| 2 · Fallos | añadir reintentos con backoff y registro | reintento observable con su espera |
| 3 · Repetir | reejecutar y comprobar que no duplica | prueba de repetición y auditoría |

## Hitos

| Hito | Título | Criterio de cierre |
| --- | --- | --- |
| H1 | Definir el DAG | tres tareas con dependencias explícitas y sin ciclos |
| H2 | Añadir reintentos | el fallo reintenta con espera creciente y se registra |
| H3 | Escribir la auditoría | cada ejecución deja qué tarea, cuándo y con qué resultado |
| H4 | Repetir sin duplicar | la segunda ejecución deja el mismo total de filas |

## Criterios de terminado

> **Criterio del catálogo:** «El DAG ejecuta las tres tareas en orden, el reintento se registra con su
> espera y la segunda ejecución no duplica filas del CSV local.»

- [ ] El DAG declara tres tareas (`validar`, `agregar`, `publicar`), sus dependencias sin ciclos y el
      orden de ejecución; el grafo se puede imprimir o exportar.
- [ ] `validar` comprueba 2000 filas, 500 usuarios, 4 eventos por usuario y la clave
      `(usuario_id, fecha)` única; un CSV que no cuadra detiene el flujo con error declarado.
- [ ] El fallo forzado en una tarea reintenta con espera creciente, con máximo de intentos, y el registro
      enseña la espera aplicada y el error que la motivó.
- [ ] Cada tarea deja su marca de auditoría con tarea, hora, resultado y número de filas; la auditoría
      permite reconstruir la ejecución completa.
- [ ] La segunda ejecución deja el **mismo total de filas** en la tabla publicada; el recuento y el
      contenido por clave coinciden, no solo el número.
- [ ] El agregado producido por el DAG cuadra con el CSV: 500 usuarios y las conversiones por cohorte.
- [ ] `README.md` reproduce la ejecución, el fallo y la repetición con comandos; reejecutar da lo mismo.

## Entregables

- Código: `dag.py` (grafo, orden y ejecución), `tareas.py` (validar, agregar, publicar),
  `reintentos.py` (backoff y registro), `verificar.py`.
- `data/eventos-limpio.csv` y `data/usuarios.csv` (una fila por usuario con sus pasos).
- `resultados/dag-auditoria.json` con cada ejecución y cada reintento, y `resultados/embudo.csv` con el
  agregado publicado.
- `resultados/repeticion.json` con el antes y el después de la segunda ejecución.
- `README.md` con comandos, orden del DAG, política de backoff, clave de idempotencia y límites.

## Rúbrica

| ID | Criterio | Peso | % | Cómo se comprueba |
| --- | --- | --- | --- | --- |
| R1 | define un DAG con tareas ordenadas | 3 | 25 % | autoevaluado: el grafo declara tres tareas, dependencias y ausencia de ciclos |
| R2 | reintenta con backoff | 3 | 25 % | autoevaluado: el registro del fallo muestra espera creciente, intento y error |
| R3 | es idempotente al repetir | 3 | 25 % | automático: `verificar.py` reejecuta y compara el total y las claves de la tabla publicada |
| R4 | deja auditoría de cada ejecución | 3 | 25 % | autoevaluado: cada tarea deja tarea, hora, resultado y filas en `dag-auditoria.json` |

## Riesgos típicos

- **Encadenar scripts:** `&&` no es un DAG; no hay dependencias declaradas, ni backoff, ni auditoría.
- **Reintentar sin espera:** reintentos inmediatos saturan la fuente y no arreglan el fallo; el backoff
  se declara y se prueba.
- **Idempotencia aparente:** comprobar que el número de filas coincide no basta; hay que comparar las
  claves, porque dos ejecuciones pueden dejar 2000 filas con contenidos distintos.
- **Auditoría sin decisión:** un log que solo dice «tarea ejecutada» no permite reconstruir el flujo;
  faltan hora, resultado y filas.
- **Contar eventos como usuarios:** `visita` aparece 851 veces; el agregado se mide con usuarios únicos.
- **Reintentar errores de datos:** un esquema roto no se arregla reintentando; se distingue error
  transitorio de error permanente.
- **Probar el backoff esperando de verdad:** la prueba tarda minutos y se vuelve frágil; el reloj se
  inyecta y la espera se registra.
- **Inventar una API:** el proyecto declara que no hay fuente externa; solo el CSV local.

## Repositorios que te sirven para esto

Consulta documentada (RAG local de Inforepositorios, 2026-11-06):
`python F:\Inforepositorios\consultar.py "orquestación de DAG con reintentos" -n 5 --json` · o `node tools/sugerir-repos.mjs P47`.

- **cronstable** (<https://github.com/ptweezy/cronstable>) — orquestador ligero con DAG, reintentos, historial y paneles sobre trabajos en YAML: el modelo más cercano al DAG del proyecto. Licencia MIT; límite: está pensado para trabajos del sistema en una máquina o un clúster, no es Airflow.
- **dagucloud/dagu** (<https://github.com/dagucloud/dagu>) — orquestador declarativo con dependencias y reintentos: contraste directo con cronstable para elegir el modelo de DAG. Licencia GPL-3.0; límite: sin ficha propia en el catálogo (es un interno de recopilación); GPL-3.0.
- **GoCron** (<https://github.com/flohoss/gocron>) — programador con interfaz web, variables por trabajo e historial en SQLite: útil para la parte de auditoría de reintentos. Licencia MIT; límite: no tiene DAG: solo cron con dependencias simples.

Solo se pega lo que sirve; el resto de resultados de la consulta se descartó. El contrato del hueco y cómo se rellena están en
[`RAG-REPOSITORIOS.md`](../RAG-REPOSITORIOS.md).
## Enlaces

- Ficha del dataset en el portal: `docs/fichas-proyecto/eventos-app.md` (solo lectura; no viaja al
  repositorio).
- [P42 · Ingesta incremental idempotente](p42-ingesta-incremental.md) — la otra mitad del oficio: la
  carga por clave que este DAG orquesta.
- [P48 · Imágenes 8×8](p48-imagenes-8x8.md) — otro flujo reproducible con datos locales.
- [Plantilla de las fichas](../fichas-ideas/PLANTILLA.md)
