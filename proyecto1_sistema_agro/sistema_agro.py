# Sistema de planificación, registro y mecanización agropecuaria
# Versión 0.4 - Sesión 5

# --- Definición de funciones ---
def cap_efectiva(ancho_m, vel_kmh, eficiencia):
    cap_teorica = (ancho_m * vel_kmh) / 10
    return cap_teorica * eficiencia


def horas_trabajo(area_ha, cap_ha_h):
    return area_ha / cap_ha_h


def combustible_l(horas, consumo_l_h):
    return horas * consumo_l_h


def costo_por_ha(horas, costo_hora, area_ha):
    costo_total = horas * costo_hora
    return costo_total / area_ha


def clasificar_lote(area_ha):
    if area_ha < 1:
        return "Lote pequeño"
    elif area_ha < 5:
        return "Lote mediano"
    else:
        return "Lote grande"


def maquinaria_recomendada(pendiente, textura):
    if pendiente > 30:
        return "Labor manual"
    elif pendiente > 15:
        return "Motocultor"
    elif textura == "arcilloso":
        return "Tractor liviano"
    else:
        return "Tractor estándar"


# --- Programa principal ---
lotes = []

print("=== SISTEMA AGRO v0.4 ===")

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

    rendimiento = float(input("Rendimiento esperado (t/ha): "))
    pendiente = float(input("Pendiente del terreno (%): "))
    textura = input("Textura del suelo (en minúsculas): ").strip().lower()

    # Ficha de la maquinaria (diccionario)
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

    maq = {
        "nombre": nombre_maquina,
        "ancho_m": ancho_m,
        "vel_kmh": vel_kmh,
        "eficiencia": eficiencia,
        "costo_hora": costo_hora,
        "consumo_l_h": consumo_l_h,
    }

    # Diccionario del lote con el diccionario de máquina adentro
    lote = {
        "nombre": nombre_unidad,
        "area_ha": area_ha,
        "rendimiento": rendimiento,
        "pendiente": pendiente,
        "textura": textura,
        "maq": maq,
    }

    lotes.append(lote)

    print()
    otro = input("¿Agregar otro lote? (s/n): ").strip().lower()
    if otro == "n" or otro == "no":
        break

# 2. Recorrido de la lista para resúmenes individuales y acumuladores
area_total = 0
produccion_total = 0
horas_total = 0
combustible_total = 0
costo_acumulado = 0

for lote in lotes:
    # Cálculos usando las funciones y encadenando claves para la máquina
    produccion_t = lote["area_ha"] * lote["rendimiento"]
    c_efectiva = cap_efectiva(
        lote["maq"]["ancho_m"],
        lote["maq"]["vel_kmh"],
        lote["maq"]["eficiencia"],
    )
    horas = horas_trabajo(lote["area_ha"], c_efectiva)
    combustible = combustible_l(horas, lote["maq"]["consumo_l_h"])
    costo_ha = costo_por_ha(horas, lote["maq"]["costo_hora"], lote["area_ha"])
    costo = costo_ha * lote["area_ha"]

    clasificacion = clasificar_lote(lote["area_ha"])
    maq_recom = maquinaria_recomendada(lote["pendiente"], lote["textura"])

    print()
    print("=== RESUMEN ===")
    print("Unidad:", lote["nombre"])
    print("Área (ha):", lote["area_ha"])
    print("Clasificación del lote:", clasificacion)
    print("Producción esperada (t):", round(produccion_t, 2))
    print("Máquina:", lote["maq"]["nombre"])
    print("Maquinaria recomendada:", maq_recom)
    print("Capacidad efectiva (ha/h):", round(c_efectiva, 2))
    print("Horas de trabajo:", round(horas, 2))
    print("Combustible (L):", round(combustible, 2))
    print("Costo total ($):", round(costo))
    print("Costo por hectárea ($):", round(costo_ha))

    # Acumuladores generales
    area_total += lote["area_ha"]
    produccion_total += produccion_t
    horas_total += horas
    combustible_total += combustible
    costo_acumulado += costo

# 3. Resumen general final
print()
print("=== RESUMEN GENERAL ===")
print("Lotes registrados:", len(lotes))
print("Área total (ha):", round(area_total, 2))
print("Producción total (t):", round(produccion_total, 2))
print("Horas totales:", round(horas_total, 1))
print("Combustible total (L):", round(combustible_total, 2))
print("Costo total ($):", round(costo_acumulado, 2))
print("Costo por hectárea ($):", round(costo_acumulado / area_total, 2))