import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

# 1. Leer el archivo con Path
ruta_csv = Path(__file__).parent / "plaga_afidos.csv"
datos = pd.read_csv(ruta_csv)

# 2. Dibujar la línea de conteo de pulgones
plt.plot(datos["semana"], datos["conteo"], marker="o", label="Conteo")

# 3. Dibujar la línea horizontal del umbral de alerta
plt.axhline(20, linestyle="--", color="red", label="Umbral de alerta")

# 4. Configurar título, etiquetas con unidades, leyenda y cuadrícula
plt.title("Conteo semanal de pulgones y umbral de alerta")
plt.xlabel("Tiempo (semanas)")
plt.ylabel("Cantidad (pulgones por planta)")
plt.legend()
plt.grid(True)
plt.tight_layout()

# 5. Guardar y mostrar la gráfica
ruta_png = Path(__file__).parent / "plaga_afidos.png"
plt.savefig(ruta_png)
plt.show()

# Respuesta: ¿En qué semanas se supera el umbral?
# El umbral de alerta de 20 pulgones por planta se supera en las semanas 5, 6, 7 y 8.