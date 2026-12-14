# Cimientos v2 — contratos congelados

Fuente: `ESPECIFICACION-v2.md` (ap. 2–5, 8) y maquetas
`INFORMES/2026-12-14/MAQUETAS/` (`tokens.css`, `01-portada.md`, `BRIEF-COMUN.md`).
Carpeta nueva `v2-cimientos/`; no se toca `web/` ni `sitio/`. Ola 1 NO construida.

## 1. Ficheros

| Fichero | Contenido |
|---|---|
| `tokens.css` | Copia exacta de `MAQUETAS/tokens.css` (paleta «papel y cuaderno», D8.1). No se edita aquí; el origen manda. |
| `router.js` | Mapa `RUTAS` con las 10 rutas del ap. 4 + `resolver()` + `hojaDeVista()`. Sin dependencias. |
| `vistas/*.css` | Una hoja por vista (10). Solo andamiaje y clases con nombre; el diseño de cada ola las rellena. |

## 2. Mapa de rutas congelado (ap. 4)

| Ruta | Vista | Hoja | Objetivo (5 segundos / frase) |
|---|---|---|---|
| `#/` | portada | `vistas/portada.css` | Qué es, por dónde empezar, prueba real |
| `#/temario` | temario | `vistas/temario.css` | Entrar por nivel (3 columnas) |
| `#/c/:id` | leccion | `vistas/leccion.css` | Leer, probar y comprobar |
| `#/proyectos` | proyectos | `vistas/proyectos.css` | Elegir qué construir |
| `#/proyectos/:id` | proyecto-detalle | `vistas/proyecto-detalle.css` | Un encargo claro |
| `#/rutas` | rutas | `vistas/rutas.css` | Elegir camino (tronco + 4 salidas) |
| `#/casos` | casos | `vistas/casos.css` | Ver análisis reales |
| `#/datasets` | datasets | `vistas/datasets.css` | Usar los datos |
| `#/progreso` | progreso | `vistas/progreso.css` | Saber qué llevas (local, exportable) |
| `#/buscar` | buscar | `vistas/buscar.css` | Encontrar (índice al enfocar) |

Navegación común (las 4 de `BRIEF-COMUN.md`): Temario · Proyectos · Rutas · Progreso.
La portada no marca `aria-current` (no es ninguno de los 4 destinos).

## 3. Reglas congeladas

1. **Tokens**: solo `var(--*)` de `tokens.css`. Nada de colores ni tamaños base propios en las vistas.
2. **Marco común** (`BRIEF-COMUN.md`): cabecera una línea ≤ 64 px, sans en navegación; barra móvil con los mismos 4 destinos (≥ 44×44); enlace «Saltar al contenido»; `<main id="principal" tabindex="-1">` sin contorno; anillo `var(--foco-anillo)` en controles; pie de una línea.
3. **Texto de interfaz**: 0 `§`, 0 eyebrows, 0 cadenas con ≥ 2 `·` (criterio ap. 5).
4. **Idioma**: solo español; cadenas separables para traducir después (D8.2).
5. **Carga inicial**: sin motor SQL, sin Pyodide, sin índice de búsqueda (criterio ap. 5).
6. **Cifras**: solo las de `tools/cifras.py` (D5). Progreso ficticio siempre rotulado «Datos de ejemplo».
7. **Contrastes**: texto ≥ 4,5:1, interfaz ≥ 3:1, 0 cajas blancas fijas en oscuro (ap. 5).
8. **Propiedad**: cada ola trabaja en sus vistas; `tokens.css` y `router.js` solo cambian descongelando este contrato.

## 4. No es Ola 1

Estas hojas son andamiaje vacío con nombre de clases. No hay HTML de vistas, ni motor SQL,
ni catálogo, ni fichas, ni rutas implementadas. La Ola 1 (portada, SQL, casos, proyectos,
ficha, rutas) y la Ola 2 construyen sobre estos contratos sin redefinirlos.
