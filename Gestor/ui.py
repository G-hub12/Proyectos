## Equivalente al menú de consola, pero en forma de interfaz gráfica.

from tkinter import *
from tkinter import ttk
import helpers
import database as db
from tkinter.messagebox import askokcancel, WARNING

class CentreWidgetMixing:
     def center(self):
        self.update()
        w = self.winfo_width()
        h = self.winfo_height()
        ws = self.winfo_screenwidth()
        hs = self.winfo_screenheight()
        x = int(ws/2-w/2)
        y = int (hs/2-h/2)
        self.geometry(f"{ws}x{hs}+{x}+{y}")

class CreateClientWindow(Toplevel, CentreWidgetMixing):
    def __init__(self, parent):
        super().__init__(parent)
        self.title("Añadir libro")
        self.build()
        self.center()
        self.transient(parent)
        self.grab_set()

    def build(self):
        frame = Frame(self)
        frame.pack(padx=20, pady=10)
        Label(frame, text= "Titulo").grid(row = 0, column = 0)
        Label(frame, text = "Autor").grid(row = 0, column= 1)
        Label(frame, text = "Nota").grid (row=0,column=2)
    
        titulo = Entry(frame)
        titulo.grid(row=1, column=0)
        titulo.bind("<KeyRelease>", lambda event: self.validate(event, 0))
        autor = Entry(frame)
        autor.grid(row = 1, column=1)
        autor.bind("<KeyRelease>", lambda event: self.validate(event, 1))
        nota = Entry(frame)
        nota.grid (row=1, column=2)
        nota.bind("<KeyRelease>", lambda event: self.validate(event, 2))
        frame = Frame(self)
        frame.pack(pady=10)

        self.crear = Button(frame, text="Crear", command=self.create_book)
        self.crear.configure(state=DISABLED)
        self.crear.grid(row=0, column=0)
        Button(frame, text="Cancelar", command=self.close).grid(row=0, column=1)
        
        self.validaciones = [False, False, False]
        self.titulo = titulo
        self.autor = autor
        self.nota = nota
    def validate(self, event, index):
        valor = event.widget.get()
        valido = helpers.titulo_valido(valor, db.Libros.lista) if index == 0 else (len(valor)>=1 and len(valor) <=30)
        event.widget.configure({"bg": "Green"} if valido else {"bg":"Red"})
    
    ## Cambiar el estado del botón en base a las validaciones
        self.validaciones[index] = valido
        self.crear.config(state=NORMAL if self.validaciones == [True, True, True] else DISABLED)
       
    def create_book(self):
        for libro in db.Libros.lista:
            self.master.treeview.insert(
                parent = '',
                index='end',
                iid = self.titulo.get(),
                values = (self.titulo.get(), self.autor.get(), self.nota.get()))
            db.Libros.crear(self.titulo.get(), self.autor.get(), self.nota.get())
            self.close()
        
    def close(self):
        self.destroy()
        self.update()

class ModificateClientWindow(Toplevel, CentreWidgetMixing):
    def __init__(self, parent):
        super().__init__(parent)
        self.title("Modificar libro")
        self.build()
        self.center()
        self.transient(parent)
        self.grab_set()

    def build(self):
        frame = Frame(self)
        frame.pack(padx=20, pady=10)
        Label(frame, text= "Titulo").grid(row = 0, column = 0)
        Label(frame, text = "Autor").grid(row = 0, column= 1)
        Label(frame, text = "Nota").grid (row=0,column=2)
        titulo = Entry(frame)
        titulo.grid(row=1, column=0)
        autor = Entry(frame)
        autor.grid(row = 1, column=1)        
        nota = Entry(frame)
        nota.grid (row=1, column=2)
        nota.bind("<KeyRelease>", lambda event: self.validate2(event, 2))
        frame = Frame(self)
        frame.pack(pady=10)

        self.mod = Button(frame, text="Modificar", command=self.modify_book)
        self.mod.grid(row=0, column=0)
        Button(frame, text="Cancelar", command=self.close).grid(row=0, column=1)
        self.nota = nota
        self.autor = autor
        self.titulo = titulo
        libro = self.master.treeview.focus()
        campos = self.master.treeview.item(libro,'values')
        nota.insert(0, campos[-1])
        autor.insert(0, campos[-2])
        titulo.insert(0, campos[0])

    def validate2(self, event, index):
        valor = event.widget.get()
        valido = len(valor)>=1 and len(valor) <=30 if index == 2 else None
        event.widget.configure({"bg": "Green"} if valido else {"bg":"Red"})

    def modify_book(self):
        libro = self.master.treeview.focus()
        self.master.treeview.item(
            libro, values = (self.titulo.get(), self.autor.get(), self.nota.get()))
        db.Libros.modificar(self.titulo.get(), self.nota.get())
        self.close()


    def close(self):
        self.destroy()
        self.update()

class MainWindow(Tk, CentreWidgetMixing):
    
    def __init__(self):
        super().__init__()
        self.title("Gestor de libros")
        self.build()
        self.center()
    def build(self):
        frame = Frame(self)
        frame.pack()  

        treeview = ttk.Treeview(frame)
        treeview['columns'] = ('Titulo', 'Autor', 'Nota')

        treeview.column("#0", width=0,stretch=NO)
        treeview.column('Titulo', anchor="center")
        treeview.column('Autor', anchor="center")
        treeview.column('Nota', anchor="center")

        treeview.heading('Titulo',text='Titulo',anchor="center")
        treeview.heading('Autor',text='Autor',anchor="center")
        treeview.heading('Nota',text='Nota',anchor="center")


        scrollbar = Scrollbar(frame)
        scrollbar.pack(side="right", fill=Y)
        treeview['yscrollcommand'] = scrollbar.set

        for libro in db.Libros.lista:
            treeview.insert(
                parent = '',
                index='end',
                iid = libro.titulo,
                values = (libro.titulo, libro.autor,libro.nota))
        treeview.pack()

        frame = Frame(self)
        frame.pack(pady=20)
        Button(frame, text="Crear",command=self.create).grid(row=0, column=0)
        Button(frame, text="Modificar",command=self.edit).grid(row=0, column=1)
        Button(frame, text="Borrar",command=self.delete).grid(row=0, column=2)

        self.treeview = treeview

    def delete(self):
        libro = self.treeview.focus()
        if libro:
            campos = self.treeview.item(libro,'values')
            confirmar = askokcancel(
                title = "Confirmar borrado",
                message= f"¿Borrar {campos[0]}?",
                icon = WARNING)
            if confirmar:
                self.treeview.delete(libro)
                db.Libros.eliminar(campos[0])

    def create(self):
        CreateClientWindow(self)
    def edit(self):
        if self.treeview.focus():
            ModificateClientWindow(self)
        else:
            print("Selecciona un cliente")

if __name__ == "__main__":
    app = MainWindow()
    app.mainloop()


        
