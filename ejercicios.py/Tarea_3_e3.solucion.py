# Ejercicio 3: Crecimiento de plántulas

altura = 5
semanas = 0

while altura <= 30:
    semanas = semanas + 1
    altura = altura * 1.2
    print("Semana", str(semanas) + ":", round(altura, 1))

print("Semanas necesarias:", semanas)