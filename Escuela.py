class Escuela:
    def __init__(self, nombre):
        self.nombre = nombre
        self.alumnos = []
        self.profesores = []
        self.materias = []
        self.grupos = []

    def agregar_alumno(self, alumno):
        if self.buscar_alumno(alumno.matricula) is None:
            self.alumnos.append(alumno)
            print("Alumno agregado:", alumno.nombre)
        else:
            print("El alumno con matricula:", alumno.matricula, "ya esta registrado.")

    def agregar_profesor(self, profesor):
        if self.buscar_profesor(profesor.num_empleado) is None:
            self.profesores.append(profesor)
            print("Profesor agregado:", profesor.nombre)
        else:
            print("El profesor con numero:", profesor.num_empleado, "Ya esta registrado.")

    def agregar_materia(self, materia):
        if self.buscar_materia(materia.clave) is None:
            self.materias.append(materia)
            print("Materia agregada:", materia.nombre)
        else:
            print("La materia con clave", materia.clave, "ya esta registrada")

    def agregar_grupo(self, grupo):
        if self.buscar_grupo(grupo.clave) is None:
            self.grupos.append(grupo)
            print("Grupo agregado:", grupo.clave)
        else:
            print("El grupo con clave", grupo.clave, "ya esta registrado")

    def buscar_alumno(self, matricula):
        for alumno in self.alumnos:
            if alumno.matricula == matricula:
                return alumno
        return None

    def buscar_profesor(self, num_empleado):
        for profesor in self.profesores:
            if profesor.num_empleado == num_empleado:
                return profesor
        return None

    def buscar_materia(self, clave):
        for materia in self.materias:
            if materia.clave == clave:
                return materia
        return None

    def buscar_grupo(self, clave):
        for grupo in self.grupos:
            if grupo.clave == clave:
                return grupo
        return None

    def mostrar_alumnos(self):
        print("Alumnos registrados:")
        if not self.alumnos:
            print("No hay alumnos registrados")
        for alumno in self.alumnos:
            alumno.mostrar_datos()

    def mostrar_profesores(self):
        print("Profesores registrados:")
        if not self.profesores:
            print("No hay profesores registrados")
        for profesor in self.profesores:
            profesor.mostrar_datos()

    def mostrar_materias(self):
        print("Materias registradas:")
        if not self.materias:
            print("No hay materias registradas")
        for materia in self.materias:
            materia.mostrar_datos()

    def mostrar_grupos(self):
        print("Grupos registrados:")
        if not self.grupos:
            print("No hay grupos registrados")
        for grupo in self.grupos:
            print("Clave:", grupo.clave)
            print("Materia:", grupo.materia.nombre)
            print("Alumnos inscritos:", len(grupo.alumnos))