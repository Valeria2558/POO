class Universidad:
    def __init__(self, nombreUni):
        self._nombreUni=nombreUni

    @property
    def get_nombreUni(self):
        return self._nombreUni
    
    def set_nombreUni(self, nombreUni):
        self._nombreUni=nombreUni


class Carrera:
    def __init__(self, especialidad):
        self._especialidad=especialidad
    
    @property
    def get_especialidad(self):
        return self._especialidad
    
    def set_especialidad(self, especialidad):
        self._especialidad=especialidad
        
class Estudiante(Carrera, Universidad):
    def __init__(self, nombreEstudiante, edad, nombreUni, especialidad):
        Universidad.__init__(nombreUni)
        Carrera.__init__(especialidad)
        self._nombreEstudiante=nombreEstudiante
        self._edad=edad

    @property
    def get_nombreEstudiante(self):
        return self._nombreEstudiante
  
    def set_nombreEstudiante(self, nombreEstudiante):
        self._nombreEstudiante=nombreEstudiante

    @property
    def get_edad(self):
        return self._edad
    
    def set_edad(self, edad):
        self._edad=edad

persona=Estudiante("Tlín", 19, "UTD", "TI")
print(f"El estudiante {persona._nombreEstudiante} con la edad de {persona._edad} se encuentra estudiando en la {persona._nombreUni} en la carrera de {persona._especialidad}")