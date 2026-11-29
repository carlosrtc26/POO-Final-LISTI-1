from Persona import Persona

class Profesor(Persona):
    def __init__(self, nombre, edad, departamento, num_empleado, grado):
     super().__init__(nombre, edad)
     self.departamento=departamento
     self.num_empleado=num_empleado
     self.grado=grado
    
    def mostrar_datos(self):
        super().mostrar_datos()
        print("Departamento: ", self.departamento, "----", "número de empleado:", self.num_empleado, "grado de estudio: ", self.grado)


