import pandas as pd
import matplotlib.pyplot as plt
import numpy as np
from pathlib import Path


ruta_csv = Path(__file__).parent / "colmena_abejas.csv"
datos = pd.read_csv(ruta_csv)

datos["cambio"] = datos["abejas"].diff()

datos["cambio_pct"] = datos["abejas"].pct_change() * 100
print(datos.round(0))