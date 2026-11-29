# Sistema de planificación, registro y mecanización agropecuaria
# Versión 0.5 - Proyecto 1 (Final)

# --- Definición de clases ---
class MaquinaAgricola:
    def __init__(self, nombre_maquina, ancho_m, vel_kmh, eficiencia, costo_hora, consumo_l_h):
        self.nombre_maquina = nombre_maquina
        self.ancho_m = ancho_m
        self.vel_kmh = vel_kmh
        self.eficiencia = eficiencia
        self.costo_hora = costo_hora
        self.consumo_l_h = consumo_l_h

    def cap_efectiva(self):
        cap_teorica = (self.ancho_m * self.vel_kmh) / 10
        return cap_teorica * self.eficiencia

    def horas_trabajo(self, area_ha):
        return area_ha / self.cap_efectiva()

    def combustible_l(self, area_ha):
        return self.horas_trabajo(area_ha) * self.consumo_l_h

    def costo_total(self, area_ha):
        return self.horas_trabajo(area_ha) * self.costo_hora


class UnidadProductiva:
    def __init__(self, nombre_unidad, area_ha, rendimiento_t_ha, pendiente, textura, maquina):
        self.nombre_unidad = nombre_unidad
        self.area_ha = area_ha
        self.rendimiento_t_ha = rendimiento_t_ha
        self.pendiente = pendiente
        self.textura = textura
        self.maquina = maquina

    def produccion_t(self):
        return self.area_ha * self.rendimiento_t_ha

    def clasificacion(self):
        if self.area_ha < 1:
            return "Lote pequeño"
        elif self.area_ha < 5:
            return "Lote mediano"
        else:
            return "Lote grande"

    def maquinaria_recomendada(self):
        if self.pendiente > 30:
            return "Labor manual"
        elif self.pendiente > 15:
            return "Motocultor"
        elif self.textura == "arcilloso":
            return "Tractor liviano"
        else:
            return "Tractor estándar"

    def horas_trabajo(self):
        return self.maquina.horas_trabajo(self.area_ha)

    def combustible_l(self):
        return self.maquina.combustible_l(self.area_ha)

    def costo_total(self):
        return self.maquina.costo_total(self.area_ha)

    def costo_por_ha(self):
        return self.costo_total() / self.area_ha


# --- Programa principal ---
lotes = []

print("=== SISTEMA AGRO v0.5 ===")

# 1. Ciclo de registro
while True:
    print()
    nombre_unidad = input("Nombre de la unidad productiva: ")

    while True:
        area_ha = float(input("Área (ha): "))
        if area_ha > 0:
            break
        else:
            print("Error: el área debe ser mayor que 0.")

    rendimiento_t_ha = float(input("Rendimiento esperado (t/ha): "))
    pendiente = float(input("Pendiente del terreno (%): "))
    textura = input("Textura del suelo (en minúsculas): ").strip().lower()

    # Datos de la maquinaria
    nombre_maquina = input("Nombre de la máquina: ")
    ancho_m = float(input("Ancho de labor (m): "))

    while True:
        vel_kmh = float(input("Velocidad de trabajo (km/h): "))
        if vel_kmh > 0:
            break
        else:
            print("Error: la velocidad debe ser mayor que 0.")

    while True:
        eficiencia = float(input("Eficiencia de campo (entre 0 y 1): "))
        if 0 < eficiencia <= 1:
            break
        else:
            print("Error: la eficiencia debe estar entre 0 y 1.")

    costo_hora = float(input("Costo por hora de la máquina ($): "))
    consumo_l_h = float(input("Consumo de combustible (L/h): "))

    # Creación de objetos y almacenamiento en la lista
    maq = MaquinaAgricola(nombre_maquina, ancho_m, vel_kmh, eficiencia, costo_hora, consumo_l_h)
    lote = UnidadProductiva(nombre_unidad, area_ha, rendimiento_t_ha, pendiente, textura, maq)
    lotes.append(lote)

    print()
    otro = input("¿Agregar otro lote? (s/n): ").strip().lower()
    if otro == "n" or otro == "no":
        break

# 2. Recorrido de la lista de objetos para resúmenes individuales y acumuladores
area_total = 0
produccion_total = 0
horas_total = 0
combustible_total = 0
costo_acumulado = 0
mayor = lotes[0]

for lote in lotes:
    prod = lote.produccion_t()
    horas = lote.horas_trabajo()
    combustible = lote.combustible_l()
    costo = lote.costo_total()
    costo_ha = lote.costo_por_ha()

    print()
    print("=== RESUMEN ===")
    print("Unidad:", lote.nombre_unidad)
    print("Área (ha):", lote.area_ha)
    print("Clasificación del lote:", lote.clasificacion())
    print("Producción esperada (t):", round(prod, 2))
    print("Máquina:", lote.maquina.nombre_maquina)
    print("Maquinaria recomendada:", lote.maquinaria_recomendada())
    print("Capacidad efectiva (ha/h):", round(lote.maquina.cap_efectiva(), 2))
    print("Horas de trabajo:", round(horas, 2))
    print("Combustible (L):", round(combustible, 2))
    print("Costo total ($):", round(costo))
    print("Costo por hectárea ($):", round(costo_ha))

    # Acumuladores generales
    area_total += lote.area_ha
    produccion_total += prod
    horas_total += horas
    combustible_total += combustible
    costo_acumulado += costo

    # Verificación del lote de mayor producción
    if prod > mayor.produccion_t():
        mayor = lote

# 3. Resumen general final
rendimiento_promedio = produccion_total / area_total

print()
print("=== RESUMEN GENERAL ===")
print("Lotes registrados:", len(lotes))
print("Área total (ha):", round(area_total, 2))
print("Producción total (t):", round(produccion_total, 2))
print("Rendimiento promedio (t/ha):", round(rendimiento_promedio, 2))
print("Lote de mayor producción:", mayor.nombre_unidad)
print("Horas totales:", round(horas_total, 1))
print("Combustible total (L):", round(combustible_total, 2))
print("Costo total ($):", round(costo_acumulado, 2))
print("Costo por hectárea ($):", round(costo_acumulado / area_total, 2))