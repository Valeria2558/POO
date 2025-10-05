import os
os.system("cls")

class Alumno:
    def _init_(self, nombre: str, edad: int, matricula: int):
        self.__nombre = nombre        
        self.__edad = edad            
        self.__matricula = matricula  
        self.__curso = 0
        self.__nota = 0

    @property
    def nombre(self):
        return self.__nombre

    @nombre.setter
    def nombre(self, valor):
        self.__nombre = valor

    @property
    def edad(self):
        return self.__edad

    @edad.setter
    def edad(self, valor):
        self.__edad = valor

    @property
    def matricula(self):
        return self.__matricula

    @matricula.setter
    def matricula(self, valor):
        self.__matricula = valor

    @property
    def curso(self):
        return self.__curso

    @curso.setter
    def curso(self, valor):
        self.__curso = valor

    @property
    def nota(self):
        return self.__nota

    @nota.setter
    def nota(self, valor):
        self.__nota = valor

    def inscribirse(self, curso,):
        self.__curso = curso
        print(self.__nombre, "se inscribió en", curso.nombre)

    def estudiar(self):
        print(self.__nombre, "está estudiando el curso", self.__curso.nombre)


class Curso:
    def _init_(self, nombre: str, codigo: str, creditos: int):
        self.__nombre = nombre
        self.__codigo = codigo
        self.__creditos = creditos
        self.__profesor = 0

    @property
    def nombre(self):
        return self.__nombre

    @property
    def codigo(self):
        return self.__codigo

    @property
    def creditos(self):
        return self.__creditos

    @property
    def profesor(self):
        return self.__profesor

    @profesor.setter
    def profesor(self, valor):
        self.__profesor = valor

    def asignar(self, profesor):
        self.__profesor = profesor
        print("El profesor", profesor.nombre, "fue asignado al curso", self.__nombre)


class Profesor:
    def _init_(self, nombre: str, experiencia: int, num_profesor: int):
        self.__nombre = nombre
        self.__experiencia = experiencia
        self.__num_profesor = num_profesor

    @property
    def nombre(self):
        return self.__nombre

    @property
    def experiencia(self):
        return self.__experiencia

    @property
    def num_profesor(self):
        return self.__num_profesor


    def impartir(self, curso):
        curso.profesor = self
        print(self.__nombre, "imparte el curso", curso.nombre)

    def evaluar(self, alumno, nota):
        alumno.nota = nota
        print(self.__nombre, "evaluó a", alumno.nombre, "con nota", nota)


alumno1 = Alumno("Skibidi", 20, 18392)
alumno2 = Alumno("Wasazazo", 18, 18382)

curso1 = Curso("POO", "97e73", 7)
curso2 = Curso("Fundamentos de programación", "fdlpe2020", 90)

profesor1 = Profesor("Carla", 14, 29)
profesor2 = Profesor("Toni", 17, 19)

alumno1.inscribirse(curso1)
alumno2.inscribirse(curso2)

alumno1.estudiar()
alumno2.estudiar()

profesor1.impartir(curso2)
curso1.asignar(profesor2)

profesor1.evaluar(alumno2, 1.5)
profesor2.evaluar(alumno1, 7.2)

print(alumno1.nombre, "-> curso:", alumno1.curso.nombre, "| nota:", alumno1.nota)
print(alumno2.nombre, "-> curso:", alumno2.curso.nombre, "| nota:", alumno2.nota)
print(curso1.nombre, "-> profesor:", curso1.profesor.nombre)
print(curso2.nombre, "-> profesor:", curso2.profesor.nombre)