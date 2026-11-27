# Ejercicio 3 - Funciones de fertilización

def urea_kg(dosis_n_kg_ha, area_ha):
    return (dosis_n_kg_ha * area_ha) / 0.46


def bultos_a_comprar(urea, peso_bulto):
    bultos = int(urea // peso_bulto)
    if urea % peso_bulto > 0:
        bultos += 1
    return bultos


# --- Pruebas con los casos de la tabla y el caso exacto ---
# Caso 1: 3 ha, 120 kg/ha, bulto de 50 kg
u1 = urea_kg(120, 3)
b1 = bultos_a_comprar(u1, 50)
print(f"Urea (kg): {round(u1, 1)} y Bultos a comprar: {b1}")

# Caso 2: 5 ha, 120 kg/ha, bulto de 50 kg
u2 = urea_kg(120, 5)
b2 = bultos_a_comprar(u2, 50)
print(f"Urea (kg): {round(u2, 1)} y Bultos a comprar: {b2}")

# Prueba exacta: 100 kg de urea en bultos de 50 kg
print("Bultos para 100 kg:", bultos_a_comprar(100, 50))