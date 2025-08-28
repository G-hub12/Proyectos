import numeros

@numeros.mi_decorador
def mostrar_menu(perfumeria, farmacia, cosmetica):
    n = int(input('¿A qué sección desea dirigirse?\n[1] Perfumeria\n[2] Farmacia\n[3] Cosmética\n[4] Salir\n'))
    if n == 1:
        print(f"Tu turno es P-{next(perfumeria)}")
    elif n == 2:
        print(f"Tu turno es F-{next(farmacia)}")
    elif n == 3:
        print(f"Tu turno es C-{next(cosmetica)}")
    elif n == 4:
        print("Saliste del menú. Vuelva pronto.")
    else:
        print("No existe esa sección.")
        return 0  # Para opciones inválidas
    return n

def funcion_principal():
    n = 0
    generador = numeros.generador_perfumeria()
    generador1 = numeros.generador_farmacia()
    generador2 = numeros.generador_cosmetica()
    while n != 4:
        n = mostrar_menu(generador, generador1, generador2)

funcion_principal()