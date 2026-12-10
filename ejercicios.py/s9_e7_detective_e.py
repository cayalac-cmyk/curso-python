import pandas as pd
import matplotlib.pyplot as plt  # Corrección 8: ortografía correcta de matplotlib
from pathlib import Path

# 1. Leer el archivo y filtrar lote_a (plantilla base)
ruta_csv = Path(__file__).parent / "crecimiento_lotes.csv"
datos = pd.read_csv(ruta_csv)
lote_a = datos[datos["lote"] == "A"]

# 2. Graficar los datos
# Corrección 1: ambas columnas tienen el mismo tamaño (sin .head(4))
# Corrección 4: el nombre exacto de la columna es 'altura_cm'
plt.plot(lote_a["dia"], lote_a["altura_cm"], marker="o")

# 3. Configurar textos antes de mostrar o guardar
# Correcciones 2 y 3: el texto del título va entre comillas
plt.title("Crecimiento del maíz - Lote A")
plt.xlabel("Día")
plt.ylabel("Altura (cm)")

# 4. Guardar y mostrar en el orden correcto
# Corrección 6: savefig() siempre va ANTES de show() para que no salga en blanco
ruta_imagen = Path(__file__).parent / "grafica_lote_a.png"
plt.savefig(ruta_imagen)

# Correcciones 5 y 7: show() va al final de toda la configuración para abrir la ventana con todo dibujado
plt.show()