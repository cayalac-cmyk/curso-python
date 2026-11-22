# Ficha de una maquina 
datos=["Tractor con rastra", 3.0, 6.0, 0.75]

maq={
    "nombre":"Tractor con rastra","ancho_m":3.0,"vel_kmh":6.0,"eficiencia":0.75}

print(maq["nombre"])
print(maq["ancho_m"])
print(maq["vel_kmh"])
print(maq["eficiencia"])

# modificando los valores de la maquina
maq["eficiencia"]=0.8
# agregando un nuevo valor al diccionario
maq["Costo_hora"]=85000

print("Eficiencia:", maq["eficiencia"])
print("Costo por hora:", maq["Costo_hora"])
print("Maquina:", maq["nombre"], "Ancho:", maq["ancho_m"], "Velocidad:", maq["vel_kmh"], "Eficiencia:", maq["eficiencia"], "Costo por hora:", maq["Costo_hora"])

print("nombre" in maq)
print("consumo" in maq)
print(maq.get("consumo","No existe el dato de consumo"))



# recorriendo el diccionario

print("===Maquina===")

for clave, valor in maq.items():
    print(clave, ":", valor)    