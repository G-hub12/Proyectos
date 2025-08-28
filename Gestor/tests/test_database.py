import unittest
import database as db
import copy
import config
import csv

class TestDatabase(unittest.TestCase):
    def setUp(self):
        db.Libros.lista = [db.Libro("Crimen y Castigo","F. Dostoievski", "Leyendo"), 
                           db.Libro("El conde de Montecristo", "A. Dumas", 9.3),
                           db.Libro("Antifrágil", "N.Taleb", 9)]
    def test_buscar(self):
        libro_existente = db.Libros.buscar("Crimen y Castigo")
        self.assertIsNotNone(libro_existente)
        libro_noexistente = db.Libros.buscar("Libro Inexistente")
        self.assertIsNone(libro_noexistente)
    
    def test_crear(self):
        nuevo_libro = db.Libros.crear("El Cisne Negro","N.Taleb", 9.8)
        self.assertEqual(len(db.Libros.lista), 4)
        self.assertEqual(nuevo_libro.titulo, "El Cisne Negro")
        self.assertEqual(nuevo_libro.autor, "N.Taleb")
        self.assertEqual(nuevo_libro.nota, 9.8)
    
    def test_modificar(self):
        libro_a_modificar = copy.copy(db.Libros.modificar("Crimen y Castigo","Leyendo"))
        libro_modificado = db.Libros.modificar("Crimen y Castigo", 8.8)
        self.assertEqual(libro_modificado.nota, 8.8)
        
    def test_eliminar(self):
        libro_eliminado = db.Libros.eliminar("Crimen y Castigo")
        libro_buscar = db.Libros.buscar("Crimen y Castigo")
        self.assertIsNone(libro_buscar)

## Estas pruebas unitarias comprueban la funcionalidad de la gestión de los datos
# y ahora podemos desarrollar las funcionalidades al rededor de esta base Libro/Libros.

    ## Comprobación de la persistencia de los datos en el caso de las pruebas:

    def test_persistencia_csv(self):
        db.Libros.eliminar("Crimen y Castigo")
        db.Libros.eliminar("Antifrágil")
        db.Libros.modificar("El conde de Montecristo", "10")
        titulo, autor, nota = None, None, None
        with open(config.DATABASE_PATH, newline='\n') as fichero:
            reader = csv.reader(fichero, delimiter = ';')
            titulo, autor, nota = next(reader)
        
        self.assertEqual(titulo,"El conde de Montecristo")
        self.assertEqual(autor, "A. Dumas")
        self.assertEqual(nota, "10")
