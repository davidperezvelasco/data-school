# Método para estimar la clasificación final (investigación + recomendación de Codex)

Fecha: 2026-11-16. Implementación: `proyectos/clasificacion-estimada/modelo.py`. Ficha:
`INFORMES/clasificacion.html`. Respuesta íntegra de Codex: `INFORMES/CODEX-METODO.md`.

## 1 · Qué dice la literatura

- **Maher (1982)**: goles del local y del visitante como Poisson independientes con ataque y
  defensa por equipo y una ventaja de casa común. Es la base de casi todo lo que se usa hoy.
- **Dixon-Coles (1997)**: el Poisson independiente infravalora los marcadores bajos (0-0, 1-0,
  0-1, 1-1); añade un parámetro ρ que corrige esas cuatro celdas y un decaimiento temporal para
  que los partidos viejos pesen menos.
- **Simulación de ligas**: se ajustan las fuerzas con lo jugado, se simulan los partidos que
  quedan miles de veces y se cuenta cuántas veces acaba cada equipo en cada puesto (Elo + Poisson
  + Monte Carlo es la combinación habitual en proyectos abiertos).
- **Validación honesta**: cortar la temporada antes del final, simular y comparar; nunca elegir el
  método mirando el resultado final.

Fuentes consultadas: [Maher vía Codex](https://doi.org/10.1111/j.1467-9574.1982.tb00782.x),
[Dixon-Coles](https://ajbuckeconbikesail.net/wkpapers/Airports/MVPoisson/soccer_betting.pdf),
[Elo + Poisson + Monte Carlo en una liga real](https://github.com/lucasmontanheiro/brasileirao2025_prediction_model),
[simulación de una temporada con Dixon-Coles](https://github.com/opisthokonta/goalmodel).

## 2 · Qué recomendó Codex (resumen)

Poisson de ataque/defensa con ventaja de casa, **ridge o enfoque bayesiano jerárquico** para que los
equipos con pocos partidos no se disparen, **Dixon-Coles solo si mejora fuera de muestra**,
**pesos por recencia** con semilla pequeña de semividas elegida por validación temporal, y
**Monte Carlo de 50.000 temporadas** con **incertidumbre paramétrica**: en cada trayectoria se
extraen los parámetros de su distribución y no se reajusta con resultados simulados. Validación con
log-loss/Brier de 1X2 y RPS de puestos, no solo con el acierto del campeón.

## 3 · Qué se implementó y por qué

| Decisión | Lo que se hizo | Motivo |
|---|---|---|
| Modelo de goles | Poisson ataque/defensa + γ de casa | Es el estándar, se puede explicar y solo usa goles |
| Estimación | máxima verosimilitud con ridge (0,02) | Sin ridge, un equipo con 3 partidos se dispara |
| Recencia | peso exp(−0,05 · jornadas de antigüedad) | Aproxima la forma sin inventar fechas |
| Dixon-Coles | **no** implementado | Con 108 partidos de corte, ρ no se estima estable; queda como mejora |
| Incertidumbre | 10 remuestreos de partidos, 5.000 simulaciones cada uno | Mete la incertidumbre de los parámetros en el resultado |
| Simulaciones | 50.000 | Error estándar de una probabilidad ≈ 0,2 puntos |
| Validación | backtest a jornada 12 con la tabla real | Es la única prueba honesta con una temporada |

## 4 · Resultado del backtest (Tercera Federación 2025-26, grupo 43)

- Corte en la jornada 12: 108 partidos jugados, 198 simulados, 18 equipos.
- **Error medio de posición: 2,17 puestos.** Error medio de puntos: 4,22.
- El campeón real (Atlético Tordesillas) sale primero en el **47 %** de las simulaciones.
- Ventaja de casa estimada: **1,133** (el local marca un 13,3 % más).

## 5 · Lo que falta para que sea un modelo «de verdad»

1. **xG o tiros** para separar mérito de suerte (la federación no los publica).
2. **Varias temporadas** para validar el método, no solo describir una.
3. **Dixon-Coles con ρ** y comparación fuera de muestra.
4. **Reglamento de desempate** implementado (puntos, diferencia, goles, particular).
5. **Fechas reales** en vez de jornadas para el decaimiento temporal.
