from Persona import Persona

class alumno(Persona):
    def __init__(self, nombre, edad, carrera, matricula, promedio):
     super().__init__(nombre, edad)
     self.carrera=carrera
     self.matricula=matricula
     10>=promedio>=0
     self.promedio=promedio
    
    def mostrar_datos(self):
        super().mostrar_datos()
        print("carrera: ", self.carrera, "----", "matricula: ", self.matricula, "