# Ejercicio 4: Lecturas de humedad

lecturas = 0
suma_humedad = 0
bajo_20 = 0

while True:
    humedad = float(input("Ingrese la lectura de humedad del suelo (%) o -1 para terminar: "))

    if humedad == -1:
        break

    lecturas = lecturas + 1
    suma_humedad = suma_humedad + humedad

    if humedad < 20:
        bajo_20 = bajo_20 + 1

if lecturas == 0:
    print("No se registraron lecturas")
else:
    promedio = suma_humedad / lecturas
    print("Lecturas:", lecturas)
    print("Promedio (%):", round(promedio, 2))
    print("Lecturas bajo 20 %:", bajo_20)