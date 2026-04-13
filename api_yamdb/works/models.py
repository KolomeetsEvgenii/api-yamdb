import datetime as dt

from django.core.exceptions import ValidationError
from django.db import models


def validate_year(value):
    """Проверяет, что год не больше текущего."""
    if value > dt.datetime.now().year:
        raise ValidationError('Год выпуска не может быть больше текущего.')


class BaseNameSlugModel(models.Model):
    """Абстрактная модель с полями name и slug."""

    name = models.CharField(
        'Название',
        max_length=256,
    )
    slug = models.SlugField(
        'Слаг',
        max_length=50,
        unique=True,
    )

    class Meta:
        abstract = True
        ordering = ('name',)

    def __str__(self):
        """Строковое представление объекта."""
        return self.name


class Category(BaseNameSlugModel):
    """Модель категории произведения."""

    class Meta(BaseNameSlugModel.Meta):
        verbose_name = 'Категория'
        verbose_name_plural = 'Категории'


class Genre(BaseNameSlugModel):
    """Модель жанра произведения."""

    class Meta(BaseNameSlugModel.Meta):
        verbose_name = 'Жанр'
        verbose_name_plural = 'Жанры'


class Title(models.Model):
    """Модель произведения."""

    name = models.CharField(
        'Название',
        max_length=256,
    )
    year = models.SmallIntegerField(
        'Год выпуска',
        validators=[validate_year],
    )
    description = models.TextField(
        'Описание',
        blank=True,
        null=True,
    )
    category = models.ForeignKey(
        Category,
        on_delete=models.SET_NULL,
        null=True,
        related_name='titles',
        verbose_name='Категория',
    )
    genre = models.ManyToManyField(
        Genre,
        related_name='titles',
        verbose_name='Жанр',
    )

    class Meta:
        verbose_name = 'Произведение'
        verbose_name_plural = 'Произведения'
        ordering = ('name',)

    def __str__(self):
        """Строковое представление произведения."""
        return self.name
