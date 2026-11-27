# Ejercicio 1 - Lecturas de humedad en una lista

humedades = [18, 32, 15, 40, 27, 22]

# Cálculos con funciones integradas de listas
cantidad = len(humedades)
promedio = sum(humedades) / cantidad
maxima = max(humedades)
minima = min(humedades)

# Contador para lecturas por debajo de 20 %
bajo_20 = 0
for h in humedades:
    if h < 20:
        bajo_20 += 1

# Salida esperada
print("Lecturas:", cantidad)
print("Promedio (%):", round(promedio, 2))
print("Máxima (%):", maxima)
print("Mínima (%):", minima)
print("Lecturas bajo 20 %:", bajo_20)