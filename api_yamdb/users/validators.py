from django.utils.translation import gettext_lazy
from django.forms import ValidationError
from django.core.validators import RegexValidator

from api.constants import REGEX_USERNAME, RESERVED_USERNAME


def validate_not_me(value):
    if value == RESERVED_USERNAME:
        raise ValidationError(
            gettext_lazy(
                'Имя пользователя не может'
                f'быть {RESERVED_USERNAME}.'
            ),
            code='invalid_username'
        )
    
username_validator = RegexValidator(
    regex=REGEX_USERNAME,
    message=gettext_lazy(
        'Имя пользователя может содержать только буквы,'
        f'цифры и символы {REGEX_USERNAME}'
    ),
    code='invalid_username'
)
