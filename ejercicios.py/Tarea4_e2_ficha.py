# Ejercicio 2 - Ficha de un animal

ficha = {
    "nombre": "Lucero",
    "peso_inicial_kg": 380.0,
    "peso_final_kg": 452.0,
    "dias": 90,
}

# Cálculo de ganancia diaria usando los valores del diccionario
ganancia = (ficha["peso_final_kg"] - ficha["peso_inicial_kg"]) / ficha["dias"]

# Agregar la nueva clave al diccionario
ficha["ganancia_kg_dia"] = round(ganancia, 2)

# Recorrer la ficha para mostrarla completa
for clave, valor in ficha.items():
    print(clave, ":", valor)