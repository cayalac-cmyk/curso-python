import pandas as pd
from pathlib import Path

# 1. Leer el archivo con Path
ruta_csv = Path(__file__).parent / "riego.csv"
datos = pd.read_csv(ruta_csv)

# 2. Mostrar los tipos de dato originales
print("--- Tipos de dato originales ---")
print(datos.dtypes)

# 3. Convertir la columna humedad_pct a número (convirtiendo texto/vacíos a NaN)
datos["humedad_pct"] = pd.to_numeric(datos["humedad_pct"], errors="coerce")

# 4. Mostrar la tabla limpia
print()
print("--- Tabla con datos convertidos ---")
print(datos)

# 5. Contar faltantes y calcular promedio
faltantes = datos["humedad_pct"].isna().sum()
promedio = round(datos["humedad_pct"].mean(), 2)

print()
print("Faltantes en humedad_pct:", faltantes)
print("Humedad promedio:", promedio)

# 6. Mostrar cuántas filas quedan con dropna()
filas_limpias = datos.dropna()
print("Filas que quedan después de dropna():", len(filas_limpias))