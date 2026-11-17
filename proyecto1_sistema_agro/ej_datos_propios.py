# Sistema de Planificación, registro y mecanización agropecuaria
# version 0.2 - sesion 3
print("=== SISTEMA AGRO V 0.2 ===")

# --- Registro de la unidad productiva ---
nombre_unidad = input("Ingrese el nombre de la unidad productiva: ")
area_ha = float(input("Ingrese el área de la unidad productiva (en hectáreas): "))
rendimiento_t_ha = float(input("Ingrese el rendimiento esperado (en toneladas por hectárea): "))
precio_tonelada = float(input("Ingrese el precio de venta esperado por tonelada ($): "))
pendiente = float(input("Ingrese la pendiente del lote en porcentaje: "))
textura = input("Textura del suelo (arenoso, arcilloso, limoso, franco): ").strip().lower()

# --- Registro de la maquinaria ---
nombre_maquina = input("Ingrese el nombre de la maquinaria: ")
ancho_m = float(input("Ingrese el ancho de labor (en metros): "))
vel_kmh = float(input("Ingrese la velocidad de trabajo (en km/h): "))
eficiencia = float(input("Ingrese la eficiencia de la maquinaria (entre 0 y 1, ej. 0.75): "))
costo_hora = float(input("Ingrese el costo por hora de operación de la máquina ($): "))
consumo_l_h = float(input("Ingrese el consumo de combustible por hora (L/h): "))

# --- Validación de datos ---
if area_ha <= 0:
    print("Error: área inválida")

elif vel_kmh <= 0:
    print("Error: velocidad inválida")

elif eficiencia <= 0 or eficiencia > 1:
    print("Error: eficiencia inválida (debe ser mayor a 0 y hasta 1)")

else:
    # ---- Cálculos ----
    productividad_t = area_ha * rendimiento_t_ha
    capacidad_teorica = (ancho_m * vel_kmh) / 10
    cap_efectiva = capacidad_teorica * eficiencia
    horas = area_ha / cap_efectiva
    costo_total = horas * costo_hora
    costo_ha = costo_total / area_ha

    # Cálculos del reto opcional (combustible e ingreso esperado)
    combustible_total = horas * consumo_l_h
    ingreso_esperado = productividad_t * precio_tonelada

    # Clasificación del lote por tamaño
    if area_ha < 1:
        clasificacion = "Lote pequeño"
    elif area_ha < 5:
        clasificacion = "Lote Mediano"
    else:
        clasificacion = "Lote grande"

    # Maquinaria Recomendada
    if pendiente > 30:
        maq_recomendada = "Labor Manual"
    elif pendiente > 15:
        maq_recomendada = "Motocultor"
    elif textura == "arcilloso":
        maq_recomendada = "Tractor Liviano"
    else:
        maq_recomendada = "Tractor estándar"

    # ---- Resultados ----
    print()
    print("=== Resumen ===")
    print("Unidad productiva:", nombre_unidad)
    print("Área (ha):", area_ha)
    print("Clasificación del lote:", clasificacion)
    print(f"Producción esperada (t): {productividad_t:.2f}")
    print(f"Ingreso esperado ($): {ingreso_esperado:,.0f}")
    print("Máquina:", nombre_maquina)
    print("Maquinaria Recomendada:", maq_recomendada)
    print(f"Capacidad efectiva (ha/h): {cap_efectiva:.2f}")
    print(f"Horas requeridas: {horas:.2f}")
    print(f"Combustible estimado (L): {combustible_total:.2f}")
    print(f"Costo total ($): {costo_total:,.0f}")
    print(f"Costo por hectárea ($): {costo_ha:,.0f}")

    