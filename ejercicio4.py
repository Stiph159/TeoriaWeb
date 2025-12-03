while True:
    try:
        numero = int(input("Ingresa un numero entero: "))
        print("Numero ingresado:", numero)
        print("Cuadrado:", numero * numero)
        break
    except ValueError:
        print("Error: Ingresa solo numeros enteros.")
