nombre = input("Ingresa tu nombre: ")
edad = input("Ingresa tu edad: ")

with open("datos.txt", "a") as archivo:
    archivo.write(f'Nombre: "{nombre}", Edad: "{edad}"\n')

print("Datos guardados correctamente")
