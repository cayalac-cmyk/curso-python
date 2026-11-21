# Produccion de varios lotes 

rendimiento = 3.8
area_total = 0
produccion_total = 0

for lote in range(1, 5):
    area_lote= float(input(f"Ingresa el area del lote : "))
    area_total = area_total + area_lote
    produccion_total += (area_lote * rendimiento)

print("Area total de los lotes es: ", area_total)
print("Produccion total de los lotes es: ", produccion_total)

    
