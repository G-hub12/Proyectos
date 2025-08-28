import os
import platform

def limpiar_pantalla(): os.system("cls") if platform.system() == "Windows" else os.system("clear")

def leer_texto(longitud_min=0, longitud_max=100, mensaje=None):
    print(mensaje) if mensaje else None
    while True:
        texto = input("Ingrese el texto: ")
        if longitud_min <= len(texto) <= longitud_max:
            return texto
        else:
            print(f"El texto debe tener entre {longitud_min} y {longitud_max} caracteres. Intente de nuevo.")

def titulo_valido(tit, lista):
    for libro in lista:
        if libro.titulo == tit:
            print("Este título ya está almacenado")
            return False
    return True
    
            