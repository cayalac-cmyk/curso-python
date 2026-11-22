# Sistema de planificación, registro y mecanización agropecuaria
# Versión 0.3 - Sesión 4

lotes = 0
area_total = 0
produccion_total = 0
horas_total = 0
combustible_total = 0
costo_acumulado = 0

print("=== SISTEMA AGRO v0.3 ===")

while True:
    # --- Registro de la unidad productiva ---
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

    # --- Registro de la maquinaria ---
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

    # --- Cálculos del lote ---
    produccion_t = area_ha * rendimiento_t_ha
    cap_teorica = (ancho_m * vel_kmh) / 10
    cap_efectiva = cap_teorica * eficiencia
    horas = area_ha / cap_efectiva
    costo = horas * costo_hora
    costo_ha = costo / area_ha
    combustible = horas * consumo_l_h

    # --- Clasificación del lote por tamaño ---
    if area_ha < 1:
        clasificacion = "Lote pequeño"
    elif area_ha < 5:
        clasificacion = "Lote mediano"
    else:
        clasificacion = "Lote grande"

    # --- Maquinaria recomendada ---
    if pendiente > 30:
        maq_recomendada = "Labor manual"
    elif pendiente > 15:
        maq_recomendada = "Motocultor"
    elif textura == "arcilloso":
        maq_recomendada = "Tractor liviano"
    else:
        maq_recomendada = "Tractor estándar"

    # --- Resumen del lote ---
    print()
    print("=== RESUMEN ===")
    print("Unidad:", nombre_unidad)
    print("Área (ha):", area_ha)
    print("Clasificación del lote:", clasificacion)
    print("Producción esperada (t):", round(produccion_t, 2))
    print("Máquina:", nombre_maquina)
    print("Maquinaria recomendada:", maq_recomendada)
    print("Capacidad efectiva (ha/h):", round(cap_efectiva, 2))
    print("Horas de trabajo:", round(horas, 2))
    print("Combustible (L):", round(combustible, 2))
    print("Costo total ($):", round(costo))
    print("Costo por hectárea ($):", round(costo_ha))

    # --- Acumuladores ---
    lotes = lotes + 1
    area_total = area_total + area_ha
    produccion_total = produccion_total + produccion_t
    horas_total = horas_total + horas
    combustible_total = combustible_total + combustible
    costo_acumulado = costo_acumulado + costo

    print()
    otro = input("¿Desea agregar otro lote? (si/no): ").strip().lower()
    if otro == "no":
        break

print()
print("=== RESUMEN GENERAL ===")
print("Lotes registrados:", lotes)
print("Área total (ha):", round(area_total, 2))
print("Producción total (t):", round(produccion_total, 2))
print("Horas totales:", round(horas_total, 1))
print("Combustible total (L):", round(combustible_total, 2))
print("Costo total ($):", round(costo_acumulado))
print("Costo por hectárea ($):", round(costo_acumulado / area_total))
        
    
        
    
