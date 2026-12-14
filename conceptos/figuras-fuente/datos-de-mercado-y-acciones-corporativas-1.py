"""datos-de-mercado-y-acciones-corporativas-1.py — tres vistas de la misma serie: el precio
bruto con sus saltos mecánicos, el precio ajustado y la rentabilidad acumulada. La figura de
la página de datos de mercado y acciones corporativas."""

import numpy as np
from matplotlib.dates import DateFormatter

from comun import *

estilo()

# Serie semanal de un valor con tres acciones corporativas. Es la MISMA serie, los mismos eventos
# y el mismo ajuste que el primer bloque verificable de la página (datos-de-mercado-y-acciones-
# corporativas--01): split 1:2 el 16 de febrero, dividendo de 1,5 puntos el 22 de marzo y
# contrasplit 3:2 el 3 de mayo.
fechas = np.array(["2024-01-05", "2024-02-09", "2024-02-16", "2024-03-15", "2024-03-22",
                   "2024-04-26", "2024-05-03"], dtype="datetime64[D]")
bruto = np.array([100.0, 103.0, 75.0, 69.0, 74.0, 78.0, 117.0])

# (posición de la fecha ex, dividendo por acción, factor de precio del evento). El factor es un
# dato del evento y no del movimiento del día: un split 1:2 parte el precio (0,5) y un
# contrasplit 3:2 lo multiplica por 1,5. El dividendo no cambia el formato del precio.
eventos = {2: (0.0, 0.5), 4: (1.5, 1.0), 6: (0.0, 1.5)}

# DIVISOR: el índice ajustado es bruto / divisor, y el divisor se actualiza en cada evento para
# que el índice no salte por un cambio de formato del precio.
divisor = np.ones(len(bruto))
d = 1.0
for i in range(len(bruto)):
    if i in eventos:
        d *= eventos[i][1]
    divisor[i] = d

ajustado = bruto / divisor
# El índice de la figura es el mismo ajustado del bloque verificable: ya parte de 100 en enero,
# así que la última cifra ES la rentabilidad acumulada (156 = +56 %).
indice = ajustado
retornos = np.concatenate([[np.nan], np.diff(indice) / indice[:-1]])
solo_precio = bruto / bruto[0] * 100.0

pos = list(eventos)   # posiciones de las fechas ex: 2, 4 y 6

fig, ejes = plt.subplots(3, 1, figsize=(8.6, 9.6), sharex=True)

# --- 1. El precio bruto: dos escalones que no son rentabilidad ------------------
ejes[0].plot(fechas, bruto, color=ROJO, linewidth=1.6, marker="o", markersize=3)
for k, etiqueta, color in zip(pos, ["split 1:2", "dividendo de 1,5", "contrasplit 3:2"],
                              [NARANJA, MORADO, NARANJA]):
    ejes[0].axvline(fechas[k], color=color, linewidth=1.1, linestyle="--", alpha=0.85,
                    label=etiqueta)
ejes[0].set_ylabel("puntos por acción")
titulo(ejes[0], "El precio bruto salta cuando hay una acción corporativa",
       "cada salto es contabilidad, no rentabilidad: sin ajustar, la serie no sirve para medir")
rejilla(ejes[0])
numeros(ejes[0], "y")
# Un poco de aire abajo: la leyenda va en una esquina vacía y sin margen se sale del panel.
ejes[0].set_ylim(56, 128)
ejes[0].legend(loc="lower left", ncol=3)

# --- 2. El precio ajustado: la misma serie, ya comparable ----------------------
ejes[1].plot(fechas, indice, color=AZUL, linewidth=1.8, marker="o", markersize=3)
for k, color in zip(pos, [NARANJA, MORADO, NARANJA]):
    ejes[1].axvline(fechas[k], color=color, linewidth=1.1, linestyle="--", alpha=0.85)
ejes[1].set_ylabel("índice ajustado (100 = enero)")
titulo(ejes[1], "Ajustado, los saltos mecánicos desaparecen",
       "el 16 de febrero la serie sube de verdad y el contrasplit de mayo no mueve nada")
# Cada fecha ex lleva el movimiento de ese día sobre la serie ajustada, en porcentaje.
etiquetas = [
    f"split 1:2: {retornos[pos[0]] * 100:+.2f} % ese día".replace(".", ","),
    f"dividendo de 1,5: {retornos[pos[1]] * 100:+.2f} % ese día".replace(".", ","),
    f"contrasplit 3:2: {retornos[pos[2]] * 100:+.2f} % ese día".replace(".", ","),
]
for texto, color in zip(etiquetas, [NARANJA, MORADO, NARANJA]):
    ejes[1].plot([], [], color=color, linewidth=1.1, linestyle="--", label=texto)
rejilla(ejes[1])
numeros(ejes[1], "y")
# El techo se sube para que la leyenda quepa ARRIBA sin tocar la curva.
ejes[1].set_ylim(88, 196)
ejes[1].legend(loc="upper left", fontsize=8)

# --- 3. Lo que se gana o se pierde de verdad -----------------------------------
ejes[2].plot(fechas, indice, color=VERDE, linewidth=1.8, marker="o", markersize=3,
             label="quitando los saltos mecánicos (ajustado)")
ejes[2].plot(fechas, solo_precio, color=REJILLA, linewidth=1.6, linestyle="--",
             label="solo el precio, tal como cotiza")
ejes[2].axhline(100, color=TEXTO, linewidth=0.8)
ejes[2].set_ylabel("nivel del índice")
ejes[2].xaxis.set_major_formatter(DateFormatter("%d-%b"))
titulo(ejes[2], "Sin ajustar, la cuenta sale 39 puntos corta",
       "de 100 a 156 con el ajuste y de 100 a 117 solo con el precio: la diferencia es mecánica")
ejes[2].set_ylim(56, 200)
ejes[2].legend(loc="upper left")
rejilla(ejes[2])
numeros(ejes[2], "y")

guardar(fig, "datos-de-mercado-acciones-bruto-ajustado-acumulada")

# Los números que cita la página, calculados aquí y no escritos a mano.
print("fecha        bruto   divisor  ajustado   salto bruto  salto ajustado")
for i, f in enumerate(fechas):
    r_bruto = "" if i == 0 else f"{bruto[i] / bruto[i - 1] - 1:+.4f}"
    r_aj = "" if i == 0 else f"{retornos[i]:+.4f}"
    print(f"{str(f)}  {bruto[i]:6.1f}  {divisor[i]:7.4f}  {indice[i]:8.3f}   {r_bruto:>8s}      {r_aj:>8s}")
print()
print("índice final             ", f"{indice[-1]:.4f}")
print("solo el precio final     ", f"{solo_precio[-1]:.4f}")
print("total ajustado           ", f"{indice[-1] / indice[0] - 1:+.4f}")
print("total solo el precio     ", f"{bruto[-1] / bruto[0] - 1:+.4f}")
print("diferencia en puntos     ", f"{indice[-1] - solo_precio[-1]:.4f}")
print("salto bruto en el split  ", f"{bruto[pos[0]] / bruto[pos[0] - 1] - 1:+.4f}",
      " ajustado", f"{retornos[pos[0]]:+.4f}")
print("salto bruto en el dividendo", f"{bruto[pos[1]] / bruto[pos[1] - 1] - 1:+.4f}",
      " ajustado", f"{retornos[pos[1]]:+.4f}",
      " con el dividendo cobrado", f"{(bruto[pos[1]] + 1.5) / bruto[pos[1] - 1] - 1:+.4f}")
print("salto bruto en el contrasplit", f"{bruto[pos[2]] / bruto[pos[2] - 1] - 1:+.4f}",
      " ajustado", f"{retornos[pos[2]]:+.4f}")
