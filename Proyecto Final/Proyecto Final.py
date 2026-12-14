import math


# ---------- VALIDA LAS ENTRADAS DEL USUARIO ----------

def Leer_Decimal(Mensaje, Permitir_Cero=True):
    """Solicita un número decimal válido."""
    while True:
        try:
            Texto = input(Mensaje).strip().replace(",", ".")
            Valor = float(Texto)

            # RECHAZA VALORES NO VALIDOS PARA EL CODIGO.
            if not math.isfinite(Valor):
                print("Error: ingrese un número finito.")
            elif Valor < 0:
                print("Error: el valor no puede ser negativo.")
            elif Valor == 0 and not Permitir_Cero:
                print("Error: el valor debe ser mayor que cero.")
            else:
                return Valor

        except ValueError:
            print("Error: ingrese un número válido, por ejemplo 1500.50.")


def Leer_Entero(Mensaje, Minimo, Maximo=None):
    """Solicita un entero dentro del rango permitido."""
    while True:
        try:
            Valor = int(input(Mensaje))

            if Valor < Minimo:
                print(f"Error: el valor mínimo permitido es {Minimo}.")
            elif Maximo is not None and Valor > Maximo:
                print(f"Error: el valor máximo permitido es {Maximo}.")
            else:
                return Valor

        except ValueError:
            print("Error: ingrese un número entero válido.")


def Leer_Categorias(Cantidad):
    """Solicita nombres no vacíos y sin categorías duplicadas."""
    Categorias = []

    for Indice in range(Cantidad):
        while True:
            Nombre = input(
                f"Nombre de la categoría {Indice + 1}: "
            ).strip()

            if Nombre == "":
                print("Error: el nombre no puede estar vacío.")
                continue

            Repetida = False

            for Categoria in Categorias:
                if Nombre.casefold() == Categoria.casefold():
                    Repetida = True
                    break

            if Repetida:
                print("Error: esa categoría ya fue registrada.")
            else:
                Categorias.append(Nombre)
                break

    return Categorias


# ---------- REGISTRO Y CÁLCULO DE GASTOS ----------

def Registrar_Gastos(Cantidad_Dias, Categorias):
    """Construye una matriz: filas = días, columnas = categorías."""
    Gastos = []

    for Dia in range(Cantidad_Dias):
        print(f"\n--- REGISTRO DEL DÍA {Dia + 1} ---")
        Gastos_Del_Dia = []

        for Categoria in Categorias:
            Monto = Leer_Decimal(f"Gasto en {Categoria}: ")
            Gastos_Del_Dia.append(Monto)

        Gastos.append(Gastos_Del_Dia)

    return Gastos


def Calcular_Totales(Gastos, Cantidad_Categorias):
    """Calcula los totales mediante recorridos y acumuladores."""
    Totales_Dias = []
    Totales_Categorias = [0.0] * Cantidad_Categorias
    Gasto_Total = 0.0

    for Dia in range(len(Gastos)):
        Total_Dia = 0.0

        for Categoria in range(Cantidad_Categorias):
            Monto = Gastos[Dia][Categoria]

            Total_Dia += Monto
            Totales_Categorias[Categoria] += Monto

        Totales_Dias.append(Total_Dia)
        Gasto_Total += Total_Dia

    return Gasto_Total, Totales_Dias, Totales_Categorias


# ----------  ANÁLISIS DE LOS DATOS INGRESADOS ----------

def Mostrar_Extremos(Valores, Nombres, Tipo):
    """Encuentra máximos y mínimos, para motrar en el reporte final."""
    Mayor = Valores[0]
    Menor = Valores[0]

    for Valor in Valores:
        if Valor > Mayor:
            Mayor = Valor

        if Valor < Menor:
            Menor = Valor

    Nombres_Mayor = []
    Nombres_Menor = []

    for Indice in range(len(Valores)):
        if Valores[Indice] == Mayor:
            Nombres_Mayor.append(Nombres[Indice])

        if Valores[Indice] == Menor:
            Nombres_Menor.append(Nombres[Indice])

    print(
        f"{Tipo} con mayor gasto: "
        f"{', '.join(Nombres_Mayor)} -> {Mayor:.2f}"
    )

    print(
        f"{Tipo} con menor gasto: "
        f"{', '.join(Nombres_Menor)} -> {Menor:.2f}"
    )


def Mostrar_Resumen(
    Presupuesto,
    Categorias,
    Gasto_Total,
    Totales_Dias,
    Totales_Categorias
):
    """Presenta los indicadores y el análisis del periodo."""
    Cantidad_Dias = len(Totales_Dias)

    # El presupuesto y la cantidad de días son mayores que cero.
    Presupuesto_Restante = Presupuesto - Gasto_Total
    Porcentaje_Utilizado = Gasto_Total / Presupuesto * 100
    Promedio_Diario = Gasto_Total / Cantidad_Dias

    print("\n========== RESUMEN GENERAL ==========")
    print(f"Presupuesto inicial: {Presupuesto:.2f}")
    print(f"Gasto total del periodo: {Gasto_Total:.2f}")
    print(f"Presupuesto restante: {Presupuesto_Restante:.2f}")
    print(f"Porcentaje utilizado: {Porcentaje_Utilizado:.2f}%")
    print(f"Promedio de gasto diario: {Promedio_Diario:.2f}")

    if Gasto_Total > Presupuesto:
        Exceso = Gasto_Total - Presupuesto
        print(f"ALERTA: se superó el presupuesto por {Exceso:.2f}.")
    elif Gasto_Total == Presupuesto:
        print("Se utilizó exactamente todo el presupuesto.")
    else:
        print("El gasto se mantiene dentro del presupuesto.")

    print("\n--- TOTAL POR DÍA ---")
    Nombres_Dias = []

    for Dia in range(Cantidad_Dias):
        Nombre = f"Día {Dia + 1}"
        Nombres_Dias.append(Nombre)
        print(f"{Nombre}: {Totales_Dias[Dia]:.2f}")

    print("\n--- TOTAL POR CATEGORÍA ---")

    for Categoria in range(len(Categorias)):
        print(
            f"{Categorias[Categoria]}: "
            f"{Totales_Categorias[Categoria]:.2f}"
        )

    print("\n--- MAYORES Y MENORES GASTOS ---")

    Mostrar_Extremos(
        Totales_Dias,
        Nombres_Dias,
        "Día(s)"
    )

    Mostrar_Extremos(
        Totales_Categorias,
        Categorias,
        "Categoría(s)"
    )

    Dias_Sobre_Promedio = 0
    Dias_Sin_Gastos = 0

    for Total_Dia in Totales_Dias:
        if Total_Dia > Promedio_Diario:
            Dias_Sobre_Promedio += 1

        if Total_Dia == 0:
            Dias_Sin_Gastos += 1

    print(
        f"\nDías con gasto superior al promedio: "
        f"{Dias_Sobre_Promedio}"
    )
    print(f"Días sin gastos: {Dias_Sin_Gastos}")

    print("\n--- CATEGORÍAS CON MÁS DEL 40% DEL GASTO TOTAL ---")

    # Evita dividir entre cero si no hubo gastos.
    if Gasto_Total == 0:
        print("No se calculan porcentajes porque no hubo gastos.")
    else:
        Hay_Categoria_Destacada = False

        for Categoria in range(len(Categorias)):
            Porcentaje = (
                Totales_Categorias[Categoria] / Gasto_Total * 100
            )

            if Porcentaje > 40:
                print(
                    f"{Categorias[Categoria]}: "
                    f"{Porcentaje:.2f}% del gasto total."
                )
                Hay_Categoria_Destacada = True

        if not Hay_Categoria_Destacada:
            print("Ninguna categoría supera el 40% del gasto total.")


# ---------- CONSULTAS ----------

def Consultar_Dia(Gastos, Categorias, Totales_Dias):
    Dia = Leer_Entero(
        f"Indique el día que desea consultar (1-{len(Gastos)}): ",
        1,
        len(Gastos)
    )

    Indice_Dia = Dia - 1

    print(f"\n--- GASTOS DEL DÍA {Dia} ---")

    for Categoria in range(len(Categorias)):
        print(
            f"{Categorias[Categoria]}: "
            f"{Gastos[Indice_Dia][Categoria]:.2f}"
        )

    print(f"Total del día: {Totales_Dias[Indice_Dia]:.2f}")


def Consultar_Categoria(Gastos, Categorias, Totales_Categorias):
    print("\nCategorías disponibles:")

    for Indice in range(len(Categorias)):
        print(f"{Indice + 1}. {Categorias[Indice]}")

    Seleccion = Leer_Entero(
        "Seleccione el número de categoría: ",
        1,
        len(Categorias)
    )

    Indice_Categoria = Seleccion - 1

    print(f"\n--- GASTOS EN {Categorias[Indice_Categoria]} ---")

    for Dia in range(len(Gastos)):
        print(
            f"Día {Dia + 1}: "
            f"{Gastos[Dia][Indice_Categoria]:.2f}"
        )

    print(
        f"Total de la categoría: "
        f"{Totales_Categorias[Indice_Categoria]:.2f}"
    )


# ---------- MENU PRINCIPAL DEL SISTEMA----------

def Principal():
    print("====================================")
    print(" SISTEMA DE CONTROL DE GASTOS")
    print("====================================")
    print("Ingrese montos sin separadores de miles.")
    print("Para los decimales puede utilizar punto o coma.\n")

    Presupuesto = Leer_Decimal(
        "Presupuesto disponible para el periodo: ",
        Permitir_Cero=False
    )

    Cantidad_Dias = Leer_Entero(
        "Cantidad de días que registrará: ",
        1
    )

    Cantidad_Categorias = Leer_Entero(
        "Cantidad de categorías: ",
        1
    )

    Categorias = Leer_Categorias(Cantidad_Categorias)

    Gastos = Registrar_Gastos(
        Cantidad_Dias,
        Categorias
    )

    Gasto_Total, Totales_Dias, Totales_Categorias = Calcular_Totales(
        Gastos,
        Cantidad_Categorias
    )

    # Muestra los resultados después de registrar los gastos.
    Mostrar_Resumen(
        Presupuesto,
        Categorias,
        Gasto_Total,
        Totales_Dias,
        Totales_Categorias
    )

    while True:
        print("\n============== MENÚ ==============")
        print("1. Consultar los gastos de un día")
        print("2. Consultar los gastos de una categoría")
        print("3. Mostrar el resumen completo")
        print("4. Salir")

        Opcion = Leer_Entero(
            "Seleccione una opción: ",
            1,
            4
        )

        if Opcion == 1:
            Consultar_Dia(
                Gastos,
                Categorias,
                Totales_Dias
            )

        elif Opcion == 2:
            Consultar_Categoria(
                Gastos,
                Categorias,
                Totales_Categorias
            )

        elif Opcion == 3:
            Mostrar_Resumen(
                Presupuesto,
                Categorias,
                Gasto_Total,
                Totales_Dias,
                Totales_Categorias
            )

        else:
            print("\nGracias por utilizar el sistema. ¡Hasta pronto!")
            break


if __name__ == "__main__":
    Principal()
