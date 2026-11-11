# P40 · A/B test de principio a fin

| Campo | Valor |
| --- | --- |
| ID | P40 |
| Ruta | ciencia |
| Nivel | intermedio |
| Roles | científico de datos, ingeniero de datos |
| Tiempo | 8 h |
| Dataset local | `eventos-app` (2000 filas × 6 columnas, CC0-1.0; la copia local no está en `datasets/csv/`) |
| API real | Ninguna: solo el CSV local |
| Entregable | informe con el test, el efecto, su intervalo y la decisión |

## Qué demuestra

Que congelas la hipótesis y la métrica antes de mirar el resultado. Que calculas el tamaño muestral antes
de ejecutar y lo comparas con la muestra que tienes. Que das el efecto con su intervalo y no solo un
p-valor. Y que distingues una cohorte asignada por un generador de una intervención aleatoria.

## Enunciado

Con los 500 usuarios de la app, plantea un test entre dos variantes —por ejemplo, orgánico frente a
pago— sobre una métrica de conversión: si el usuario compró o no. Escribe la hipótesis con su dirección
esperada antes de calcular nada, comprueba el reparto, calcula el tamaño muestral que haría falta y
presenta el test, el efecto y su intervalo, con una decisión que se pueda defender.

El detalle que decide la dificultad es que aquí **no hay experimento**. El canal lo asigna el
generador al crear el usuario, no un sorteo entre eventos; la diferencia de conversión entre orgánico
(53 de 238) y pago (9 de 197) es grande porque la impone el generador, no porque el canal cause nada. El
informe puede practicar el método completo, pero tiene que decir en la primera página que es una
comparación entre cohortes, no un A/B real.

La segunda dificultad es el tamaño. La muestra son 238 y 197 usuarios, y la conversión de pago es baja:
con 9 compras, la aproximación normal es frágil y cualquier efecto pequeño no se detectaría. Hay que
declarar el efecto mínimo detectable, el nivel de significación, la potencia y la regla de parada antes
de mirar el CSV, y no cambiar la métrica a mitad.

El dato es local, sintético y CC0-1.0; no hay usuarios reales. No hay API: el test se hace **solo con el
CSV local**.

## Datos y preparación

- **Fichero:** `eventos-app` — **2000 filas** y **6 columnas**; sintético, semilla fija y CC0-1.0. **La
  copia local no está en `datasets/csv/`**: no aparece en los manifiestos del workspace y esta ficha no
  enlaza el CSV. La referencia es la ficha del portal
  (`aprender/docs/fichas-proyecto/eventos-app.md`, solo lectura). Checksum declarado:
  `sha256:f926f5f961c5a338c4479bfbab9398de8986f57d77fd8becada41bee4c054460`.
- **Columnas:** `usuario_id` (texto `U0001`–`U0500`), `fecha` (ISO 8601), `evento` (texto), `canal`
  (texto), `minutos_sesion` (decimal) y `plan` (texto). La métrica del test se construye desde
  `evento = compra`, no desde `minutos_sesion`.
- **Grano y clave:** una fila es un evento; 500 usuarios × 4 eventos. `(usuario_id, fecha)` es única y
  cada usuario tiene sus cuatro eventos en días distintos.
- **Reparto observado:** 238 usuarios orgánicos, 197 de pago y 65 referidos. El reparto no es aleatorio:
  el canal se asigna al crear el usuario. Es un dato de la cohorte, no una variante de test.
- **Conversión observada:** compras por cohorte: orgánico 53 de 238 (22,3 %), pago 9 de 197 (4,6 %) y
  referido 12 de 65 (18,5 %). Son 74 compras en total, contadas por usuario, no por evento.
- **Calendario:** del 2026-01-02 al 2026-02-02; la primera actividad de cada usuario cae entre el 2 y el
  11 de enero. No hay fecha de asignación de variante, porque no hubo asignación.
- **Plan:** atributo del usuario (`gratis` o `pro`; en el fichero hay 148 `pro` de 500, 29,6 %); no es una
  variante aleatoria. Compararlo
  como si lo fuera es el error que el proyecto pide evitar.
- **Lo que no hay:** asignación aleatoria, fecha de intervención, exposición por usuario, importe de
  compra, campaña ni dispositivo. Sin asignación no hay causalidad: hay comparación de cohortes.
- **Sin API:** el catálogo declara `api: []`; el diseño, el test y el informe usan **solo el CSV local**.

## Código y lecciones por paso

Código ejecutable: [`codigo/README.md`](../p40-ab-test-completo/codigo/README.md) y
[`p40-ab-test-completo-codigo.zip`](../p40-ab-test-completo/p40-ab-test-completo-codigo.zip).
`python codigo/verificar.py` termina en `RESULTADO: VERDE` con 24 comprobaciones, sin red.

| Paso del código | Qué se aprende | Lección del temario |
| --- | --- | --- |
| 1 · Unidad del test | Usuario, no evento, como denominador | [`Población y muestra`](../../conceptos/f02/poblacion-y-muestra.md) |
| 2 · Hipótesis congelada | Escribir la regla antes de mirar | [`Contraste de hipótesis`](../../conceptos/f02/contraste-de-hipotesis.md) |
| 3 · Tamaño muestral | Potencia y efecto mínimo detectable | [`Tamaño muestral`](../../conceptos/f02/tamano-muestral.md) |
| 4 · p-valor y errores | Qué significa α y qué no | [`Errores tipo I y II y potencia`](../../conceptos/f02/errores-tipo-i-ii-y-potencia.md) |
| 5 · Efecto con intervalo | Dar magnitud y corregir por multiplicidad | [`Intervalos de confianza`](../../conceptos/f02/intervalos-de-confianza.md) |

## Roadmap de 3 fases

| Fase | Objetivo | Entregable |
| --- | --- | --- |
| 1 · Hipótesis | escribir la hipótesis y la métrica antes de mirar | hipótesis y métrica congeladas |
| 2 · Diseño | repartir variantes y calcular el tamaño muestral | tabla del reparto y el tamaño necesario |
| 3 · Decidir | calcular el test y el intervalo del efecto | informe con la decisión y su incertidumbre |

## Hitos

| Hito | Título | Criterio de cierre |
| --- | --- | --- |
| H1 | Fijar la hipótesis | nombra variante, métrica y dirección esperada |
| H2 | Repartir y dimensionar | comprueba el reparto y da el tamaño muestral |
| H3 | Calcular el test | da el p-valor con el estadístico elegido |
| H4 | Dar el efecto y su intervalo | presenta el efecto con su intervalo, no solo el p-valor |

## Criterios de terminado

> **Criterio del catálogo:** «El informe declara la hipótesis, el tamaño muestral y el efecto con su
> intervalo, y la decisión sale del test sobre el CSV local.»

- [ ] La hipótesis, la variante, la métrica y la dirección esperada están escritas antes del test y no
      cambian después.
- [ ] El reparto de usuarios por variante está comprobado y suma 500; se declara que no hubo
      asignación aleatoria.
- [ ] El tamaño muestral se calcula a priori con proporción base, efecto mínimo detectable, nivel de
      significación y potencia declarados, y se compara con la muestra disponible.
- [ ] El test usa el estadístico adecuado para dos proporciones (o el exacto si la aproximación no
      aguanta), con su p-valor y su intervalo del efecto al 95 %.
- [ ] La decisión sale de la regla escrita antes de mirar: se acepta o se rechaza la hipótesis, y se
      dice qué no se puede concluir.
- [ ] El informe declara el número de comparaciones hechas y corrige si se comparan las tres cohortes
      entre sí.
- [ ] No hay parada anticipada ni cambio de métrica: si se simula una secuencia, la regla está escrita.
- [ ] `README.md` reproduce el test con comandos y reejecutar da el mismo p-valor y el mismo intervalo.

## Entregables

- `ab_test.py` con `hipotesis()`, `tamano_muestral()`, `contraste_proporciones()` y `decision()`.
- `informe.md` con la hipótesis congelada, el diseño, el resultado y la decisión.
- `resultados/reparto.csv` con usuarios, compras y tasa por cohorte.
- `resultados/test.json` con el estadístico, el p-valor, el efecto, su intervalo y el tamaño calculado.
- `README.md` con comandos, supuestos, nivel de significación, potencia y límites del experimento.

## Rúbrica

| ID | Criterio | Peso | % | Cómo se comprueba |
| --- | --- | --- | --- | --- |
| R1 | declara hipótesis y variantes | 3 | 22 % | autoevaluado: hay una hipótesis escrita con variante, métrica y dirección antes del resultado |
| R2 | calcula tamaño y comprueba muestra | 3 | 22 % | autoevaluado: aparece el cálculo a priori y la comparación con 238 y 197 usuarios |
| R3 | da el p-valor con su significación | 3 | 21 % | autoevaluado: el p-valor va con el estadístico elegido y el nivel de significación declarado |
| R4 | presenta el efecto con intervalo | 3 | 21 % | automático: el efecto va con su intervalo al 95 % y el validador lo recalcula |
| R5 | declara el límite del experimento | 2 | 14 % | autoevaluado: el informe dice que no hubo asignación aleatoria y qué no permite concluir |

## Riesgos típicos

- **Mirar y parar:** cortar el test al ver un p-valor bajo infla la tasa de falsos positivos; la regla
  de parada va escrita antes.
- **Cambiar la métrica:** pasar de compra por usuario a minutos de sesión después de ver el resultado
  convierte el test en una búsqueda de significación.
- **Tratar el canal como aleatorio:** el canal lo asigna el generador; presentar la diferencia como
  efecto causal del canal es leer de más.
- **Contar eventos en vez de usuarios:** 74 compras son eventos de 74 usuarios distintos; con `visita`
  repetida el denominador se dispara.
- **Tamaño muestral a posteriori:** calcular la potencia después de ver el resultado y usarla para
  justificar la decisión es circular.
- **Comparar tres cohortes sin corregir:** tres pares de comparaciones al 5 % tienen más probabilidad de
  falso positivo; se declara y se corrige.
- **Aproximación normal con 9 compras:** la proporción de pago es pequeña; el intervalo normal puede
  salir por debajo de cero. Se usa Wilson o el test exacto.
- **p-valor sin efecto:** decir «significativo» sin el tamaño del efecto ni su intervalo deja una
  decisión sin magnitud.

## Repositorios que te sirven para esto

Consulta documentada (RAG local de Inforepositorios, 2026-11-06):
`python F:\Inforepositorios\consultar.py "test A/B con tamaño muestral y significación" -n 5 --json` · o `node tools/sugerir-repos.mjs P40`.

La consulta no devolvió repositorios que sirvan para este proyecto (2026-11-06). El catálogo de Inforepositorios
pesa hoy hacia herramientas de agentes e IA local, y aquí hace falta diseño de experimentos A/B. Se deja la consulta para
repetirla cuando el catálogo crezca; no se rellena con ruido. El contrato del hueco está en
[`RAG-REPOSITORIOS.md`](../RAG-REPOSITORIOS.md).
## Enlaces

- Ficha del dataset en el portal (solo lectura): `aprender/docs/fichas-proyecto/eventos-app.md`.
- [Manifiesto de los 10 datasets](../../datasets/datasets.json) y
  [manifiesto del lote nuevo](../../datasets/datasets-nuevos-2026-11-05.json) — comprobados: ninguno
  incluye `eventos-app`, por eso el CSV no está en `datasets/csv/`.
- [P39 · Analítica de producto: embudo y cohortes](p39-embudo-y-cohortes.md) — los mismos usuarios, la
  tabla que alimenta el test.
- [Código ejecutable de P40](../p40-ab-test-completo/codigo/README.md) y
  [ZIP descargable](../p40-ab-test-completo/p40-ab-test-completo-codigo.zip) — el test, el intervalo y la
  puerta del proyecto.
