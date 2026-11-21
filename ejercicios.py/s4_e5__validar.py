# Repetir hasta que el dato sea válido

ancho_labor_m = 3
velocidad_kmh = 6

while True:
    eficiencia = float(input("Ingrese la eficiencia de la maquinaria (en porcentaje, entre 0 y 1): "))

    if eficiencia <= 0 or eficiencia > 1:
        print("Error: La eficiencia debe ser un valor entre 0 y 1.")
    else:
        break

capacidad_efectiva = (ancho_labor_m * velocidad_kmh / 10) * eficiencia
print("La capacidad efectiva de la maquinaria es:", capacidad_efectiva, "ha/h")