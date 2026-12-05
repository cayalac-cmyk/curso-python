import pandas as pd
from pathlib import Path

# 1. Leer el archivo peso_novillo.csv desde la misma carpeta del script
ruta_csv = Path(__file__).parent / "peso_novillo.csv"
datos = pd.read_csv(ruta_csv)

# 2. Guardar las columnas/valores en variables (según las pistas)
peso = datos["peso_kg"]
meses = datos["mes"].max()

# 3. Calcular la ganancia total y la ganancia mensual
ganancia_total = peso.max() - peso.min()
ganancia_mensual = ganancia_total / meses

# 4. Mostrar los resultados redondeados a 2 decimales
print("Ganancia total (kg):", round(ganancia_total, 2))
print("Ganancia mensual (kg/mes):", round(ganancia_mensual, 2))

# 5. Evaluar si la ganancia mensual es adecuada (>= 18 kg/mes)
if ganancia_mensual >= 18:
    print("Ganancia adecuada")
else:
    print("Ganancia baja")