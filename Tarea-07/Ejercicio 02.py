# Ejercicio 2 - Costo de impresión de materiales

# Entrada de datos
Afiches = int(input("Ingrese la cantidad de afiches a imprimir: "))
Precio_Afiche = float(input("Ingrese el precio de impresión por afiche: "))

Volantes = int(input("Ingrese la cantidad de volantes a imprimir: "))
Precio_Volante = float(input("Ingrese el precio de impresión por volante: "))

Porcentaje_Impuesto = float(input("Ingrese el porcentaje de impuesto (%): "))

# Procesos para validar resultados

Costo_Afiches = Afiches * Precio_Afiche
Costo_Volantes =Volantes * Precio_Volante
Subtotal = Costo_Afiches + Costo_Volantes
Impuesto = Subtotal * (Porcentaje_Impuesto / 100)
Total_Pagar = Subtotal + Impuesto

# Salidas
print("\n----- RESULTADOS -----")
print(f"Costo total de los afiches: ₡{Costo_Afiches:.2f}")
print(f"Costo total de los volantes: ₡{Costo_Volantes:.2f}")
print(f"Subtotal de la impresión: ₡{Subtotal:.2f}")
print(f"El {Porcentaje_Impuesto:.2f} de impuesto es de: ₡{Impuesto:.2f}")
print(f"Total por pagar: ₡{Total_Pagar:.2f}")
