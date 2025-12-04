from django.db.models.signals import post_save
from django.dispatch import receiver
from .models import Recette
@receiver(post_save, sender=Recette)
def recette_created_handler(sender, instance, created, **kwargs):
    if created:
        print(f"Nouvelle recette créée : {instance.title}")