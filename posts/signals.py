from django.db.models.signals import post_save, post_delete
from django.dispatch import receiver
from .models import Post


@receiver(post_save, sender=Post)
def increment_posts_count(sender, instance, created, **kwargs):
    if created:
        instance.author.posts_count += 1
        instance.author.save(update_fields=['posts_count'])


@receiver(post_delete, sender=Post)
def decrement_posts_count(sender, instance, **kwargs):
    instance.author.posts_count -= 1
    instance.author.save(update_fields=['posts_count'])