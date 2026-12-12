import pandas as pd
import matplotlib.pyplot as plt
import numpy as np
from pathlib import Path


ruta_csv = Path(__file__).parent / "peso_novillo.csv"
datos = pd.read_csv(ruta_csv)

print(datos)

datos["ganancia"] = datos["peso_kg"].diff()

datos["cambio_pct"] = datos["peso_kg"].pct_change() * 100
print(datos.round(1))

print("Ganancia promedio por semana:", round(datos["ganancia"].mean(), 2))