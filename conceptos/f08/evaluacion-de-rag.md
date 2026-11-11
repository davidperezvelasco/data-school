---
id: evaluacion-de-rag
titulo: Evaluación de RAG
fase: 8
nivel: avanzado
rutas: [ds]
prerequisitos: [rag-arquitectura, evaluacion-de-llms, reranking, metricas-de-ranking]
tags: [rag, evaluacion, retrieval, metricas, fidelidad]
resumen: Medir un RAG son dos evaluaciones: si el recuperador trae el fragmento correcto (precision@k, recall@k, MRR) y si el generador se apoya de verdad en lo recuperado. Un número alto en una no arregla la otra.
fuentes: ["Es et al. (2023), 'RAGAS: Automated Evaluation of Retrieval Augmented Generation'", "Manning, Raghavan y Schütze (2008), 'Introduction to Information Retrieval', capítulo 8", "Gao et al. (2023), 'Retrieval-Augmented Generation for Large Language Models: A Survey'"]
---

## En una frase

Evaluar un RAG son **dos evaluaciones distintas** —si el recuperador trae el fragmento que responde y
si el generador se queda dentro de lo que trajo— y un número bueno en una de ellas no arregla la otra.

## La idea

Un sistema de RAG son dos sistemas encadenados: un **recuperador** y un **generador**. Si solo mides
la respuesta final, un cero te dice que algo va mal pero no si el fallo está en la búsqueda o en la
redacción. Y no se arreglan igual: una búsqueda mala se corrige con troceado, índice o reordenación;
una generación mala, con el prompt y la instrucción de citar.

La evaluación empieza por un **conjunto de preguntas propio**. Cada caso lleva cuatro piezas:

- la **pregunta**, escrita como la haría un usuario real;
- los **fragmentos relevantes**: qué documentos del corpus responden, según una persona que sepa del
  dominio (no según lo que devolvió el sistema);
- la **respuesta esperada**, si la hay, o al menos los hechos que deben aparecer;
- el **tipo de caso**: respondible, no respondible (el corpus no lo cubre) o ambiguo.

Con 40–200 casos propios se empieza; con los fallos reales que aparezcan en producción, se crece. Es
el mismo bucle de [[evaluacion-de-llms|evaluación de LLMs]]: un fallo que no se convierte en caso
vuelve a ocurrir.

**El primer tramo: la recuperación.** Se mide con el ranking de fragmentos que devuelve el
recuperador antes de generar. Tres métricas cubren casi todo:

- `precision@k` — de los `k` fragmentos que mandas al modelo, qué proporción es relevante. Mide el
  **ruido** que pagas.
- `recall@k` — de todos los fragmentos relevantes que existen, qué proporción entra en el top-`k`.
  Mide el **techo**: lo que no se recupera, el generador no lo puede usar.
- `MRR` (*mean reciprocal rank*) — la inversa de la posición del primer fragmento relevante, promediada
  sobre las preguntas. Mide qué tan arriba aparece lo bueno: un 1,0 significa que siempre está el
  primero; un 0,5, que de media está el segundo.

**El segundo tramo: la generación.** Aquí «correcto» no basta: una respuesta puede ser cierta por
casualidad y no estar apoyada en el contexto, y eso también es un fallo del RAG. Se miden dos cosas
separadas:

- **fidelidad** (*faithfulness*, o *groundedness*) — proporción de afirmaciones de la respuesta que se
  sostienen en los fragmentos recuperados. Se cuenta **afirmación a afirmación**: una respuesta con
  tres frases y una inventada tiene fidelidad 2/3 aunque el resto sea correcto.
- **respuesta correcta** — proporción de casos en los que la respuesta coincide con la esperada (o
  contiene los hechos exigidos). Es la métrica de negocio; la anterior es la de confianza.

Y una tercera que se olvida: **tasa de abstención correcta**. En los casos no respondibles, el sistema
debe decir que no lo sabe; si contesta, está alucinando con el formato del sistema
([[alucinaciones-y-limites|alucinaciones]]).

**Los límites de la medición.** La fidelidad no se calcula sola: hace falta descomponer la respuesta
en afirmaciones y comprobar cada una contra los fragmentos. Eso se hace a mano en una muestra pequeña
o con un juez automático **validado** contra esa muestra. Un juez sin validar mide lo que el juez
prefiere, no lo que el sistema acierta. Y el conjunto de prueba no puede ser público: si las preguntas
estuvieron en el entrenamiento de algún modelo, mides memoria, no capacidad.

Por último, la lección que ordena todo: **el techo del sistema es el `recall`**. Si el fragmento
bueno no está entre los recuperados, ningún prompt lo salva; el producto de eslabones de
[[rag-arquitectura|la arquitectura RAG]] se aplica también a la evaluación. Primero se arregla la
recuperación; después se toca la generación.

## Definición formal

Para cada pregunta `i` de un conjunto de `N` casos, sea `R_i` el conjunto de fragmentos relevantes,
`T_i(k)` los `k` primeros que devuelve el recuperador y `pos_i` la posición del primer fragmento
relevante:

:::formula
P@k = |T_i(k) ∩ R_i| / k        R@k = |T_i(k) ∩ R_i| / |R_i|
:::

:::formula
MRR = (1/N) · Σᵢ 1/pos_i        (0 si no aparece ninguno)
:::

:::parametros
| Símbolo | Qué es | Unidades | Si sube… |
| --- | --- | --- | --- |
| `k` | Cuántos fragmentos se mandan al modelo (o se evalúan) | fragmentos | Sube el `recall` y baja la `precision@k`: pagas más contexto y más ruido |
| `R_i` | Fragmentos que responden de verdad a la pregunta `i` | conjunto de ids | Lo fija una persona con el corpus delante, no el sistema |
| `T_i(k)` | Los `k` primeros del ranking del recuperador | lista ordenada | El orden importa para `MRR`; para `P@k` y `R@k`, solo el conjunto |
| `P@k` | Precisión en el top-`k` | entre 0 y 1 | Alta significa poco ruido enviado al modelo |
| `R@k` | Exhaustividad en el top-`k` | entre 0 y 1 | Es el techo: lo que no entra aquí no lo puede citar el generador |
| `MRR` | Media de la inversa de la posición del primer acierto | entre 0 y 1 | Alta significa que el fragmento bueno está arriba, que es lo que abarata el contexto |
| **Fidelidad** | Afirmaciones sostenidas / afirmaciones totales de la respuesta | entre 0 y 1 | Alta no implica respuesta correcta: un texto puede citar bien un fragmento irrelevante |
:::

Para la generación, con `A_i` las afirmaciones de la respuesta y `S_i` las que se sostienen en los
fragmentos citados:

:::formula
fidelidad = Σᵢ |S_i| / Σᵢ |A_i|        acierto = (1/N) · Σᵢ 1[respuesta_i correcta]
:::

- `Σ|S| / Σ|A|` agrega **afirmaciones**, no preguntas: una respuesta larga con una invención pesa lo
  mismo que una corta con una invención, que es lo correcto si el usuario lee las dos.
- La corrección se mide contra la respuesta esperada o contra los hechos exigidos; si la referencia
  admite varias formas («30 días», «un mes»), la comparación exacta de texto es la métrica equivocada.

## Ejemplo

Cuatro preguntas sobre un corpus de juguete de 10 documentos, con `k = 3`:

| Pregunta | P@3 | R@3 | MRR |
| --- | ---: | ---: | ---: |
| plazo de devolución | 0,33 | 0,50 | 0,50 |
| qué cubre la garantía | 0,67 | 0,67 | 1,00 |
| cómo sigo mi pedido | 0,00 | 0,00 | 0,00 |
| formas de pago | 0,67 | 1,00 | 1,00 |
| **Macro** | **0,417** | **0,542** | **0,625** |

Las cifras cuentan historias distintas: el `MRR` de 0,625 dice que en tres de cuatro preguntas el
primer acierto está en la primera o segunda posición; el `recall` de 0,542 dice que **casi la mitad
de los fragmentos relevantes se quedan fuera** del contexto. La recuperación no está lista, por muy
bien que responda el modelo con lo que le llega. El `hit@3` es 0,75: tres de cuatro preguntas tienen
al menos un acierto en el top-3, y aun así la cuarta no puede responderse.

Dos sistemas sobre las mismas cuatro preguntas, con la fidelidad anotada afirmación a afirmación:

| Sistema | Fidelidad | Respuestas correctas |
| --- | ---: | ---: |
| A | 0,80 (8/10 afirmaciones) | 0,50 |
| B | 0,73 (8/11 afirmaciones) | 1,00 |

`A` se apoya mejor en las fuentes pero se equivoca la mitad de las veces; `B` acierta siempre pero
inventa una afirmación de cada once. **Ninguno gana en las dos**: elige cuál castigas según lo que
cueste cada error, y no promedies las dos métricas en un número único que oculte la decisión.

## Código

El juguete completo: 10 documentos, 4 preguntas con sus fragmentos relevantes y el ranking del
recuperador. Calcula las tres métricas de recuperación y las resume.

```python verificable
# Juguete de evaluacion de un RAG: 10 documentos y 4 preguntas con su fragmento correcto.
documentos = {
    "d01": "devoluciones: plazo de 30 dias naturales",
    "d02": "envios: entrega en 24-48 horas",
    "d03": "devoluciones: producto defectuoso",
    "d04": "garantia: dos anos en aparatos electricos",
    "d05": "devoluciones: gastos de envio a cargo del cliente",
    "d06": "pagos: tarjeta, transferencia y contrarreembolso",
    "d07": "envios: seguimiento del pedido",
    "d08": "garantia: que no cubre la garantia",
    "d09": "pagos: factura y datos fiscales",
    "d10": "garantia: tramitacion de una reparacion",
}

casos = [
    # (pregunta, documentos relevantes, ranking que devuelve el recuperador)
    ("cuanto dura el plazo de devolucion", {"d01", "d05"}, ["d03", "d01", "d07", "d09"]),
    ("que cubre la garantia", {"d04", "d08", "d10"}, ["d10", "d06", "d04", "d02"]),
    ("como sigo mi pedido", {"d07"}, ["d02", "d04", "d06"]),
    ("que formas de pago hay", {"d06", "d09"}, ["d09", "d01", "d06", "d03"]),
]

K = 3

def precision_at_k(relevantes, ranking, k):
    return sum(1 for d in ranking[:k] if d in relevantes) / k

def recall_at_k(relevantes, ranking, k):
    return sum(1 for d in ranking[:k] if d in relevantes) / len(relevantes)

def reciprocal_rank(relevantes, ranking):
    for posicion, documento in enumerate(ranking, start=1):
        if documento in relevantes:
            return 1 / posicion
    return 0.0

print(f"documentos: {len(documentos)} · preguntas: {len(casos)} · k={K}\n")
for pregunta, relevantes, ranking in casos:
    p = precision_at_k(relevantes, ranking, K)
    r = recall_at_k(relevantes, ranking, K)
    m = reciprocal_rank(relevantes, ranking)
    print(f"{pregunta[:32]:32s} P@3 {p:.2f}  R@3 {r:.2f}  MRR {m:.2f}")

n = len(casos)
print()
print("macro P@3:", round(sum(precision_at_k(r, q, K) for _, r, q in casos) / n, 3))
print("macro R@3:", round(sum(recall_at_k(r, q, K) for _, r, q in casos) / n, 3))
print("macro MRR:", round(sum(reciprocal_rank(r, q) for _, r, q in casos) / n, 3))
aciertos = sum(1 for _, r, q in casos if any(d in r for d in q[:K]))
print("hit@3    :", round(aciertos / n, 3), f"({aciertos} de {n} preguntas)")
```

:::claves
- `ranking[:k]` es una **lista ordenada** y `R_i` es un **conjunto**: la intersección se hace con `in`, no con un `and` de listas. Confundir ambos tipos da resultados que parecen métricas y no lo son.
- `precision_at_k` divide entre `k`, no entre lo que devolvió el recuperador. Si a una pregunta le llegan 2 fragmentos para un `k = 3`, la precisión se calcula sobre 3: el hueco cuenta como no relevante.
- `recall_at_k` divide entre `len(relevantes)`, que es lo que existe, no lo que el sistema encontró. Por eso el `recall` no puede subir recuperando más de lo que hay, y por eso es el techo del sistema.
- `enumerate(ranking, start=1)` da la posición **empezando en 1**, que es la que usa la definición de `MRR`. Con `start=0` el primer puesto valdría 1/0 y el código reventaría.
- El `for` de resumen recorre `casos` con nombres distintos (`r`, `q`) para no chocar con las variables del bucle anterior: la métrica se recalcula, no se guarda. En un conjunto grande se guardaría una lista de resultados y se resumiría después.
- `hit@3` no es una media de las otras: cuenta **preguntas con al menos un acierto**, no fragmentos. Una pregunta puede tener `hit = 1` y `P@3 = 0,33` a la vez.
:::

El segundo bloque evalúa la generación con dos sistemas: fidelidad afirmación a afirmación y
respuestas correctas, sin mezclar las dos en un número único.

```python verificable
# Dos sistemas que responden a las mismas 4 preguntas.
# La fidelidad se anota afirmacion a afirmacion: cuantas frases de la respuesta se sostienen en los
# fragmentos recuperados. La correccion es una etiqueta humana por pregunta.
sistemas = {
    "A": [(3, 3, True), (1, 2, True), (2, 3, False), (2, 2, False)],
    "B": [(3, 4, True), (2, 2, True), (2, 3, True), (1, 2, True)],
}

for nombre, casos in sistemas.items():
    sostenidas = sum(s for s, _, _ in casos)
    afirmaciones = sum(t for _, t, _ in casos)
    fidelidad = sostenidas / afirmaciones
    correctas = sum(1 for _, _, ok in casos if ok) / len(casos)
    print(f"sistema {nombre}: fidelidad {fidelidad:.2f} ({sostenidas}/{afirmaciones}) · respuestas correctas {correctas:.2f}")

print()
print("A gana en fidelidad; B gana en respuestas correctas: ninguno gana en las dos.")
```

:::claves
- La fidelidad agrega **afirmaciones** (`sum(sostenidas) / sum(afirmaciones)`), no promedia la fidelidad de cada pregunta. Si promediaras por pregunta, una respuesta con 10 afirmaciones pesaría lo mismo que una con 2, y la métrica dependería de lo hablador que sea el sistema.
- `(3, 3, True)` es una tupla `(sostenidas, total, correcta)`; el `for` la desempaqueta en tres nombres. Añadir un cuarto dato (por ejemplo, si la cita existe) obliga a tocar las tres partes, y eso es bueno: la estructura queda a la vista.
- `sum(1 for _, _, ok in casos if ok)` cuenta los `True` porque un booleano vale 1 en una suma. Es exactitud, no fidelidad: dos respuestas correctas de cuatro dan 0,50 aunque las dos se apoyen perfectamente en el contexto.
- El `print` final es la conclusión del bloque: los dos sistemas empatan en sostenidas (8) pero no en afirmaciones (10 frente a 11). Sin ese detalle, la diferencia de 0,80 frente a 0,73 parece ruido y no lo es.
- La corrección se anota a mano, no se calcula con una comparación de texto. Comparar `"30 días"` con `"un mes"` a nivel de carácter daría 0 aunque la respuesta sea correcta: la etiqueta tiene que venir de una persona o de un juez validado.
:::

## Errores típicos

- **Evaluar solo la respuesta final.** El número global no dice dónde está el fallo. Si la
  recuperación no trae el fragmento, cambiar el prompt no arregla nada: mide `R@k` antes de tocar la
  generación.
- **Usar un conjunto público como si fuera propio.** Si las preguntas estuvieron en el entrenamiento
  de algún modelo, la evaluación mide memoria. Conjunto propio, escrito para tu corpus y revisado.
- **Mezclar las dos evaluaciones en un solo número.** Un `score` que promedia recuperación y
  generación no te deja decidir qué arreglar; y esconde que una parte del sistema es peor que la otra.
- **Subir `k` para subir el `recall` y llamarlo mejora.** Recuperar 50 fragmentos sube el `recall`
  (y el coste) pero baja la `precision@k` y entierra la información buena en el medio del contexto
  ([[ventanas-de-contexto|ventana de contexto]]). Recuperar mucho, reordenar
  ([[reranking|reordenación]]) y enviar poco.
- **Anotar la fidelidad «a ojo de respuesta completa».** Sin descomponer en afirmaciones, una
  respuesta con dos frases buenas y una inventada pasa por fiel si suena convincente. Marca cada
  afirmación como sostenida o no; el juez automático entra después de validarse contra esa anotación.
- **No incluir casos sin respuesta.** Si todas las preguntas del conjunto se pueden responder, no
  estás midiendo la abstención, que es donde aparecen las alucinaciones más caras
  ([[alucinaciones-y-limites|alucinaciones]]).
- **Evaluar con el mismo conjunto con el que ajustas.** Probar veinte prompts contra el mismo
  conjunto y quedarte con el mejor infla el resultado igual que en cualquier búsqueda de
  hiperparámetros: reserva una parte que no toques hasta la decisión final.

## Comprueba que lo sabes

:::quiz
p: Un RAG tiene recall@5 de 0,95 pero solo responde bien el 55 % de las preguntas. ¿Dónde puede estar el problema?
o: En el recuperador, que no trae los fragmentos
o: En la generación: el fragmento está, pero el modelo no lo usa, cita mal o se apoya en lo que no recuperó. Hay que medir la fidelidad y la corrección por separado
o: En las métricas, porque recall@5 y acierto no se pueden medir juntos
a: 2
e: Si el fragmento relevante entra en el top-5 en el 95 % de las consultas, el techo del sistema es alto: el fallo está después de recuperar. Mide fidelidad (¿se apoya en lo recuperado?) y acierto (¿responde lo esperado?) y revisa el prompt, el orden de los fragmentos y la abstención.
:::

:::quiz
p: ¿Qué mide de verdad el MRR?
o: Cuántos fragmentos relevantes entran en el top-k
o: La inversa de la posición del primer fragmento relevante, promediada sobre las preguntas
o: La proporción de fragmentos enviados al modelo que son relevantes
a: 2
e: El MRR premia que el primer acierto esté arriba: 1,0 si siempre es el primero, 0,5 si de media es el segundo. No dice cuántos relevantes hay ni cuántos se recuperan; para eso están recall@k y precision@k.
:::

:::quiz
p: El sistema A tiene fidelidad 0,80 y acierto 0,50; el B, fidelidad 0,73 y acierto 1,00. ¿Qué conclusión es la correcta?
o: A es mejor porque tiene más fidelidad, que es lo propio de un RAG
o: No existe un único ganador: A se apoya mejor en las fuentes y B responde mejor; la decisión depende de qué cueste cada tipo de error
o: Hay que promediar las dos métricas para decidir sin ambigüedad
a: 2
e: Las dos métricas miden fallos distintos: inventar cosas que no están en el contexto (mala fidelidad) o no responder lo que se pregunta (mal acierto). Elegir exige saber si el uso es de consulta inventariable o de atención al cliente, y con qué coste. Promediar en silencio es esconder esa decisión.
:::

:::aviso
Un RAG sin casos sin respuesta en el conjunto de prueba está ciego: todas las preguntas se pueden
contestar, así que la métrica no ve las invenciones. Añade preguntas cuya respuesta **no esté** en el
corpus y exige que el sistema se abstenga; ahí es donde se mide la confianza que puedes vender.
:::
