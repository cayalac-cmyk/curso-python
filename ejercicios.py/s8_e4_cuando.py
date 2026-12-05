# cuando un numero llega como texto, se debe convertir a numero para poder operar con el

import pandas as pd
from pathlib import Path    
ruta_csv = Path(__file__).parent / "conteo_campo.csv"
datos = pd.read_csv(ruta_csv)

print(datos.dtypes)  # Muestra los tipos de datos de cada columna

datos["conteo"] = pd.to_numeric(datos["conteo"], errors='coerce')  # Convierte la columna "conteo" a numérico, reemplazando errores con NaN
print()
print(datos)

print(datos.dtypes)

  # Muestra los tipos de datos después de la conversión

print()
print("datoos faltantes en la columna conteo:", datos["conteo"].isna().sum())  # Cuenta los valores faltantes en la columna "conteo"    
print("Conteo promedio:", round(datos["conteo"].mean(), 2))  # Calcula y muestra el promedio de la columna "conteo" 
