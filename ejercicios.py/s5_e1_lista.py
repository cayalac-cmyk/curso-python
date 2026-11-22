# Lista de areas

areas_ha = [2.5,1.2,3.0,0.8,4.5]

print("lotes registrados:",len(areas_ha)) #elementos de la lista
print("primer lote registrado:",areas_ha[0])
print("último lote registrado:",areas_ha[-1]) # index negativo
print("penúltimo lote registrado:",areas_ha[-2]) # index negativo

#ingresar datos de los lotes
areas_ha.append(1.5)
areas_ha.append(4.5)


areas_ha.append(float(input("Ingrese el area del lote nuevo: ")))  

while True:
    area_nueva = float(input("Ingrese el area del lote nuevo: "))
    if area_nueva <= 0:
        print("Error: El area debe ser un valor positivo.")
    else:
        areas_ha.append(area_nueva)
        break



# Modificar un elemento de la lista

areas_ha[1] = 1.4  # Cambiar el area del segundo lote a 1.4 ha
areas_ha[0] = 5  # Cambiar el area del primer lote a 5 ha

for i in range(0,len(areas_ha)):
    print(f"El area del Lote {i+1} es : {areas_ha[i]} ha")

print("")
print("lista actualizada de areas de los lotes:",areas_ha)
print("El area total de los lotes es:",sum(areas_ha),"ha")
print("El lote con mayor area es:",max(areas_ha),"ha")
print("El lote con menor area es:",min(areas_ha),"ha")
print("El promedio de area de los lotes es:",round(sum(areas_ha)/len(areas_ha),2),"ha")