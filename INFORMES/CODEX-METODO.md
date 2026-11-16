**Defendería un Poisson de ataque/defensa con regularización e incertidumbre paramétrica; añadiría Dixon–Coles y recencia solo si mejoran la predicción temporal.**

Primero, una inconsistencia: **18 equipos × 34 jornadas / 2 = 306 partidos**, la temporada completa. Si los 306 ya tienen resultados, solo puedes hacer simulaciones retrospectivas desde cortes anteriores, ocultando los resultados posteriores.

1. **Modelo de goles y fuerzas.** Para local \(i\), visitante \(j\):
   \[
   \log\lambda_{ij}=b+h+a_i+d_j,\qquad
   \log\mu_{ij}=b+a_j+d_i.
   \]
   \(a\) representa ataque; \(d\), debilidad defensiva; \(h\), ventaja local común. Impón \(\sum a_i=\sum d_i=0\). Evitaría fuerzas distintas en casa/fuera por equipo: demasiados parámetros. Esta estructura aprovecha los goles y ajusta por rival; Elo sería un comparador secundario, pues necesita otro modelo para generar marcadores y diferencias de goles. [Maher](https://doi.org/10.1111/j.1467-9574.1982.tb00782.x).

2. **Poisson frente a Dixon–Coles.** Compararía Poisson independiente con una extensión que añade un único \(\rho\), regularizado hacia cero, para corregir 0–0, 0–1, 1–0 y 1–1. Restringe \(\rho\) para mantener probabilidades válidas. Con esta muestra, Dixon–Coles no merece preferencia automática: si la mejora fuera de muestra es pequeña o inestable, conservaría Poisson. Al simular Dixon–Coles, muestrea su distribución **conjunta**, no dos Poisson independientes. [Dixon–Coles](https://ajbuckeconbikesail.net/wkpapers/Airports/MVPoisson/soccer_betting.pdf).

3. **Regularización.** Preferiría estimación bayesiana jerárquica: ataques y defensas normales centrados en cero, con dispersión compartida y priors moderados. Así, los equipos con pocos partidos se acercan más a la media. La alternativa práctica es máxima verosimilitud penalizada con ridge. Evitaría máxima verosimilitud sin penalización, especialmente en cortes tempranos.

4. **Recencia.** Usa \(w=\exp(-\xi\Delta j)\), midiendo antigüedad en jornadas porque no tienes fechas. Predefine una rejilla pequeña de semividas: \(\{\infty,17,8\}\) jornadas, con \(\xi=\log(2)/H\). Elige mediante validación temporal interna y favorece \(\xi=0\) si no hay mejora clara. No ajustes un \(\xi\) por equipo. El decaimiento reduce información efectiva; no identifica por sí solo una evolución real.

5. **Monte Carlo.** Empezaría con **50.000 temporadas**: el error estándar máximo de una probabilidad estimada ronda 0,22 puntos porcentuales. Conserva resultados conocidos y calendario pendiente. En cada temporada, extrae conjuntamente los parámetros de su distribución estimada y simula todos los partidos restantes; mantenlos constantes dentro de esa trayectoria. Esto incorpora incertidumbre sobre fuerzas. No reajustes usando resultados simulados como evidencia nueva. Publica \(P(\text{puesto}=k)\), puntos e intervalos.

   Ordena por puntos y diferencia de goles si esa es tu convención; completa empates con goles marcados y sorteo neutral. Para clasificación oficial, verifica e implementa el reglamento específico.

6. **Validación honesta.** Ajusta decisiones con cortes anteriores a la jornada 25; reserva 25–34 para evaluación secuencial, reestimando únicamente con resultados disponibles. Compara con Poisson regularizado sin recencia y un modelo homogéneo con ventaja local.

   Prioriza log-loss y Brier de 1X2; examina calibración con pocos intervalos amplios. Para puestos, usa RPS ordinal y cobertura de intervalos; MAE de posición como complemento. [Verificación probabilística](https://arxiv.org/abs/2106.14345).

**Evita** particiones aleatorias, filtraciones futuras y seleccionar hiperparámetros sobre el examen final. Una temporada proporciona un campeón y clasificaciones retrospectivas dependientes: su acierto es descriptivo; no demuestra calibración ni superioridad generalizable.
