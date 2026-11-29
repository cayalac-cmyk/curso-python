class PlanUrea:
    def __init__(self, area_ha, dosis_n_kg_ha):
        self.area_ha = area_ha
        self.dosis_n_kg_ha = dosis_n_kg_ha

    def urea_kg(self):
        return (self.dosis_n_kg_ha * self.area_ha) / 0.46

    def bultos(self, peso_bulto):
        total_kg = self.urea_kg()
        completos = int(total_kg // peso_bulto)
        if total_kg % peso_bulto > 0:
            completos += 1
        return completos


# --- Programa principal ---
planes = [
    PlanUrea(3, 120),
    PlanUrea(5, 120)
]

for p in planes:
    print("Urea (kg):", round(p.urea_kg(), 1), "Bultos a comprar:", p.bultos(50))