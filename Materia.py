from Profesor import Profesor

class Materia:
    def __init__(self, nombre_materia, creditos, profesor):
        if not isinstance (profesor, Profesor):
            raise ValueError ("el profesor asignado debe ser uno en la base de datos")
        self.nombre_materia=nombre_materia
        self.creditos=creditos
        self.profesor=profesor
    
    def mostrar_datos(self):
        print(
            f"Materia: {self.nombre_materia} ---- "
            f"Créditos: {self.creditos} ---- "
            f"Profesor: {self.profesor.nombre}"
        )