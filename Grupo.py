from Alumno import Alumno


class Grupo:
    def __init__(self, clave, materia):
        self.clave = clave
        self.materia = materia
        self.alumnos = []

    def inscribir(self, alumno):
        if not isinstance(alumno, Alumno):
            print("Error: Solo puedes inscribir alumnos registrados")
            return False

        for inscrito in self.alumnos:
            if inscrito.matricula == alumno.matricula:
                print(f"El alumno con matricula {alumno.matricula} ya estaba inscrito")
                return False

        self.alumnos.append(alumno)
        print(f"Alumno {alumno.nombre} fue inscrito en el grupo {self.clave}")
        return True

    def dar_baja(self, matricula):
        for alumno in self.alumnos:
            if alumno.matricula == matricula:
                self.alumnos.remove(alumno)
                print(f"El alumno {alumno.nombre} fue removido con éxito del grupo {self.clave}")
                return True

        print(f"No se encontró un alumno con matricula {matricula}")
        return False

    def revisar_promedios(self):
        por_eliminar = []

        for alumno in self.alumnos:
            if alumno.promedio < 5:
                por_eliminar.append(alumno)

        for alumno in por_eliminar:
            self.alumnos.remove(alumno)
            print("Alumno dado de baja por promedio insuficiente:", alumno.nombre)
            
    def mostrar_alumnos(self):
        if not self.alumnos:
            print(f"No hay alumnos inscritos en el grupo {self.clave}.")
            return

        for alumno in self.alumnos:
            alumno.mostrar_datos()