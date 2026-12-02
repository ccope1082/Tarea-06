print("DISTRIBUCIÓN DEL PRESUPUESTO DE UN VIAJE")

# Datos que suministra el usuario
Costo_Transporte = float(input("Costo total del transporte: "))
Costo_Hospedaje = float(input("Costo total del hospedaje: "))
Costo_Alimentacion = float(input("Costo total de la alimentación: "))
Personas = int(input("Cantidad de personas: "))
Dias = int(input("Cantidad de días del viaje: "))

# Operaciones a realizar
Costo_Total = Costo_Transporte + Costo_Hospedaje + Costo_Alimentacion
Costo_Por_Persona = Costo_Total / Personas
Costo_Diario_Grupal = Costo_Total / Dias
Costo_Diario_Persona = Costo_Diario_Grupal / Personas

# Resultados
print("\n--- PRESUPUESTO DEL VIAJE ---")
print(f"Costo total del viaje: ₡{Costo_Total:,.2f}")
print(f"Costo del viaje por persona: ₡{Costo_Por_Persona:,.2f}")
print(f"Costo diario del grupo: ₡{Costo_Diario_Grupal:,.2f}")
print(f"Costo diario por persona: ₡{Costo_Diario_Persona:,.2f}")
