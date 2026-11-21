# ¿ cuantas horas alcanza el tanque?
combustible_tanque_L = 55
consumo_L_h = 12
horas= 0

while combustible_tanque_L > consumo_L_h:
    combustible_tanque_L = combustible_tanque_L - consumo_L_h
    horas += 1
    print(f"En la hora {horas} quedan {combustible_tanque_L} litros de combustible en el tanque")   

print(f"El tanque alcanza para {horas} horas de trabajo")
print(f"Quedan {combustible_tanque_L} litros de combustible en el tanque") 
