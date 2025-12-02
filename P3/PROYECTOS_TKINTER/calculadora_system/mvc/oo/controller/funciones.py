from tkinter import messagebox
from model import operaciones

#Controlador

class Controladores:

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
        #messagebox.showinfo(icon='info', title='División', message=f'{numero1}/{numero1}={division}')
        resultado=messagebox.askquestion(message=f'{numero1}/{numero1}={division} \n\n ¿Quieres guardar la operación en la BD?',icon='question')
        if resultado=='yes':
            pass
            #operaciones.Operaciones.insertar(numero1,numero2,signo,resultado)