class Animal:
    def __init__(self, nombre, peso_inicial_kg, peso_final_kg, dias):
        self.nombre = nombre
        self.peso_inicial_kg = peso_inicial_kg
        self.peso_final_kg = peso_final_kg
        self.dias = dias

    def ganancia_diaria(self):
        return (self.peso_final_kg - self.peso_inicial_kg) / self.dias


# --- Programa principal ---
animales = [
    Animal("Lucero", 380.0, 452.0, 90),
    Animal("Mariposa", 410.0, 479.0, 90),
    Animal("Canelo", 395.0, 440.0, 90)
]

mejor = animales[0]

for a in animales:
    ganancia = a.ganancia_diaria()
    print(a.nombre, round(ganancia, 2))
    
    if ganancia > mejor.ganancia_diaria():
        mejor = a

print("Mayor ganancia:", mejor.nombre)