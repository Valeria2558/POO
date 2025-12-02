from tkinter import *


def mostrarEstado(tipo):
    resultado.config(text=f"{tipo}")


ventana=Tk()
ventana.title("Menú")
ventana.geometry("500x500")

menuBar=Menu(ventana)
ventana.config(menu=menuBar)

archivoMenu=Menu(menuBar, tearoff=False)
menuBar.add_cascade(label='Archivo',menu=archivoMenu)
archivoMenu.add_command(label='Nuevo Archivo',command=lambda: mostrarEstado("Nuevo Archivo"))
archivoMenu.add_command(label='Guardar Archivo',command=lambda: mostrarEstado("Guardar Archivo"))
archivoMenu.add_separator()
archivoMenu.add_command(label='Salir',command=ventana.quit)


edicionMenu=Menu(menuBar, tearoff=False)
menuBar.add_cascade(label='Edición',menu=edicionMenu)
edicionMenu.add_command(label='Copiar', command=lambda: mostrarEstado('Copiar'))
edicionMenu.add_command(label='Recortar',command=lambda: mostrarEstado("Recortar"))
edicionMenu.add_separator()
edicionMenu.add_command(label='Salir',command=ventana.quit)

resultado=Label(ventana,text="")
resultado.pack()

ventana.mainloop()