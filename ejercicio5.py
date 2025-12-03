lista = ["a", 10, 5.7, True, "fin"]

try:
    indice = int(input("Ingresa un indice (0-4): "))
    print("Elemento:", lista[indice])
except ValueError:
    print("Error: Debes ingresar un numero.")
except IndexError:
    print("Error: Indice fuera de rango.")
