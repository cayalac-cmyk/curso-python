# Histograma
# Histograma
import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

ruta_csv = Path(__file__).parent / "alturas_dia35.csv"
datos = pd.read_csv(ruta_csv)

# Limpia espacios y toma automáticamente la columna de alturas (la última o única numérica)
datos.columns = datos.columns.str.strip()
print("Columnas encontradas:", datos.columns.tolist())

columna_altura = datos.select_dtypes(include="number").columns[-1]

# Crea el histograma (bins=10 divide los datos en 10 barras/intervalos; edgecolor separa las barras)
plt.hist(datos[columna_altura], bins=8, color="skyblue", edgecolor="black")

plt.title("Distribución de alturas (Día 35)")
plt.xlabel("Altura (cm)")
plt.ylabel("Frecuencia (cantidad de plantas)")
plt.grid(axis="y", alpha=0.75)
plt.show()