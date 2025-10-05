"""
Realizar un programa en el cual se declaren dos valores enteros por teclado utilizando el método
__init__. Calcular después la suma, resta, multiplicación y división. Utilizar un método para cada una
e imprimir los resultados obtenidos. LLamar a la clase Calculadora.

"""

import os
os.system("cls")
"""
class calculadora():
    def __init__(self, num1, num2):
        self.num1= num1
        self.num2= num2

    def suma(self):
        return self.num1 + self.num2
    
    def resta(self):
        return self.num1 - self.num2
    
    def multiplicar(self):
        return self.num1 * self.num2
    
    def dividir(self):
        return self.num1 / self.num2

calc= calculadora(5,10)
    
print(f"\n\t...Resultados de las operaciones...\n Sumados: {calc.suma}\n Restados:{calc.resta}\n Multiplicados:{calc.multiplicar}\n Divididos:{calc.dividir}\n")

"""

class Calculadora:
    def __init__(self):
        self._num1=int(input("Número 1:"))
        self._num2=int(input("Número 2:"))

    @property
    def num1(self):
        return self._num1
    
    @num1.setter
    def num1(self,num1):
        self._num1=num1
    
    @property
    def num2(self):
        return self._num2
    
    @num2.setter
    def num1(self,num2):
        self._num2=num2
    
    def sumar(self):
        return self._num1+self._num2
    
    def restar(self):
        return self._num1-self._num2
    
    def multiplicar(self):
        return self._num1*self._num2
    
    def dividir(self):
        return self._num1/self._num2
    
operacion=Calculadora()
print(f"{operacion.num1}+{operacion.num2}={operacion.sumar()}")
print(f"{operacion.num1}-{operacion.num2}={operacion.restar()}")
print(f"{operacion.num1}*{operacion.num2}={operacion.multiplicar()}")
print (f"{operacion.num1}/{operacion.num2}={operacion.dividir()}")
