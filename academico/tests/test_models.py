import pytest
from django.db import IntegrityError
from academico.models import Profesor, Curso, Estudiante, Inscripcion

@pytest.mark.django_db
def test_unique_inscripcion():
    prof = Profesor.objects.create(nombre="Profe", email="p@p.com")
    curso = Curso.objects.create(nombre="Cálculo", profesor=prof)
    est = Estudiante.objects.create(nombre="Ana", email="a@a.com")
    Inscripcion.objects.create(estudiante=est, curso=curso)
    with pytest.raises(IntegrityError):
        Inscripcion.objects.create(estudiante=est, curso=curso)
