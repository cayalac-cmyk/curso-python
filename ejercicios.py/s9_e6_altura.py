# Altura y tasa
import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

ruta_csv = Path(__file__).parent / "crecimiento_lotes.csv"
datos = pd.read_csv(ruta_csv)

lote_a = datos[datos["lote"] == "A"].copy()

# Calcula el crecimiento y la tasa (sin espacio al final de "Crecimiento")
lote_a["Crecimiento"] = lote_a["altura_cm"].diff()
lote_a["Tasa de crecimiento"] = lote_a["Crecimiento"] / lote_a["dia"].diff()

# Imprime todo el DataFrame para ver todas las columnas juntas
print(lote_a)

fig, ejes = plt.subplots(1, 2, figsize=(10, 4))

ejes[0].plot(lote_a["dia"], lote_a["altura_cm"], marker="o" , color="blue")
ejes[0].set_title("Crecimiento del lote A") 
ejes[0].set_xlabel("Día")
ejes[0].set_ylabel("Altura (cm)")
ejes[0].grid(True)

ejes[1].plot(lote_a["dia"], lote_a["Tasa de crecimiento"], marker="s", color="red")
ejes[1].set_title("Tasa de crecimiento del lote A")
ejes[1].set_xlabel("Día")
ejes[1].set_ylabel("Tasa de crecimiento (cm/día)")
ejes[1].grid(True)

plt.tight_layout()
plt.show()

ruta_png = Path(__file__).parent / "crecimiento_lote_a.png"
plt.savefig(ruta_png)

print(f"Gráfica guardada en: {ruta_png}")

plt.show()