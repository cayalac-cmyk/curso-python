#Sistema de Planificacion, registro y mecanizacion agropecuaria 
# version 0.2 - sesion 3 
print("===SISTEMA AGRO V 0.2 ===")

#---Registro de la unidad productiva----

nombre_unidad= input("Ingrese el nombre de la unidad productiva:")
area_ha=float(input("Ingrese el area de la unidad productiva (en hectareas)"))
rendimiento_t_ha=float(input("Ingrese el rendimiento esperado(en toneladas por hectarea):"))
pendiente=float(input("Inrese la pedndiente del lote en porcentaje "))
textura=input("Textura del suelo (en minusculas): ").lower()

# -----Registro de la maquinaria-----
nombre_maquina=input("Ingrese el nombre de la maquinaria ")
ancho_m=float(input("Ingrese el ancho de labor (en metros )"))
vel_kmh=float(input("Ingrese la velocidad de trabajo (en km/h):"))
eficiencia=float(input("Ingrese la eficiencia de la maquinaria(en porcentaje,entre 0 y 1):"))
costo_hora=float(input("Ingrese el costo por hora de operacion de la maquina"))

# Validacion de datos 

if area_ha <=0:
    print("Error:area invalida")

elif vel_kmh <=0:
    print("Error: velocidad invalida")

elif eficiencia < 0 or eficiencia > 1:
    print("Error: eficiencia invalida")

else:
    #----Calculos----
    productividad_t=area_ha*rendimiento_t_ha
    capacidad_teorica=ancho_m*vel_kmh/10
    cap_efectiva=capacidad_teorica*eficiencia
    horas=area_ha / cap_efectiva
    costo_total=horas*costo_hora
    costo_ha=costo_total / area_ha
    # clasificacion del lote por tamaño 
    if area_ha < 1:
        clasificacion= "Lote pequeño"

    elif area_ha < 5:
        clasificacion="Lote Mediano"

    else:
        clasificacion="Lote grande"

    # Maquinaria Recomendada

    if pendiente > 30:
        maq_recomendada = "Labor Manual"

    elif pendiente > 15:
        maq_recomendada = "Motocultor"

    elif textura == "arcilloso":
        maq_recomendada= "Tractor Liviano"

    else:
        maq_recomendada="Tractor estandar "
    



    # Resultados
    print()
    print("===Resumen===")
    print("Unidad productiva:", nombre_unidad)
    print("Area (ha):",area_ha)
    print("Clasificacion del lote:",clasificacion)
    print("Produccion esperada (t):",productividad_t)
    print("Maquina:" ,nombre_maquina)
    print("Maquinaria Recomendada:",maq_recomendada)
    print("Capacidad efectiva (ha/h)", cap_efectiva)
    print("Horas requeridas",horas)
    print("Costo total",costo_total)
    print("Costo por hectarea:",costo_ha)
