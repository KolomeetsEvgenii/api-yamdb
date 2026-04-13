from django.contrib.auth.tokens import default_token_generator
from django.core.mail import send_mail
from django.utils import timezone

from users.constants import BASE_EMAIL


def take_confirmation_code(user):
    '''Генерирует токен подтверждения для пользователя'''
    return default_token_generator.make_token(user)


def send_token(user):
    '''Отправляет сообщение с кодом на почту пользователя.'''
    confirmation_code = take_confirmation_code(user)
    send_mail(
        subject='Код подтверждения',
        message=(
            'Здравствуйтe!\n'
            'Ваш код подтверждения в YaMDb: \n'
            f'{confirmation_code}\n'
            'Код действителен в течение 10 минут.'
        ),
        from_email=BASE_EMAIL,
        recipient_list=[user.email],
    )
