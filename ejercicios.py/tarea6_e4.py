import pandas as pd
from pathlib import Path

# 1. Leer el archivo huevos_semanales.csv desde la misma carpeta
ruta_csv = Path(__file__).parent / "huevos_semanales.csv"
datos = pd.read_csv(ruta_csv)

# 2. Mostrar primeras filas, ficha técnica y resumen estadístico
print("--- Primeras filas ---")
print(datos.head())

print("\n--- Ficha técnica ---")
datos.info()

print("\n--- Resumen estadístico ---")
print(datos.describe())

# 3. Elegir la columna 'huevos_recogidos' y calcular promedio, máximo y mínimo
huevos = datos["huevos_recogidos"]

print("\n--- Análisis de huevos recogidos ---")
print("Promedio semanal:", round(huevos.mean(), 2))
print("Máximo recogido:", huevos.max())
print("Mínimo recogido:", huevos.min())

# 4. Tres descubrimientos sobre los datos:
# - La producción promedio fue de 152.5 huevos por semana, con una variación de 33 huevos entre la peor y la mejor semana.
# - El valor mínimo (131 huevos en la semana 4) coincide con la única semana en que bajó a 23 el número de gallinas activas.
# - Al incorporar una gallina adicional en la semana 5 (25 activas), la producción alcanzó su pico máximo de 164 huevos en la semana 6.