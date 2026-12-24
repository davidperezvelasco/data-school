# Backlog — Data School

Estado a **2026-12-16**. Refleja la especificación v2 aprobada por David el 14/12/2026
(`ESPECIFICACION-v2.md`) y el cierre de las Olas 1 y 2 del producto. Lo histórico se conserva
resumido en «Historial».

## Cifras vigentes

Medidas con `python -I tools/cifras.py F:\Proyectos\ProyectoServidor\aprender-v2` (salida en
`INFORMES/2026-12-16/CIFRAS.md`):

| Cifra | Valor | Fuente |
|---|---|---|
| Conceptos en el archivo (`conceptos/f00..f12`) | 467 | `tools/cifras.py` |
| Conceptos en el producto (`aprender-v2/contenido`) | 467 | `tools/cifras.py` |
| Con evidencia ejecutada en archivo y producto | 465 y 465 | `tools/cifras.py` |
| Conceptos conceptuales sin evidencia | 2: `fuentes-y-canales`, `rutas-de-aprendizaje` | `tools/cifras.py` |
| CSV en el archivo | 14 (lote original 10 + lote nuevo 4) | `tools/cifras.py` |
| Datasets que sirve el portal | 23 | `tools/cifras.py` |
| ZIP de proyectos en el producto | 63 | `tools/cifras.py` |
| Casos con página propia en el producto | 7 (`airbnb-madrid`, `clasificacion-simulada`, `f1`, `futbol`, `pvpc-luz`, `taxis-nyc`, `undercuts`; `finanzas.html` es la redirección a `pvpc-luz.html`) | recuento de `aprender-v2\web\casos` y `sitio\casos` |
| Fuentes verificadas | 32 (15 solo admiten enlace y resumen) | `README.md` y `fuentes/FUENTES.md` |

## Hecho

| # | Tarea | Resultado | Evidencia |
|---|---|---|---|
| 1 | Contenido `f00`–`f12` revisado y sincronizado | 467 conceptos en archivo y producto, 465 con evidencia ejecutada, 2 conceptuales (`fuentes-y-canales`, `rutas-de-aprendizaje`). Paridad 467/467 | `tools/cifras.py`; `INFORMES/2026-12-16/CIFRAS.md`; `INFORMES/2026-12-14/REVISION-cruzada-contenido.md` |
| 2 | Revisión cruzada de contenido | Veredicto «Publicable con correcciones»; 59/59 scripts de muestra reproducidos; corregidos H1/H2 | `REVISION-cruzada-contenido.md`; commits `4bab3cf` y `8c8e386` |
| 3 | Revisión cruzada de interfaz | Veredicto «Publicable con correcciones»; 14 hallazgos UI-01…UI-14 corregidos | `REVISION-cruzada-interfaz.md`; commit `94c37ee` |
| 4 | Cimientos v2 | Tokens, router de 10 rutas, 10 hojas y contratos; 18/18 contrastes | `INFORMES/2026-12-14/OLEADA-B.md`; `v2-cimientos/` |
| 5 | Maquetas v2 | Cinco maquetas HTML + MD + capturas | `INFORMES/2026-12-14/MAQUETAS/` |
| 6 | **Ola 1** | Portada, SQL DuckDB-WASM, casos, proyectos/ficha, rutas y activación de vistas; revisión Astra con 4 rondas y **GO** en `ff3112e`; desplegada en `data-school-site@024767f` | `INFORMES/2026-12-16/OLA-1-INTEGRACION.md`; `test:ola1` 23/23 |
| 7 | **Ola 2** | Temario, lección, datasets (+ detalle), progreso y buscar; Python/Pyodide diferido; repaso SM-2 conectado; D-055; commit `73aac16` y despliegue `data-school-site@6db90a7` | `INFORMES/2026-12-16/OLA-2-INTEGRACION.md`; `test:ola2` 40/40; puertas en verde |
| 8 | **D-055** | Fila 5 de `pedidos` en `2024-01-06` (empate de fecha) en archivo, scripts y producto; bloques SQL verificados con DuckDB 1.5.6 | `INFORMES/2026-12-16/OLA-2-INTEGRACION.md`; `conceptos/f03/sql-select-y-filtros.md` |
| 9 | **Licencias de los 4 candidatos** (D-056) | `leyabierta/leyes`: solo enlace (sin LICENSE); FBref: solo enlace (términos prohíben base sustituta y entrenamiento IA); DeepSeek API: API de pago verificada solo con clave en servidor; NVIDIA NIM: solo enlace con cuenta/términos; 0 `propuesta:` pendientes | `INFORMES/2026-12-16/LICENCIAS-CANDIDATOS.md`; `proyectos/guardados-clasificacion.json` |
| 10 | **3 conceptos ausentes** | `redes-privadas-y-vpn`, `exponer-un-homelab` y `dorking-y-exposicion-de-ficheros` en f11 (37 conceptos), con 6 bloques Python ejecutados y salidas; índices, README, `CONTENIDO-TEMARIO.md`, competencias y producto sincronizados | `INFORMES/2026-12-16/BORRADOR-CONCEPTOS-EMBER/README.md`; `conceptos/f11/`; `test:ola2` y portada actualizados |
| 11 | Publicación | `https://davidperezvelasco.github.io/data-school-site/` sirve Ola 2 con 467 conceptos: código `be7ed5f` en `origin/v2/ola-1` (commit de regresiones `66ab7ad`), despliegue `data-school-site@2aa3fc4`, HTTP 200 y Pages `success`; auditoría V30 con Opus: GO | `INFORMES/2026-12-16/OLA-2-ASTRA-CORRECCIONES.md` |
| 12 | **Brief I-04 convertido en ficha P74** | `proyectos/fichas-guardados/p74-mapa-biblioteca-guardados.md` con 5 pasos ejecutables, roadmap, hitos, rúbrica y RAG; `IDEAS-GUARDADOS.md` marca I-04 como convertido; puerta `--lote guardados` da P74 OK (72 comprobaciones). No se ha dado de alta en el portal (siguiente paso si se decide publicar como proyecto guiado) | `proyectos/fichas-guardados/p74-mapa-biblioteca-guardados.md`; `tools/verificar-fichas-proyecto.mjs` |
| 13 | **Rutas y miniaturas** | Rutas lee el avance real del perfil local (sin selector «Datos de ejemplo»); 131/131 en `comprobar-rutas` (incluye huecos, desmarcado intermedio y dos pestañas); revisadas las 63 miniaturas (todas existen) y corregidas las correspondencias evidentes de P54, P58, P62 y P73 | `sitio/v2/vistas/rutas.js`; `comprobar-rutas.mjs`; `proyectos.js` y `proyecto-detalle.js` |

## Falta

### Mejoras no bloqueantes de las revisiones

1. **Auditoría independiente de la Ola 2**: cerrada con **GO en V30 (Opus)** sobre `be7ed5f`; 17/17 puertas y 673 regresiones tras incorporar las cinco pruebas V28 en `66ab7ad`. Avisos no bloqueantes: preferencia guardada durante confirmación de modo, marcado del mismo proyecto en dos pestañas, tamaño máximo de copias, respuestas de «Estudiar preguntas» al abrir Repaso y transferencia con perfil nombrado; decisión de David sobre notas/favoritos/práctica/posponer/lectura en ficha nueva y visto bueno de los tres conceptos de F11.
2. **Rendimiento con redes reales** y **lector de pantalla** en los recorridos completos (no medibles con las herramientas locales actuales).
3. **Datos legales**: `titular.json` sigue vacío; no bloquea mientras el proyecto no sea de pago (D-049). Si se publica como producto de pago, lo rellena David.
4. **Deuda conocida de la puerta de fichas**: `--lote guardados` con catálogo compara P66–P70 del lote de guardados con proyectos P66–P70 ya registrados en el portal con otros títulos (colisión histórica); P74 pasa por su formato (72 comprobaciones). No afecta al producto publicado.

## Depende de David

1. **Datos legales**: rellenar `titular.json` si el proyecto pasa a ser de pago (D-049).
2. **Visto bueno de la nueva publicación** de contenido (conceptos nuevos) tras la auditoría de Astra.

## Historial (resumen; detalle en `INFORMES/` y en el historial de git de este fichero)

- **2026-11-04/05**: consolidación desde la viva (459 conceptos), 16 fichas de ideas (P49–P64), 14 de portfolio (P35–P48), 4 datasets nuevos y regla dataset/API; 325 guardados capturados y clasificados.
- **2026-11-06/07**: 5 proyectos nuevos con lección ejecutable (P66–P70), 5 conceptos nuevos hasta 464; 35 proyectos con código ejecutable; segunda captura de guardados (343) y brief I-05.
- **2026-11-08/09**: ampliación de paquetes descargables del portal hasta 45.
- **2026-12-14**: se aprueba `ESPECIFICACION-v2.md`, se escriben cimientos v2 y 5 maquetas, se cierran revisiones cruzadas y se publica `e339b45` con 464 conceptos.
- **2026-12-16**: Ola 1 (`ff3112e`, desplegada `024767f`), Ola 2 (`73aac16`, desplegada `6db90a7`), D-055, licencias D-056 y 3 conceptos nuevos de f11 (467 en archivo y producto). Revisión independiente de Ola 2 con Astra: V1–V4, V5–V12 corregidos en `2d2931a`, `557d433`, `0ad988a`, `3d98ab4`, `d4aaf43`, `1c102ca`, `8bb5c01` y `c9bd503`; V13 (`c9bd503`, NO-GO) corregidos en `b61b174` (desplegada `1098004`); V14 (`b61b174`, NO-GO) corregidos en `2efffe2` (desplegada `7634ff6`); V15 (`2efffe2`, NO-GO) corregidos en `6df3e8e` (desplegada `090cb26`); V16 (`6df3e8e`, NO-GO) corregidos en `0529612` (desplegada `20d74c0`); V17 (`0529612`, NO-GO) corregidos en `1f92d23` (desplegada `c33660e`); V18 (`1f92d23`, NO-GO) corregidos en `c434200` (desplegada `0923487`); V19 (`c434200`, NO-GO) corregidos en `0848730` (desplegada `f0a7000`); V20 (`0848730`, NO-GO) corregidos en `c24b4d4` (desplegada `29f62d0`); V28 lanzada sobre `000da51`.

## Cómo se genera trabajo cuando el backlog baja de cinco

Tres fuentes, en este orden: **huecos del catálogo** (fuentes sin resumen propio, datasets sin uso,
proyectos sin criterios), **calidad del archivo** (enlaces caídos, evidencia de ejecución desfasada,
figuras sin referencia) y **competencia** (lo que hace bien el sector y aquí falta). Toda
investigación termina en fichero con propuesta ejecutable de nivel 1 o 2; si cambia el alcance, es
nivel 3 y se anota.

### Tarea de contenido que dejó la revisión de Astra

- [x] Añadir la fila de empate de fecha a `conceptos/f03/sql-select-y-filtros.md` y a su script de verificación (`conceptos/verificacion/`), regenerar la salida y mantener la paridad con el producto (D-055). Hecho el 2026-12-16.
