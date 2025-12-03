
class Persona:
    def __init__(self, nombre, edad, dni):
        self.nombre = nombre
        self.edad = edad
        self.dni = dni

    def presentarse(self):
        print(f"Hola, mi nombre es {self.nombre}, tengo {self.edad} años y mi DNI es {self.dni}.")

persona1 = Persona("María", 22, "73289415")
persona2 = Persona("Luis", 30, "81923467")

persona1.presentarse()
persona2.presentarse()
