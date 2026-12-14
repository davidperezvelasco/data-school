# Data School — la casa del contenido de datos e IA

Aquí está **todo el material de datos e IA junto**: los 464 conceptos del portal (462 con código
ejecutado y 2 conceptuales, `fuentes-y-canales` y `rutas-de-aprendizaje`), las 32 fuentes
verificadas, los datasets con su licencia, los proyectos con su criterio de terminado y la
investigación de la que salen las decisiones. El producto que lo publica es **Muestra**; esta
carpeta es el **catálogo y el archivo** del que se tira. Las cifras de conceptos, datasets y
paquetes salen de [`INFORMES/2026-12-14/CIFRAS.md`](INFORMES/2026-12-14/CIFRAS.md).

- Portal publicado: [davidperezvelasco.github.io/data-school-site](https://davidperezvelasco.github.io/data-school-site/)
  (repo [`data-school-site`](https://github.com/davidperezvelasco/data-school-site), generado desde aquí).

Consolidación hecha el **2026-11-04** a partir de cinco orígenes. Lo medido y lo descartado, con
números, está en [`INVENTARIO.md`](INVENTARIO.md) y [`CONSOLIDACION.md`](CONSOLIDACION.md).

## Estructura

| Carpeta | Qué hay | Cuánto |
|---|---|---|
| [`fuentes/`](fuentes/) | Catálogo de fuentes comprobadas, el trío principal + alternativas por tramo y la plantilla para dar de alta una fuente | **32 fuentes** (31 vivas, 1 muerta), **10 resúmenes de ejemplo** |
| [`conceptos/`](conceptos/) | Los 464 conceptos en 13 fases, con su definición, código ejecutado, figuras, evidencia de ejecución e índices de consulta y lectura | **464 conceptos** (462 con evidencia ejecutada; 2 conceptuales), 350 fuentes de figura, 370 SVG, 1.951 ficheros de verificación |
| [`proyectos/`](proyectos/) | Los 2 proyectos completos (`pf-01` y `pf-02`: código, datos, verificación y criterios), el catálogo de práctica y las fichas por proyecto | **2 completos**; 63 paquetes ZIP en el producto según `CIFRAS.md` |
| [`datasets/`](datasets/) | Datasets sintéticos propios con licencia CC0-1.0, checksum, generador, fichas de uso y verificación ejecutada; catálogo de los externos que solo se enlazan | **14 CSV** en el archivo con ficha y perfil; 23 conjuntos en el portal según `CIFRAS.md` |
| [`investigacion/`](investigacion/) | Cómo presentan su catálogo seis plataformas, investigación del portal (NotebookLM, APIs, certificaciones…) y el registro del rediseño de Muestra | Estudios e informes enlazados en la carpeta |
| [`tools/`](tools/) | Comprobador de enlaces con pruebas, puerta y programador semanal, medidor de orígenes y verificador del código de los conceptos | Herramientas locales de comprobación |
| [`designs/`](designs/) | Sistema de diseño (tokens, tema claro/oscuro y preview de componente) | 1 sistema |

## Documentos de la raíz

- [`ESPECIFICACION.md`](ESPECIFICACION.md) — qué es el producto y qué pantallas promete.
- [`AGENTE.md`](AGENTE.md) — ficha del agente: misión, reglas y cómo se trabaja.
- [`BACKLOG.md`](BACKLOG.md) — qué toca ahora y qué está esperando decisión.
- [`DECISIONES.md`](DECISIONES.md) — lo decidido con su motivo y lo que no decide el agente.
- [`INVENTARIO.md`](INVENTARIO.md) — medición de los cinco orígenes, con números.
- [`CONSOLIDACION.md`](CONSOLIDACION.md) — qué se trae, de dónde y qué se descarta.
- [`ESTADO-AGENTE.md`](ESTADO-AGENTE.md) — estado de la sesión para el panel.

## Reglas

- **Se enlaza y se resume, no se copia.** Las fuentes de terceros se enlazan; su licencia decide
  qué se puede citar y qué no. De las 32 fuentes, las que solo admiten enlace + resumen propio
  se marcan como tales en el catálogo.
- **462 de 464 conceptos llevan código ejecutado**, no código de ejemplo: la prueba está en
  `conceptos/verificacion/` (942 `.py`, 33 `.sql` y 975 salidas). Los 2 restantes son
  conceptuales y sin evidencia ejecutada: `fuentes-y-canales` y `rutas-de-aprendizaje`
  (`CIFRAS.md`).
- **Todo dataset lleva licencia y procedencia**: los 14 CSV propios del archivo son CC0-1.0,
  sintéticos, con checksum SHA-256 y generador, ficha de uso y perfil de `data_profile`; el
  portal sirve 23 conjuntos según `CIFRAS.md`. Los externos se enlazan y se comprueba su
  licencia por ítem.
- **La viva es la fuente de verdad del contenido.** El archivo de Orca era una foto anterior
  (438 conceptos, 6 CSV, 0 salidas de ejecución); no se pierde nada al no duplicarlo.
- **Sin GitHub Actions.** Pruebas, comprobaciones y comprobador periódico, todo en local.
- **Commit local y push selectivo**: un solo push al final de cada sesión de trabajo.

## Cómo se comprueba

```powershell
npm test                         # pruebas del comprobador de enlaces (Node 20+, sin instalar nada)
npm run check:links              # comprueba fuentes e investigación y escribe INFORMES/enlaces-<fecha>.md
npm run check:links:strict       # igual, pero sale con código 1 si hay enlaces caídos
powershell -NoProfile -ExecutionPolicy Bypass -File tools/comprobar-enlaces.ps1   # puerta de enlaces
powershell -NoProfile -ExecutionPolicy Bypass -File tools/medir-origenes.ps1
powershell -NoProfile -ExecutionPolicy Bypass -File tools/verificar-conceptos.ps1   # ejecuta el código sin evidencia
```

- **Comprobación periódica sin GitHub Actions:** `tools/programar-enlaces.ps1` registra una tarea
  semanal de Windows que ejecuta la puerta y deja el informe fechado en `INFORMES/`. Se lanza una
  vez (`-Quitar` para deshacerla); no se ha ejecutado en esta sesión porque cambia el sistema.
- **Datos:** el lote original de 10 CSV tiene su ficha en [`datasets/FICHAS.md`](datasets/FICHAS.md)
  y su perfil en [`datasets/VERIFICACION.md`](datasets/VERIFICACION.md) (10/10 cargan, 63/63
  columnas y tipos, 0 nulos, 0 duplicados); el lote nuevo de 4 CSV tiene ficha y perfil propios en
  [`datasets/FICHAS-NUEVOS-2026-11-05.md`](datasets/FICHAS-NUEVOS-2026-11-05.md) y
  [`datasets/VERIFICACION-NUEVOS-2026-11-05.md`](datasets/VERIFICACION-NUEVOS-2026-11-05.md).

La medición de los orígenes y el informe de enlaces de esta consolidación están en
[`INFORMES/`](INFORMES/).

## En el portfolio

[Ficha de presentación de Data School](https://davidperezvelasco.github.io/proyectos/data-school/)
