import pandas as pd
import matplotlib.pyplot as plt
import numpy as np
from pathlib import Path

# 1. Cargar datos (si tu archivo se llama 'pesos_mazorca.csv', cambia el nombre abajo)
ruta_csv = Path(__file__).parent / "pesos_mazorca.csv"
datos = pd.read_csv(ruta_csv)

peso=datos["peso_g"]

q1, q3 = np.percentile(peso, [25, 75])
iqr = q3 - q1

bajo = q1 - 1.5 * iqr
alto = q3 + 1.5 * iqr


fuera=(peso < bajo) | (peso > alto )
print(datos[fuera])
plt.boxplot(datos["peso_g"], vert=False, patch_artist=True, boxprops=dict(facecolor="#56B4E9"))
plt.title(" pesos de 30 mazorca")
plt.xlabel("Peso (g)")
plt.show()