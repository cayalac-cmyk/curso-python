class TanqueCombustible:
    def __init__(self, capacidad_l, nivel_l):
        self.capacidad_l = capacidad_l
        self.nivel_l = nivel_l

    def cargar(self, litros):
        self.nivel_l = self.nivel_l + litros
        if self.nivel_l > self.capacidad_l:
            self.nivel_l = self.capacidad_l

    def usar(self, litros):
        if litros > self.nivel_l:
            return False
        self.nivel_l = self.nivel_l - litros
        return True


# --- Programa principal ---
t = TanqueCombustible(100, 40)

print("Nivel inicial (L):", t.nivel_l)

t.cargar(30)
print("Después de cargar 30 (L):", t.nivel_l)

print("Usar 50:", t.usar(50), "- Nivel (L):", t.nivel_l)
print("Usar 30:", t.usar(30), "- Nivel (L):", t.nivel_l)

t.cargar(100)
print("Después de cargar 100 (L):", t.nivel_l)


