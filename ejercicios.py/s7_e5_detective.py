# Última línea del error: NameError: name 'pd' is not defined. Did you mean: 'id'?
# Significado: Se intentó usar 'pd' sin haber importado primero la librería pandas.

import pandas as pd
from pathlib import Path

ruta_csv = Path(__file__).parent / "crecimiento_maiz.csv"
datos = pd.read_csv(ruta_csv)
print(datos.head())

# Última línea del error: FileNotFoundError: [Errno 2] No such file or directory: 'crecimiento.csv'
# Significado: El archivo 'crecimiento.csv' no existe; el nombre correcto en la carpeta es 'crecimiento_maiz.csv'.

import pandas as pd
from pathlib import Path

ruta_csv = Path(__file__).parent / "crecimiento_maiz.csv"
datos = pd.read_csv(ruta_csv)
print(datos.head())

# Última línea del error: KeyError: 'altura'
# Significado: No existe ninguna columna llamada exactamente 'altura' en el CSV; el nombre real de la columna es 'altura_cm'.

import pandas as pd
from pathlib import Path

ruta_csv = Path(__file__).parent / "crecimiento_maiz.csv"
datos = pd.read_csv(ruta_csv)
print(datos["altura_cm"].mean())

# Última línea del error: AttributeError: 'DataFrame' object has no attribute 'Head'. Did you mean: 'head'?
# Significado: Python distingue entre mayúsculas y minúsculas; el método se escribe en minúscula: .head().

import pandas as pd
from pathlib import Path

ruta_csv = Path(__file__).parent / "crecimiento_maiz.csv"
datos = pd.read_csv(ruta_csv)
print(datos.head())