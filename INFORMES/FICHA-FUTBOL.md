# Proyecto de datos · El gol en el fútbol de Castilla y León — ficha

Los ocho apartados, con las cifras del análisis del 2026-11-16. El fichero listo para publicar es
**`INFORMES/futbol.html`**; esta ficha es el texto de revisión.

---

## 1 · La pregunta

Todo el mundo tiene una teoría sobre el fútbol de base: que al final de la temporada se marca menos
porque los equipos se juegan cosas, que jugar en casa vale un plus y que hay equipos que «ganan sin
jugar bien». Las tres se pueden medir.

**¿Se marcan menos goles al final? ¿Cuánto vale jugar en casa? ¿Qué equipo saca más puntos de los que
dicen sus goles?**

## 2 · Los datos y su fuente

- **321.326 partidos jugados con marcador** de Castilla y León, 15 temporadas (**2012-13 → 2026-27**).
- **Fuente:** base canónica de **Fondo Popular/FACYLF** en el servidor, alimentada desde el portal de
  la **Real Federación de Castilla y León de Fútbol** (rfcylf.es) y La Preferente, con el bruto
  guardado y huellado.
- **Qué se usa:** goles de local y visitante, jornada, grupo, competición, categoría y temporada.
- **Cobertura:** 866 ediciones y 290 competiciones; solo el **23,8 %** de las ediciones están completas.
  Se analiza lo que hay y se dice lo que falta.
- **Licencia:** datos públicos de la federación; se citan y no se modifican.
- **Huellas:** `5dbaf6bc8d4c` (totales), `4f89f77a59b9` (equipos), `b76484db3711` (tramos).

## 3 · El proceso

1. Contar en la base los partidos jugados con marcador y comprobar que no hay huecos.
2. Agrupar goles por número de jornada y detectar la caída del final.
3. Repetir la medida dentro de cada grupo, en tercios de su propia temporada.
4. Contar victorias locales, empates y visitantes; comparar goles de local y visitante.
5. Ajustar la recta puntos ↔ diferencia de goles y quedarse con los equipos que cuadran con la
   clasificación oficial.

## 4 · El hallazgo

| Dato | Valor |
|---|---|
| Partidos con marcador | 321.326 |
| Goles | 1.951.390 |
| Goles por partido | 6,07 (de 3,84 en aficionados a 8,10 en alevines) |
| Partidos sin categoría | 4.010 (4,10 goles por partido) |
| Partidos de fútbol sala | 8.638 (7,79 goles por partido) |
| Gana el local / empate / visitante | 48,6 % / 11,5 % / 39,9 % |
| Ventaja de casa | +0,435 goles por partido (3,254 frente a 2,819) |

**La caída de goles del final es, sobre todo, composición.** Por número de jornada baja de 3,96 a
3,49; dentro de cada grupo, en aficionados no baja (3,78 → 3,77 → 3,97) y en la base cae un 3,1 %
(6,69 → 6,31 → 6,48), no un 12 %.

**Quién rinde por encima de sus goles.** Recta ajustada con los datos: puntos/partido = 1,4443 +
0,2145 × (diferencia de goles/partido). Solo equipos validados contra la clasificación oficial
(30.886 de 46.933) y con ≥ 20 partidos. Primero: **Gª Segoviana "B"** (cadete, 2022-23): 82 puntos
frente a 56,96 esperados. En aficionados, **C.D. Langa** (2023-24): 76 puntos con 74 goles a favor y
40 en contra, frente a 50,6 esperados. En el otro extremo, **S.D. Ponferradina "B"** (2023-24): 14
puntos donde la recta dice 41,2.

## 5 · Qué he hecho

Elegí tres preguntas que se contestan con datos que ya estaban en casa. Escribí las consultas contra
la base canónica (solo lectura), las guardé en ficheros para poder repetirlas y exporté los resultados
a CSV con su huella. Comprobé la cobertura antes de analizar y validé el cómputo de cada equipo contra
la clasificación oficial: 46.933 comparaciones, 30.886 exactas, y solo esas entran en el ranking. El
ajuste se hace con los propios datos y se recorta a [0, 3] puntos por partido. La página no hace
peticiones externas.

## 6 · Qué no he hecho

- **No he usado las actas** (4,5 M de eventos): no hacen falta para goles ni para local/visitante.
- **No corrijo por nivel del grupo**: una sola recta para todo Castilla y León.
- **No explico la causa** de la ventaja local: no hay público, viajes ni descansos en los datos.
- **No analizo jugadores**, solo equipos y partidos.
- **No predigo**: todo es descriptivo.
- **La cobertura es parcial** (23,8 % de ediciones completas); los equipos con pocos partidos se
  apartan del ranking.

## 7 · Qué he aprendido

Que la primera cifra que sale casi nunca es la respuesta: la caída de goles por jornada era un efecto
de composición. Que contar goles no es contar puntos: dos equipos con la misma diferencia de goles
pueden acabar con 20 puntos de diferencia. Y que validar contra la fuente separa lo que se puede
afirmar de lo que es un artefacto del recorte.

## 8 · Conceptos usados

- **Efecto de composición**: la media global cambia porque cambia la mezcla, no cada grupo.
- **Ventaja de jugar en casa**: diferencia de goles y reparto de victorias.
- **Puntos esperados por diferencia de goles**: recta ajustada y recortada a [0, 3].
- **Validación contra la fuente**: comparar con la clasificación oficial y apartar lo que no cuadra.
- **Huella del fichero**: los tres hashes, para saber sobre qué datos se trabajó.
- **Reproducibilidad**: consultas en ficheros, CSV con huella y página sin dependencias.
