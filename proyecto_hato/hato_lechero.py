class Racion:
    def __init__(self, nombre_racion, kg_concentrado_dia, precio_kg_concentrado, kg_forraje_dia, precio_kg_forraje):
        self.nombre_racion = nombre_racion
        self.kg_concentrado_dia = kg_concentrado_dia
        self.precio_kg_concentrado = precio_kg_concentrado
        self.kg_forraje_dia = kg_forraje_dia
        self.precio_kg_forraje = precio_kg_forraje

    def costo_dia(self):
        return (self.kg_concentrado_dia * self.precio_kg_concentrado) + (self.kg_forraje_dia * self.precio_kg_forraje)

    def costo_periodo(self, dias):
        return self.costo_dia() * dias


class Vaca:
    def __init__(self, nombre, raza, peso_inicial_kg, peso_final_kg, dias, litros_dia, precio_litro, racion):
        self.nombre = nombre
        self.raza = raza
        self.peso_inicial_kg = peso_inicial_kg
        self.peso_final_kg = peso_final_kg
        self.dias = dias
        self.litros_dia = litros_dia
        self.precio_litro = precio_litro
        self.racion = racion

    def ganancia_diaria(self):
        return (self.peso_final_kg - self.peso_inicial_kg) / self.dias

    def produccion_total_l(self):
        return self.litros_dia * self.dias

    def clasificacion(self):
        if self.litros_dia < 10:
            return "Producción baja"
        elif self.litros_dia < 20:
            return "Producción media"
        else:
            return "Producción alta"

    def ingreso(self):
        return self.produccion_total_l() * self.precio_litro

    def costo_alimentacion(self):
        return self.racion.costo_periodo(self.dias)

    def margen(self):
        return self.ingreso() - self.costo_alimentacion()

    def costo_por_litro(self):
        return self.costo_alimentacion() / self.produccion_total_l()

    def recomendacion(self):
        if self.margen() < 0:
            return "Revisar la ración"
        elif self.ganancia_diaria() < 0:
            return "Revisar el manejo"
        else:
            return "Mantener el manejo"


# --- Registro de vacas ---
hato = []

while True:
    print("\n=== REGISTRO DE VACA ===")
    nombre = input("Nombre de la vaca: ")
    raza = input("Raza: ")

    while True:
        peso_inicial_kg = float(input("Peso inicial (kg): "))
        if peso_inicial_kg > 0:
            break
        else:
            print("Error: el peso debe ser mayor que 0")

    peso_final_kg = float(input("Peso final (kg): "))

    while True:
        dias = int(input("Días de seguimiento: "))
        if dias > 0:
            break
        else:
            print("Error: los días deben ser mayores que 0")

    while True:
        litros_dia = float(input("Producción promedio (L/día): "))
        if litros_dia > 0:
            break
        else:
            print("Error: la producción debe ser mayor que 0")

    precio_litro = float(input("Precio de venta por litro ($): "))

    print("\n--- Ración de esta vaca ---")
    nombre_racion = input("Nombre de la ración: ")
    kg_concentrado_dia = float(input("Concentrado (kg/día): "))
    precio_kg_concentrado = float(input("Precio del concentrado ($/kg): "))
    kg_forraje_dia = float(input("Forraje (kg/día): "))
    precio_kg_forraje = float(input("Precio del forraje ($/kg): "))

    racion_vaca = Racion(
        nombre_racion,
        kg_concentrado_dia,
        precio_kg_concentrado,
        kg_forraje_dia,
        precio_kg_forraje
    )

    vaca = Vaca(
        nombre,
        raza,
        peso_inicial_kg,
        peso_final_kg,
        dias,
        litros_dia,
        precio_litro,
        racion_vaca
    )

    hato.append(vaca)

    otra = input("\n¿Desea agregar otra vaca? (si/no): ").strip().lower()
    if otra == "no":
        break


# --- Resumen de cada vaca y acumulación de totales ---
produccion_total_hato = 0
litros_dia_total = 0
ingreso_total = 0
costo_total = 0
vacas_perdidas = 0
mayor_produccion = hato[0]
mayor_margen = hato[0]

for vaca in hato:
    print()
    print("=== RESUMEN DE LA VACA ===")
    print("Nombre:", vaca.nombre)
    print("Raza:", vaca.raza)
    print("Clasificación:", vaca.clasificacion())
    print("Ganancia diaria de peso (kg):", round(vaca.ganancia_diaria(), 2))
    print("Producción total (L):", round(vaca.produccion_total_l(), 1))
    print("Ración:", vaca.racion.nombre_racion)
    print("Costo de la ración por día ($):", round(vaca.racion.costo_dia()))
    print("Ingreso por leche ($):", round(vaca.ingreso()))
    print("Costo de alimentación ($):", round(vaca.costo_alimentacion()))
    print("Margen ($):", round(vaca.margen()))
    print("Costo por litro ($):", round(vaca.costo_por_litro()))
    print("Recomendación:", vaca.recomendacion())

    produccion_total_hato += vaca.produccion_total_l()
    litros_dia_total += vaca.litros_dia
    ingreso_total += vaca.ingreso()
    costo_total += vaca.costo_alimentacion()

    if vaca.margen() < 0:
        vacas_perdidas += 1

    if vaca.litros_dia > mayor_produccion.litros_dia:
        mayor_produccion = vaca

    if vaca.margen() > mayor_margen.margen():
        mayor_margen = vaca


# --- Resumen final del hato ---
margen_total = ingreso_total - costo_total
promedio_dia_vaca = litros_dia_total / len(hato)
costo_litro_hato = costo_total / produccion_total_hato

print()
print("=== RESUMEN DEL HATO ===")
print("Vacas registradas:", len(hato))
print("Producción total (L):", round(produccion_total_hato, 1))
print("Promedio por vaca (L/día):", round(promedio_dia_vaca, 2))
print("Ingreso total ($):", round(ingreso_total))
print("Costo de alimentación total ($):", round(costo_total))
print("Margen total ($):", round(margen_total))
print("Costo por litro del hato ($):", round(costo_litro_hato))
print("Vacas con pérdidas:", vacas_perdidas)
print("Mayor producción diaria:", mayor_produccion.nombre)
print("Mayor margen:", mayor_margen.nombre)