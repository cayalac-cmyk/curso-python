# Pasadas area y combustible

ancho_labor_m= 4
largo_labor_m= 625
consumo_litro_h= 6

ha_pasada= ancho_labor_m * largo_labor_m / 10000
ha_total = 0
combustible_total = 0

pasada = 0 # contador
while pasada < 6 :
    ha_total = ha_total + ha_pasada 
    combustible_total += (ha_pasada * consumo_litro_h)
    print(f"En la pasada {pasada + 1} van acumuladas {ha_total} hectareas y {combustible_total} litros de combustible")
    pasada += 1



for pasada in range(1, 7):
    ha_total = ha_total + ha_pasada
    combustible_total += (ha_pasada * consumo_litro_h)
    print(f"En la pasada {pasada} van acumuladas {ha_total} hectareas y {combustible_total} litros de combustible")