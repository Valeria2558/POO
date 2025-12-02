from tkinter import *

ventana=Tk()
ventana.title("CheckButton")
ventana.geometry("500x500")

def mostrarEstado():
    if opcion.get()==1:
        resultado.config(text="Notificaciones Activadas")
    else:
        resultado.config(text="Notificaciones Desactivadas")
    

opcion=IntVar()
checkBoton=Checkbutton(ventana,text="¿Deseas recibir notificaciones?",variable=opcion,onvalue=1,offvalue=0)
checkBoton.pack()

boton=Button(ventana,text="Confirmar",command=mostrarEstado)
boton.pack()

resultado=Label(ventana,text="")
resultado.pack()

ventana.mainloop()