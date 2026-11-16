# Fútbol · análisis (goles, local vs visitante y quién rinde por encima)

Cifras calculadas el **2026-11-16** sobre **321.326 partidos jugados con marcador** de Castilla y
León (2012-13 → 2026-27). Consultas en `proyectos/futbol-cyl/consultas/`; resultados en
`proyectos/futbol-cyl/data/`.

## 1 · Goles por jornada: la caída que no existe

Por **número de jornada**, la media de goles por partido parece bajar al final de la temporada:

| Jornadas | Partidos | Goles por partido |
|---|---:|---:|
| 1–5 | 10.420 | 3,96 |
| 6–10 | 9.084 | 3,87 |
| 11–20 | 16.406 | 3,79 |
| 21–30 | 12.691 | 3,84 |
| 31–38 | 1.874 | 3,49 |

Parece un desplome de casi medio gol. **No lo es**: en las primeras jornadas juegan todas las
categorías (los alevines meten 8 goles por partido) y en las últimas solo quedan los grupos largos
(aficionados, 3,8). Es un efecto de composición.

La forma de comprobarlo es medir **dentro de cada grupo**, en tercios de su propia temporada:

| Grupo | Inicio | Medio | Final |
|---|---:|---:|---:|
| Aficionados | 3,780 | 3,770 | 3,966 |
| Base (alevín a juvenil) | 6,689 | 6,313 | 6,479 |

**Dentro de cada grupo el ritmo de goles no baja**: en aficionados incluso sube un poco al final
(3,78 → 3,97). La conclusión honesta es que la sensación de «menos goles al final» es un artefacto
de mezclar categorías, no un cambio del juego.

## 2 · Local vs visitante

| | Partidos | Gana local | Empate | Gana visitante | Goles local | Goles visitante |
|---|---:|---:|---:|---:|---:|---:|
| **Total** | 321.326 | 48,6 % | 11,5 % | 39,9 % | 3,254 | 2,819 |

La ventaja de jugar en casa es de **0,435 goles por partido** (3,254 − 2,819). Por categoría:

| Categoría | Partidos | Gana local | Empate | Gana visitante | Ventaja local (goles) |
|---|---:|---:|---:|---:|---:|
| alevín | 59.382 | 49,1 % | 7,6 % | 43,3 % | +0,44 |
| benjamín | 52.800 | 48,7 % | 8,2 % | 43,0 % | +0,38 |
| aficionados | 50.475 | 48,0 % | 18,7 % | 33,2 % | +0,49 |
| infantil | 45.315 | 48,5 % | 11,3 % | 40,1 % | +0,43 |
| cadete | 40.050 | 48,5 % | 12,6 % | 38,9 % | +0,46 |
| juvenil | 36.769 | 48,3 % | 15,7 % | 36,0 % | +0,50 |
| prebenjamín | 32.525 | 48,8 % | 6,8 % | 44,5 % | +0,31 |

Dos cosas que sí cambian con la edad: **los empates** (7 % en prebenjamín, 19 % en aficionados) y
la **ventaja local**, que es máxima en juveniles y aficionados (~0,5 goles) y mínima en
prebenjamines (0,31). En todas las categorías el local gana más que el visitante.

## 3 · Qué equipo rinde por encima de lo esperado

**Método.** Se ajusta, con los propios datos, la recta *puntos por partido = 1,4443 + 0,2145 ×
(diferencia de goles por partido)*, y se compara cada equipo con lo que predice esa recta. El
resultado se recorta a [0, 3] y se excluyen los equipos en el suelo o el techo. **Solo entran
equipos cuyo cómputo cuadra exactamente con la clasificación oficial** (30.886 de 46.933): si a un
equipo le falta una jornada o suma partidos de otra fase, se aparta.

Con mínimo de 20 partidos quedan **16.431 equipos-temporada** evaluados. La dispersión es pequeña
(desviación típica 0,26 puntos por partido; el 94,1 % cae dentro de ±0,5), así que salirse de +0,7
es raro de verdad.

**Rinden por encima (aficionados, fútbol 11 adulto):**

| Equipo | Temporada | Partidos | Puntos | Esperados | Exceso/partido |
|---|---|---:|---:|---:|---:|
| C.D. Langa | 2023-24 | 30 | 76 | 50,6 | **+0,85** |
| Atlético Mansillés | 2019-20 | 22 | 57 | 39,3 | +0,81 |
| C.D. Astudillo | 2023-24 | 34 | 89 | 61,8 | +0,80 |

**En toda la base**, el primero es la **Gª Segoviana C.F. "B"** (cadete, 2022-23): 82 puntos frente
a 56,96 esperados, con 89 goles a favor y 12 en contra en 28 partidos.

**Rinden por debajo:**

| Equipo | Temporada | Categoría | Partidos | Puntos | Esperados | Exceso/partido |
|---|---|---|---:|---:|---:|---:|
| S.D. Ponferradina "B" | 2023-24 | aficionados | 34 | 14 | 41,2 | −0,80 |
| C.D. Unión Delicias | 2017-18 | juvenil | 24 | 5 | 24,4 | −0,81 |

La lectura: hay equipos que **ganan los partidos igualados y pierden los que ya tenían perdidos**
(C.D. Langa: 76 puntos con 74 goles a favor y 40 en contra), y equipos que **no convierten su
diferencia de goles en puntos**. Es la diferencia entre «jugar bien» y «sumar».

**Comprobación contra la fuente.** El caso de C.D. Langa y el de Sotillo "B" (2015-16: 42 puntos
oficiales con 32 goles a favor y 66 en contra, confirmado en la clasificación oficial) enseñan que
el fútbol base produce resultados extremos: un equipo puede acabar con diferencia de goles negativa
y muchos puntos si gana por la mínima y pierde por goleada.

## 4 · Lo que este análisis no dice

- No dice **por qué** un equipo rinde por encima: no hay tiros, posesión ni xG en la fuente.
- No compara **categorías entre sí**: un alevín de 8 goles por partido no es «mejor» que un
  aficionado de 3,8; juegan distinto.
- No corrige por **nivel del grupo**: la recta es única para todo Castilla y León.
- No es una **predicción**: describe lo que ya pasó.
