# Produccion por lote recorriendo la lista de lotes

area_ha=[2.5,1.2,3.0,0.8,4.5]
rendimiento_t_ha=3.8

produccion_total=0
grande_lote=0

for i in range(0,len(area_ha)):
    productividad_t=area_ha[i]*rendimiento_t_ha
    produccion_total+=productividad_t
    if area_ha[i]>2:
        grande_lote+=1
    print(f"El lote {i+1} con area {area_ha[i]} ha tiene una produccion esperada de {productividad_t} t")
          
    print(i+1,area_ha[i], round(productividad_t,2))
    print(f"El número de lotes con área mayor a 2 ha es de {grande_lote}")

print(f"La producción total esperada de los lotes es de {produccion_total} t" )
print(f"Lotes con área mayor a 2 ha son: {grande_lote}")
