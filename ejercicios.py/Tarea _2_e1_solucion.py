# Ejercicio 1: Bultos de urea

dosis_n_ha = 120
concentracion_urea = 0.46
peso_bulto = 50
area_ha = 3

urea_total = (dosis_n_ha * area_ha) / concentracion_urea
bultos_completos = int(urea_total // peso_bulto)
sobrante = urea_total % peso_bulto

if sobrante > 0:
    bultos_comprar = bultos_completos + 1
else:
    bultos_comprar = bultos_completos

print("Urea total (kg):", round(urea_total, 1))
print("Bultos completos:", bultos_completos)
print("Sobrante (kg):", round(sobrante, 1))
print("Bultos a comprar:", bultos_comprar)