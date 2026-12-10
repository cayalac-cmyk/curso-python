import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

# 1. Leer el archivo con Path
ruta_csv = Path(__file__).parent / "alturas_dia35.csv"
datos = pd.read_csv(ruta_csv)

# 2. Dibujar el histograma con bins=5
plt.hist(datos["altura_cm"], bins=5, edgecolor="black")

# 3. Configurar título, etiquetas y cuadrícula
plt.title("Distribución de alturas en el día 35")
plt.xlabel("Altura (cm)")
plt.ylabel("Frecuencia (cantidad de plantas)")
plt.grid(axis="y", linestyle="--", alpha=0.7)
plt.tight_layout()

# 4. Guardar la imagen antes de mostrarla e imprimir el mensaje
ruta_png = Path(__file__).parent / "histograma_alturas.png"
plt.savefig(ruta_png)
print("Gráfica guardada en:", ruta_png.name)

# 5. Mostrar la gráfica
plt.show()

# Respuesta: ¿Con cuántos bins se entiende mejor la distribución, 5, 8 o 15? ¿Por qué?
# Se entiende mejor con 8 bins. Con 5 bins los intervalos son muy anchos y agrupan demasiado los datos,
# ocultando detalles de la forma de la distribución. Por el contrario, con 15 bins se fragmenta
# demasiado la muestra en barras muy delgadas (algunas vacías o con 1 solo dato), generando ruido visual.
# Con 8 bins se logra el equilibrio ideal para ver dónde se concentran la mayoría de las alturas.