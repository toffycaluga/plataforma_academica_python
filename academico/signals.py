from django.db.models.signals import post_save
from django.dispatch import receiver
from .models import Estudiante, Perfil

@receiver(post_save, sender=Estudiante)
def create_profile(sender, instance, created, **kwargs):
    if created and not hasattr(instance, "perfil"):
        Perfil.objects.create(estudiante=instance)
