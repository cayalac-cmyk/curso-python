import pandas as pd
from pathlib import Path

# 1. Encabezado y datos de entrada
print("=== ANÁLISIS EXPLORATORIO DE DATOS AGROPECUARIOS ===")
archivo = input("Nombre del archivo CSV: ")
columna = input("Nombre de la columna a analizar: ")

# 2. Leer el archivo (usando Path(__file__).parent para evitar errores de ruta en VS Code)
ruta_csv = Path(__file__).parent / archivo
datos = pd.read_csv(ruta_csv)

# 3. Conocer la tabla
print()
print("--- Primeras filas ---")
print(datos.head())

print()
print("--- Estructura de la tabla ---")
datos.info()

print()
print("--- Resumen estadístico ---")
print(datos.describe())

# 4. Resumir la columna
valores = datos[columna]

print()
print(f"--- Columna analizada: {columna} ---")
print("Promedio:", round(valores.mean(), 2))
print("Mínimo:", valores.min())
print("Máximo:", valores.max())