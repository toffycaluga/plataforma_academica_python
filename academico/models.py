from __future__ import annotations
from django.core.validators import MinValueValidator, MaxValueValidator
from django.db import models
from django.utils.translation import gettext_lazy as _


class TimeStampedModel(models.Model):
    """Abstracta: created_at/updated_at para auditoría básica."""
    created_at = models.DateTimeField(auto_now_add=True, editable=False)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        abstract = True


class Profesor(TimeStampedModel):
    """Profesor imparte varios cursos (1:N)."""
    nombre = models.CharField(_("nombre"), max_length=150)
    email = models.EmailField(_("email"), unique=True)

    class Meta:
        ordering = ["nombre"]
        verbose_name = _("Profesor")
        verbose_name_plural = _("Profesores")

    def __str__(self) -> str:
        return f"{self.nombre} <{self.email}>"


class Curso(TimeStampedModel):
    """Curso pertenece a un profesor (FK con CASCADE)."""
    nombre = models.CharField(_("nombre"), max_length=150)
    descripcion = models.TextField(_("descripción"), blank=True)
    profesor = models.ForeignKey(
        Profesor,
        on_delete=models.CASCADE,
        related_name="cursos",
        db_index=True,
        verbose_name=_("profesor"),
    )

    class Meta:
        ordering = ["nombre"]
        indexes = [models.Index(fields=["nombre"])]
        verbose_name = _("Curso")
        verbose_name_plural = _("Cursos")

    def __str__(self) -> str:
        return f"{self.nombre} (Prof.: {self.profesor.nombre})"


class Estudiante(TimeStampedModel):
    """Estudiante puede inscribirse en varios cursos vía Inscripcion."""
    nombre = models.CharField(_("nombre"), max_length=150)
    email = models.EmailField(_("email"), unique=True)

    cursos = models.ManyToManyField(
        Curso,
        through="Inscripcion",
        related_name="estudiantes",
        verbose_name=_("cursos"),
    )

    class Meta:
        ordering = ["nombre"]
        verbose_name = _("Estudiante")
        verbose_name_plural = _("Estudiantes")

    def __str__(self) -> str:
        return self.nombre


class Perfil(TimeStampedModel):
    """Relación 1:1 con cascade."""
    estudiante = models.OneToOneField(
        Estudiante, on_delete=models.CASCADE, related_name="perfil", verbose_name=_("estudiante")
    )
    biografia = models.TextField(_("biografía"), blank=True)
    foto = models.ImageField(_("foto de perfil"), upload_to="perfiles/", blank=True, null=True)
    redes = models.JSONField(_("redes sociales"), blank=True, null=True)

    class Meta:
        verbose_name = _("Perfil")
        verbose_name_plural = _("Perfiles")

    def __str__(self) -> str:
        return f"Perfil de {self.estudiante.nombre}"


class EstadoInscripcion(models.TextChoices):
    ACTIVO = "ACTIVO", _("Activo")
    FINALIZADO = "FINALIZADO", _("Finalizado")


class Inscripcion(TimeStampedModel):
    """Entidad intermedia M:N con datos extra y unicidad (estudiante, curso)."""
    estudiante = models.ForeignKey(
        Estudiante, on_delete=models.CASCADE, related_name="inscripciones", verbose_name=_("estudiante")
    )
    curso = models.ForeignKey(
        Curso, on_delete=models.CASCADE, related_name="inscripciones", verbose_name=_("curso")
    )
    fecha_inscripcion = models.DateField(_("fecha de inscripción"), auto_now_add=True)
    estado = models.CharField(
        _("estado"), max_length=12, choices=EstadoInscripcion.choices, default=EstadoInscripcion.ACTIVO, db_index=True
    )
    nota_final = models.DecimalField(
        _("nota final"), max_digits=3, decimal_places=1,
        validators=[MinValueValidator(1.0), MaxValueValidator(7.0)],
        blank=True, null=True
    )

    class Meta:
        ordering = ["-created_at"]
        constraints = [
            models.UniqueConstraint(fields=["estudiante", "curso"], name="unique_inscripcion_estudiante_curso")
        ]
        indexes = [models.Index(fields=["estudiante", "curso"])]
        verbose_name = _("Inscripción")
        verbose_name_plural = _("Inscripciones")

    def __str__(self) -> str:
        return f"{self.estudiante.nombre} → {self.curso.nombre} ({self.estado})"
