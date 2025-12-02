from tkinter import *
from controller import funciones

def interfaz1():
    #Interfaz o view
    ventana=Tk()
    ventana.title("Calculadora básica")
    ventana.geometry("600x400")
    ventana.resizable(False,False)

    n1=IntVar()
    n2=IntVar()
    txt_numero1=Entry(ventana, textvariable=n1,width=5,justify='right')
    txt_numero1.pack(side='top',anchor='center')

    txt_numero2=Entry(ventana, textvariable=n2,width=5,justify='right')
    txt_numero2.pack(side='top',anchor='center')

    btn_suma=Button(ventana,text='+',command=lambda: funciones.suma(n1.get(), n2.get()))
    btn_suma.pack()

    btn_resta=Button(ventana,text='-', command=lambda: funciones.resta(n1.get(),n2.get()))
    btn_resta.pack()

    btn_multiplicacion=Button(ventana, text='X', command=lambda: funciones.multiplicacion(n1.get(),n2.get()))
    btn_multiplicacion.pack()

    btn_division=Button(ventana,text='/', command=lambda: funciones.division(n1.get(),n2.get()))
    btn_division.pack()

    btn_salir=Button(ventana, text='Salir', command=ventana.quit)
    btn_salir.pack()

    def eliminar(self, ventana):
        lbl_titulo=Label(ventana, text=f".:: Borrar una Operación ::.")
        lbl_titulo.pack(pady=10)
        lbl_id=Label(ventana, text="ID de la Operación: ")
        lbl_id.pack(pady=5)
        id=IntVar()
        

    ventana.mainloop()