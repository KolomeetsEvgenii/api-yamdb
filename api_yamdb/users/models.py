from django.contrib.auth.models import AbstractUser
from django.db import models


class CustomUser(AbstractUser):
    bio = models.TextField(blank=True, verbose_name='Биография')
    role = models.CharField(
        max_length=20,
        choices=[
            ('user', 'User'),
            ('moderator', 'Moderator'),
            ('admin', 'Admin'),
        ],
        default='user',
        verbose_name='Роль'
    )
    confirmation_code = models.CharField(
        max_length=10,
        blank=True,
        null=True,
        verbose_name='Код подтверждения'
    )
    code_created_at = models.DateTimeField(
        blank=True,
        null=True,
        verbose_name='Выдан от'
    )
    code_expires_at = models.DateTimeField(
        blank=True,
        null=True,
        verbose_name='Выдан до'
    )

    class Meta:
        verbose_name = 'пользователей'
        verbose_name_plural = 'Пользователи'

    def __str__(self):
        return f'{self.username} - {self.email}'
