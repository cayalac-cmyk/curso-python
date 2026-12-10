import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

# 1. Leer el archivo con Path
ruta_csv = Path(__file__).parent / "peso_novillo.csv"
datos = pd.read_csv(ruta_csv)

# 2. Dibujar la gráfica de línea
plt.plot(datos["mes"], datos["peso_kg"], marker="o", color="brown")

# 3. Configurar título, etiquetas y cuadrícula
plt.title("Peso de un novillo")
plt.xlabel("Mes")
plt.ylabel("Peso (kg)")
plt.grid(True)
plt.tight_layout()

# 4. Guardar la imagen antes de mostrarla
ruta_png = Path(__file__).parent / "peso_novillo.png"
plt.savefig(ruta_png)
print("Gráfica guardada en:", ruta_png.name)

# 5. Mostrar la ventana con la gráfica
plt.show()