def mi_decorador(func):
    """Decorador que permite saludar a los clientes de la Farmacia
        y decirles que aguarden a que sean atendidos."""
    def wrapper(perfumeria, farmacia, cosmetica):
        print("Bienvenido a la Farmacia Curalotodo.")
        resultado = func(perfumeria, farmacia, cosmetica)
        
        # Solo si NO es salir (4) y NO es opción inválida
        if resultado in [1, 2, 3]:
            print("Aguarde a ser atendido.")
        elif resultado == 4:
            print("Gracias por visitar la Farmacia Curalotodo.")
            
        return resultado
    return wrapper
def generador_perfumeria():
    num = 0
    while num < 100:
        yield num
        num +=1
        if num == 99:
            num = 0

def generador_farmacia():
    num = 0
    while num < 100:
        yield num
        num +=1
        if num == 99:
            num = 0
def generador_cosmetica():
    num = 0
    while num < 100:
        yield num
        num +=1
        if num == 99:
            num = 0


