"""
Crear una calculadora:
1.- Dos campos de texto
2.- 4 Botones para las Operaciones
3.- Mostrar el resultado en una alerta
"""
from tkinter import *
from tkinter import messagebox

#Controlador o Controller
def suma(numero1, numero2):
    suma=numero1+numero2
    messagebox.showinfo(icon='info',title='Suma',message=f'{numero1}+{numero2}={suma}')

def resta(numero1, numero2):
    resta=numero1-numero2
    messagebox.showinfo(icon='info', title='Resta', message=f'{numero1}-{numero2}={resta}')

def multiplicacion(numero1, numero2):
    multiplicacion=numero1*numero2
    messagebox.showinfo(icon='info',title='Multiplicación',message=f'{numero1}X{numero2}={multiplicacion}')

def division(numero1, numero2):
    division=numero1/numero2
    messagebox.showinfo(icon='info', title='División', message=f'{numero1}/{numero1}={division}')

        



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

btn_suma=Button(ventana,text='+',command=lambda: suma(n1.get(), n2.get()))
btn_suma.pack()

btn_resta=Button(ventana,text='-', command=lambda: resta(n1.get(),n2.get()))
btn_resta.pack()

btn_multiplicacion=Button(ventana, text='X', command=lambda: multiplicacion(n1.get(),n2.get()))
btn_multiplicacion.pack()

btn_division=Button(ventana,text='/', command=lambda: division(n1.get(),n2.get()))
btn_division.pack()

btn_salir=Button(ventana, text='Salir', command=ventana.quit)
btn_salir.pack()

ventana.mainloop()
