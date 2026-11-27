# Ejercicio 4 - Parcelas forestales

def estado_plantacion(edad, dap):
    if edad >= 15 and dap >= 25:
        return "Listo para aprovechamiento"
    elif edad >= 15 or dap >= 25:
        return "Casi listo"
    else:
        return "En crecimiento"


# Lista de diccionarios con los datos de cada parcela
parcelas = [
    {"nombre": "Parcela A", "edad": 18, "dap": 28},
    {"nombre": "Parcela B", "edad": 10, "dap": 30},
    {"nombre": "Parcela C", "edad": 15, "dap": 25},
    {"nombre": "Parcela D", "edad": 8, "dap": 10},
    {"nombre": "Parcela E", "edad": 18, "dap": 20},
]

# Recorrido de la lista y conteo de parcelas listas
listas = 0

for parcela in parcelas:
    estado = estado_plantacion(parcela["edad"], parcela["dap"])
    print(parcela["nombre"], estado)
    if estado == "Listo para aprovechamiento":
        listas += 1

print("Parcelas listas:", listas)