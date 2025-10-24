from academico.models import Profesor, Curso, Estudiante, Perfil, Inscripcion, EstadoInscripcion

# Profesores y cursos
prof1 = Profesor.objects.create(nombre="Ada Lovelace", email="ada@uni.edu")
prof2 = Profesor.objects.create(nombre="Alan Turing", email="alan@uni.edu")
c1 = Curso.objects.create(nombre="Algoritmos", profesor=prof1, descripcion="Intro a algoritmos")
c2 = Curso.objects.create(nombre="Estructuras de Datos", profesor=prof1)
c3 = Curso.objects.create(nombre="Criptografía", profesor=prof2)

# Estudiantes + perfiles
e1 = Estudiante.objects.create(nombre="Grace Hopper", email="grace@alumnos.edu")
e2 = Estudiante.objects.create(nombre="Katherine Johnson", email="katherine@alumnos.edu")
e3 = Estudiante.objects.create(nombre="Donald Knuth", email="donald@alumnos.edu")
Perfil.objects.create(estudiante=e1, biografia="Compilers")
Perfil.objects.create(estudiante=e2, biografia="Matemática aplicada")

# Inscripciones
Inscripcion.objects.create(estudiante=e1, curso=c1, estado=EstadoInscripcion.ACTIVO)
Inscripcion.objects.create(estudiante=e1, curso=c2, estado=EstadoInscripcion.ACTIVO)
Inscripcion.objects.create(estudiante=e2, curso=c1, estado=EstadoInscripcion.FINALIZADO, nota_final=6.2)
Inscripcion.objects.create(estudiante=e3, curso=c3, estado=EstadoInscripcion.ACTIVO)

print("Cursos de e1:", list(e1.cursos.values_list("nombre", flat=True)))
print("Inscripciones en c1:", [(i.estudiante.nombre, i.estado) for i in c1.inscripciones.select_related("estudiante")])

# Cambios de estado
ins = Inscripcion.objects.get(estudiante=e1, curso=c1)
ins.estado = EstadoInscripcion.FINALIZADO
ins.nota_final = 6.5
ins.save(update_fields=["estado","nota_final"])

# Cascada: borrar prof1 elimina c1/c2 e inscripciones relacionadas
before = (Curso.objects.count(), Inscripcion.objects.count())
prof1.delete()
after = (Curso.objects.count(), Inscripcion.objects.count())
print("Cursos antes/después:", before[0], after[0])
print("Inscripciones antes/después:", before[1], after[1])
