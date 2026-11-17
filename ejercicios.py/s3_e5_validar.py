# Validar los datos de campo 

ancho_m=3
area_ha=float(input("Ingrese el area del lote en hectareas:"))
vel_km_h=float(input("Ingrese la velocidad del viento en km/h"))
eficiencia=float(input("Ingrese la eficiencia de campo (0-1):"))

if area_ha <= 0:
  print("Error: area invalida")

elif vel_km_h < 0:
  print("Error: Velocidad invalida")

elif eficiencia < 0 or eficiencia > 1:
  print("Error: eficiencia invalida")

else:
  cap_efectiva=ancho_m*vel_km_h/10*eficiencia
  hora= area_ha/ cap_efectiva
  print("Capacidad efectiva (ha/h):",round(cap_efectiva,2))
  print("Hora de trabajo:",round(hora,2))

  

