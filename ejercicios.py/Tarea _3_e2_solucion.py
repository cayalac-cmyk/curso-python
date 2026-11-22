# Ejercicio 2: Calendario de riego

total_riegos = 0

for dia in range(3, 16, 3):
    print("Día", str(dia) + ": regar")
    total_riegos = total_riegos + 1

print("Total de riegos:", total_riegos)