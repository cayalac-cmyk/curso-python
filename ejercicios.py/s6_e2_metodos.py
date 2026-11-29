# Metodos del lote


class lote:
    def __init__(self, nombre_unidad, area_ha, rendimiento_tn_ha):
        self.nombre_unidad = nombre_unidad
        self.area_ha = area_ha
        self.rendimiento_tn_ha = rendimiento_tn_ha

    def calcular_produccion(self):
        return self.area_ha * self.rendimiento_tn_ha

    def clasificar_lote(self):
        if self.area_ha < 1:
            return "Pequeño"
        elif self.area_ha < 5:
            return "Mediano"    
        else:
            return "Grande"

lote1 = lote("Esperanza", 2.5, 4.2)
lote2 = lote("Altos", 0.8, 4.0) 
lote3 = lote("Roble", 6.0, 3.5)

lotes = [lote1, lote2, lote3]

produccion_total =0


for lote in lotes:
    produccion_total += lote.calcular_produccion()
    print("Nombre de la unidad:", lote.nombre_unidad)
    print("Área (ha):", lote.area_ha)
    print("Rendimiento (tn/ha):", lote.rendimiento_tn_ha)
    print("Producción total (tn):", round(lote.calcular_produccion(), 2))
    print("Clasificación del lote:", lote.clasificar_lote())
    print("producción total acumulada:", round(produccion_total, 2))
    print()