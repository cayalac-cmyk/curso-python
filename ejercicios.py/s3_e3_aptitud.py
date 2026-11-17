# Aptitud para mecanizar
area_ha = float(input("Ingrese el área del lote en hectáreas: "))
pendiente = float(input("Ingrese la pendiente del lote en porcentaje: "))
tipo_suelo = input("Ingrese el tipo de suelo del lote (arenoso, arcilloso, limoso, franco): ").strip().lower()
tiene_riego = input("¿El lote tiene riego? (si/no): ").strip().lower() == "si"

if area_ha >= 2 and pendiente <= 15:
    print("Apto para mecanizar")

if tipo_suelo == "franco" or tipo_suelo == "arenoso":
    print("Buen drenaje")

if not tiene_riego:
    print("Programar riego")