# Fútbol · qué datos entran (competiciones, fuente y periodo)

Documento de datos del tercer proyecto. Todas las cifras están medidas el **2026-11-16** contra la
base canónica que ya está en el servidor, no copiadas de un informe anterior.

## 1 · La fuente

| Pieza | Qué es |
|---|---|
| **Origen** | Portal de la Real Federación de Castilla y León de Fútbol (rfcylf.es): calendarios, resultados, clasificaciones y actas. Complementado con La Preferente para competiciones provinciales. |
| **Dónde vive** | Base PostgreSQL privada `facylf_canonico_4` en el servidor de David (`127.0.0.1:5433` dentro del servidor, accesible por SSH). Solo lectura para este proyecto. |
| **Quién la llena** | El proyecto **Fondo Popular/FACYLF**, que recolecta con su propio cliente y guarda el bruto con huella. Este proyecto **no descarga nada nuevo**: consulta lo ya canónico. |
| **Licencia y uso** | Datos públicos de la federación, instancia privada. Se publican agregados y no se exponen datos personales (menores). Misma regla que el resto de FACYLF. |

**Nota sobre la cifra del encargo.** El encargo decía **567.634 partidos**. Medido hoy en las cuatro
bases canónicas del servidor, Castilla y León tiene **328.100 partidos** (canónico_4), 281.343
(canónico_3 y _2) y 280.779 (canónico). La cifra de 567.634 no se ha podido reproducir en ninguna.
Se trabaja con la medida y se dice.

## 2 · El periodo

**15 temporadas: de 2012-13 a 2026-27.** La primera está muy incompleta (614 partidos: es el arranque
de la recolección) y la última está en curso (8.589 partidos). El núcleo sólido es **2013-14 a
2025-26**.

| Temporada | Partidos | Jugados |
|---|---:|---:|
| 2012-13 | 614 | 613 |
| 2013-14 | 12.876 | 12.808 |
| 2014-15 | 27.901 | 27.813 |
| 2015-16 | 23.720 | 23.613 |
| 2016-17 | 28.243 | 28.121 |
| 2017-18 | 21.670 | 21.581 |
| 2018-19 | 27.515 | 27.426 |
| 2019-20 | 16.357 | 15.908 |
| 2020-21 | 9.357 | 9.064 |
| 2021-22 | 22.657 | 21.391 |
| 2022-23 | 35.007 | 33.612 |
| 2023-24 | 26.857 | 26.254 |
| 2024-25 | 37.524 | 36.536 |
| 2025-26 | 29.213 | 28.511 |
| 2026-27 | 8.589 | 8.075 |
| **Total** | **328.100** | **321.326** |

## 3 · Qué competiciones entran

**866 ediciones** y **290 nombres de competición** distintos, organizados en categorías de fútbol
base y aficionados. Las mayores por volumen:

| Competición | Categoría | Ediciones | Partidos | Periodo |
|---|---|---:|---:|---|
| 1ª División Provincial de Aficionados | aficionados | 13 | 23.975 | 2013-14 → 2026-27 |
| 3ª División Provincial de Alevines | alevín | 11 | 19.284 | 2015-16 → 2026-27 |
| 2ª División Provincial de Alevines | alevín | 11 | 17.593 | 2015-16 → 2026-27 |
| 3ª División Provincial de Benjamines | benjamín | 11 | 14.997 | 2015-16 → 2026-27 |
| 1ª División Provincial de Alevines | alevín | 11 | 14.112 | 2015-16 → 2026-27 |
| 1ª División Provincial de Juveniles | juvenil | 11 | 14.013 | 2015-16 → 2026-27 |
| 1ª División Provincial de Infantiles | infantil | 11 | 13.853 | 2015-16 → 2026-27 |
| 1ª División Provincial de Cadetes | cadete | 11 | 13.325 | 2015-16 → 2026-27 |
| 1ª División Regional de Aficionados | aficionados | 14 | 7.195 | 2013-14 → 2026-27 |
| 2ª División Provincial de Aficionados | aficionados | 13 | 8.202 | 2013-14 → 2026-27 |

Reparto por categoría (partidos jugados con marcador):

| Categoría | Partidos | Goles por partido |
|---|---:|---:|
| alevín | 59.382 | 8,10 |
| benjamín | 52.800 | 7,42 |
| aficionados | 50.475 | 3,84 |
| infantil | 45.315 | 5,33 |
| cadete | 40.050 | 4,97 |
| juvenil | 36.769 | 4,58 |
| prebenjamín | 32.525 | 8,00 |
| sin categoría | 4.010 | 4,10 |

**Modalidad y género:** 8.638 partidos de fútbol sala (7,79 goles por partido) y 319.462 de fútbol;
2.140 partidos femeninos y el resto sin etiqueta de género en el origen (mayoritariamente masculino).

## 4 · Cobertura: lo que hay y lo que no

Las **866 ediciones no están completas**. Según la auditoría de FACYLF, solo el **23,8 %** (206 de
867) tienen todos sus grupos completos. Esto **no se tapa**: el análisis de goles y de local/visitante
se hace sobre los **321.326 partidos jugados con marcador**, que es lo que hay, y se dice.

Consecuencias prácticas:

- Un equipo con 29 partidos y otro con 30 en el mismo grupo es normal: hay jornadas sin recolectar.
- Por eso el ranking de «rinde por encima de lo esperado» exige **mínimo 20 partidos**.

## 5 · Validación

Se comparó lo calculado desde los resultados con la **clasificación oficial** guardada en el canónico
(última jornada de cada grupo):

| Comprobación | Resultado |
|---|---:|
| Equipos comparados | 46.933 |
| Difieren en puntos | 4.073 (8,7 %) |
| Difieren en goles a favor/en contra | 16.037 (34,2 %) |
| Difieren en partidos jugados | 4.679 (10,0 %) |

Las diferencias se explican en su mayoría porque la última clasificación oficial guardada es de una
jornada distinta a la de los resultados recolectados (el propio FACYLF lo llama «por conciliar»). Se
dice en la ficha.

## 6 · Qué no se usa

- **Actas y eventos** (alineaciones, tarjetas, cambios): hay 4,5 M de eventos, pero no hacen falta
  para goles ni para local/visitante.
- **Jugadores**: fuera del alcance de este proyecto.
- **Previsión**: todo es descriptivo.

## 7 · Reproducirlo

Las consultas están en `proyectos/futbol-cyl/consultas/` y los CSV resultantes en
`proyectos/futbol-cyl/data/`. Para regenerarlos:

```sh
ssh servidor "docker exec -i facylf-postgres psql -U facylf_admin -d facylf_canonico_4 -F ';' -A -P footer=off" \
  < proyectos/futbol-cyl/consultas/09-totales.sql > proyectos/futbol-cyl/data/totales.csv
```

`python proyectos/futbol-cyl/analisis.py` recalcula los puntos esperados y el ranking.
