# DOCS — Backlog, decisiones y coherencia de la especificación v2 (2026-12-15)

Trabajo de documentación en `F:\Proyectos\data-school`, rama `main`. Sin `git add`, `commit` ni `push`;
solo se editan los ficheros de abajo y se crea este informe. No se ha escrito el alias antiguo de
GitHub: el usuario que aparece en los documentos es `davidperezvelasco`.

## Ficheros cambiados

### 1. `BACKLOG.md`

Reescrito para reflejar el estado real tras la aprobación de `ESPECIFICACION-v2.md` (14/12/2026):

- **Cifras vigentes**: tabla con 464 conceptos en archivo y producto; 462 con evidencia en ambos;
  2 conceptuales sin evidencia (`fuentes-y-canales`, `rutas-de-aprendizaje`); 14 CSV en el archivo
  (10 + 4); 23 datasets en el portal; 63 ZIP de proyectos; 7 casos con página propia; 32 fuentes
  (15 solo enlace). Cada cifra remite a su fuente.
- **Hecho**: contenido `f00`–`f12` y paridad 464/464; revisión cruzada de contenido (H1 y H2
  corregidos; 59/59 scripts reproducidos); revisión cruzada de interfaz (UI-01…UI-14) y su corrección
  en el producto (`94c37ee`); cimientos v2 (`v2-cimientos/`, 10 rutas, 10 hojas, tokens idénticos);
  5 maquetas; puertas `test:estados` 37/37 y `test:interfaz` 21/21 (con `test:tipografia` 65/70 y
  `test:usabilidad` 119/132 como fallos previos conocidos); despliegue de la demo `e339b45`.
- **Falta**: Ola 1 (portada, SQL en navegador, casos, proyectos/ficha con rúbrica visible, rutas,
  partir el monolito por vistas); Ola 2 (repaso espaciado y motor Python/Pyodide, más lección,
  temario, búsqueda, progreso, datasets, rendimiento, legal y accesibilidad); y los pendientes de
  contenido/fuentes comprobados en los ficheros:
  - 4 candidatos a dataset/API con licencia sin verificar (leyes españolas, FBref, DeepSeek API,
    NVIDIA NIM), que constan como `propuesta:` en `proyectos/guardados-clasificacion.json`;
  - 3 conceptos ausentes (`exponer-un-homelab`, `dorking-y-exposicion-de-ficheros`,
    `redes-privadas-y-vpn`), comprobado que no existen en `conceptos/` y que constan como `nuevo:` en
    la clasificación;
  - 1 brief por convertir en ficha; se verificó que `proyectos/IDEAS-GUARDADOS.md` contiene **5**
    briefs (I-01 a I-05) y ninguno está convertido en ficha (se corrige el «4 briefs» del backlog
    antiguo).
- **Depende de David**: aprobar las 5 maquetas; datos legales (`titular.json` vacío, no bloquea
  mientras no sea de pago, D-049); visto bueno antes de empujar o desplegar.
- **Historial**: resumen breve de noviembre (consolidación, guardados, P66–P70, conceptos añadidos,
  35 proyectos con código y 1.346 comprobaciones, 45 paquetes al 9/11) y del 14/12, en lugar de
  borrar el histórico.
- Se mantiene la regla de generación de trabajo cuando el backlog baja de cinco.

### 2. `DECISIONES.md`

Añadida la sección «Sesión de la especificación v2 (2026-12-14)» con el mismo formato de tabla
(`ID | Decisión | Motivo | Nivel | Reversible`):

- **D-044 a D-050**: las 7 decisiones del apartado 8 de `ESPECIFICACION-v2.md` (paleta única «papel y
  cuaderno», solo español, portada con prueba real, repaso espaciado en Ola 2, rúbrica visible
  plegada, `titular.json` vacío sin bloquear si no es de pago, cinco maquetas). Nivel 3 (aprobadas
  por David el 14/12 respondiendo «lo recomendado»).
- **D-051**: SQL en el navegador con **DuckDB-WASM** primero (Ola 1, 23 datasets). Motivo según la
  especificación: ejecutar código sin instalar nada (§1) y SQL primero (D2). Alternativa descartada
  que consta en ella: «lectura de código sin ejecutar» (D2); el §5 descarta descargar el motor SQL
  en la carga inicial. Se anota que la especificación lo llama «motor SQL» y que el nombre
  DuckDB-WASM consta en `REVISION-neon.md` y `MAQUETAS/03-leccion.md`.
- **D-052**: Python en el navegador con **Pyodide** en la Ola 2, cargado solo al pulsar «Ejecutar».
  Motivo: ejecutar sin instalar nada (§1) y no descargar Pyodide en la carga inicial (§5). Alternativa
  descartada: «lectura de código sin ejecutar» (D2); el §5 descarta cargarlo en la portada.

No se han inventado motivos ni alternativas fuera de lo que consta en `ESPECIFICACION-v2.md` (y, para
el nombre del motor SQL, en los ficheros citados).

### 3. `ESPECIFICACION-v2.md` (cambios mínimos de coherencia)

- **Sección 6, punto 3 (Ola 2)**: se quitan «y glosario» y «laboratorios» de la lista, porque el mapa
  aprobado del apartado 4 tiene 10 pantallas y ni el router congelado ni las hojas de
  `v2-cimientos/` tienen ruta para `#/glosario` ni `#/laboratorios`.
- **Sección 6, punto 4**: se corrige «los 5 sin código» a «los 2 conceptos conceptuales sin código
  (`fuentes-y-canales` y `rutas-de-aprendizaje`)», que es lo que da `tools/cifras.py`.

#### Hecho en el repo sobre glosario y laboratorios (tarea 3a)

- `v2-cimientos/router.js` define exactamente **10 rutas** (`RUTAS`), las del apartado 4 de la
  especificación; `v2-cimientos/vistas/` contiene **10 hojas CSS**, una por vista. No hay ruta ni hoja
  para glosario ni laboratorios, y `CONTRATOS.md` congela ese mapa.
- El producto actual (`F:\Proyectos\ProyectoServidor\aprender\sitio\app.js`) sí conserva las vistas
  heredadas `#/glosario` y `#/laboratorios`, pero no forman parte del mapa v2 aprobado.
- Por eso la corrección de coherencia posible sin cambiar decisiones es alinear el punto 3 de la
  sección 6 con el mapa congelado: quitar glosario y laboratorios de la lista de la Ola 2. Añadirlos
  como pantallas nuevas obligaría a descongelar `router.js`/`CONTRATOS.md` y sería una decisión nueva.

#### Hecho sobre «5 sin código» (tarea 3b)

- `python -I tools/cifras.py` (ejecutado en esta sesión) devuelve **464** conceptos en archivo y
  producto, **462** con evidencia en ambos y solo **2** sin evidencia: `fuentes-y-canales` y
  `rutas-de-aprendizaje`. El apartado 6, punto 4 queda corregido a esos 2 con sus nombres.

### 4. `INFORMES/2026-12-15/DOCS-backlog-decisiones.md`

Este informe.

## De dónde sale cada cifra usada

| Dato | Fuente ejecutada/leída en esta sesión |
|---|---|
| 464 conceptos archivo, 464 producto, 462 y 462 con evidencia, 2 sin evidencia, 14 CSV (10+4), 23 datasets, 63 ZIP | `python -I tools/cifras.py` ejecutado el 2026-12-15; coincide con `INFORMES/2026-12-14/CIFRAS.md` |
| Nombres de los 2 sin evidencia | salida de `python -I tools/cifras.py` e `INFORMES/2026-12-14/REVISION-cruzada-contenido.md` §2/§6 |
| 7 casos con página propia | recuento de `F:\Proyectos\ProyectoServidor\aprender\web\casos` y `sitio\casos`: 8 HTML, de los que `finanzas.html` es redirección a `pvpc-luz.html` |
| 32 fuentes y 15 solo enlace | `README.md` (línea 4) y `fuentes/FUENTES.md` (recuento, línea 96) |
| UI-01…UI-14 y su corrección | `INFORMES/2026-12-14/REVISION-cruzada-interfaz.md` (tabla de 14 hallazgos) y `git -C F:\Proyectos\ProyectoServidor\aprender log` (commit `94c37ee`, 2026-12-14 18:31:33 +0100) |
| Puertas 37/37, 21/21, 65/70 y 119/132; cimientos v2; demo `e339b45`; Ola 1 pendiente de maquetas | `INFORMES/2026-12-14/OLEADA-B.md` y commits `2dae1ca`, `30b6837`, `8c8e386` del producto |
| 5 maquetas | `INFORMES/2026-12-14/MAQUETAS/01-portada.html`, `02-ruta.html`, `03-leccion.html`, `04-proyecto.html`, `05-progreso.html` |
| 10 rutas y 10 hojas en `v2-cimientos/` | `v2-cimientos/router.js` y listado de `v2-cimientos/vistas/` |
| 4 candidatos a dataset/API con `propuesta:` | `proyectos/guardados-clasificacion.json` (4 entradas con destino `propuesta:`: leyes españolas en GitHub, FBref, DeepSeek API, NVIDIA NIM) |
| 3 conceptos ausentes | comprobación con Python sobre `conceptos/f[0-9][0-9]/*.md` (los 3 dan `False`) y `guardados-clasificacion.json` (entradas `nuevo:`) |
| 5 briefs I-01…I-05 y ninguno convertido | `proyectos/IDEAS-GUARDADOS.md` (encabezados `## I-01` a `## I-05`) y búsqueda en `proyectos/fichas-*/` sin coincidencias |
| 35 proyectos con código, 1.346 comprobaciones, 45 paquetes al 9/11, guardados 325/343 | `BACKLOG.md` anterior (leído antes de reescribirlo) y `ESTADO-AGENTE.md` |

## Comprobación final

No se ha modificado ningún otro fichero. Los cambios quedan en el árbol de trabajo para que el
coordinador haga `git add`, `commit` y `push`.
