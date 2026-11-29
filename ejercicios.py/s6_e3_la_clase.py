# la clase maquina agricola

class MaquinaAgricola:
    def __init__(self, nombre_maquina,ancho_m,velocidad_kmh,eficiencia,costo_hora,consumo_litro_hora):
        self.nombre_maquina = nombre_maquina
        self.ancho_m = ancho_m
        self.velocidad_kmh = velocidad_kmh
        self.eficiencia = eficiencia
        self.costo_hora = costo_hora
        self.consumo_litro_hora = consumo_litro_hora

    def cap_efectiva(self):
        return self.ancho_m * self.velocidad_kmh /10 * self.eficiencia

    def horas_de_trabajo(self, area_ha):
        return area_ha / self.cap_efectiva()

    def costo_total(self, area_ha):
        horas = self.horas_de_trabajo(area_ha)
        return self.costo_hora * horas

    def consumo_combustible(self, area_ha):
        horas = self.horas_de_trabajo(area_ha)
        return self.consumo_litro_hora * horas   


maquina1 = MaquinaAgricola("Tractor con rastra", 3.0, 6.0, 0.75, 85000, 9)
maquina2 = MaquinaAgricola("Motocultor", 1, 3, 0.6, 40000, 2.5)

maquinas = [maquina1, maquina2]

for maquina in maquinas:
    print("Nombre de la máquina:", maquina.nombre_maquina)
    print("Ancho (m):", maquina.ancho_m)
    print("Velocidad (km/h):", maquina.velocidad_kmh)
    print("Eficiencia:", maquina.eficiencia)
    print("Costo por hora:", maquina.costo_hora)
    print("Consumo de combustible (litros/hora):", maquina.consumo_litro_hora)
    print("Capacidad efectiva (ha/h):", round(maquina.cap_efectiva(), 2))
    print("Horas de trabajo para 2.5 ha:", round(maquina.horas_de_trabajo(2.5), 2))
    print("Costo total para 2.5 ha:", round(maquina.costo_total(2.5), 2))
    print("Consumo de combustible para 2.5 ha:", round(maquina.consumo_combustible(2.5), 2))
    print()