# Ejercicio 3
#Crear un programa que pida continuamente la temperatura y la valide

temperatura = 0.0
bucle = True

while bucle:
    print("HORNO".center(34, "-"))
    temperatura = input("Ingrese la temperatura del horno: ")

    if temperatura == "":
        print("No puede ingresar un caracter en blanco")
    elif temperatura == "FIN":
        break
    #elif not temperatura.isdigit():
    #    print("No puede ingresar texto")
    elif not (temperatura.replace(".", "", 1).isdigit() and temperatura.count(".") <= 1):
        print("No puede ingresar caracteres")
    else:
        temperatura = float(temperatura)
        if temperatura < 100.0 or temperatura > 500.0:
            print("¡ADVERTENCIA! Temperatura fuera de rango")
        elif temperatura > 100.0 or temperatura < 500.0:
            print(f"Su temperatura actual es {temperatura}")