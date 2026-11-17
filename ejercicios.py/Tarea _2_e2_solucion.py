# Ejercicio 2: Decisión de riego

humedad = float(input("Ingrese la humedad del suelo (%): "))

if humedad < 0 or humedad > 100:
    print("Error: humedad inválida")
elif humedad < 20:
    print("Riego urgente")
elif humedad < 35:
    print("Riego programado")
else:
    print("Humedad suficiente: no regar")