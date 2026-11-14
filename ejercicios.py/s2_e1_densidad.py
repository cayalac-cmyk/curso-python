#Densidad de siembra
#datos de entrada 
area_ha=1.2 # esta variable corresponde al numero del lote 
distancia_surcos_m=0.8
distancia_plantas_m=0.3


area_m2=area_ha*10000
plantas_lote=area_m2 / (distancia_surcos_m*distancia_plantas_m)
plantas_ha=10000/(distancia_surcos_m*distancia_plantas_m)

print("Plantas por lote",plantas_lote)
print("Plantas por hectarea",int(plantas_ha))

plantas_ha=int(plantas_ha)

print(type(plantas_ha))

# Extension: semillas a comprar
germinacion=0.9
semillas=plantas_lote/germinacion
print("semillas a comprar",round(semillas))

total=semillas*10
