#Ejercicio práctico #2 "Modelar y Diagramar en POO"

import os
os.system("cls")
#Clase de coches
class Coches:
    def __init__(self, color, marca, velocidad): #Método constructor que inicializa los valores cuando se instancia un objeto de la clase
        self.__color=color #Atributos del objeto
        self.__marca=marca
        self.__velocidad=velocidad

#Métodos del objeto
def acelerar(self,incremento): 
    self.__velocidad=self.__velocidad+incremento
    return self.__velocidad

def frenar(self,decremento):
    self.__velocidad=self.__velocidad-decremento
    return self.__velocidad

def tocar_claxon(self):
    print("Piiiiii")

#Instanciar o crear objetos de la clase Coches
coche1=Coches("Blanco","Toyota","220")
coche2=Coches("Amarillo","Nissan","180")

print(coche1.acelerar(50))
print(coche1.frenar(80))
print(coche1.tocar_claxon())

#print(f"Los valores del objeto 1 son: {coche1.__marca},{coche1.__color},{coche1.__velocidad}")
#velocidad=coche1.acelerar(50)
#print(f"El coche 1 aceleró de: {coche1.__velocidad} a {velocidad}")
#print(f"Los valores del objeto 2 son: {coche2.__marca},{coche2.__color},{coche2.__velocidad}")
#velocidad=coche2.frenar(100)
#print(f"El coche 2 aceleró de: {coche2.__velocidad} a {velocidad}")
