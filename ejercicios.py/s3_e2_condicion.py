# Ficha de condiciones de un lote 

area_ha=float(input("Ingrese el area del lote en hectareas"))
pendiente=float(input("Inrese la pedndiente del lote en porcentaje "))
suelo=input("Ingrese el tipo de suelo del lote (arenoso,arcilloso,limoso):").lower()

es_grande=area_ha >=5
pendiente_suave= pendiente <12
suelo_arcilloso = suelo=="arcilloso"

print("Lote es grande:",es_grande)
print("Lote tiene pendiente suave",pendiente_suave)
print("Lote tiene suelo arcilloso",suelo_arcilloso)

print(type(es_grande))
