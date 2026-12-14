import pandas as pd

# Un ejemplo mínimo también lleva escrito lo que esperabas. Sin esa línea, quien
# ayuda no sabe si el fallo está en el código o en tu expectativa.
minimo = pd.Series(["10,50", "20,00"])
esperado = pd.Series([10.5, 20.0])
obtenido = pd.to_numeric(minimo, errors="coerce")

print(f"esperaba {esperado.tolist()}")            # -> [10.5, 20.0]
print(f"obtuve   {obtenido.tolist()}")            # -> [nan, nan]
print(f"coincide {obtenido.equals(esperado)}")    # -> False