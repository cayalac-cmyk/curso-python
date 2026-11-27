# Lista de Lotes con su ficha técnica
lotes = [
    {"nombre": "Esperanza", "area_ha": 2.5},
    {"nombre": "Altos", "area_ha": 0.8},
    {"nombre": "Roble", "area_ha": 4.0},
]

# agregar un lote adicional
lotes.append({"nombre": "Cañada", "area_ha": 1.7})

# recorrer y acumular la lista de lotes y mostrar su ficha técnica
area_total=0
mayor= lotes[0]["area_ha"]
for lote in lotes:
    area_total= area_total + lote["area_ha"]
    if lote["area_ha"] > mayor:
        mayor = lote["area_ha"]
    print(lote["nombre"],  lote["area_ha"],)

print("Área total(ha):",round(area_total, 2))
print("Mayor área (ha):",round(mayor, 2))



