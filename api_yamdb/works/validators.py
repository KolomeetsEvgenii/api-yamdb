import datetime as dt

from django.core.exceptions import ValidationError


def validate_year(value):
    """Проверяет, что год не больше текущего."""
    if value > dt.datetime.now().year:
        raise ValidationError('Год выпуска не может быть больше текущего.')
