import pandas as pd
from pathlib import Path

ruta_csv = Path(__file__).parent/"plaga_afidos.csv"

datos=pd.read_csv(ruta_csv)

print(datos.head())

conteo= datos["conteo"]

print("Promedio semanal:",round(conteo.mean(),2))
print("Maximo:",conteo.max())
print("Minimo",conteo.min())
print("Total",conteo.sum())

#comparacion{}

print()
print(datos.describe())