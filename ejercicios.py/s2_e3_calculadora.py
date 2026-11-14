# Calculadora de siembra interativa

#datos de entrada 
area_ha=float(input("Ingrese el Area del lote(ha):"))

distancia_surcos_m=float(input("Ingrese la distancia entre surcos (m):"))

distancia_plantas_m=float(input("Ingrese la distancia entre plantas(m):"))

area_m2=area_ha*10000
plantas_lote=area_m2 / (distancia_surcos_m*distancia_plantas_m)
plantas_ha=10000/(distancia_surcos_m*distancia_plantas_m)

print("Plantas por lote",plantas_lote)
print("Plantas por hectarea",int(plantas_ha))

