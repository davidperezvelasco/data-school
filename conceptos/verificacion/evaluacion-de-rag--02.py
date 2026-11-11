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