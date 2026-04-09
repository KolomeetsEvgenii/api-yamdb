import random
from datetime import timedelta

from django.core.mail import send_mail
from django.utils import timezone


def change_code_fields(user, val_1, val_2, val_3):
    '''Сохраняет код и данные о нем в объект модели.'''

    user.confirmation_code = val_1
    user.code_created_at = val_2
    user.code_expires_at = val_3
    user.save(
        update_fields=[
            'confirmation_code',
            'code_created_at',
            'code_expires_at'
        ]
    )


def send_code(user):
    '''Отправляет сообщение с кодом на почту пользователя.'''

    code = str(random.randint(100000000, 9999999999))
    now = timezone.now()
    code_timer = now + timedelta(minutes=10)

    change_code_fields(user, code, now, code_timer)

    send_mail(
        subject='Код подтверждения',
        message=(
            'Здравствуйтe!\n'
            'Ваш код подтверждения в YaMDb: \n'
            f'{code}\n'
            'Код действителен в течение 10 минут.'
        ),
        from_email='from@example.ru',
        recipient_list=[user.email],
    )
