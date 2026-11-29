from Persona import Persona


class Alumno(Persona):
    def __init__(self, nombre, edad, carrera, matricula, promedio):
        super().__init__(nombre, edad)
        if not isinstance(promedio, (int, float)) or not (0 <= promedio <= 10):
            raise ValueError("El promedio debe ser un número entre 0 y 10.")
        self.carrera = carrera
        self.matricula = matricula
        self.promedio = promedio

    def mostrar_datos(self):
        super().mostrar_datos()
        print(
            f"Carrera: {self.carrera} ---- "
            f"Matrícula: {self.matricula} ---- "
            f"Promedio: {self.promedio}"
        )
