import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

# Guarda y busca el CSV en la misma carpeta donde está tu script (c:\curso python\ejercicios.py\)
ruta_csv = Path(__file__).parent / "crecimiento_lotes.csv"

# Si el archivo no existe todavía, lo crea automáticamente con datos de ejemplo
if not ruta_csv.exists():
    contenido_ejemplo = """lote,dia,altura_cm
A,1,5
A,2,8
A,3,12
A,4,17
B,1,4
B,2,9
B,3,15
B,4,21
"""
    ruta_csv.write_text(contenido_ejemplo, encoding="utf-8")
    print("Archivo creado en:", ruta_csv)

datos = pd.read_csv(ruta_csv)

lote_a = datos[datos["lote"] == "A"]
lote_b = datos[datos["lote"] == "B"]

plt.plot(lote_a["dia"], lote_a["altura_cm"], marker="o", label="Lote A")
plt.plot(lote_b["dia"], lote_b["altura_cm"], marker="s", label="Lote B")

plt.title("Crecimiento de los lotes A y B")
plt.xlabel("Día")          # Corregido: decía print.xlabel
plt.ylabel("Altura (cm)")

plt.legend()               # Separado en su propia línea
plt.grid(True)             # Separado en su propia línea
plt.show()