try:
    with open("datos.txt", "r") as archivo:
        lineas = archivo.readlines()
        for linea in lineas:
            print(linea.strip())
        print("Total de usuarios:", len(lineas))
except FileNotFoundError:
    print("Error: El archivo no existe.")
