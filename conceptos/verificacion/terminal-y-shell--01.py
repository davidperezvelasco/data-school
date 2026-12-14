import subprocess
import sys

# Toda orden termina con un código: 0 es éxito y otra cosa es fallo.
ok = subprocess.run([sys.executable, "-c", "pass"])
roto = subprocess.run([sys.executable, "-c", "raise SystemExit(3)"])
print("codigo de exito:", ok.returncode)      # -> codigo de exito: 0
print("codigo de fallo:", roto.returncode)    # -> codigo de fallo: 3

# El encadenado de la shell ("haz B solo si A sale bien") es un if sobre ese código.
if roto.returncode != 0:
    print("A fallo, B no se ejecuta")