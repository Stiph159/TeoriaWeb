class Empleado:
    def __init__(self, nombre, sueldo):
        self.nombre = nombre
        self.sueldo = sueldo

    def mostrar_info(self):
        print("Empleado:", self.nombre, "- Sueldo:", self.sueldo)

class Gerente(Empleado):
    def __init__(self, nombre, sueldo, departamento):
        super().__init__(nombre, sueldo)
        self.departamento = departamento

    def mostrar_info(self):
        print("Gerente:", self.nombre, "- Sueldo:", self.sueldo, "- Departamento:", self.departamento)

empleado1 = Empleado("Juan", 1500)
gerente1 = Gerente("Ana", 3000, "Ventas")

empleado1.mostrar_info()
gerente1.mostrar_info()
