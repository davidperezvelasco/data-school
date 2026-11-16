# Diseño de validación · clasificación simulada (para revisión de Codex)

Estado: **borrador previo al código**. Basado en `F:\Inforepositorios\PLAN-PREDICCION.md` y
`VARIABLES-PREDICCION.md` (16/11/2026). Lo que sigue es lo que voy a implementar; se manda a Codex
antes de escribirlo.

## 1 · Problema y datos

- **Objetivo:** predecir 1X2 de cada partido (y de ahí simular la clasificación final) con error
  medido, batiendo a tres líneas base.
- **Datos:** categoría aficionados de Castilla y León, 2012-13 → 2026-27 (49.500 partidos con
  marcador; 2012-13 y 2026-27 incompletas). Variables de alineaciones, cuerpos técnicos y fechas ya
  exportadas.

## 2 · Corte temporal (`as_of`)

Cada fila de features se calcula con **solo los partidos anteriores** a su pitido inicial:

- Elo: se actualiza después del partido; la feature es el Elo previo.
- Forma y goles recientes: ventana de 5 partidos anteriores.
- Descanso: días desde el partido anterior de cada equipo.
- Cambio de entrenador: 1 si el equipo cambió de técnico en los últimos 30 días.
- Impacto de jugadores: se calcula con la **temporada anterior completa** (nunca la actual).

**Auditoría de fuga:** test que recalcula las features de los primeros N partidos con el dataset
truncado a esa fecha y comprueba que son idénticas a las del dataset completo.

## 3 · Dos decaimientos (hiperparámetros)

- **Entre temporadas:** `w_temporada = δ_s ** (T - t)`.
- **Dentro de temporada:** `w_partido = δ_w ** (J - j)`.
- Rejilla: δ_s ∈ {0,75; 0,80; 0,85}, δ_w ∈ {0,85; 0,90; 0,92}. Se elige **por validación temporal**
  (temporada de validación, no la de prueba) y se publica el elegido con su error.
- Se aplican como **pesos de muestra** en Poisson/Dixon-Coles y en el ML; Elo usa K ponderado por el
  mismo peso (K_efectivo = K · w).

## 4 · Prior bayesiano para jugadores sin historial

- Impacto propio del jugador: puntos/partido con él menos sin él (calculado en la temporada anterior).
- **Contracción:** `impacto = w · propio + (1 - w) · media_equipo`, con
  `w = partidos / (partidos + 5)`.
- **`confianza_jugador` = w**, como feature explícita para que el modelo sepa cuándo adivina.
- Ajuste por categoría: si el jugador cambia de nivel, su impacto se corrige por el nivel de la
  categoría nueva (factor simple, se prueba 0,8 / 1,0 / 1,2).

## 5 · Validación en cascada

- Para cada T ∈ {2023-24, 2024-25, 2025-26, 2026-27}: entrenar con **todas las temporadas < T**,
  validar en T (features con `as_of` dentro de T).
- Se publica el error **por temporada** y **agregado** (media ponderada por partidos).
- La temporada de validación para elegir hiperparámetros es la anterior a la de prueba; nunca la
  misma.

## 6 · Tres líneas base (obligatorias)

1. **Siempre gana el local**: clase predicha = local; para log loss se usa una probabilidad suavizada
   (0,98 / 0,01 / 0,01) y se dice.
2. **Frecuencia de resultados** de la liga en entrenamiento.
3. **Elo** con la regresión logística estándar (sin variables adicionales).

El modelo solo se publica si bate a las tres en log loss y Brier.

## 7 · Métricas

- **Log loss** y **Brier** multiclase para 1X2.
- **MAE de goles** por partido (comparando goles esperados con reales).
- **Calibración** por décimas de probabilidad (tabla y gráfico).
- Todo agregado y por temporada.

## 8 · Simulación

- Con los parámetros ajustados hasta la jornada de corte, simular las jornadas restantes 20.000 veces.
- Por equipo: P(puesto = k), puesto esperado, puntos esperados y rango P10–P90.
- Backtest: comparar la tabla estimada con la real y publicar el error medio de posición.

## 9 · Lo que NO se va a hacer en esta iteración (y por qué)

- Minutos por jugador y goles con minuto: la tabla de apariciones no trae minutos; se usa partidos
  como proxy y se declara.
- Árbitro, sinergia de parejas, remontadas: requieren actas que no están normalizadas para todas las
  temporadas.
- Predicción en vivo jornada a jornada: queda para el despliegue en Fondo Popular.

## 10 · Revisión de Codex y cambios aceptados

Revisión completa: `INFORMES/CODEX-REVISION-VALIDACION.md`. Aceptado e implementado:

- **Contrato de disponibilidad** y auditoría en varios cortes (`pruebas/test_fuga.py`): se recalcula
  con el dataset truncado y las features deben coincidir; partidos sin fecha fuera (2.957) y contados.
- **Cascada anidada**: para cada T se elige la semivida con su temporada anterior y se prueba una vez
  en T; la elección nunca ve el examen.
- **Decaimiento con control**: la rejilla incluye «sin decaimiento» y gana en las cuatro temporadas.
  Se publica tal cual.
- **Elo como línea base propia**: empate explícito con la tasa del entrenamiento y sin pesos de
  muestra; no se usa como modelo de goles.
- **Prior corregido**: contracción a cero (no a la media), conteo de partidos con y sin jugador e
  indicador de sin historial.
- **Tres líneas base** y comparación con **bootstrap por bloques** temporada-grupo.
- **Calibración por clase** con tamaños de muestra, calculada solo con predicciones fuera de muestra.

No aplicado en esta iteración (declarado en la ficha): minutos por jugador, árbitro, sinergia de
parejas y remontadas; incertidumbre paramétrica completa en la simulación (se usa remuestreo simple).
