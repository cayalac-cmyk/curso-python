# Funciones de Mecanización Agrícola

def  cap_teorica(ancho_m, velocidad_kmh):
    return (ancho_m * velocidad_kmh) / 10

def cap_efectiva(ancho_m, velocidad_kmh, eficiencia):
    return cap_teorica(ancho_m, velocidad_kmh) * eficiencia

def horas(area_ha, cap_ha_h):
    return area_ha / cap_ha_h

def costo(horas, costo_hora , area_ha):
    return (horas * costo_hora) / area_ha


# usar las funciones

teorica = cap_teorica(3, 6)
efectiva = cap_efectiva(3, 6, 0.75)
horas_trabajo = horas(2.5, efectiva)
costo_total = costo(horas_trabajo, 85000, 2.5)

print("Capacidad teórica:", teorica)
print("Capacidad efectiva:", efectiva)
print("Horas de trabajo:", round(horas_trabajo, 2))
print("Costo total:", round(costo_total, 2))