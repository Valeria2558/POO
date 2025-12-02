from tkinter import *
from tkinter import ttk

ventana=Tk()
ventana.title("ProgressBar")
ventana.geometry("500x500")

def progreso():
    barraprogreso['value']=0
    ventana.update()
    for i in range(101):
        barraprogreso["value"]=i
        ventana.update()
        ventana.after(50)

barraprogreso=ttk.Progressbar(ventana,mode='indeterminate',length=200)
barraprogreso.pack()

boton= Button(ventana, text="Iniciar Progreso", command=progreso)
boton.pack()

resultado=Label(ventana,text="")
resultado.pack()

ventana.mainloop()