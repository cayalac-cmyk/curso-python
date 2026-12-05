# Filtrar filas

import pandas as pd
from pathlib import Path    

ruta_csv = Path(__file__).parent / "crecimiento_lotes.csv"
datos = pd.read_csv(ruta_csv)

altas= datos[datos["altura_cm"] > 30]  # Filtra las filas donde la altura es mayor a 30 cm
print(altas)

print("Mediciones sobre 30 cm:", len(altas)) 

print()
lote_b= datos[datos["lote"] == "B"]  # Filtra las filas donde el lote es "B"
print(lote_b)  # Muestra las primeras 3 filas que cumplen con la condición

print()
b_tarde= datos[(datos["lote"] == "B") & (datos["dia"] >= 21)]
print(b_tarde)  # Filtra las filas donde el lote es "B" y el día es mayor a 5