#Sistema de Planificacion, registro y mecanizacion agropecuaria 
# version 0.1 - sesion 2 
print("===SISTEMA AGRO V 0.1 ===")

#---Registro de la unidad productiva----

nombre_unidad= input("Ingrese el nombre de la unidad productiva:")
area_ha=float(input("Ingrese el area de la unidad productiva (en hectareas)"))
rendimiento_t_ha=float(input("Ingrese el rendimiento esperado(en toneladas por hectarea):"))

# -----Registro de la maquinaria-----
nombre_maquina=input("Ingrese el nombre de la maquinaria ")
ancho_m=float(input("Ingrese el ancho de labor (en metros )"))
vel_kmh=float(input("Ingrese la velocidad de trabajo (en km/h):"))
eficiencia=float(input("Ingrese la eficiencia de la maquinaria(en porcentaje,entre 0 y 1):"))
costo_hora=float(input("Ingrese el costo por hora de operacion de la maquina"))

#----Calculos----
productividad_t=area_ha*rendimiento_t_ha
capacidad_teorica=ancho_m*vel_kmh/10
cap_efectiva=capacidad_teorica*eficiencia
horas=area_ha / cap_efectiva
costo_total=horas*costo_hora
costo_ha=costo_total / area_ha

# Resultados
print()
print("Resumen")
print("Unidad productiva:", nombre_unidad)
print("Area (ha)",area_ha)
print("Produccion esperada (t):",productividad_t)
print("Maquina",nombre_maquina)
print("Capacidad efectiva (ha/h)", cap_efectiva)
print("Horas requeridas",horas)
print("Costo total",costo_total)
print("Costo por hectarea:",costo_ha)
