import pandas as pd
from pathlib import Path

# 1. Leer el archivo con Path
ruta_csv = Path(__file__).parent / "peso_novillo.csv"
datos = pd.read_csv(ruta_csv)

# 2. Crear columnas de ganancia y tasa mensual
datos["ganancia_kg"] = datos["peso_kg"].diff()
datos["tasa_kg_mes"] = datos["ganancia_kg"] / datos["mes"].diff()

# 3. Mostrar la tabla completa
print("--- Tabla de crecimiento del novillo ---")
print(datos)

# 4. Calcular métricas principales
promedio = datos["tasa_kg_mes"].mean()
max_ganancia = datos["ganancia_kg"].max()
filas_max = datos[datos["ganancia_kg"] == max_ganancia]

print()
print("Ganancia promedio (kg/mes):", round(promedio, 2))
print("Mayor ganancia (kg):", max_ganancia)

print()
print("--- Mes(es) con la mayor ganancia ---")
print(filas_max)

# 5. Evaluación del promedio
print()
if promedio >= 18:
    print("Ganancia adecuada")
else:
    print("Ganancia baja")