# Clase de libro
class Libro:
    def __init__(self, nombre, fecha_publicacion, paginas, autor): #atributos necesarios de la clase libro
        self.nombre = nombre # crear atributo de nombre
        self.fecha_publicacion = fecha_publicacion # crear atributo de fecha de publicacion
        self.paginas = paginas # crear atributo de paginas
        self.autor = autor # Llamar a la clase autor para usar sus datos

    def __str__(self): # Metodo para representacion textual
        return f"'{self.nombre}' ({self.fecha_publicacion}, {self.paginas} páginas), por {self.autor.nombre}"   #f-string para escribir cadena de texto con variables

# Clase de autor
class Autor:
    def __init__(self, nombre, nacionalidad, fecha_nacimiento): # atributos necesarios de la clase autor
        self.nombre = nombre # crear atributo de nombre
        self.nacionalidad = nacionalidad # crear atributo de nacionalidad
        self.fecha_nacimiento = fecha_nacimiento #crear atributo de fecha de nacimiento 

    def __str__(self): # Metodo para representacion textual
        return f"{self.nombre} ({self.nacionalidad}, nacido en {self.fecha_nacimiento})" #f-string para escribir cadena de texto con variables
    
# Clase de biblioteca
class Biblioteca:
    def __init__(self): # se crea una clase vacia, pues recibe datos desde los metodos   
        self.libros = [] # lista vacia para almacenar libros
        self.autores = [] # lista vacia para almacenar autores

    def agregar_autor(self, autor): # metodo para agregar autores en la lista
        self.autores.append(autor)

    def agregar_libro(self, libro): # metodo para agregar libros en la lista
        self.libros.append(libro)
    
    def buscar_libros_por_autor(self, nombre_autor): # metodo para buscar libros en la biblioteca y devuelva una lista con los resultados
        resultados = [] # lista vacia para guardar libros que coincuden con el autor
        for libro in self.libros: # recorre los libros almacenados  en la biblioteca
            if libro.autor.nombre == nombre_autor: # compara si el autor del libro coincide con la busqueda
                resultados.append(libro) 
        return resultados # muestra los resultados de la busqueda
    
# finalizacion de programa, a partir de aqui se realizan pruebas // pendiente entender esto

if __name__ == "__main__":
    # Crear una instancia de la biblioteca
    biblioteca = Biblioteca()

    # Crear autores
    autor1 = Autor("Isabel Allende", "Chilena", "1942-08-02")
    autor2 = Autor("Gabriel García Márquez", "Colombiano", "1927-03-06")

    # Agregar autores a la biblioteca
    biblioteca.agregar_autor(autor1)
    biblioteca.agregar_autor(autor2)

    # Crear libros
    libro1 = Libro("La casa de los espíritus", "1982", 368, autor1)
    libro2 = Libro("Cien años de soledad", "1967", 417, autor2)

    # Agregar libros a la biblioteca
    biblioteca.agregar_libro(libro1)
    biblioteca.agregar_libro(libro2)

    # Buscar libros por autor
    nombre_buscado = "Gabriel García Márquez"
    resultados = biblioteca.buscar_libros_por_autor(nombre_buscado)

    if resultados:
        print(f"Libros de {nombre_buscado}:")
        for libro in resultados:
            print("-", libro)
    else:
        print("No se encontraron libros de ese autor.")