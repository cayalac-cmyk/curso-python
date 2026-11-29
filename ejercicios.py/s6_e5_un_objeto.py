# Un objeto dentro de otro

class MaquinaAgricola:
    def __init__(self, nombre_maquina, ancho_m, vel_kmh, eficiencia, costo_hora, consumo_l_h):
        self.nombre_maquina = nombre_maquina
        self.ancho_m = ancho_m
        self.vel_kmh = vel_kmh
        self.eficiencia = eficiencia
        self.costo_hora = costo_hora
        self.consumo_l_h = consumo_l_h

    def cap_efectiva(self):
        return (self.ancho_m * self.vel_kmh / 10) * self.eficiencia

    def horas_trabajo(self, area_ha):
        return area_ha / self.cap_efectiva()

    def costo_total(self, area_ha):
        return self.horas_trabajo(area_ha) * self.costo_hora


class UnidadProductiva:
    def __init__(self, nombre_unidad, area_ha, maquina):
        self.nombre_unidad = nombre_unidad
        self.area_ha = area_ha
        self.maquina = maquina

    def costo_total(self):
        return self.maquina.costo_total(self.area_ha)


# --- Programa principal ---
lotes = [
    UnidadProductiva("Roble", 4.0, MaquinaAgricola("Tractor estándar", 4, 6, 0.7, 60000, 8)),
    UnidadProductiva("Cañada", 1.7, MaquinaAgricola("Motocultor", 1, 3, 0.6, 40000, 2.5))
]

costo_acumulado = 0

for l in lotes:
    costo = l.costo_total()
    print(l.nombre_unidad, l.maquina.nombre_maquina, round(costo))
    costo_acumulado += costo

print("Costo total ($):", round(costo_acumulado))