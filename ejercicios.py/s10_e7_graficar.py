import pandas as pd
import matplotlib.pyplot as plt
import numpy as np
from pathlib import Path


ruta_csv = Path(__file__).parent / "pesos_mazorca.csv"
datos = pd.read_csv(ruta_csv)

plt.boxplot(datos["peso_g"], vert=False, patch_artist=True, boxprops=dict(facecolor="#56B4E9"))
plt.title(" pesos de 30 mazorca")
plt.xlabel("Peso (g)")
plt.show()