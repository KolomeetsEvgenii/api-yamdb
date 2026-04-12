from django.contrib.auth.models import AbstractUser
from django.db import models

from users.constants import ROLE_ADMIN, ROLE_MODERATOR, ROLE_USER


class CustomUser(AbstractUser):
    """Модель пользователя."""

    email = models.EmailField(
        'email address',
        unique=True,
        max_length=254
    )
    bio = models.TextField(blank=True, verbose_name='Биография')
    role = models.CharField(
        max_length=20,
        choices=[
            (ROLE_USER, 'User'),
            (ROLE_MODERATOR, 'Moderator'),
            (ROLE_ADMIN, 'Admin'),
        ],
        default=ROLE_USER,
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

    @property
    def is_admin(self):
        """True, если юзер — 'is_superuser or role == ROLE_ADMIN'."""

        return bool(self.is_superuser or self.role == ROLE_ADMIN)

    @property
    def is_moderator(self):
        """True, если юзер — 'role == ROLE_MODERATOR'."""

        return self.role == ROLE_MODERATOR
