# Tu primera clase de Python

class lote:
    def __init__(self, nombre_unidad, area_ha, rendimiento_tn_ha):
        self.nombre_unidad = nombre_unidad
        self.area_ha = area_ha
        self.rendimiento_tn_ha = rendimiento_tn_ha


lote1 = lote("Esperanza", 2.5, 4.2)
lote2 = lote("Altos", 0.8, 4.0)

# atributos lote1
print("Nombre de la unidad:", lote1.nombre_unidad)
print("Área (ha):", lote1.area_ha)
print("Rendimiento (tn/ha):", lote1.rendimiento_tn_ha)

#atributos lote2
print("Nombre de la unidad:", lote2.nombre_unidad)  
print("Área (ha):", lote2.area_ha)
print("Rendimiento (tn/ha):", lote2.rendimiento_tn_ha)

# cambiar el valor del atributo 
lote2.area_ha = 1.4
print("Área (ha) del lote2 después de la modificación:", lote2.area_ha)
print("Área (ha) del lote1 después de la modificación:", lote1.area_ha)
