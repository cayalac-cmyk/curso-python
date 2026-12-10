# Versión 0.3
import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

# 1. Encabezado y datos de entrada
print("=== ANÁLISIS EXPLORATORIO DE DATOS AGROPECUARIOS ===")
archivo = input("Nombre del archivo CSV: ")
columna = input("Nombre de la columna a analizar: ")

# 2. Leer el archivo (usando Path(__file__).parent para evitar errores de ruta en VS Code)
ruta_csv = Path(__file__).parent / archivo
datos = pd.read_csv(ruta_csv)

# 3. Conocer la tabla
print()
print("--- Primeras filas ---")
print(datos.head())

print()
print("--- Estructura de la tabla ---")
datos.info()

print()
print("--- Resumen estadístico ---")
print(datos.describe())

# 4. Resumir la columna
valores = datos[columna]

print()
print(f"--- Columna analizada: {columna} ---")
print("Promedio:", round(valores.mean(), 2))
print("Mínimo:", valores.min())
print("Máximo:", valores.max())

# ==========================================
# VERSIÓN 0.2
# ==========================================

# 5. Filtrar por lote
print()
lote = input("Lote a analizar: ")
filas = datos[datos["lote"] == lote].copy()

print()
print(f"--- Lote {lote} ---")
print(filas)

# 6. Revisar faltantes
faltantes = filas[columna].isna().sum()

print()
print(f"--- Datos faltantes en {columna} ---")
print("Faltantes:", faltantes)

# 7. Calcular la tasa
filas["crecimiento"] = filas[columna].diff()
filas["tasa_crecimiento"] = filas["crecimiento"] / filas["dia"].diff()

print()
print("--- Tasa de crecimiento (por día) ---")
print(filas)
print("Tasa promedio:", round(filas["tasa_crecimiento"].mean(), 2))
print("Tasa máxima:", round(filas["tasa_crecimiento"].max(), 2))

# ==========================================
# VERSIÓN 0.3: gráficas del lote
# ==========================================

fig, ejes = plt.subplots(1, 2, figsize=(10, 4))
ejes[0].plot(filas["dia"], filas[columna], marker="o")
ejes[0].set_title("Altura, lote " + lote)
ejes[0].set_xlabel("Día")
ejes[0].set_ylabel(columna)

ejes[1].plot(filas["dia"], filas["tasa_crecimiento"], marker="o", color="orange")
ejes[1].set_title("Tasa de crecimiento, lote " + lote)
ejes[1].set_xlabel("Día")
ejes[1].set_ylabel("Tasa (por día)")

for eje in ejes:
    eje.grid(True)
plt.tight_layout()

ruta_png = Path(__file__).parent / ("grafica_lote_" + lote + ".png")
plt.savefig(ruta_png)
print()
print("Gráfica guardada en:", ruta_png.name)
plt.show()