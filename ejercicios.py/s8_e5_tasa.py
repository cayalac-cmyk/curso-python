# Tasa de crecimiento 
import copy

import pandas as pd
from pathlib import Path    

ruta_csv = Path(__file__).parent / "crecimiento_lotes.csv"
datos = pd.read_csv(ruta_csv)

lote_a= datos[datos["lote"] == "A"].copy()  # Filtra las filas donde el lote es "A"
print(lote_a)  # Muestra las primeras 3 filas que cumplen con la condición

lote_a["crecimiento"] = lote_a["altura_cm"].diff() 
lote_a["tasa de crecimiento"] = lote_a["crecimiento"] / lote_a["dia"].diff()   # Calcula la tasa de crecimiento como el cambio porcentual de la altura  
print()
print(lote_a) 
# Calcula la tasa de crecimiento como el cambio porcentual de la altura

tasa_max = lote_a["tasa de crecimiento"].max()  # Encuentra la tasa de crecimiento máxima
print() 
print("Tasa promedio(cm/dia):", round(lote_a["tasa de crecimiento"].mean(), 2))  # Muestra la tasa de crecimiento máxima redondeada a 2 decimales
print("Tasa máxima(cm/dia):", round(tasa_max, 2))  # Muestra la tasa de crecimiento promedio redondeada a 2 decimales
print("fila con tasa máxima:", lote_a[lote_a["tasa de crecimiento"] == tasa_max])  # Muestra la fila con la tasa de crecimiento máxima

if tasa_max >= 2:
    print("El lote A tiene un crecimiento rápido")

else:
    print("creciemiento normal")