# Seleccion maquinaria 

pendiente=float(input("Inrese la pedndiente del lote en porcentaje "))
tipo_suelo=input("Ingrese el tipo de suelo del lote (arenoso,arcilloso,limoso):").lower()

if pendiente > 30:
    print("Labor Manual")

elif pendiente > 15:
    print("Motocultor")

elif tipo_suelo == "arcilloso":
    print("Tractor Liviano")

else:
    print("Tractor estandar")