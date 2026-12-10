# --- PROGRAMA A ---
# Error: ValueError: The truth value of a Series is ambiguous. Use a.empty, a.bool(), a.item(), a.any() or a.all().
# Significado: En Pandas no se puede usar el operador 'and' para combinar series booleanas; se debe usar '&' y encerrar cada condición entre paréntesis.

altas = datos[(datos["altura_cm"] > 30) & (datos["dia"] > 7)]
print(altas)


# --- PROGRAMA B ---
# Error: TypeError: Cannot perform 'rand_' with a dtyped [int64] array and scalar of type [bool]
# Significado: Faltan los paréntesis alrededor de cada comparación; como '&' tiene mayor prioridad que '==' y '>=', Python intenta operar '"B" & datos["dia"]' primero.

b_tarde = datos[(datos["lote"] == "B") & (datos["dia"] >= 21)]
print(b_tarde)


# --- PROGRAMA C ---
# Error: NameError: name 'A' is not defined
# Significado: El valor A está escrito sin comillas, por lo que Python lo busca como el nombre de una variable en lugar de una cadena de texto ("A").

lote_a = datos[datos["lote"] == "A"]
print(lote_a)


# --- PROGRAMA D ---
# Error: KeyError: 'altura'
# Significado: La columna 'altura' no existe en el DataFrame; el nombre correcto de la columna en el CSV es 'altura_cm'.

print(datos["altura_cm"].mean())