## Fichero principal
import sys
import menu
import ui


if  __name__ == "__main__":
    if len(sys.argv)>1 and sys.argv[1] == "-t":     
        menu.iniciar()  # Llama a la función del menú principal desde el módulo menu.py
    else:
        app = ui.MainWindow()
        app.mainloop()