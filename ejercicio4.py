
class Libro:
    def __init__(self, titulo, autor, anio):
        self.titulo = titulo
        self.autor = autor
        self.anio = anio
        self.disponible = True

    def prestar(self):
        if self.disponible:
            self.disponible = False
            print(f"Libro '{self.titulo}' prestado correctamente.")
        else:
            print(f"El libro '{self.titulo}' ya está prestado.")

    def devolver(self):
        self.disponible = True
        print(f"Libro '{self.titulo}' devuelto.")

    def __str__(self):
        estado = "Disponible" if self.disponible else "Prestado"
        return f"{self.titulo} | {self.autor} | {self.anio} | {estado}"


class LibroDigital(Libro):
    def __init__(self, titulo, autor, anio, formato, tamanioMB):
        super().__init__(titulo, autor, anio)
        self.formato = formato
        self.tamanioMB = tamanioMB

    def prestar(self):
        print(f"Libro digital '{self.titulo}' disponible (no se presta físicamente).")

    def __str__(self):
        return (f"{self.titulo} | {self.autor} | {self.anio} | "
                f"Digital ({self.formato}, {self.tamanioMB}MB)")


class Biblioteca:
    def __init__(self):
        self.libros = []

    def agregar_libro(self, libro):
        self.libros.append(libro)

    def listar_libros(self):
        print("\nLISTA DE LIBROS")
        for libro in self.libros:
            print(libro)

    def buscar_por_autor(self, autor):
        print(f"\nLIBROS DEL AUTOR: {autor}")
        encontrados = False
        for libro in self.libros:
            if libro.autor.lower() == autor.lower():
                print(libro)
                encontrados = True
        if not encontrados:
            print("No se encontraron libros de ese autor.")

    def prestar_libro(self, titulo):
        for libro in self.libros:
            if libro.titulo.lower() == titulo.lower():
                libro.prestar()
                return
        print("Libro no encontrado.")
        
biblioteca = Biblioteca()

libro1 = Libro("Cien años de soledad", "Gabriel García Márquez", 1967)
libro2 = Libro("Don Quijote de la Mancha", "Miguel de Cervantes", 1605)
libro3 = Libro("La ciudad y los perros", "Mario Vargas Llosa", 1963)

libro4 = LibroDigital("Python Básico", "Juan Pérez", 2022, "PDF", 5)
libro5 = LibroDigital("Aprendiendo Java", "Ana Torres", 2021, "EPUB", 3)

biblioteca.agregar_libro(libro1)
biblioteca.agregar_libro(libro2)
biblioteca.agregar_libro(libro3)
biblioteca.agregar_libro(libro4)
biblioteca.agregar_libro(libro5)

biblioteca.listar_libros()

biblioteca.prestar_libro("Cien años de soledad")

for _ in range(5):
    biblioteca.prestar_libro("Python Básico")

biblioteca.prestar_libro("Cien años de soledad")

biblioteca.buscar_por_autor("Mario Vargas Llosa")