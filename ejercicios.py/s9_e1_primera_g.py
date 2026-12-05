import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

# Un solo .parent porque crecimiento_lotes.csv está en la misma carpeta que este script
ruta_csv = Path(__file__).parent / "crecimiento_lotes.csv"
datos = pd.read_csv(ruta_csv)

lote_a = datos[datos["lote"] == "A"]

plt.plot(lote_a["dia"], lote_a["altura_cm"])
plt.show()