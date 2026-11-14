# Clasificacion del lote por tamaño

area_ha=float(input("Ingrese el area del lote en hectareas:"))

if area_ha <1:
    clase= "lote pequeño"

elif area_ha <5:
    clase="Lote mediano"

else:
    clase="Lote grande"

print("La clasificacion del lote es:",clase)