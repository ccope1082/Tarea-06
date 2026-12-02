# Ejercicio 1 - Preparación de una receta

# Entradas a Solicitar
Personas_Cantidad = int(input("Ingrese la cantidad de personas: "))
Arroz_Cantidad = float(input("Ingrese los gramos de arroz para 4 personas: "))
Carne_Cantidad = float(input("Ingrese los gramos de carne para 4 personas: "))
Salsa_Cantidad = float(input("Ingrese los mililitros de salsa para 4 personas: "))

# Proceso
Ajuste = Personas_Cantidad / 4

Arroz_Requerido = Arroz_Cantidad * Ajuste
Carne_Requerido = Carne_Cantidad * Ajuste
Salsa_Requerida = Salsa_Cantidad * Ajuste

# Salidas
print("\n=== Ingredientes necesarios ===")
print(f"Arroz: {Arroz_Requerido:.2f} gramos")
print(f"Carne: {Carne_Requerido:.2f} gramos")
print(f"Salsa: {Salsa_Requerida:.2f} mililitros")
