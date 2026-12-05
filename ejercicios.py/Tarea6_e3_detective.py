# Errores encontrados y su significado (en orden de aparición):
# 1. SyntaxError: invalid syntax -> Faltaba una coma (,) entre "Promedio:" y promedio dentro del print().
# 2. FileNotFoundError -> Faltaba la extensión ".csv" en el nombre del archivo ("plaga_afidos.csv").
# 3. AttributeError -> El método se escribe en minúscula: .head(), no .Head().
# 4. KeyError: 'Conteo' -> El nombre real de la columna está en minúscula: "conteo".

import pandas as pd
from pathlib import Path

ruta_csv = Path(__file__).parent / "plaga_afidos.csv"
datos = pd.read_csv(ruta_csv)

print(datos.head())
promedio = datos["conteo"].mean()
print("Promedio:", promedio)