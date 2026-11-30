class FungicidaGota:
    def __init__(self, nombre_producto, ingrediente_activo, modo_accion, dosis_kg_l_ha, caldo_l_ha, costo_unidad):
        self.nombre_producto = nombre_producto
        self.ingrediente_activo = ingrediente_activo
        self.modo_accion = modo_accion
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


class LotePapa:
    def __init__(self, nombre_lote, variedad, area_ha, plantas_evaluadas, plantas_enfermas, severidad_pct, humedad_relativa, fungicida):
        self.nombre_lote = nombre_lote
        self.variedad = variedad
        self.area_ha = area_ha
        self.plantas_evaluadas = plantas_evaluadas
        self.plantas_enfermas = plantas_enfermas
        self.severidad_pct = severidad_pct
        self.humedad_relativa = humedad_relativa
        self.fungicida = fungicida

    def incidencia_pct(self):
        return (self.plantas_enfermas / self.plantas_evaluadas) * 100

    def area_afectada_ha(self):
        return self.area_ha * (self.incidencia_pct() / 100)

    def nivel_alerta(self):
        if self.severidad_pct < 5:
            return "Alerta Verde (Preventivo)"
        elif self.severidad_pct <= 20:
            return "Alerta Amarilla (Umbral de acción)"
        else:
            return "Alerta Roja (Epidemia activa)"

    def estrategia_recomendada(self):
        if self.severidad_pct > 20:
            return "Erradicación de focos + Fungicida sistémico curativo (rotar mecanismo)"
        elif self.severidad_pct >= 5 or self.humedad_relativa > 85:
            return "Aplicación de fungicida sistémico + protectante cada 5-7 días"
        else:
            return "Aplicación preventiva con fungicida protectante (Mancozeb/Clorotalonil)"

    def advertencia_producto(self):
        if (self.severidad_pct >= 5 or self.humedad_relativa > 85) and self.fungicida.modo_accion == "protectante":
            return "PRECAUCIÓN: Severidad/humedad alta para aplicar solo protectante; se sugiere mezclar con sistémico."
        return "Modo de acción acorde al estado epidemiológico del lote."

    def producto_total(self):
        return self.fungicida.producto_total(self.area_ha)

    def caldo_total_l(self):
        return self.fungicida.caldo_total_l(self.area_ha)

    def bombas_20l(self):
        return self.fungicida.bombas_20l(self.area_ha)

    def costo_total(self):
        return self.fungicida.costo_total(self.area_ha)

    def costo_por_ha(self):
        return self.costo_total() / self.area_ha


lotes = []

print("=== SISTEMA FITOPATOLÓGICO: GOTA DE LA PAPA (Phytophthora infestans) ===")

while True:
    print()
    while True:
        nombre_lote = input("Nombre del lote: ").strip()
        if nombre_lote != "":
            break
        print("Error: el nombre del lote no puede quedar vacío.")

    variedades_validas = ["diacol capiro", "pastusa suprema", "parda pastusa", "ica unica", "criolla colombia", "tuquerreña"]
    while True:
        variedad_in = input("Variedad (Diacol Capiro / Pastusa Suprema / Parda Pastusa / ICA Unica / Criolla Colombia / Tuquerreña): ").strip().lower()
        if variedad_in in variedades_validas:
            variedad = variedad_in.title()
            break
        print("Error: variedad no reconocida. Escribe exactamente una de las opciones mostradas.")

    while True:
        try:
            area_ha = float(input("Área del lote (ha): "))
            if area_ha > 0:
                break
            print("Error: el área debe ser mayor que 0.")
        except ValueError:
            print("Error: ingresa un número válido usando punto decimal (ej. 3.5).")

    while True:
        try:
            plantas_evaluadas = int(input("Número de plantas muestreadas: "))
            if plantas_evaluadas > 0:
                break
            print("Error: debes evaluar al menos 1 planta (número entero).")
        except ValueError:
            print("Error: ingresa un número entero sin decimales ni letras (ej. 100).")

    while True:
        try:
            plantas_enfermas = int(input("Plantas con síntomas de gota: "))
            if 0 <= plantas_enfermas <= plantas_evaluados:
                break
            print(f"Error: debe estar entre 0 y {plantas_evaluados} (total de plantas evaluadas).")
        except ValueError:
            print("Error: ingresa un número entero válido (ej. 12).")

    while True:
        try:
            severidad_pct = float(input("Severidad promedio en follaje (0 a 100): "))
            if not (0 <= severidad_pct <= 100):
                print("Error: la severidad debe estar entre 0 y 100.")
            elif plantas_enfermas == 0 and severidad_pct > 0:
                print("Error: si hay 0 plantas enfermas, la severidad debe ser 0.")
            elif plantas_enfermas > 0 and severidad_pct == 0:
                print("Error: si hay plantas enfermas, la severidad debe ser mayor que 0.")
            else:
                break
        except ValueError:
            print("Error: ingresa un número válido sin el símbolo % (ej. 12.5).")

    while True:
        try:
            humedad_relativa = float(input("Humedad relativa promedio (0 a 100): "))
            if 0 <= humedad_relativa <= 100:
                break
            print("Error: la humedad relativa debe estar entre 0 y 100.")
        except ValueError:
            print("Error: ingresa un número válido sin el símbolo % (ej. 88).")

    while True:
        nombre_producto = input("Nombre comercial del fungicida: ").strip()
        if nombre_producto != "":
            break
        print("Error: el nombre del fungicida no puede quedar vacío.")

    while True:
        ingrediente_activo = input("Ingrediente activo: ").strip()
        if ingrediente_activo != "":
            break
        print("Error: el ingrediente activo no puede quedar vacío.")

    while True:
        modo_accion = input("Modo de acción (protectante / sistemico): ").strip().lower()
        if modo_accion in ["protectante", "sistemico"]:
            break
        print("Error: escribe exactamente 'protectante' o 'sistemico' (sin tildes).")

    while True:
        try:
            dosis_kg_l_ha = float(input("Dosis comercial (kg o L / ha): "))
            if dosis_kg_l_ha > 0:
                break
            print("Error: la dosis debe ser mayor que 0.")
        except ValueError:
            print("Error: ingresa un número válido usando punto decimal (ej. 2.5).")

    while True:
        try:
            caldo_l_ha = float(input("Volumen de caldo de aplicación (L / ha): "))
            if caldo_l_ha > 0:
                break
            print("Error: el volumen de caldo debe ser mayor que 0.")
        except ValueError:
            print("Error: ingresa un número válido (ej. 500).")

    while True:
        try:
            costo_unidad = float(input("Costo por kg o L de fungicida ($): "))
            if costo_unidad > 0:
                break
            print("Error: el costo debe ser mayor que 0.")
        except ValueError:
            print("Error: ingresa el precio sin signo $ ni puntos de miles (ej. 85000).")

    fungicida = FungicidaGota(nombre_producto, ingrediente_activo, modo_accion, dosis_kg_l_ha, caldo_l_ha, costo_unidad)
    lote = LotePapa(nombre_lote, variedad, area_ha, plantas_evaluadas, plantas_enfermas, severidad_pct, humedad_relativa, fungicida)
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
area_afectada_total = 0
suma_incidencia = 0
producto_acumulado = 0
caldo_acumulado = 0
costo_acumulado = 0
lote_critico = lotes[0]

for lote in lotes:
    incidencia = lote.incidencia_pct()
    area_afec = lote.area_afectada_ha()
    prod_tot = lote.producto_total()
    caldo_tot = lote.caldo_total_l()
    bombas = lote.bombas_20l()
    costo = lote.costo_total()
    costo_ha = lote.costo_por_ha()

    print()
    print("=== DIAGNÓSTICO Y PRESCRIPCIÓN FITOSANITARIA ===")
    print("Lote:", lote.nombre_lote, f"({lote.variedad})")
    print("Área total (ha):", lote.area_ha, f"| Área afectada estimada (ha): {round(area_afec, 2)}")
    print("Incidencia (%):", round(incidencia, 1))
    print("Severidad en follaje (%):", lote.severidad_pct)
    print("Estado epidemiológico:", lote.nivel_alerta())
    print("Estrategia recomendada:", lote.estrategia_recomendada())
    print("Producto asignado:", lote.fungicida.nombre_producto, f"[{lote.fungicida.ingrediente_activo} - {lote.fungicida.modo_accion}]")
    print("Validación técnica del insumo:", lote.advertencia_producto())
    print("Cantidad de producto (kg o L):", round(prod_tot, 2))
    print("Volumen de mezcla (L):", round(caldo_tot, 1), f"(~{round(bombas, 1)} bombas de 20 L)")
    print("Costo total aplicación ($):", round(costo))
    print("Costo por hectárea ($):", round(costo_ha))

    area_total += lote.area_ha
    area_afectada_total += area_afec
    suma_incidencia += incidencia
    producto_acumulado += prod_tot
    caldo_acumulado += caldo_tot
    costo_acumulado += costo

    if lote.severidad_pct > lote_critico.severidad_pct:
        lote_critico = lote

incidencia_promedio = suma_incidencia / len(lotes)

print()
print("=== RESUMEN FITOSANITARIO GENERAL ===")
print("Lotes monitoreados:", len(lotes))
print("Área total evaluada (ha):", round(area_total, 2))
print("Área total con presencia de gota (ha):", round(area_afectada_total, 2))
print("Incidencia promedio en finca (%):", round(incidencia_promedio, 1))
print("Lote más crítico (mayor severidad):", lote_critico.nombre_lote, f"({lote_critico.severidad_pct}%)")
print("Total fungicida requerido (kg o L):", round(producto_acumulado, 2))
print("Volumen total de caldo (L):", round(caldo_acumulado, 1))
print("Costo total de control ($):", round(costo_acumulado))
print("Costo promedio por hectárea ($):", round(costo_acumulado / area_total))

"""
========================================================================================
GUÍA RÁPIDA: SISTEMA DE CONTROL DE GOTA EN PAPA (Phytophthora infestans)
========================================================================================

¿PARA QUÉ SIRVE ESTE PROGRAMA?
Este programa te ayuda a revisar el estado de la gota en tus lotes de papa y a calcular
exactamente cuánto fungicida, cuánta agua y cuánto dinero necesitas para fumigar.

Al meter los datos de cada lote, el programa hace las cuentas por ti y te dice:
  1. Qué porcentaje del lote está enfermo (Incidencia) y cuántas hectáreas afecta.
  2. Qué tan grave es el problema (Alerta Verde, Amarilla o Roja).
  3. Qué tipo de fumigación hacer y si el producto que elegiste sí sirve para ese caso.
  4. Cuántos kilos o litros de fungicida comprar y cuántas bombas de 20 L se van a gastar.
  5. Cuánto cuesta fumigar ese lote y el resumen total de toda la finca.

----------------------------------------------------------------------------------------
REGLAS SENCILLAS PARA METER LOS DATOS (¡LÉELAS ANTES DE EMPEZAR!)
Si te equivocas escribiendo algo, el programa te avisará y te dejará corregirlo:
  - Decimales con PUNTO: Escribe 2.5 (nunca uses coma como 2,5).
  - Precios limpios: Escribe 85000 (sin signo $ y sin puntos de miles).
  - Porcentajes sin símbolo: Escribe solo el número, por ejemplo 80 (no 80%).
  - Palabras exactas: Cuando te den opciones entre paréntesis, escríbelas igual y sin tildes.

----------------------------------------------------------------------------------------
¿QUÉ TE VA A PEDIR EL PROGRAMA PASO A PASO?

1. Datos de tu lote en campo:
   - Nombre del lote: Cómo llamas al terreno (ej. "El Mirador").
   - Variedad: Escribe una de estas opciones: Diacol Capiro, Pastusa Suprema,
     Parda Pastusa, ICA Unica, Criolla Colombia o Tuquerreña.
   - Área (ha): Cuántas hectáreas mide el lote (ej. 3.5).
   - Plantas muestreadas: Cuántas matas revisaste en total (ej. 100).
   - Plantas con síntomas: Cuántas de esas matas tenían manchas de gota (ej. 12).
   - Severidad (0 a 100): Qué tanto daño promedio tienen las hojas enfermas (ej. 15).
     *Nota: Si pusiste 0 plantas enfermas, la severidad debe ser 0.*
   - Humedad relativa (0 a 100): Humedad del ambiente en tu zona (ej. 85).

2. Datos del fungicida que vas a aplicar:
   - Nombre comercial: Cómo se llama el producto (ej. "Ridomil Gold").
   - Ingrediente activo: Qué químico trae por dentro (ej. "Metalaxil + Mancozeb").
   - Modo de acción: Escribe "protectante" (si solo protege por fuera) o "sistemico"
     (si entra a la planta y cura).
   - Dosis (kg o L / ha): Cuánto producto se echa por hectárea según la etiqueta (ej. 2.5).
   - Volumen de caldo (L / ha): Cuántos litros de agua gastas por hectárea (ej. 500).
   - Costo ($): Cuánto vale 1 kilo o 1 litro de ese fungicida (ej. 85000).

3. Para terminar:
   - ¿Monitorear otro lote? (s / n): Escribe "s" si vas a meter otro lote, o "n" si ya
     terminaste y quieres ver todos los resultados y cuentas finales.

----------------------------------------------------------------------------------------
¿CÓMO INTERPRETAR LOS RESULTADOS QUE ARROJA EL PROGRAMA?

1. Incidencia vs. Severidad (No significan lo mismo):
   - Incidencia (%): Es qué tan regada está la enfermedad en el lote (ej. 30% significa
     que 3 de cada 10 matas tienen gota). El "Área afectada estimada" te traduce ese
     porcentaje a hectáreas reales enfermas.
   - Severidad (%): Es qué tan comida o quemada está cada mata por el hongo. Es el
     dato más importante para decidir con qué fuerza fumigar.

2. Semáforo de Alertas Epidemiológicas:
   - Alerta Verde (Severidad menor a 5%): El lote está sano o apenas empezando. Basta
     con fumigar de forma preventiva usando un fungicida protectante (de contacto).
   - Alerta Amarilla (Severidad entre 5% y 20%, o humedad mayor a 85%): ¡Cuidado! El
     clima húmedo acelera el hongo y ya cruzaste el umbral de daño. Debes aplicar una
     mezcla de fungicida sistémico + protectante cada 5 a 7 días.
   - Alerta Roja (Severidad mayor a 20%): Epidemia activa. Hay que eliminar focos muy
     dañados y aplicar un sistémico curativo fuerte, rotando ingredientes activos para
     no crear resistencia.

3. Validación técnica del insumo:
   - Si estás en Alerta Amarilla o Roja y metiste un producto "protectante", el sistema
     te lanzará una PRECAUCIÓN porque un producto de contacto solo no alcanza a frenar
     una infección que ya avanzó.

4. Datos operativos y Resumen General:
   - Bombas de 20 L: Te dice exactamente cuántas fumigadoras de espalda debes preparar
     para organizar el trabajo de los jornaleros en campo.
   - Lote más crítico: En el resumen final, te señala cuál es el lote con mayor
     severidad para que mandes a fumigar ese primero antes de que se pierda.
========================================================================================
"""