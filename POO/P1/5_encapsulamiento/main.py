def acelerar(self):
    return "Estoy acelerancdo el coche"
def frenar(self):
    return "Estoy frenando el coche"

from Coches import Coches
num_coches=int(input("¿Cuántos coches deseas?"))

for i in range(0,num_coches):
    print(f"Datos del coche")
    marca=input("Ingresa la Marca").upper
    color=input("Ingresa el color").upper
    modelo=input("Ingresa el modelo").upper
    velocidad=int(input("Ingresa la potencia"))
    Potencia=int(input("ingresa la potencia"))
    plazas=int(input("Ingresa las plazas:"))

    coche1=Coches(marca,color,modelo,velocidad,Potencia,plazas)
    print(f"Datos del vehículo: \n Marca:{coche1.marca} \n Color: {coche1.color} \n Modelo:{coche1.modelo} \n Velocidad:{coche1.velocidad} \n Plazas: {coche1.plazas}")
