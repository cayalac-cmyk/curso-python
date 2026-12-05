# Sistema de planificación, registro y mecanización agropecuaria
# Versión 0.5 - Proyecto 1 (Final)

# --- Función auxiliar de validación ---
def pedir_float(mensaje, mayor_que=None, maximo=None):
    while True:
        try:
            valor = float(input(mensaje))
            if mayor_que is not None and valor <= mayor_que:
                print(f"Error: el valor debe ser mayor que {mayor_que}.")
                continue
            if maximo is not None and valor > maximo:
                print(f"Error: el valor no puede ser mayor que {maximo}.")
                continue
            return valor
        except ValueError:
            print("Error: ingrese un número válido.")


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
    nombre_unidad = input("Nombre de la unidad productiva: ").strip()
    area_ha = pedir_float("Área (ha): ", mayor_que=0)
    rendimiento_t_ha = pedir_float("Rendimiento esperado (t/ha): ", mayor_que=-0.0001)
    pendiente = pedir_float("Pendiente del terreno (%): ", mayor_que=-0.0001)
    textura = input("Textura del suelo (en minúsculas): ").strip().lower()

    # Datos de la maquinaria
    nombre_maquina = input("Nombre de la máquina: ").strip()
    ancho_m = pedir_float("Ancho de labor (m): ", mayor_que=0)
    vel_kmh = pedir_float("Velocidad de trabajo (km/h): ", mayor_que=0)
    eficiencia = pedir_float("Eficiencia de campo (entre 0 y 1): ", mayor_que=0, maximo=1)
    costo_hora = pedir_float("Costo por hora de la máquina ($): ", mayor_que=-0.0001)
    consumo_l_h = pedir_float("Consumo de combustible (L/h): ", mayor_que=-0.0001)

    # Creación de objetos y almacenamiento en la lista
    maq = MaquinaAgricola(nombre_maquina, ancho_m, vel_kmh, eficiencia, costo_hora, consumo_l_h)
    lote = UnidadProductiva(nombre_unidad, area_ha, rendimiento_t_ha, pendiente, textura, maq)
    lotes.append(lote)

    print()
    otro = input("¿Agregar otro lote? (s/n): ").strip().lower()
    if otro in ("n", "no"):
        break

# 2. Recorrido de la lista de objetos para resúmenes individuales y acumuladores
area_total = 0
produccion_total = 0
horas_total = 0
combustible_total = 0
costo_acumulado = 0
mayor = lotes[0]
mayor_prod = mayor.produccion_t()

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
    print("Maquinaria recomendada:", lote.maquina.maquinaria_recomendada() if hasattr(lote.maquina, "maquinaria_recomendada") else lote.maquinaria_recomendada())
    print("Capacidad efectiva (ha/h):", round(lote.maquina.cap_efectiva(), 2))
    print("Horas de trabajo:", round(horas, 2))
    print("Combustible (L):", round(combustible, 2))
    print("Costo total ($):", round(costo, 2))
    print("Costo por hectárea ($):", round(costo_ha, 2))

    # Acumuladores generales
    area_total += lote.area_ha
    produccion_total += prod
    horas_total += horas
    combustible_total += combustible
    costo_acumulado += costo

    # Verificación del lote de mayor producción
    if prod > mayor_prod:
        mayor = lote
        mayor_prod = prod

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