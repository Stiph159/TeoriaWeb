class Libro:
    def __init__(self, titulo, autor, paginas):
        self.titulo = titulo
        self.autor = autor
        self.paginas = paginas

    @staticmethod
    def es_extenso(libro):
        return libro.paginas > 300

libros = []

for i in range(3):
    t = input("Titulo del libro: ")
    a = input("Autor del libro: ")
    p = int(input("Paginas: "))
    libro = Libro(t, a, p)
    libros.append(libro)

for l in libros:
    print("Libro:", l.titulo, "- Extenso:", Libro.es_extenso(l))
