# Clase de libro
class Libro:
    def __init__(self, nombre, fecha_publicacion, paginas, autor, genero): #atributos necesarios de la clase libro
        self.nombre = nombre # crear atributo de nombre
        self.fecha_publicacion = fecha_publicacion # crear atributo de fecha de publicacion
        self.paginas = paginas # crear atributo de paginas
        self.autor = autor # Llamar a la clase autor para usar sus datos
        self.genero = genero # crear atributo de genero literario

    def __str__(self): # Metodo para representacion textual, genera un texto con toda la informacion del libro
        return f"'{self.nombre}' ({self.fecha_publicacion}, {self.genero}, {self.paginas} páginas), por {self.autor.nombre}"   #f-string para escribir cadena de texto con variables

# Clase de autor
class Autor:
    def __init__(self, nombre, nacionalidad, fecha_nacimiento): # atributos necesarios de la clase autor
        self.nombre = nombre # crear atributo de nombre
        self.nacionalidad = nacionalidad # crear atributo de nacionalidad
        self.fecha_nacimiento = fecha_nacimiento #crear atributo de fecha de nacimiento 

    def __str__(self): # Metodo para representacion textual, genera un texto con toda la informacion del autor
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
    
# finalizacion de programa, a partir de aqui se realizan pruebas || chatGPT

if __name__ == "__main__": # variable especial para ejecutar el archivo desde la consola
    # Crear una instancia de la biblioteca
    biblioteca = Biblioteca()

    # Crear autores
    autor1 = Autor("Kristopher Rodas", "Salvadoreño", "1998-06-25") # ejemplo 1
    autor2 = Autor("Gabriel García Márquez", "Colombiano", "1927-03-06") # ejemplo 2

    # Agregar autores a la biblioteca
    biblioteca.agregar_autor(autor1) # agregar ejemplo 1 a la memoria
    biblioteca.agregar_autor(autor2) # agregar ejemplo 2 a la memoria

    # Crear libros
    libro1 = Libro("Imaginaria", "2022", 368, autor1, "Ficción") # ejemplo 1
    libro2 = Libro("Cien años de soledad", "1967", 417, autor2, "Realismo Mágico") # ejemplo 2

    # Agregar libros a la biblioteca
    biblioteca.agregar_libro(libro1) # agregar ejemplo 1 a la memoria
    biblioteca.agregar_libro(libro2) # agregar ejemplo 2 a la memoria

    # Buscar libros por autor
    nombre_buscado = "Gabriel García Márquez" # aqui va el autor que queremos buscar
    resultados = biblioteca.buscar_libros_por_autor(nombre_buscado)

    if resultados: # condicional para devolver un texto con el resultado de la busqueda
        print(f"Libros de {nombre_buscado}:")
        for libro in resultados:
            print("-", libro)
    else: # condicional para devolver un texto si no hay resultados en la busqueda
        print("No se encontraron libros de ese autor.")