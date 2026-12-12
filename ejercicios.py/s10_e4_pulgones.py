import pandas as pd
import matplotlib.pyplot as plt
import numpy as np
from pathlib import Path


ruta_csv = Path(__file__).parent / "plaga_afidos.csv"
datos = pd.read_csv(ruta_csv)
print(datos)
datos["cambio"] = datos["conteo"].diff()
datos["cambio_pct"] = datos["conteo"].pct_change() * 100
print(datos.round(0))


plt.plot(datos["semana"], datos["conteo"], marker="o", color="#E69F00", linewidth=2.5, label="Conteo de pulgones")
plt.title("Conteo de pulgones por semana")
plt.xlabel("Semana")
plt.ylabel("Conteo de pulgones")
plt.grid(True)
plt.show()