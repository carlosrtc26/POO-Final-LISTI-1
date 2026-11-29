from Alumno import Alumno
from Escuela import Escuela
from Grupo import Grupo
from Materia import Materia
from Profesor import Profesor

escuela1 = Escuela("Universidad Veracruzana")

while True:
    print("\n--- Menú Principal ---")
    print("1. Registrar alumno")
    print("2. Registrar profesor")
    print("3. Crear materia")
    print("4. Crear grupo")
    print("5. Inscribir alumno en grupo")
    print("6. Dar de baja a un alumno")
    print("7. Revisar promedios del grupo")
    print("8. Mostrar listas")
    print("0. Salir")

    opcion = input("Elige una opción: ").strip()

    if opcion == "1":
        print("\nRegistrar alumno")
        nombre = input("Nombre del alumno: ").strip()
        try:
            edad = int(input("Edad: "))
            carrera = input("Carrera: ").strip()
            matricula = input("Matrícula: ").strip()
            promedio = float(input("Promedio (0 a 10): "))
        except ValueError:
            print("Error: edad y promedio deben ser valores numéricos.")
            continue

        if 0 <= promedio <= 10:
            nuevo_alumno = Alumno(nombre, edad, carrera, matricula, promedio)
            escuela1.agregar_alumno(nuevo_alumno)
        else:
            print("El promedio debe estar entre 0 y 10.")

    elif opcion == "2":
        print("\nRegistrar profesor")
        nombre = input("Nombre del profesor: ").strip()
        try:
            edad = int(input("Edad: "))
        except ValueError:
            print("Error: la edad debe ser un número entero.")
            continue
        departamento = input("Departamento: ").strip()
        num_empleado = input("Número de empleado: ").strip()
        grado = input("Grado: ").strip()

        nuevo_profesor = Profesor(nombre, edad, departamento, num_empleado, grado)
        escuela1.agregar_profesor(nuevo_profesor)

    elif opcion == "3":
        print("\nCrear materia")
        clave_materia = input("Clave de la materia: ").strip()
        nombre_materia = input("Nombre de la materia: ").strip()
        try:
            creditos = int(input("Créditos: "))
        except ValueError:
            print("Error: los créditos deben ser un número entero.")
            continue
        num_empleado = input("Número de empleado del profesor: ").strip()

        profesor = escuela1.buscar_profesor(num_empleado)
        if profesor is not None:
            nueva_materia = Materia(clave_materia, nombre_materia, creditos, profesor)
            escuela1.agregar_materia(nueva_materia)
        else:
            print("No existe un profesor con ese número de empleado.")

    elif opcion == "4":
        print("\nCrear grupo")
        clave_grupo = input("Clave o número de grupo: ").strip()
        busqueda_materia = input("Clave de la materia: ").strip()

        materia_encontrada = escuela1.buscar_materia(busqueda_materia)
        if materia_encontrada is not None:
            nuevo_grupo = Grupo(clave_grupo, materia_encontrada)
            escuela1.agregar_grupo(nuevo_grupo)
        else:
            print("No existe esa materia. Primero debes registrarla.")

    elif opcion == "5":
        print("\nInscribir alumno en grupo")
        clave_grupo = input("Clave del grupo: ").strip()
        grupo = escuela1.buscar_grupo(clave_grupo)

        if grupo is not None:
            matricula = input("Matrícula del alumno: ").strip()
            alumno = escuela1.buscar_alumno(matricula)

            if alumno is not None:
                grupo.inscribir(alumno)
            else:
                print("No existe ese alumno.")
        else:
            print("No existe ese grupo.")

    elif opcion == "6":
        print("\nDar de baja a un alumno")
        clave_grupo = input("Clave del grupo: ").strip()
        grupo = escuela1.buscar_grupo(clave_grupo)

        if grupo is not None:
            matricula = input("Matrícula del alumno: ").strip()
            grupo.dar_baja(matricula)
        else:
            print("No existe ese grupo.")

    elif opcion == "7":
        print("\nRevisar promedios del grupo")
        clave_grupo = input("Clave del grupo: ").strip()
        grupo = escuela1.buscar_grupo(clave_grupo)

        if grupo is not None:
            grupo.revisar_promedios()
        else:
            print("No existe ese grupo.")

    elif opcion == "8":
        print("\nMostrar listas")
        print("1. Lista de alumnos")
        print("2. Lista de profesores")
        print("3. Lista de materias")
        print("4. Lista de grupos")

        sub_op = input("Elige una opción: ").strip()
        if sub_op == "1":
            escuela1.mostrar_alumnos()
        elif sub_op == "2":
            escuela1.mostrar_profesores()
        elif sub_op == "3":
            escuela1.mostrar_materias()
        elif sub_op == "4":
            escuela1.mostrar_grupos()
        else:
            print("Opción no válida en listas.")

    elif opcion == "0":
        print("Saliendo del sistema...")
        break

    else:
        print("Opción no válida.")