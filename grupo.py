class grupo:
    def __init__(self, clave, materia, alumnos):
        self.clave=clave
        self.materia=materia
        self.alumnos= []
    def inscribir (self):
        if not isinstance (alumno, Alumno):
            print("Error: Solo puedes inscribir alumnos registrados")
            return False
        for inscrito in self.alumnos:
            if inscrito.matricula == alumno.matricula:
                print(f"El alumno con matricula {alumno.matricula} ya estaba inscrito")
        self.alumnos.append(alumno)
        print(f"alumno {self.alumno} fue inscrito en el grupo {self.clave}")
        return True
    def dar_baja(self, matricula):
        for alumno in self.alumnos:
            if alumno.matricula == matricula:
                self.alumnos.remove(alumno)
                print(f"El alumno {self.nombre} fue removido con éxito del grupo {self,clave}")
                return True
            
        print(f"No se encontró un alumno con matricula {self.matricula}")
        return False
 