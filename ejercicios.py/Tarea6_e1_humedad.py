import pandas as pd
from pathlib import Path

# 1. Leer el archivo humedad_suelo.csv desde la misma carpeta
ruta_csv = Path(__file__).parent / "humedad_suelo.csv"
datos = pd.read_csv(ruta_csv)

# 2. Mostrar las 3 primeras filas, la ficha técnica (info) y el resumen estadístico (describe)
print("--- Primeras 3 filas ---")
print(datos.head(3))

print("\n--- Ficha técnica ---")
datos.info()

print("\n--- Resumen estadístico ---")
print(datos.describe())

# 3. Calcular promedio, mínima y máxima de la humedad
humedad = datos["humedad_pct"]
promedio = humedad.mean()
minima = humedad.min()
maxima = humedad.max()

print("\n--- Resultados de humedad ---")
print("Humedad promedio (%):", round(promedio, 2))
print("Humedad mínima (%):", minima)
print("Humedad máxima (%):", maxima)

# 4. Evaluar si la humedad mínima es menor que 28
if minima < 28:
    print("Revisar riego")
else:
    print("Humedad adecuada")