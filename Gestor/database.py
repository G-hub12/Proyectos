## Fichero que controla los datos, y provee una interfaz para interactuar con los datos.
## Script que gestiona la información.
import csv
import config
class Libro:
    def __init__(self, titulo, autor, nota):
        self.titulo = titulo
        self.autor = autor
        self.nota  = nota
    def __str__(self):
        return f"{self.titulo} - {self.autor} - {self.nota}"
    

class Libros:

    lista = [] ## Referencia de la clase. 
    try:
        with open(config.DATABASE_PATH,'r', newline='\n') as fichero:
            reader = csv.reader(fichero, delimiter=';')
            for row in reader:
                if len(row) == 0:
                    continue  # Ignora filas vacías
                if len(row) == 3:
                    titulo, autor, nota = row
                    libro = Libro(titulo, autor, nota)
                    lista.append(libro)
                else:
                    print(f"Fila mal formateada: {row}")
    except Exception as e:
        print(f"Error al leer el fichero: {e}")

    @staticmethod

    def buscar(titulo):
        for libro in Libros.lista:
            if libro.titulo == titulo:
                return libro
        return None
    
    @staticmethod

    def crear(titulo, autor, nota):
        libro = Libros.buscar(titulo)
        if libro is None:
            libro = Libro(titulo, autor, nota)
            Libros.lista.append(libro)
            Libros.guardar()            
            return libro
        
        else:
            return libro.autor, libro.nota
        

    @staticmethod
    def modificar(titulo, nota):
        libro = Libros.buscar(titulo)
        if libro is not None:
            libro.nota = nota
            Libros.guardar()
            return libro
        else:
            print("Libro no encontrado.")
            return None        
    
    @staticmethod
    def eliminar(titulo):
        libro = Libros.buscar(titulo)
        if libro is not None:
            Libros.lista.remove(libro)
            Libros.guardar()
            return f"El libro {libro.titulo} se ha eliminado correctamente"
        else:
            print("Libro no encontrado.")
            return False

    @staticmethod
    def guardar():
        with open(config.DATABASE_PATH,'w', newline='\n') as fichero:
            writer = csv.writer(fichero, delimiter=';')
            for libro in Libros.lista:
                #print(type(libro),libro)
                writer.writerow((libro.titulo, libro.autor, libro.nota)) 
                print("El libro se ha guardado correctamente")


