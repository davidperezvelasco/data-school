# Diseño de medición · undercuts (para revisión de Codex)

Estado: **borrador previo a la última iteración del código**. Fuente de datos: OpenF1
(`api.openf1.org/v1`), carreras de 2024 y 2025 (48 carreras, 1.644 paradas). Ficha destino:
`INFORMES/undercuts.html`.

## 1 · Qué se quiere medir

Un **undercut** es parar antes que el rival para salir por delante cuando él pare. Quiero medir tres
cosas separadas y no confundirlas:

1. **Coste**: segundos que cuesta la parada en cada circuito (`pit_duration`, tiempo en el pit lane).
2. **Éxito**: ¿se gana la posición tras la parada? Y, sobre todo, ¿se gana **al rival concreto** que
   todavía no ha parado (duelo de undercut)?
3. **Ventana**: vueltas que se tarda en recuperar la posición perdida (censurada a 10).

## 2 · Definiciones propuestas

- **Posición en la vuelta L**: la muestra de `/position` más cercana en tiempo al `date_start` de esa
  vuelta del piloto.
- **Éxito neto**: posición en L−1 frente a posición en L+5. Positivo = se gana.
- **Duelo de undercut**: en L−1, el rival es el piloto inmediatamente por delante. Si ese rival para
  **después** de L y como mucho 5 vueltas más tarde, el duelo existe. Éxito = a las 5 vueltas de
  nuestra parada estamos por delante de él.
- **Ventana**: si se pierde posición al parar, vueltas hasta volver a la posición previa (máx. 10);
  si no se recupera, censura a la derecha.

## 3 · Sesgos que veo y cómo los controlo

| Sesgo | Control propuesto |
|---|---|
| El rival de delante también para y devuelve la posición | Duelo solo con rivales que paran **después** |
| Paradas bajo coche de seguridad o bandera roja | Excluir vueltas con `safety_car`/`red_flag` del endpoint de banderas (si existe) |
| Circuitos con pocas paradas | Mínimo 10 duelos por circuito; publicar n |
| Pilotos con pocas paradas | Mínimo 8 paradas por piloto; publicar n |
| Épocas distintas (2024 vs 2025) | Separar por temporada y comparar con intervalo |
| Censura de la ventana | Publicar % censurado además de la mediana |
| Muestreo de posición por fecha | Anclar a `date_start` de la vuelta, no a la parada |

## 4 · Métricas y validación

- Éxito: proporción con IC95 (Wilson) por circuito, piloto y equipo.
- Ventana: mediana con % censurado.
- Coste: media y mediana de `pit_duration`, con n.
- Contraste 2024 vs 2025: diferencia de proporciones con IC95.
- No hay verdad de referencia externa: la validación es **interna** (definiciones explícitas y
  robustez ante la elección de ventana: probar 3, 5 y 8 vueltas).

## 5 · Lo que no se puede medir con esta fuente

- El hueco en segundos entre dos coches (solo posiciones por vuelta).
- Degradación real por compuesto separada del combustible.
- Estrategia libre: coches de seguridad y banderas cambian la ventana.

## 6 · Preguntas para Codex

1. ¿La definición de duelo de undercut es correcta o hay otra más estándar?
2. ¿Qué sesgo introduce comparar posiciones a 5 vueltas y cómo elegir ese horizonte?
3. ¿Cómo tratar los duelos en los que el rival para en la misma vuelta o antes?
4. ¿La censura de la ventana está bien tratada con mediana + % censurado?
5. ¿Qué métrica de éxito defenderías para publicar y cuál dejarías como secundaria?

## 7 · Revisión de Codex y cambios aceptados

Revisión completa: `INFORMES/CODEX-REVISION-UNDERCUTS.md`. Aceptado e implementado:

- **Duelo con protocolo congelado**: rival inmediatamente por delante antes de parar, que para después
  y dentro de la ventana; el desenlace se mide cuando **ambos** han completado la parada (vuelta de
  salida del rival), no a un número fijo de vueltas.
- **Exclusiones explícitas** y publicadas: sin vuelta anterior, rival sin respuesta en la ventana,
  sin rival delante, parada simultánea, bandera o coche de seguridad.
- **Coste renombrado**: «tiempo en pit lane», no «pérdida neta» (no es comparable con seguir en pista).
- **IC por bootstrap de carreras** (no Wilson), porque los duelos de una carrera no son independientes.
- **Sensibilidad al horizonte** 3/5/8 vueltas publicada.
- **Muestras mínimas** y marca de exploratorio por debajo de 100 duelos.
- **Censura**: se publica el % que recupera en 10 vueltas, no una mediana que favorezca recuperaciones rápidas.

No aplicado: incidencia acumulada tipo Aalen–Johansen para abandonos (requiere seguimiento completo y
marca de abandono por vuelta), y hueco real en segundos con `/intervals` (queda como siguiente paso).
