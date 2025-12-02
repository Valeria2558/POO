from tkinter import *

ventana=Tk()
ventana.title("ListBox")
ventana.geometry("500x500")

def mostrarEstado():
    seleccion=lista.get(lista.curselection())
    resultado.config(text=f"Seleccionaste: {seleccion}")

lista=Listbox(ventana,width=10,height=5,selectmode='single')
lista.pack()

opciones=['Amarillo','Rojo','Azúl','Morado']
for i in opciones:
    lista.insert(END,i)

boton= Button(ventana, text="Mostrar Selección del Usuario", command=mostrarEstado)
boton.pack()

resultado=Label(ventana,text="")
resultado.pack()

ventana.mainloop()