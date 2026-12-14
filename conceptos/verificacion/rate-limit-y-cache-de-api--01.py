class TokenBucket:
    """Cubeta de fichas: capacidad máxima y fichas que se reponen por segundo."""

    def __init__(self, capacidad, fichas_por_segundo):
        self.capacidad = capacidad
        self.recarga = fichas_por_segundo
        self.fichas = float(capacidad)
        self.ultimo = 0.0

    def pedir(self, llegada):
        # El cliente no manda antes de terminar la espera anterior: la petición empieza en
        # max(llegada, último) y desde ahí se recargan las fichas que falten.
        ahora = max(llegada, self.ultimo)
        self.fichas = min(self.capacidad, self.fichas + (ahora - self.ultimo) * self.recarga)
        self.ultimo = ahora
        if self.fichas >= 1:
            self.fichas -= 1
            return ahora, 0.0
        espera = (1 - self.fichas) / self.recarga
        self.fichas = 0.0
        self.ultimo = ahora + espera
        return self.ultimo, espera


bucket = TokenBucket(capacidad=5, fichas_por_segundo=2)
llegadas = [0.0, 0.1, 0.2, 0.3, 0.4, 0.5, 0.6, 1.0, 1.5, 2.0, 2.5, 3.0]
evitadas = 0
total_espera = 0.0
print("llegada  inicio  espera")
for t in llegadas:
    inicio, espera = bucket.pedir(t)
    if espera == 0:
        evitadas += 1
    total_espera += espera
    print(f"{t:7.1f}  {inicio:6.1f}  {espera:6.2f}")

print()
print(f"peticiones: {len(llegadas)} - sin espera: {evitadas} - con espera: {len(llegadas) - evitadas}")
print(f"espera total: {total_espera:.2f} s - espera media por peticion: {total_espera / len(llegadas):.2f} s")