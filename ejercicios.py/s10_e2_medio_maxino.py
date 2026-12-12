import pandas as pd
import matplotlib.pyplot as plt
import numpy as np
from pathlib import Path

# 1. Cargar datos (detecta automáticamente si usa coma ',' o punto y coma ';')
ruta_csv = Path(__file__).parent / "colmena_abejas.csv"
datos = pd.read_csv(ruta_csv, sep=None, engine="python")
datos.columns = datos.columns.str.strip()  # Quita espacios ocultos en los nombres

print("Columnas reales del archivo:", list(datos.columns))

# 2. Identificar automáticamente la columna de tiempo (semana/día) y la de población
cols_num = datos.select_dtypes(include="number").columns.tolist()

col_tiempo = next((c for c in cols_num if "sem" in c.lower() or "dia" in c.lower() or "tiem" in c.lower()), cols_num[0])
col_abejas = next((c for c in cols_num if c != col_tiempo), cols_num[-1])

# 3. Cálculos de variación y tasa de crecimiento
datos["cambio"] = datos[col_abejas].diff()
datos["tasa_semanal"] = datos["cambio"] / datos[col_tiempo].diff()
datos["crecimiento_porcentual"] = datos[col_abejas].pct_change() * 100

print("\n=== TABLA COMPLETA DE LA COLMENA ===")
print(datos)

# 4. Análisis de extremos y promedios
fila_max_aumento = datos.loc[datos["cambio"].idxmax()]
fila_min_aumento = datos.loc[datos["cambio"].idxmin()]
fila_max_poblacion = datos.loc[datos[col_abejas].idxmax()]
fila_min_poblacion = datos.loc[datos[col_abejas].idxmin()]

crecimiento_total = datos[col_abejas].iloc[-1] - datos[col_abejas].iloc[0]
periodo_total = datos[col_tiempo].iloc[-1] - datos[col_tiempo].iloc[0]

print("\n=== RESUMEN ESTADÍSTICO DE LA COLMENA ===")
print(f"• Población inicial ({col_tiempo} {datos[col_tiempo].iloc[0]}): {datos[col_abejas].iloc[0]:.0f} abejas")
print(f"• Población final ({col_tiempo} {datos[col_tiempo].iloc[-1]}): {datos[col_abejas].iloc[-1]:.0f} abejas")
print(f"• Crecimiento neto total: {crecimiento_total:+.0f} abejas en {periodo_total} unidades de tiempo")
print(f"• Promedio de población: {datos[col_abejas].mean():.1f} abejas")
print(f"• Promedio de cambio por periodo: {datos['cambio'].mean():+.1f} abejas")

print("\n=== HITOS Y EXTREMOS ===")
print(f"• Mayor aumento: +{fila_max_aumento['cambio']:.0f} abejas (en {col_tiempo} {fila_max_aumento[col_tiempo]:.0f})")
print(f"• Menor cambio / mayor caída: {fila_min_aumento['cambio']:+.0f} abejas (en {col_tiempo} {fila_min_aumento[col_tiempo]:.0f})")
print(f"• Población máxima alcanzada: {fila_max_poblacion[col_abejas]:.0f} abejas (en {col_tiempo} {fila_max_poblacion[col_tiempo]:.0f})")
print(f"• Población mínima registrada: {fila_min_poblacion[col_abejas]:.0f} abejas (en {col_tiempo} {fila_min_poblacion[col_tiempo]:.0f})")

# 5. Gráfico explicativo (2 paneles)
fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(10, 8), sharex=True)
fig.suptitle("Análisis de Población y Crecimiento de la Colmena", fontsize=14, fontweight="bold")

# Panel superior: Población total
ax1.plot(datos[col_tiempo], datos[col_abejas], marker="o", color="#E69F00", linewidth=2.5, label="Población de abejas")
ax1.axhline(datos[col_abejas].mean(), color="gray", linestyle="--", alpha=0.7, label=f"Promedio ({datos[col_abejas].mean():.0f})")
ax1.scatter(fila_max_poblacion[col_tiempo], fila_max_poblacion[col_abejas], color="red", zorder=5, s=80)
ax1.annotate(
    f"Máximo: {fila_max_poblacion[col_abejas]:.0f}\n({col_tiempo}: {fila_max_poblacion[col_tiempo]:.0f})",
    xy=(fila_max_poblacion[col_tiempo], fila_max_poblacion[col_abejas]),
    xytext=(0, -35), textcoords="offset points", ha="center",
    arrowprops=dict(arrowstyle="->", color="red"), fontweight="bold", color="darkred"
)
ax1.set_ylabel("Número de abejas")
ax1.set_title("Evolución de la población total")
ax1.grid(True, linestyle=":", alpha=0.6)
ax1.legend()

# Panel inferior: Cambio por periodo
colores_barras = ["#2E8B57" if x >= 0 else "#CD5C5C" for x in datos["cambio"].fillna(0)]
ax2.bar(datos[col_tiempo], datos["cambio"].fillna(0), color=colores_barras, alpha=0.85, label="Cambio por periodo")
ax2.axhline(0, color="black", linewidth=1)
ax2.annotate(
    f"Mayor aumento: +{fila_max_aumento['cambio']:.0f}\n({col_tiempo}: {fila_max_aumento[col_tiempo]:.0f})",
    xy=(fila_max_aumento[col_tiempo], fila_max_aumento["cambio"]),
    xytext=(0, 12), textcoords="offset points", ha="center",
    arrowprops=dict(arrowstyle="->", color="darkgreen"), fontweight="bold", color="darkgreen"
)
ax2.set_xlabel(col_tiempo.capitalize())
ax2.set_ylabel("Cambio de abejas")
ax2.set_title("Variación respecto al registro anterior")
ax2.grid(True, linestyle=":", alpha=0.6)

plt.tight_layout()
plt.show()