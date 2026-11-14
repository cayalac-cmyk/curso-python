# Aptitud para mecanizar
area_ha=float(input("Ingrese el area del lote en hectareas"))
pendiente=float(input("Inrese la pedndiente del lote en porcentaje "))
tipo_suelo=input("Ingrese el tipo de suelo del lote (arenoso,arcilloso,limoso):").lower()
tiene_riego= input("El lote tiene riego?(si/no):")

if tiene_riego=="si":
tiene_riego=True

else:
tiene_riego= False

if (area_ha >= 2 and pendiente <= 15):
    print("Apto para mecanizar")

if (tipo_suelo == "franco" or tipo_suelo == "arenoso"):
    print("Buen drenaje")

if not tiene_riego:
    print("Programar riego")

