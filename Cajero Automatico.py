saldo = 50000
opcion = 0

while opcion != 4:
    print(50*"=")
    print("CAJERO AUTOMÁTICO".center (50, "-"))
    print(50*"=")
    print("1. Consultar saldo")
    print("2. Ingresar dinero")
    print("3. Retirar dinero")
    print("4. Salir")
    print(50*"=")
    
    opcion = int(input("Seleccione una opción: "))

    match opcion:
        case 1:
            print(f"\nSu saldo actual es: ${saldo}")

        case 2:
            monto = float(input("\nIngrese la cantidad a depositar: $"))
            if monto <= 0:
                print("Error: No se pueden ingresar cantidades negativas o iguales a cero.")
            else:
                saldo += monto
                print(f"Depósito exitoso. Su nuevo saldo es: ${saldo}\n")

        case 3:
            monto = float(input("\nIngrese la cantidad a retirar: $"))
            if monto <= 0:
                print("Error: No se pueden retirar cantidades negativas o iguales a cero.")
            elif monto > saldo:
                print("Fondos insuficientes.")
            else:
                saldo -= monto
                print(f"Retiro exitoso. Su nuevo saldo es: ${saldo}")

        case 4:
            print("\nGracias por utilizar nuestros servicios. ¡Hasta luego!")

        case _:
            print("\nOpción inválida. Intente nuevamente.")


