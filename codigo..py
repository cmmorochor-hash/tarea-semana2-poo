class Libro:
    def __init__(self, titulo, autor, paginas, disponible=True):
        self.titulo = titulo
        self.autor = autor
        self.paginas = paginas
        self.disponible = disponible

    def mostrar_informacion(self):
        estado = "Disponible" if self.disponible else "Prestado"
        print(f"Titulo: {self.titulo} | Autor: {self.autor} | Paginas: {self.paginas} | Estado: {estado}")

    def prestar(self):
        if self.disponible:
            self.disponible = False
            print(f"Se presto '{self.titulo}'.")
        else:
            print(f"'{self.titulo}' ya esta prestado.")

    def devolver(self):
        if not self.disponible:
            self.disponible = True
            print(f"Se devolvio '{self.titulo}'.")
        else:
            print(f"'{self.titulo}' ya estaba disponible.")


def main():
    libro1 = Libro("Cien anos de soledad", "Gabriel Garcia Marquez", 471)
    libro2 = Libro("Clean Code", "Robert C. Martin", 464)

    libro1.mostrar_informacion()
    libro2.mostrar_informacion()

    libro1.prestar()
    libro2.prestar()
    libro1.devolver()

    libro1.mostrar_informacion()
    libro2.mostrar_informacion()


if __name__ == "__main__":
    main()