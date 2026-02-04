from django.db.models.signals import post_save
from django.dispatch import receiver
from .models import User, Role


@receiver(post_save, sender=User)
def assign_default_role(sender, instance, created, **kwargs):
    if created and not instance.role:
        user_role, _ = Role.objects.get_or_create(name=Role.USER)
        instance.role = user_role
        instance.save(update_fields=['role'])