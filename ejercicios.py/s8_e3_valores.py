import pandas as pd
from pathlib import Path

ruta_csv = Path(__file__).parent / "crecimiento_lotes.csv"
datos = pd.read_csv(ruta_csv)

print(datos.isna().sum()) 
print()
print(datos[datos["altura_cm"].isna()])

sin_faltantes = datos.dropna()
print()
print("Filas antes de eliminar valores faltantes:", len(datos))
print("Filas después de eliminar valores faltantes:", len(sin_faltantes))

promedio_altura = datos["altura_cm"].mean()
print()
print("Promedio de altura:", round(promedio_altura, 2))

# Línea corregida:
datos["altura_cm"] = datos["altura_cm"].fillna(promedio_altura)

print()
print(datos[(datos["lote"] == "B")])