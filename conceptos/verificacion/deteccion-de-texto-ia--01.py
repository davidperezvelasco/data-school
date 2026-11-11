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