from django.contrib import admin
from .models import Profesor, Curso, Estudiante, Perfil, Inscripcion

@admin.register(Profesor)
class ProfesorAdmin(admin.ModelAdmin):
    list_display = ("nombre", "email", "created_at")
    search_fields = ("nombre", "email")
    ordering = ("nombre",)

@admin.register(Curso)
class CursoAdmin(admin.ModelAdmin):
    list_display = ("nombre", "profesor", "created_at")
    search_fields = ("nombre", "profesor__nombre")
    list_filter = ("profesor",)
    autocomplete_fields = ("profesor",)

@admin.register(Estudiante)
class EstudianteAdmin(admin.ModelAdmin):
    list_display = ("nombre", "email", "created_at")
    search_fields = ("nombre", "email")

@admin.register(Perfil)
class PerfilAdmin(admin.ModelAdmin):
    list_display = ("estudiante",)
    search_fields = ("estudiante__nombre",)

@admin.register(Inscripcion)
class InscripcionAdmin(admin.ModelAdmin):
    list_display = ("estudiante", "curso", "estado", "nota_final", "fecha_inscripcion")
    list_filter = ("estado", "curso")
    search_fields = ("estudiante__nombre", "curso__nombre")
    autocomplete_fields = ("estudiante", "curso")
