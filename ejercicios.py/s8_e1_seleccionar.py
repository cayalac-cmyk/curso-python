# Seleccionar columnas 

import pandas as pd
from pathlib import Path

ruta_csv = Path(__file__).parent / "crecimiento_lotes.csv"
datos = pd.read_csv(ruta_csv)

print(datos[ "altura_cm"].head(3))  # Selecciona la columna "altura_cm" y muestra las primeras 3 filas

print(datos[[ "dia" , "altura_cm" ]].head(3))  # Selecciona las columnas "dia" y "altura_cm" y muestra las primeras 3 filas

print(datos[[ "lote" , "dia" ]].head(3))  # Selecciona las columnas "lote" y "dia" y muestra las primeras 3 filas