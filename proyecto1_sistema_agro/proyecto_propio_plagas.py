class ControlPlaga:
    def __init__(self, nombre_producto, ingrediente_activo, tipo_control, dosis_kg_l_ha, caldo_l_ha, costo_unidad):
        self.nombre_producto = nombre_producto
        self.ingrediente_activo = ingrediente_activo
        self.tipo_control = tipo_control
        self.dosis_kg_l_ha = dosis_kg_l_ha
        self.caldo_l_ha = caldo_l_ha
        self.costo_unidad = costo_unidad

    def producto_total(self, area_ha):
        return self.dosis_kg_l_ha * area_ha

    def caldo_total_l(self, area_ha):
        return self.caldo_l_ha * area_ha

    def bombas_20l(self, area_ha):
        return self.caldo_total_l(area_ha) / 20

    def costo_total(self, area_ha):
        return self.producto_total(area_ha) * self.costo_unidad


class LoteCafe:
    def __init__(self, nombre_lote, variedad, area_ha, frutos_evaluados, frutos_brocados, pct_broca_afuera, control):
        self.nombre_lote = nombre_lote
        self.variedad = variedad
        self.area_ha = area_ha
        self.frutos_evaluados = frutos_evaluados
        self.frutos_brocados = frutos_brocados
        self.pct_broca_afuera = pct_broca_afuera
        self.control = control

    def infestacion_pct(self):
        return (self.frutos_brocados / self.frutos_evaluados) * 100

    def nivel_riesgo(self):
        inf = self.infestacion_pct()
        if inf < 2.0:
            return "Nivel Bajo (Mantener recolección oportuna / Re-Re)"
        elif inf <= 5.0:
            return "Nivel Moderado (Cerca al Umbral de Daño Económico)"
        else:
            return "Nivel Crítico (Supera el Umbral del 5% - Acción inmediata)"

    def recomendacion_mip(self):
        inf = self.infestacion_pct()
        if inf <= 2.0:
            return "Control cultural (Re-Re) + Instalación de trampas con alcohol"
        elif self.pct_broca_afuera >= 50:
            return "Aspersión dirigida al foco (biológica con Beauveria o química) + Re-Re"
        else:
            return "NO asperjar aún (broca profunda en almendra). Realizar Re-Re sanitario urgente"

    def producto_total(self):
        return self.control.producto_total(self.area_ha)

    def caldo_total_l(self):
        return self.control.caldo_total_l(self.area_ha)

    def bombas_20l(self):
        return self.control.bombas_20l(self.area_ha)

    def costo_total(self):
        return self.control.costo_total(self.area_ha)

    def costo_por_ha(self):
        return self.costo_total() / self.area_ha


lotes = []

print("=== SISTEMA ENTOMOLÓGICO MIP: BROCA DEL CAFÉ (Hypothenemus hampei) ===")

while True:
    print()
    while True:
        nombre_lote = input("Nombre del lote: ").strip()
        if nombre_lote != "":
            break
        print("Error: el nombre del lote no puede quedar vacío.")

    variedades_validas = ["castillo", "caturra", "cenicafe 1", "colombia", "tabi", "borbon"]
    while True:
        variedad_in = input("Variedad de café (Castillo / Caturra / Cenicafe 1 / Colombia / Tabi / Borbon): ").strip().lower()
        if variedad_in in variedades_validas:
            variedad = variedad_in.title()
            break
        print("Error: variedad no reconocida. Elige una de las opciones mostradas.")

    while True:
        try:
            area_ha = float(input("Área del lote (ha): "))
            if area_ha > 0:
                break
            print("Error: el área debe ser mayor que 0.")
        except ValueError:
            print("Error: ingresa un número válido usando punto decimal (ej. 2.5).")

    while True:
        try:
            frutos_evaluados = int(input("Total de frutos evaluados en el muestreo: "))
            if frutos_evaluados > 0:
                break
            print("Error: debes evaluar al menos 1 fruto (número entero).")
        except ValueError:
            print("Error: ingresa un número entero sin decimales ni letras (ej. 200).")

    while True:
        try:
            frutos_brocados = int(input("Número de frutos con perforación de broca: "))
            if 0 <= frutos_brocados <= frutos_evaluados:
                break
            print(f"Error: debe estar entre 0 y {frutos_evaluados} (el total de frutos evaluados).")
        except ValueError:
            print("Error: ingresa un número entero válido (ej. 15).")

    while True:
        try:
            pct_broca_afuera = float(input("Porcentaje de brocas en posición A o B (0 a 100): "))
            if 0 <= pct_broca_afuera <= 100:
                break
            print("Error: el porcentaje debe estar entre 0 y 100.")
        except ValueError:
            print("Error: ingresa un número válido sin el símbolo % (ej. 75).")

    while True:
        nombre_producto = input("Nombre comercial del producto: ").strip()
        if nombre_producto != "":
            break
        print("Error: el nombre del producto no puede quedar vacío.")

    while True:
        ingrediente_activo = input("Ingrediente activo o agente biológico: ").strip()
        if ingrediente_activo != "":
            break
        print("Error: el ingrediente activo no puede quedar vacío.")

    while True:
        tipo_control = input("Tipo de control (biologico / quimico): ").strip().lower()
        if tipo_control in ["biologico", "quimico"]:
            break
        print("Error: escribe exactamente 'biologico' o 'quimico' (sin tildes).")

    while True:
        try:
            dosis_kg_l_ha = float(input("Dosis comercial (kg o L / ha): "))
            if dosis_kg_l_ha > 0:
                break
            print("Error: la dosis debe ser mayor que 0.")
        except ValueError:
            print("Error: ingresa un número válido usando punto decimal (ej. 1.0).")

    while True:
        try:
            caldo_l_ha = float(input("Volumen de caldo de aplicación (L / ha): "))
            if caldo_l_ha > 0:
                break
            print("Error: el volumen de caldo debe ser mayor que 0.")
        except ValueError:
            print("Error: ingresa un número válido (ej. 300).")

    while True:
        try:
            costo_unidad = float(input("Costo por kg o L del producto ($): "))
            if costo_unidad > 0:
                break
            print("Error: el costo debe ser mayor que 0.")
        except ValueError:
            print("Error: ingresa el precio sin signo $ ni puntos de miles (ej. 145000).")

    insumo = ControlPlaga(nombre_producto, ingrediente_activo, tipo_control, dosis_kg_l_ha, caldo_l_ha, costo_unidad)
    lote = LoteCafe(nombre_lote, variedad, area_ha, frutos_evaluados, frutos_brocados, pct_broca_afuera, insumo)
    lotes.append(lote)

    print()
    while True:
        otro = input("¿Monitorear otro lote? (s / n): ").strip().lower()
        if otro in ["s", "si", "n", "no"]:
            break
        print("Error: opción no válida. Responde 's' para sí o 'n' para no.")

    if otro in ["n", "no"]:
        break

area_total = 0
suma_infestacion = 0
producto_acumulado = 0
caldo_acumulado = 0
costo_acumulado = 0
lote_critico = lotes[0]

for lote in lotes:
    infestacion = lote.infestacion_pct()
    prod_tot = lote.producto_total()
    caldo_tot = lote.caldo_total_l()
    bombas = lote.bombas_20l()
    costo = lote.costo_total()
    costo_ha = lote.costo_por_ha()

    print()
    print("=== DIAGNÓSTICO Y PRESCRIPCIÓN MIP ===")
    print("Lote:", lote.nombre_lote, f"({lote.variedad})")
    print("Área (ha):", lote.area_ha)
    print("Infestación de broca (%):", round(infestacion, 2))
    print("Broca expuesta (Posición A/B %):", lote.pct_broca_afuera)
    print("Estado frente al umbral:", lote.nivel_riesgo())
    print("Recomendación técnica MIP:", lote.recomendacion_mip())
    print("Insumo asignado:", lote.control.nombre_producto, f"[{lote.control.ingrediente_activo} - {lote.control.tipo_control}]")
    print("Cantidad de producto (kg o L):", round(prod_tot, 2))
    print("Volumen de mezcla (L):", round(caldo_tot, 1), f"(~{round(bombas, 1)} bombas de 20 L)")
    print("Costo total aplicación ($):", round(costo))
    print("Costo por hectárea ($):", round(costo_ha))

    area_total += lote.area_ha
    suma_infestacion += infestacion
    producto_acumulado += prod_tot
    caldo_acumulado += caldo_tot
    costo_acumulado += costo

    if infestacion > lote_critico.infestacion_pct():
        lote_critico = lote

infestacion_promedio = suma_infestacion / len(lotes)

print()
print("=== RESUMEN ENTOMOLÓGICO GENERAL DE LA FINCA ===")
print("Lotes monitoreados:", len(lotes))
print("Área total evaluada (ha):", round(area_total, 2))
print("Infestación promedio en finca (%):", round(infestacion_promedio, 2))
print("Lote más crítico (mayor infestación):", lote_critico.nombre_lote, f"({round(lote_critico.infestacion_pct(), 2)}%)")
print("Total insumo requerido (kg o L):", round(producto_acumulado, 2))
print("Volumen total de caldo (L):", round(caldo_acumulado, 1))
print("Costo total estimado ($):", round(costo_acumulado))
print("Costo promedio por hectárea ($):", round(costo_acumulado / area_total))



"""
========================================================================================
GUÍA RÁPIDA: SISTEMA DE CONTROL DE BROCA EN CAFÉ (Hypothenemus hampei)
========================================================================================

¿PARA QUÉ SIRVE ESTE PROGRAMA?
Este programa te ayuda a revisar qué tan atacado por broca está tu cafetal y a tomar
decisiones inteligentes para no perder plata fumigando cuando no se debe.

Al meter los datos de cada lote, el programa hace las cuentas por ti y te dice:
  1. Qué porcentaje de granos tienen broca (Infestación) y si ya pasaste el límite peligroso.
  2. Si vale la pena fumigar o si es mejor mandar a recoger granos (Re-Re), dependiendo
     de qué tan adentro de la almendra esté metido el insecto.
  3. Cuántos kilos o litros de producto comprar y cuántas bombas de 20 L se van a gastar.
  4. Cuánto cuesta la aplicación por lote y el gasto total de toda la finca.

----------------------------------------------------------------------------------------
REGLAS SENCILLAS PARA METER LOS DATOS (¡LÉELAS ANTES DE EMPEZAR!)
Si te equivocas escribiendo algo, el programa te avisará y te dejará corregirlo:
  - Decimales con PUNTO: Escribe 2.5 (nunca uses coma como 2,5).
  - Números enteros: En conteo de granos no uses decimales (ej. 200).
  - Precios limpios: Escribe 145000 (sin signo $ y sin puntos de miles).
  - Porcentajes sin símbolo: Escribe solo el número, por ejemplo 75 (no 75%).
  - Palabras exactas: Escribe las opciones tal como aparecen y sin tildes.

----------------------------------------------------------------------------------------
¿QUÉ TE VA A PEDIR EL PROGRAMA PASO A PASO?

1. Datos del lote y conteo en campo:
   - Nombre del lote: Cómo llamas al cafetal (ej. "La Rivera").
   - Variedad de café: Escribe exactamente una de estas opciones: Castillo, Caturra,
     Cenicafe 1, Colombia, Tabi o Borbon.
   - Área (ha): Cuántas hectáreas mide el lote (ej. 2.2).
   - Total de frutos evaluados: Cuántos granos de café revisaste en total (ej. 200).
   - Frutos con perforación: Cuántos de esos granos tenían hueco de broca (ej. 14).
   - Porcentaje de brocas en posición A o B (0 a 100): De 100 granos brocados que
     abraste, en cuántos el insecto todavía está afuera o apenas entrando (ej. 80).

2. Datos del producto que vas a aplicar:
   - Nombre comercial: Cómo se llama el producto (ej. "Verismo" o "Bassianil").
   - Ingrediente activo / agente: Qué químico o hongo trae (ej. "Beauveria bassiana").
   - Tipo de control: Escribe "biologico" (hongo como Beauveria) o "quimico" (insecticida).
   - Dosis (kg o L / ha): Cuánto producto se echa por hectárea según etiqueta (ej. 1.0).
   - Volumen de caldo (L / ha): Cuántos litros de agua gastas por hectárea (ej. 300).
   - Costo ($): Cuánto vale 1 kilo o 1 litro de ese producto (ej. 145000).

3. Para terminar:
   - ¿Monitorear otro lote? (s / n): Escribe "s" para meter otro lote, o "n" si ya
     terminaste y quieres ver el diagnóstico y las cuentas finales de toda la finca.

----------------------------------------------------------------------------------------
¿CÓMO INTERPRETAR LOS RESULTADOS QUE ARROJA EL PROGRAMA?

1. Infestación (%) y el Umbral del 5%:
   - Nivel Bajo (Menor a 2%): La plaga está controlada. No gastes en fumigación; solo
     mantén buena recolección (Re-Re) y trampas con alcohol.
   - Nivel Moderado (Entre 2% y 5%): ¡Ojo! Te estás acercando al límite económico.
     Prepara control biológico o revisión de focos calientes.
   - Nivel Crítico (Mayor a 5%): Superaste el Umbral de Daño Económico. Si no actúas
     ya, las pérdidas en cosecha y calidad de pergamino serán altas.

2. La regla de oro: Posición A/B (Afuera) vs. Posición C/D (Adentro):
   - Si el porcentaje de broca en posición A/B es 50% o más: El insecto está expuesto
     en el ombligo del grano. El programa te recomendará FUMIGAR (dirigido al foco),
     porque el producto sí le va a caer encima.
   - Si es menor al 50%: La mayoría de las brocas ya se metieron hasta la almendra.
     El programa te dirá "NO asperjar aún", porque ningún químico llega allá adentro y
     botarías la plata. En ese caso, la solución es hacer Re-Re sanitario urgente.

3. Datos operativos y Resumen General:
   - Bombas de 20 L: Te dice exactamente cuántas fumigadoras de espalda debes preparar
     para organizar los jornaleros del día.
   - Lote más crítico: En el resumen final, te señala cuál es el lote con mayor
     infestación para que mandes las cuadrillas a atender ese lote primero.
========================================================================================
"""

