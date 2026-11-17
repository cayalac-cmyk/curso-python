# Ejercicio 4: Madurez de una plantación forestal

edad = int(input("Ingrese la edad de los árboles (años): "))
dap = float(input("Ingrese el DAP del tronco (cm): "))

if edad >= 15 and dap >= 25:
    print("Listo para aprovechamiento")
elif edad >= 15 or dap >= 25:
    print("Casi listo: seguir monitoreando")
else:
    print("En crecimiento")