# Ejercicio 1: Producción de leche de la semana

total_leche = 0

for dia in range(1, 6):
    litros = int(input("Ingrese la producción de leche del día (L): "))
    total_leche = total_leche + litros

promedio = total_leche / 5

print("Total (L):", total_leche)
print("Promedio diario (L):", promedio)