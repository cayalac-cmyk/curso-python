import pandas as pd
from pathlib import Path

# 1. Leer el archivo produccion_leche.csv desde la misma carpeta
ruta_csv = Path(__file__).parent / "produccion_leche.csv"
datos = pd.read_csv(ruta_csv)

# 2. Seleccionar la columna litros y definir el precio
litros = datos["litros"]
precio_litro = 1800

# 3. Calcular métricas
total = litros.sum()
promedio = litros.mean()
mejor_dia = litros.max()
ingreso = total * precio_litro

# 4. Mostrar resultados con el formato esperado
print("Total de litros:", round(total, 1))
print("Promedio diario (L):", round(promedio, 2))
print("Mejor día (L):", mejor_dia)
print("Ingreso ($):", round(ingreso))