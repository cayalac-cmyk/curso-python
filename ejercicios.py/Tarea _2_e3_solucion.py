# Ejercicio 3: Evaluar la ganancia de peso

peso_inicial = float(input("Ingrese el peso inicial (kg): "))
peso_final = float(input("Ingrese el peso final (kg): "))
dias = int(input("Ingrese los días: "))

if dias <= 0:
    print("Error: días inválidos")
else:
    ganancia_diaria = (peso_final - peso_inicial) / dias

    if ganancia_diaria >= 0.9:
        evaluacion = "excelente"
    elif ganancia_diaria >= 0.6:
        evaluacion = "aceptable"
    else:
        evaluacion = "revisar la alimentación"

    print("Ganancia diaria de peso (kg/día):", round(ganancia_diaria, 2), "y Evaluación:", evaluacion)