# Conocer el peso de un novillo

import pandas as pd
from pathlib import Path

ruta_csv=Path(__file__).parent/"peso_novillo.csv"

# Cargar el archivo CSV
df = pd.read_csv(ruta_csv)
print(df.head(3))

df.info()

print(df.describe()) 


# cuantas filas tiene la tabla 
# 8 filas 

# de que tipo son es peso_kg?
# de tipo entero

# cual es el promedio de peso_kg?
# 252 kg
# cuales son el minimo y maximo 
# minimo 185 kg y max 318 kg 

