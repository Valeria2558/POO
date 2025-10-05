import os
os.system("cls")
#Método constructor: Con este método se inicializa un objeto cuando es creado con valores iniciales
class Coches:
    marca=""
    color=""
    modelo=""
    velocidad=0
    caballaje=0
    plazas=0

    def acelerar(self):
        return "Estoy acelerancdo el coche"
    def frenar(self):
        return "Estoy frenando el coche"

    
coche1=Coches()
coche1.marca="VW"
coche1.color="Blanco"
coche1.modelo="2022"
coche1.velocidad=220
coche1.caballaje=150
coche1.plazas=5
coche1.num_serie="HJEDAJA39"
    




coche2=Coches()
coche2.setMarca("Audi")
coche2.SetColor("Rojo")
coche2.setModelo(2020)
coche2.setVelocidad(280)
coche2.setCaballaje(300)
coche2.setPlazas(5)


coche2.marca="Audi"
coche2.color="Rojo"
coche2.modelo="2020"
coche2.velocidad=280
coche2.caballaje=300
coche2.plazas=5

coche3=Coches()
coche3.marca="Honda"

print(f"El coche 1 es un {coche1.marca} de color {coche1.color} y su velocidad es {coche1.velocidad}km/h y su ")
print(f"El coche 2 es un {coche2.marca} de color {coche2.color} y su velocidad es {coche2.velocidad}km/h y su ")

"""
Crear los métodos getter y setter. Estos métodos son importantes y necesarios en todas las clases para que el programador interactue con
los valores de los atributos a través de estos métodos. Digamos que es la manera más adecuada y recomendada para solicitar
un valor (get) y/o para ingresar o cambiar un valor (set) a un atributo particular de la clase a través de un objeto.

En teoría se debería crear un método getters y setters por cada atributo que contenga la clase

Los métodos get siempre regresan valor, es decir, el valor de la propiedad a través del return.
Por otro lado el método set siempre recibe parámetros para cambiar o modificar el valor del atributo o propiedad en cuestión

"""
def getMarca(self):
    return self.marca

def setMarca(self,marca):
    self.marca=marca
    
def getColor(self):
    return self.color

def SetColor(self,color):
    self.color=color

def getModelo(self):
    return self.modelo

def setModelo(self,modelo):
    self.modelo=modelo

def getVelocidad(self):
    return self.velocidad

def setVelocidad(self,velocidad):
    self.velocidad=velocidad

def getCaballaje(self):
    return self.caballaje

def setCaballaje(self,caballaje):
    self.caballaje=caballaje

def getPlazas(self):
    return self.plazas

def setPlazas(self,plazas):
    self.plazas=plazas



    
    