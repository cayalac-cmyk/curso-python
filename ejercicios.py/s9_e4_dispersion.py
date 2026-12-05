# Dispersion
import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

ruta_csv = Path(__file__).parent / "fertilizante.csv"
datos = pd.read_csv(ruta_csv)

# Limpia posibles espacios ocultos en los nombres de las columnas
datos.columns = datos.columns.str.strip()
print("Columnas encontradas:", datos.columns.tolist())

# Toma automáticamente la primera columna para X y la segunda para Y
col_x = datos.columns[0]
col_y = datos.columns[1]

plt.scatter(datos[col_x], datos[col_y])

plt.title("Relación entre fertilizante y rendimiento")
plt.xlabel("Dosis de fertilizante (kg/ha)")
plt.ylabel("Rendimiento")
plt.grid(True)
plt.show()