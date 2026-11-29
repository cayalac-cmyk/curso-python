class Lote:
    def __init__(self, nombre, area_ha, rendimiento_t_ha):
        self.nombre = nombre
        self.area_ha = area_ha
        self.rendimiento_t_ha = rendimiento_t_ha

    def produccion_t(self):
        return self.area_ha * self.rendimiento_t_ha


class Finca:
    def __init__(self, nombre):
        self.nombre = nombre
        self.lotes = []

    def agregar_lote(self, lote):
        self.lotes.append(lote)

    def area_total(self):
        total = 0
        for lote in self.lotes:
            total += lote.area_ha
        return total

    def produccion_total(self):
        total = 0
        for lote in self.lotes:
            total += lote.produccion_t()
        return total


# --- Programa principal ---
finca = Finca("El Paraíso")

finca.agregar_lote(Lote("A", 2.5, 4.2))
finca.agregar_lote(Lote("B", 1.2, 3.8))
finca.agregar_lote(Lote("C", 3.0, 4.0))

area = finca.area_total()
produccion = finca.produccion_total()
rendimiento_promedio = produccion / area

print("Finca:", finca.nombre)
print("Lotes:", len(finca.lotes))
print("Área total (ha):", round(area, 2))
print("Producción total (t):", round(produccion, 2))
print("Rendimiento promedio (t/ha):", round(rendimiento_promedio, 2))