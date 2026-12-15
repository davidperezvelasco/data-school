# Perfil común de revisión (M-10)

Una **única secuencia por id** y un **único perfil de revisión coherente** alimentan «Empezar»,
«Continuar», anterior, siguiente y las barras de avance en **01, 02, 05 y 06**. Antes de este cambio,
01 anunciaba 25 % con el paso 13 como siguiente, 05 describía un último paso incoherente y, con el
tronco terminado, volvía a recomendar el último paso. Ahora las cuatro vistas derivan todo del mismo
estado.

## Fuente única

- `herramientas/perfil/secuencia.json` — la secuencia (ids, título, fase real, nivel, orden, resumen)
  y los estados. Generada por `herramientas/perfil/generar-secuencia.cjs`.
- El mismo JSON se inlinea en cada HTML dentro de `<!--perfil:inicio--> … <!--perfil:fin-->` como
  `window.PERFIL`, junto con las funciones compartidas `estadoPerfil(id)`, `derivarPerfil(estado)`,
  `faseNombre(n)` y `resumenPerfil(d)`. El bloque es idempotente (regenerar no lo duplica).

## Secuencia

- **Tronco común (14):** Cómo estudiar esto · Entorno de Python · Tipos y estructuras de Python ·
  Ficheros y codificaciones · NumPy: fundamentos · Pandas: fundamentos · Notación matemática ·
  Axiomas de probabilidad · Medidas de centralidad · Medidas de dispersión · SQL: consultas y
  filtros · SQL: uniones · SQL: agregaciones y GROUP BY · Conjuntos de entrenamiento, validación y
  prueba.
- **Salidas:** Analista de datos (6, cierre P66) · Ingeniería de datos (9, cierre P47) · Ciencia de
  datos (10, cierre P37) · Ingeniería de IA (8, cierre P45).
- **Total único = 46.** «Calidad de datos» está en Analista e Ingeniería de datos y **suma una sola
  vez** en el total único; cambiar de salida conserva el tronco (ningún id del tronco se repite en
  las salidas). La fase de cada concepto se lee de su ficha en `F:\Proyectos\data-school\conceptos`.

## Estados de continuidad (el control «Ver como»)

Cada maqueta lista en «Ver como» los mismos siete estados. `derivarPerfil` calcula, por estado, el
numerador, el denominador, el porcentaje y el siguiente paso:

| Estado | Tronco | % | Siguiente paso |
|---|---|---|---|
| Sin datos | 0/14 | 0 | Empezar por «Cómo estudiar esto» (fase 0) |
| Lección a medias (solo Cómo estudiar esto visto) | 1/14 | 7 | «Entorno de Python» (fase 3) |
| Primeros 12 del tronco | 12/14 | 86 | «SQL: agregaciones y GROUP BY» (fase 3) |
| 13 del tronco | 13/14 | 93 | «Conjuntos de entrenamiento, validación y prueba» (fase 6) |
| Tronco completo | 14/14 | 100 | «Elegir salida» |
| Tronco + Ing. de datos (5) | 14/14 | 100 | «Continuar con Contratos de datos» (salida 5/9) |
| Analista completa | 14/14 | 100 | Proyecto de cierre P66 (salida 6/6) |

«Visto» incrementa la barra, «Dominado» es una marca adicional que implica visto (contada aparte en
05) y «Hecho» se reserva para los bloques de proyecto (04). Los `dominados` de cada estado son un
subconjunto de sus `vistos`.

## Cómo regenerar

```
node herramientas/perfil/generar-secuencia.cjs   # relee conceptos, escribe secuencia.json y reinjecta el bloque
node herramientas/perfil/validar.cjs             # comprueba coherencia, ids y el render en las cuatro maquetas
```

`generar-secuencia.cjs` lee el frontmatter (`id`, `titulo`, `fase`, `nivel`, `rutas`, `resumen`) de
`F:\Proyectos\data-school\conceptos` y falla si algún id de la secuencia falta o su fase/nivel no
coincide. La secuencia de ids es la misma que ya usaba `02-ruta.html` (tronco de 14 + cuatro salidas
con cierres P66/P47/P37/P45).
