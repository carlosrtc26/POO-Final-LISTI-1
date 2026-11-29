from Profesor import Profesor


class Materia:
    def __init__(self, clave, nombre, creditos, profesor):
        if not isinstance(profesor, Profesor):
            raise ValueError("El profesor asignado debe ser un profesor registrado.")
        self.clave = clave
        self.nombre = nombre
        self.creditos = creditos
        self.profesor = profesor

    def mostrar_datos(self):
        print(
            f"Clave: {self.clave} ---- "
            f"Materia: {self.nombre} ---- "
            f"Créditos: {self.creditos} ---- "
            f"Profesor: {self.profesor.nombre}"
        )