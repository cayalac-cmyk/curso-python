from pathlib import Path
import pandas as pd

# Obtiene la ruta de la carpeta donde está este script
ruta_csv = Path(__file__).parent / "crecimiento_maiz.csv"

df = pd.read_csv(ruta_csv)
print(df)



print(df.head())
print(df.head(3))