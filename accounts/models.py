from django.db import models
from django.contrib.auth.models import AbstractUser
from django.utils import timezone
from datetime import timedelta
from django.conf import settings


class Role(models.Model):
    GUEST = 'Guest'
    USER = 'User'
    ADMIN = 'Admin'

    ROLE_CHOICES = [
        (GUEST, 'Гость'),
        (USER, 'Пользователь'),
        (ADMIN, 'Администратор'),
    ]

    name = models.CharField(max_length=50, choices=ROLE_CHOICES, unique=True)

    class Meta:
        verbose_name = 'Роль'
        verbose_name_plural = 'Роли'

    def __str__(self):
        return self.get_name_display()


class User(AbstractUser):
    STATUS_CHOICES = [
        ('online', 'В сети'),
        ('offline', 'Не в сети'),
    ]

    name = models.CharField('Имя', max_length=150, blank=True)
    profile_image = models.ImageField(
        'Фото профиля',
        upload_to='profile_images/',
        blank=True,
        null=True
    )
    role = models.ForeignKey(
        Role,
        on_delete=models.SET_NULL,
        null=True,
        verbose_name='Роль'
    )
    status = models.CharField(
        'Статус',
        max_length=10,
        choices=STATUS_CHOICES,
        default='offline'
    )
    posts_count = models.PositiveIntegerField('Количество постов', default=0)
    last_seen = models.DateTimeField('Последний визит', auto_now_add=True)

    class Meta:
        verbose_name = 'Пользователь'
        verbose_name_plural = 'Пользователи'
        ordering = ['-date_joined']

    def __str__(self):
        return self.username

    def is_online(self):
        if self.last_seen:
            timeout = timedelta(minutes=settings.USER_ONLINE_TIMEOUT)
            return timezone.now() < self.last_seen + timeout
        return False

    def update_status(self):
        self.status = 'online' if self.is_online() else 'offline'
        self.save(update_fields=['status'])