import random
from datetime import timedelta
from django.utils import timezone
from django.core.mail import send_mail


def send_code(user):
    code = str(random.randint(100000000, 9999999999))

    now = timezone.now()
    user.confirmation_code = code
    user.code_created_at = now
    user.code_expires_at = now + timedelta(minutes=10)
    user.save(update_fields=[
        'confirmation_code',
        'code_created_at',
        'code_expires_at'
    ])

    send_mail(
        subject='Код подтверждения',
        message=(
            'Здравствуйтe!\n'
            'Ваш код подтверждения в YaMDb: \n'
            f'{code}\n'
            'Код действителен в течение 10 минут.'
        ),
        from_email='from@example.com',
        recipient_list=[user.email],
    )


def clean_code(user):
    user.confirmation_code = None
    user.code_expires_at = None
    user.code_created_at = None
    user.save(update_fields=['is_active', 'confirmation_code', 'code_expires_at'])