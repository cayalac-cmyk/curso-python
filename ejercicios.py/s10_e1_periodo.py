import pandas as pd
import matplotlib.pyplot as plt
import numpy as np
from pathlib import Path

# El archivo está en la misma carpeta que este script (ejercicios.py)
ruta_csv = Path(__file__).parent / "crecimiento_lotes.csv"
datos = pd.read_csv(ruta_csv)

lote_a = datos[datos["lote"] == "A"].copy()
lote_a["crecimiento"] = lote_a["altura_cm"].diff()
lote_a["Tasa de crecimiento"] = lote_a["crecimiento"] / lote_a["tiempo_dias"].diff()

indice_max = lote_a["Tasa de crecimiento"].idxmax()
fila = lote_a.loc[indice_max]

print("Día con la tasa de crecimiento máxima del lote A:", fila["tiempo_dias"])
print("\nTabla completa del lote A:")
print(lote_a)
print("\nFila con la tasa de crecimiento máxima:")
print(fila)