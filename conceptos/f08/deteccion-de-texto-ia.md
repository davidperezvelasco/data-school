---
id: deteccion-de-texto-ia
titulo: Detección de texto generado por IA
fase: 8
nivel: avanzado
rutas: [ds]
prerequisitos: [evaluacion-de-llms, alucinaciones-y-limites, matriz-de-confusion]
tags: [llm, deteccion, texto, metricas, falsos-positivos]
resumen: Un detector de texto de IA es un clasificador sin frontera limpia: se mide con matriz de confusión y prevalencia, y se comunica como probabilidad, nunca como veredicto.
fuentes: ["Solaiman et al. (2019), 'Release Strategies and the Social Impacts of Language Models'", "Liang et al. (2023), 'GPT detectors are biased against non-native English writers'", "Sadasivan et al. (2023), 'Can AI-Generated Text be Reliably Detected?'"]
---

## En una frase

Detectar texto generado por IA es **un problema de clasificación con dos errores caros** —acusar a
un humano y dejar pasar una máquina— y sin frontera limpia: se mide con matriz de confusión y
prevalencia, y se comunica como probabilidad, nunca como veredicto.

## La idea

Los detectores comerciales y los de código abierto usan señales estadísticas, no una firma
inequívoca. Las más comunes:

- **Perplejidad y log-probabilidad**: con qué facilidad un modelo de lenguaje predice el texto. Un
  texto generado tiende a ser «demasiado predecible» para un modelo de referencia, pero un texto
  humano muy técnico o repetitivo también lo es.
- **Burstiness o ráfaga**: los humanos escriben frases de longitudes muy irregulares; un generador
  tiende a una longitud media más estable. Hay humanos uniformes y generadores que imitan el ritmo.
- **Repetición y reutilización de vocabulario**: muletillas, estructuras paralelas, conectores
  gastados. Un generador con temperatura baja repite; un humano cansado también.
- **Marcas de agua** (*watermarking*): el proveedor sesga la elección de tokens con una clave y el
  detector busca ese sesgo. Solo funciona si no se parafrasea ni se traduce el texto, y solo para
  los modelos que la aplican.
- **Metadatos y procedencia**: registro de la herramienta, historial de edición, C2PA. No es
  detección estadística, y es la señal más fiable cuando existe.

El problema de fondo es que **la frontera no separa dos distribuciones limpias**: un texto humano
editado con IA, una traducción automática o una plantilla corporativa se parecen más a «máquina»
que muchos textos escritos enteramente por personas. Por eso un detector se evalúa como cualquier
clasificador ([[matriz-de-confusion|matriz de confusión]]), con dos tasas que se mueven en sentidos
opuestos al mover el umbral:

- **Falso positivo**: texto humano marcado como IA. El coste suele ser reputacional y personal:
  acusar a un estudiante, a un escritor o a un candidato.
- **Falso negativo**: texto de IA que pasa. El coste depende del uso: en una revisión de código, poco
  (el revisor humano sigue ahí); en una evaluación académica, todo.

Hay dos límites que se olvidan con facilidad. El primero es que el detector se evalúa contra un
corpus etiquetado, y ese corpus envejece: el modelo que generó los textos cambia y el detector
entrenado ayer pierde sensibilidad hoy. El segundo es que la tasa de acierto no se puede interpretar
sin la **prevalencia**: si solo el 5 % del texto que revisas es de IA, un detector con 95 % de
especificidad marca como IA a más humanos que máquinas. Es la falacia de la tasa base, la misma que
arruina las pruebas médicas mal interpretadas ([[evaluacion-de-llms|evaluación de LLMs]]).

Por eso un detector **no es una prueba**: es una señal priorizada que decide dónde mirar una persona.
Y su evaluación honesta reporta falsos positivos y falsos negativos por separado, con el umbral
declarado y con la prevalencia del caso de uso, no un único «99 % de precisión» de marketing.

## Definición formal

Un detector es una función `f(texto) → [0, 1]` y un umbral `τ`: se marca como IA si `f(texto) > τ`.
Para un corpus etiquetado se calcula la matriz de confusión:

:::formula
VP = #{IA marcado}      FP = #{humano marcado}
FN = #{IA no marcado}   VN = #{humano no marcado}
:::

:::formula
precisión = VP / (VP + FP)        exhaustividad = VP / (VP + FN)        F1 = 2·P·R / (P + R)
:::

Y la interpretación en producción depende de la prevalencia `p` de texto de IA en lo que se revisa:

:::formula
PPV = sensibilidad · p / (sensibilidad · p + (1 − especificidad) · (1 − p))
:::

:::parametros
| Símbolo | Qué es | Unidades | Si sube… |
| --- | --- | --- | --- |
| `f(texto)` | Puntuación del detector: más alta = más «máquina» | entre 0 y 1 | Subir el umbral reduce falsos positivos y aumenta falsos negativos |
| `τ` | Umbral de decisión | entre 0 y 1 | Es una decisión de producto: cuánto pesa acusar a un humano frente a dejar pasar una máquina |
| `sensibilidad` | VP / (VP + FN): proporción de IA detectada | entre 0 y 1 | Sube bajando el umbral, a costa de marcar más humanos |
| `especificidad` | VN / (VN + FP): proporción de humanos que pasan | entre 0 y 1 | Sube subiendo el umbral, a costa de dejar pasar más IA |
| `precisión` | De lo marcado, cuánto era IA de verdad | entre 0 y 1 | Depende de la prevalencia del caso, no solo del detector |
| `p` | Prevalencia de texto de IA en la población revisada | entre 0 y 1 | Con `p` pequeño, incluso un detector bueno produce más falsos positivos que verdaderos positivos |
:::

El punto que hay que interiorizar es que **precisión y exhaustividad no son propiedades del detector
solas**: la primera cambia con la prevalencia. Un detector con `sensibilidad = 0,80` y
`especificidad = 0,95` parece excelente; sobre un 10 % de IA, su valor predictivo positivo es
`0,08 / (0,08 + 0,045) = 0,64`: de cada tres textos marcados, uno es humano. Sobre un 1 %, cae a
`0,14`: más de cinco de cada seis marcas son falsas.

## Ejemplo

Un corpus de juguete de 29 textos (15 humanos y 14 de IA) con dos rasgos controlados —repetición de
vocabulario y variabilidad de longitud de frase—. El detector es una suma ponderada de ambos, con
umbral elegido a mano:

| Clase | Repetición media | Ráfaga media | Puntuación media |
| --- | ---: | ---: | ---: |
| Humano | 0,38 | 0,47 | 0,45 |
| IA | 0,61 | 0,27 | 0,67 |

Con umbral `0,57`, la matriz de confusión es:

| | Marcado IA | Marcado humano |
| --- | ---: | ---: |
| **Es IA** | 12 | 2 |
| **Es humano** | 3 | 12 |

La precisión es `12/15 = 0,80` y la exhaustividad `12/14 = 0,86`: el F1, `0,83`. Tres humanos
marcados (falsos positivos) y dos textos de IA que pasan (falsos negativos). El mismo detector con
umbral `0,40` marca 8 humanos para detectar 13 de 14 textos de IA; con umbral `0,50` marca 5 humanos
y detecta 12. **No hay un umbral correcto en abstracto**: hay un coste de equivocarse que se decide
antes de mirar la matriz.

Y en producción, con el mismo detector (sensibilidad 0,80, especificidad 0,95), la prevalencia manda:

| Prevalencia de IA | P(IA | marcado) | Lectura |
| ---: | ---: | --- |
| 1 % | 0,14 | De cada 7 marcas, 6 son humanos |
| 5 % | 0,46 | Casi la mitad de las marcas son falsas |
| 10 % | 0,64 | El detector ya es útil como filtro, no como prueba |
| 25 % | 0,84 | La marca es informativa |
| 50 % | 0,94 | La marca es concluyente solo aquí |
| 100 % | 1,00 | Trivial: todo es IA |

Ese «99 % de precisión» de un detector comercial se midió, casi seguro, en un corpus con mitad y
mitad. En el caso real, la prevalencia puede ser del 2 %. El número no se traslada.

## Código

El corpus de juguete: frases sintéticas con dos estilos controlados, y el detector con su matriz de
confusión a dos umbrales. Solo biblioteca estándar.

```python verificable
import random
import re
import statistics

PALABRAS = ["sol", "mesa", "rapido", "ciudad", "papel", "nube", "verde", "libro",
            "calle", "fuego", "campo", "barco", "facil", "invierno", "numero",
            "piedra", "puerta", "luz", "rio", "casa", "tren", "mapa", "taza",
            "plaza", "viento", "harina", "motor", "playa", "cuerda", "sombra",
            "aceite", "madera", "ventana", "camino", "semilla", "tejado", "arena",
            "cuaderno", "martillo", "bosque"]


def frase_humana(rng):
    # Frases de longitud irregular y vocabulario variado: mucha rafaga.
    largos = [rng.choice([2, 3, 5, 8, 13, 21]) for _ in range(rng.randint(4, 6))]
    partes = [" ".join(rng.sample(PALABRAS, min(n, len(PALABRAS)))) for n in largos]
    return ". ".join(partes) + "."


def frase_ia(rng):
    # Frases de longitud casi fija y vocabulario pobre: estilo uniforme.
    largos = [rng.choice([6, 8, 9, 11]) for _ in range(4)]
    partes = [" ".join(rng.choice(PALABRAS[:12]) for _ in range(n)) for n in largos]
    return ". ".join(partes) + "."


def rasgos(texto):
    tokens = re.findall(r"\w+", texto.lower())
    frases = [f for f in re.split(r"[.!?]+", texto) if f.strip()]
    largos = [len(re.findall(r"\w+", f)) for f in frases]
    repeticion = 1 - len(set(tokens)) / len(tokens)
    burstiness = statistics.pstdev(largos) / statistics.mean(largos) if len(largos) > 1 else 0.0
    return repeticion, burstiness


def puntuacion(repeticion, burstiness):
    # Detector de juguete: la IA repite mas y varia menos, a partes iguales. Pesos elegidos a mano.
    return 0.5 * repeticion + 0.5 * (1 - min(burstiness, 1.0))


rng = random.Random(2026)
corpus = []
for _ in range(12):
    corpus.append(("humano", frase_humana(rng)))
for _ in range(3):
    corpus.append(("humano", frase_ia(rng)))     # humano uniforme: falso positivo probable
for _ in range(12):
    corpus.append(("ia", frase_ia(rng)))
for _ in range(2):
    corpus.append(("ia", frase_humana(rng)))     # IA variada: falso negativo probable

puntuados = []
for clase, texto in corpus:
    repeticion, burstiness = rasgos(texto)
    puntuados.append((clase, repeticion, burstiness, puntuacion(repeticion, burstiness)))

print(f"corpus: {len(puntuados)} textos · humanos {sum(1 for c, *_ in puntuados if c == 'humano')} · ia {sum(1 for c, *_ in puntuados if c == 'ia')}")
for clase in ("humano", "ia"):
    filas = [f for f in puntuados if f[0] == clase]
    print(f"{clase:7s} repeticion media {statistics.mean(f[1] for f in filas):.2f} · "
          f"rafaga media {statistics.mean(f[2] for f in filas):.2f} · "
          f"puntuacion media {statistics.mean(f[3] for f in filas):.2f}")

for umbral in (0.40, 0.50, 0.57):
    vp = sum(1 for c, _, _, s in puntuados if c == "ia" and s > umbral)
    fn = sum(1 for c, _, _, s in puntuados if c == "ia" and s <= umbral)
    fp = sum(1 for c, _, _, s in puntuados if c == "humano" and s > umbral)
    vn = sum(1 for c, _, _, s in puntuados if c == "humano" and s <= umbral)
    precision = vp / (vp + fp) if vp + fp else 0.0
    recall = vp / (vp + fn) if vp + fn else 0.0
    f1 = 2 * precision * recall / (precision + recall) if precision + recall else 0.0
    print(f"umbral {umbral:.2f}: VP {vp:2d} FP {fp} FN {fn} VN {vn:2d} · precision {precision:.2f} · recall {recall:.2f} · F1 {f1:.2f}")
```

:::claves
- El corpus es **sintético a propósito**: así se controlan los rasgos y se ve el mecanismo. En un caso real, el detector se evalúa con textos etiquetados por personas y con el mismo origen que el uso previsto.
- `rasgos` mide dos cosas que se pueden calcular sin un modelo grande: repetición de vocabulario y variabilidad de la longitud de frase. Un detector real añadiría perplejidad, pero el resto de la evaluación es idéntico.
- `0.5 * repeticion + 0.5 * (1 - min(burstiness, 1.0))` es una **regla a mano**, no un modelo entrenado. Con ella se ve lo importante: el detector no es magia, es una combinación de señales con un umbral que se decide aparte.
- `estadística.pstdev / mean` es el coeficiente de variación de las longitudes: 0 significaría frases todas iguales. El `if len(largos) > 1` evita dividir por cero con textos de una sola frase.
- El bucle de umbrales recalcula la matriz tres veces. Ahí se ve el compromiso: bajar el umbral sube los falsos positivos (acusar humanos) y bajar la exhaustividad del otro lado; no hay un valor «correcto» sin decidir antes qué error duele más.
- `puntuados` guarda la clase junto a los rasgos y la puntuación para no recalcular; separar el cálculo de la decisión es lo que permite cambiar el umbral sin reejecutar el detector.
:::

El segundo bloque traduce sensibilidad y especificidad a la pregunta que importa en producción: **si
mi detector marca un texto, ¿qué probabilidad hay de que sea de IA?** La respuesta depende de la
prevalencia.

```python verificable
import numpy as np

sensibilidad = 0.80    # detecta el 80 % del texto de IA
especificidad = 0.95   # deja pasar el 95 % del texto humano
prevalencias = np.array([0.01, 0.05, 0.10, 0.25, 0.50, 1.00])

print("prevalencia  P(IA|marcado)  P(humano|no marcado)")
for p in prevalencias:
    vp = sensibilidad * p
    fp = (1 - especificidad) * (1 - p)
    ppv = vp / (vp + fp) if vp + fp else 0.0
    vn = especificidad * (1 - p)
    fn = (1 - sensibilidad) * p
    npv = vn / (vn + fn) if vn + fn else 0.0
    print(f"{p:10.0%}  {ppv:12.2f}  {npv:18.2f}")

# Lectura directa: de cada 1.000 textos revisados al 5 % de prevalencia, cuantos se marcan y cuantos son humanos.
p = 0.05
marcados = (sensibilidad * p + (1 - especificidad) * (1 - p)) * 1000
falsos = (1 - especificidad) * (1 - p) * 1000
print(f"\nal 5 % de prevalencia, de 1.000 textos se marcan {marcados:.0f} y {falsos:.0f} son humanos")
```

:::claves
- `PPV = VP / (VP + FP)` es la probabilidad de que un texto marcado sea de IA. Con `p = 0,05` sale `0,46`: más de la mitad de las marcas son humanos. El mismo detector con `p = 0,50` da `0,94`.
- La cuenta de «de 1.000 textos» es la misma fórmula multiplicada por el tamaño: `0,8 · 0,05 · 1.000 = 40` verdaderos positivos frente a `0,05 · 0,95 · 1.000 ≈ 47` falsos positivos. La conclusión práctica no es «el detector es malo», sino «no se usa solo para acusar».
- `npv` responde a la pregunta contraria: de los no marcados, cuántos son de verdad humanos. Con prevalencias bajas, es altísima; con prevalencia alta, baja. Las dos precisiones se mueven con `p`.
- Los dos números —sensibilidad y especificidad— son **propiedades del detector**; el valor predictivo es una propiedad del **uso**. Reportar solo los primeros es lo que hace que un detector parezca infalible en una diapositiva.
- Esta cuenta supone que el corpus y la producción tienen la misma prevalencia y la misma mezcla de estilos. Si tu tráfico cambia (más traducciones, otro idioma, otro modelo), la estimación se rompe y hay que volver a medir.
:::

## Errores típicos

- **Usarlo como prueba única.** Un detector devuelve una puntuación, no un veredicto. Acusar a una
  persona con eso es la versión tecnológica de condenar por intuición: el falso positivo tiene coste
  humano y el sistema no lo compensa.
- **Ignorar la prevalencia.** El «99 %» de precisión medido en un corpus equilibrado no se traslada a
  un aula donde el 3 % del texto es de IA. Sin prevalencia no se puede interpretar el número.
- **No reportar falsos positivos por separado.** Un F1 global puede ser alto y la tasa de acusación a
  humanos, inaceptable. Mide y declara las dos columnas de la matriz, y si puedes, estratifícalas
  por idioma, nivel educativo y condición de hablante no nativo.
- **Evaluar con textos del mismo modelo que se quiere detectar.** El corpus y el detector se
  contaminan: si entrenas con frases del modelo A, el modelo B pasa por humano. Cambia el generador
  y vuelve a medir ([[alucinaciones-y-limites|límites del modelo]]).
- **Confundir «no detectado» con «humano».** Un detector con poca sensibilidad deja pasar mucha IA;
  su silencio no limpia el texto. La ausencia de marca no es prueba de autoría humana.
- **Olvidar el adversarial.** Parafrasear, traducir o pedir un tono concreto degrada cualquier señal
  estadística; una marca de agua se borra con una reescritura razonable. La detección es una carrera,
  no un muro.
- **No versionar el detector ni el corpus.** El modelo cambia cada pocos meses; si no queda registrada
  la versión del detector, del corpus y del umbral, la comparación entre meses es ruido.

## Comprueba que lo sabes

:::quiz
p: Un detector tiene sensibilidad 0,80 y especificidad 0,95. En un conjunto donde solo el 5 % del texto es de IA, ¿qué significa una marca?
o: Que el detector acierta el 95 % de las veces, así que el texto es casi seguro de IA
o: Que el valor predictivo positivo es 0,46: más de la mitad de las marcas son falsos positivos; la marca ordena la revisión, no la sustituye
o: Que la especificidad es baja y el detector no sirve
a: 2
e: La precisión observada depende de la prevalencia. Con p = 0,05, PPV = 0,8·0,05 / (0,8·0,05 + 0,05·0,95) = 0,46. La especificidad 0,95 es buena; el problema es que hay muchos más humanos que máquinas, así que el 5 % de error humano produce más falsos positivos que verdaderos positivos.
:::

:::quiz
p: ¿Qué mide la ráfaga (burstiness) de un texto?
o: El número de palabras por frase que el modelo predice con más probabilidad
o: Lo irregulares que son las longitudes de frase respecto a su media; los humanos suelen ser más irregulares que un generador
o: La cantidad de veces que se repite la misma palabra
a: 2
e: Es el coeficiente de variación de la longitud de las frases. Un generador tiende a una longitud más constante; un humano mezcla frases cortas y largas. Es una señal útil pero no separa por sí sola: hay humanos uniformes y generadores que imitan esa irregularidad.
:::

:::quiz
p: ¿Por qué un detector no es una prueba de autoría?
o: Porque los detectores solo funcionan en inglés
o: Porque es un clasificador con falsos positivos y falsos negativos que cambia con el modelo, el corpus y el umbral; el veredicto exige una persona que revise el caso
o: Porque la ley prohíbe usar detectores automáticos en evaluaciones académicas
a: 2
e: La frontera entre humano y máquina no es limpia: traducciones, textos editados con IA y estilos uniformes se cruzan. Un detector prioriza la revisión y una marca no equivale a culpabilidad. Además, el corpus con el que se validó envejece. Ninguna ley los prohíbe en general: el motivo es estadístico, no legal.
:::

:::trampa
Un detector con «99 % de precisión» casi siempre se midió en un corpus con mitad de textos de IA y
mitad humanos. En el uso real la prevalencia suele ser mucho menor, y ahí el número se da la vuelta:
muchos más falsos positivos que verdaderos. Antes de usar un detector en una decisión que afecta a
personas, pide la prevalencia del caso, la matriz de confusión completa y el coste de cada error. Sin
esos tres datos, el porcentaje es publicidad.
:::
