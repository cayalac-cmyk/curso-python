class ParcelaForestal:
    def __init__(self, nombre, edad, dap):
        self.nombre = nombre
        self.edad = edad
        self.dap = dap

    def estado(self):
        if self.edad >= 15 and self.dap >= 25:
            return "Listo para aprovechamiento"
        elif self.edad >= 15 or self.dap >= 25:
            return "Casi listo"
        else:
            return "En crecimiento"


# --- Programa principal ---
parcelas = [
    ParcelaForestal("Parcela A", 18, 28),
    ParcelaForestal("Parcela B", 10, 30),
    ParcelaForestal("Parcela C", 15, 25),
    ParcelaForestal("Parcela D", 8, 10),
    ParcelaForestal("Parcela E", 18, 20)
]

listas = 0

for parcela in parcelas:
    est = parcela.estado()
    print(parcela.nombre + ":", est)
    if est == "Listo para aprovechamiento":
        listas += 1

print("Parcelas listas:", listas)