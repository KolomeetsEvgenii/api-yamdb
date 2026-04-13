from django.contrib.auth.models import AbstractUser
from django.db import models

from users.validators import validate_not_me, username_validator

from users.constants import (
    ROLE_ADMIN, ROLE_MODERATOR, ROLE_USER,
    CONF_CODE_LENGTH, EMAIL_LENGTH, USERNAME_LENGTH,
    ROLE_LENGTH
)

class Account(AbstractUser):
    """Модель пользователя."""

    username = models.CharField(
        max_length=USERNAME_LENGTH,
        unique=True,
        validators=[validate_not_me, username_validator],
        help_text='Обязательное поле. Не может быть «me».'
    )

    email = models.EmailField(
        'email address',
        unique=True,
        max_length=EMAIL_LENGTH
    )
    bio = models.TextField(blank=True, verbose_name='Биография')
    role = models.CharField(
        max_length=ROLE_LENGTH,
        choices=[
            (ROLE_USER, 'User'),
            (ROLE_MODERATOR, 'Moderator'),
            (ROLE_ADMIN, 'Admin'),
        ],
        default=ROLE_USER,
        verbose_name='Роль'
    )
    confirmation_code = models.CharField(
        max_length=CONF_CODE_LENGTH,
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

        return self.is_superuser or self.role == ROLE_ADMIN

    @property
    def is_moderator(self):
        """True, если юзер — 'role == ROLE_MODERATOR'."""

        return self.role == ROLE_MODERATOR
