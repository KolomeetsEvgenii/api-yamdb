import random
from datetime import timedelta

from django.core.mail import send_mail
from django.utils import timezone

from users.constants import BASE_EMAIL


def change_code_fields(user, conf_code, created, expires):
    '''Сохраняет код и данные о нем в объект модели.'''

    user.confirmation_code = conf_code
    user.code_created_at = created
    user.code_expires_at = expires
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
        from_email=BASE_EMAIL,
        recipient_list=[user.email],
    )
