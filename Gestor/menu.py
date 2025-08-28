## Interfaz que une el run con la base de datos.
import os
import helpers 
import database as db
def iniciar():
    while True:
        helpers.limpiar_pantalla()
        print("======================")
        print("  GESTIÓN DE LIBROS  ")
        print("======================")
        print("[1] Buscar libro: ")
        print("[2] Añadir libro: ")
        print("[3] Modificar libro: ")
        print("[4] Eliminar libro: ")
        print("[5] Listar libros: ")
        print("[0] Salir")
        print("======================")
        opcion = input("Seleccione una opción: ")
        helpers.limpiar_pantalla()
        if opcion == "1":
            print("Buscando libro...")
            titulo = helpers.leer_texto(1, 100, "Ingrese el título del libro a buscar:")
            libro = db.Libros.buscar(titulo)
            if libro:
                print(f"Libro encontrado: {libro}")
            else:
                print("Libro no encontrado.")
        elif opcion == "2":
            print("Creando libro...")
            titulo = helpers.leer_texto(1, 100, "Ingrese el título del libro:")
            autor = helpers.leer_texto(1, 100, "Ingrese el autor del libro:")
            nota = helpers.leer_texto(1, 100, "Ingrese la nota del libro:")
            libro = db.Libros.crear(titulo, autor, nota)
            if libro:
                print(f"Libro creado: {libro}")
            else:
                print("Error al crear el libro.")
        elif opcion == "3":
            print("Modificando libro...")
            libro = helpers.leer_texto(1, 100, "Ingrese el título del libro a modificar:")
            print(db.Libros.buscar(libro)) if db.Libros.buscar(libro) is not None else print("Libro no encontrado.")
            nota = input("Ingrese la nueva nota del libro: ")
            libro_modificado = db.Libros.modificar(libro, nota)
            if libro_modificado:
                print(f"Libro modificado: {libro_modificado}")
            else:
                print("Error al modificar el libro.")
        elif opcion == "4":
            print("Eliminando libro...")
            titulo = helpers.leer_texto(1, 100, "Ingrese el título del libro a eliminar:")
            libro_eliminado = db.Libros.eliminar(titulo)
            if libro_eliminado:
                print(f"Libro eliminado: {libro_eliminado}")
            else:
                print("Error al eliminar el libro.")
        elif opcion == "5":
            print("Listando libros...")
            for libro in db.Libros.lista:
                print(libro)
        elif opcion == "0":
            print("Saliendo...")
            break
        else:
            print("Opción no válida. Intente de nuevo.")
        
        input("Presione Enter para continuar...")