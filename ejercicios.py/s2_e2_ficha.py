# Ficha de un animal 
nombre="Lucero"
identificacion=1042
peso_inical_kg=380.0
peso_final_kg=452.0
dias=90
en_engorde= True
ganancia_diaria=(peso_final_kg-peso_inical_kg)/dias
print("Tipo de nombre:",type(nombre))
print("Tipo de identificacion:",type(identificacion))
print("Tipo de peso_inicial_kg:",type(peso_inical_kg))
print("Tipo de peso_final_kg:",type(peso_final_kg))
print("Tipo de en_engorde:",type(en_engorde))

print()

print("Nombre:",nombre)
print("Ganancia diaria de peso (kg/dia):",ganancia_diaria )