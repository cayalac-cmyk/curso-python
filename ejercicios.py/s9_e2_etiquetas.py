import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

# Un solo .parent porque crecimiento_lotes.csv está en la misma carpeta
ruta_csv = Path(__file__).parent / "crecimiento_lotes.csv"
datos = pd.read_csv(ruta_csv)

lote_a = datos[datos["lote"] == "A"]

plt.plot(lote_a["dia"], lote_a["altura_cm"])
plt.title("Crecimiento del lote A")
plt.xlabel("Día")
plt.ylabel("Altura (cm)")
plt.grid(True)  # Va ANTES de plt.show() para que la cuadrícula aparezca
plt.show()