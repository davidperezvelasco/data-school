# F1 · análisis: posiciones ganadas y perdidas (parrilla → meta)

Calculado el **2026-11-16** sobre **26.313 filas piloto-carrera** (1.169 carreras, 77 temporadas,
820 pilotos, 78 circuitos). Código en `proyectos/f1-adelantamientos/analisis.py`; resultados en
`data/analisis.json`. Se apartan 89 filas de los años 50 en las que un piloto corrió dos coches en la
misma carrera (26.313 → 26.224 únicas).

## 1 · Dos medidas que no se pueden mezclar

| Medida | Qué cuenta | Salidas |
|---|---|---:|
| **Parrilla completa** | Todos los que salen, con el abandono en su posición final de la clasificación | 25.958 |
| **Solo los que llegan** | Se reordenan los clasificados entre sí y se compara su orden de salida con el de llegada | 15.887 |

La primera es la que se ve en la hoja de tiempos, pero **incluye el regalo de las retiradas**: si el
de delante se rompe, tú acabas más arriba sin haber adelantado. La segunda separa ese efecto.

## 2 · Parrilla completa

| | Valor |
|---|---:|
| Salidas comparables | 25.958 |
| Acaban más arriba | **51,0 %** |
| Acaban más abajo | **39,4 %** |
| Quedan igual | 9,5 % |
| Movimiento medio | **5,33 puestos** |
| Mayor subida / mayor caída | +30 / −31 |

La media del cambio es +0,03: por construcción, lo que unos ganan lo pierden otros. Lo interesante es
la asimetría: **subir es más frecuente que bajar** (51 % frente a 39 %) porque un abandono desde
delante regala puestos a todos los de atrás.

## 3 · Solo los que llegan

| | Valor |
|---|---:|
| Llegadas clasificadas | 15.887 |
| Mejoran su posición relativa | **39,5 %** |
| Empeoran | **36,5 %** |
| Repiten | 24,0 % |
| Movimiento medio | **2,01 puestos** |

Aquí la cosa está mucho más equilibrada: entre los que acaban, quien sube y quien baja casi se
reparten a partes iguales. **El movimiento real de la parrilla es de unos dos puestos**, no de cinco.

## 4 · Por tramo: la parrilla se movía más… por los abandonos

| Tramo | Salidas | Movimiento (parrilla completa) | Abandonos | Movimiento (solo los que llegan) |
|---|---:|---:|---:|---:|
| 1950–1999 | 15.028 | **6,31** | **50,7 %** | 1,81 |
| 2000+ | 10.930 | **3,98** | **22,4 %** | **2,18** |

La lectura se da la vuelta según la medida:

- **En bruto**, la F1 antigua «se movía» mucho más (6,31 frente a 3,98), pero la mitad de la parrilla
  abandonaba (50,7 % frente a 22,4 %).
- **Entre los que llegan**, la F1 moderna se mueve **más** (2,18 frente a 1,81). Es decir: la sensación
  de que antes se adelantaba más es, en buena parte, el efecto de que antes se rompían más coches.

## 5 · Por circuito (parrilla completa, mínimo 20 salidas)

| Circuito | Salidas | Movimiento medio | % que gana |
|---|---:|---:|---:|
| Indianapolis Motor Speedway | 549 | 8,15 | 49,7 % |
| Phoenix street circuit | 78 | 8,03 | 56,4 % |
| Nivelles-Baulers | 56 | 7,75 | 53,6 % |
| Donington Park | 25 | 7,52 | 56,0 % |
| Zeltweg | 20 | 7,50 | 50,0 % |
| Zolder | 247 | 7,42 | 49,4 % |
| **Autódromo Nelson Piquet** | 251 | 7,24 | 51,8 % |
| Madring | 22 | **2,18** | 68,2 % |
| Autódromo do Algarve | 40 | 2,55 | 47,5 % |
| Circuito da Boavista | 30 | 2,87 | 43,3 % |
| Jeddah Corniche | 99 | 2,99 | 46,5 % |
| Miami International | 100 | 3,08 | 41,0 % |

**Aviso sobre Indianápolis:** sus 549 salidas incluyen las **500 Millas de Indianápolis de 1950–1960**,
que puntuaban para el campeonato pero se corrían en óvalo con 33 coches y una mortalidad mecánica
altísima. Sin esa prueba, el circuito con más movimiento es **Phoenix (8,03)**. Los circuitos
modernos (Jeddah, Miami, Algarve) son los que menos mueven la parrilla: entre 2,2 y 3,1 puestos.

**Entre los que llegan** (mínimo 20), los que más mueven son Las Vegas (3,39), Indianápolis (3,36),
Sochi (2,64), Charade (2,61) y Nivelles (2,58).

## 6 · Lo que este análisis no puede decir

- **No mide la primera vuelta.** La fuente no trae la posición al paso por la primera vuelta: se mide
  de la parrilla a la meta, que es lo que hay.
- **No separa adelantamientos de errores propios.** Un piloto que se sale y pierde cinco puestos
  aparece igual que uno que se deja pasar.
- **No corrige por coche.** No dice si el que sube lo hace por pilotaje o por tener un coche superior;
  los datos no traen telemetría ni ritmo por vuelta.
- **Incluye las 500 Millas** en el cómputo por circuito global; se avisa y se da la alternativa.
