import pandas as pd
from pathlib import Path

# 1. Leer el archivo con Path
ruta_csv = Path(__file__).parent / "plaga_afidos.csv"
datos = pd.read_csv(ruta_csv)

# 2. Filtrar semanas de alerta (conteo > 20)
# (Nota: si la columna de conteo en tu CSV tiene otro nombre como 'pulgones' o 'afidos', cámbialo aquí)
alerta = datos[datos["conteo"] > 20]

print("--- Semanas de alerta (conteo > 20) ---")
print(alerta)
print("Total semanas de alerta:", len(alerta))

# 3. Crear columnas de cambio y tasa semanal
datos["cambio"] = datos["conteo"].diff()
datos["tasa_semanal"] = datos["cambio"] / datos["semana"].diff()

print()
print("--- Tabla completa con tasas ---")
print(datos)

# 4. Filtrar y contar semanas en las que la plaga aumentó
aumento = datos[datos["tasa_semanal"] > 0]

print()
print("--- Semanas con aumento de plaga ---")
print(aumento)
print("Total semanas con aumento:", len(aumento))

# 5. Mayor aumento semanal y mayor descenso semanal
print()
print("Mayor aumento semanal:", datos["tasa_semanal"].max())
print("Mayor descenso semanal:", datos["tasa_semanal"].min())