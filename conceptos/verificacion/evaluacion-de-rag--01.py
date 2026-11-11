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