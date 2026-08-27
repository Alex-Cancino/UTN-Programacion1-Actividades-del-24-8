#ejercicio 2
# Ejercicio — Punto de Venta (Fast Food)

total = 0
ejecutando = True

while True:
    print(50*"=")
    print("MENU".center(50, "-"))
    print(50*"=")
    print("1. Agregar Hamburguesa ($4500)")
    print("2. Agregar Papas Fritas ($2000)")
    print("3. Agregar Bebida ($1500)")
    print("4. Pagar el pedido")
    print("5. Cancelar pedido y salir")
    print(50*"=")
    
    opcion = int(input("Seleccione una opción: "))

    match opcion:
        case 1:
            total += 4500
            print(f"Hamburguesa agregada. Total actual: ${total}\n")

        case 2:
            total += 2000
            print(f"Papas Fritas agregadas. Total actual: ${total}\n")

        case 3:
            total += 1500
            print(f"Bebida agregada. Total actual: ${total}\n")

        case 4:
            if total == 0:
                print("El pedido está vacío. Agregue productos antes de pagar.\n")
            else:
                print(f"Total a pagar: ${total}\n")
                efectivo = float(input("Ingrese el efectivo recibido: $"))

                while efectivo < total:
                    print(f"Falta dinero. Total a pagar: ${total}")
                    efectivo += float(input("Ingrese más efectivo: $"))

                vuelto = efectivo - total
                print(f"Pago completado. Vuelto a entregar: ${vuelto}, Gracias por su compra!\n")
                total = 0

        case 5:
            print("Saliendo del sistema...")
            ejecutando = False

        case _:
            print("Opción inválida. Intente nuevamente.")