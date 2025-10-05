#Implementar paradigma estructurado VS 00
#Crear un programa que contenga el area de un rectángulo 

import os
os.system("cls")
#1.- Estructurado
def area_rectangulo(base, altura):
    area = base * altura #Expresión aritmética
    return area
base = 5
altura = 10
print("El área del rectángulo es:", area_rectangulo(base, altura))

#2.- Orientado a objetos
class AreaRectangulo:
    def AreaRectangulo(self,base,altura):
        area = base * altura
        return area

rectangulo=AreaRectangulo() #Intanciar un objeto de la clase AreaRectangulo
print("El área del rectángulo es:", rectangulo.AreaRectangulo(5,10))

class AreaRectangulo:
    def __init__(self, base, altura):
        self.base = base
        self.altura = altura

    def AreaRectangulo(self):
        area = self.base * self.altura
        return area

rectangulo = AreaRectangulo(5, 10) # Instanciar un objeto de la clase AreaRectangulo
print("El área del rectángulo es:", rectangulo.AreaRectangulo())