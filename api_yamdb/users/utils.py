import random
from datetime import timedelta
from django.utils import timezone
from django.core.mail import send_mail


def send_code(user):
    code = str(random.randint(100000000, 9999999999))

    now = timezone.now()
    user.confirmation_code = code
    user.code_expires_at = now + timedelta(minutes=10)
    user.save()

    send_mail(
        subject='Код подтверждения',
        message=(
            'Здравствуйтe!\n'
            'Ваш код подтверждения в YaMDb: \n'
            f'{code}\n'
            'Код действителен в течение 10 минут.'
        ),
        from_email='from@example.com',
        recipient_list=['s3r441@gmail.com'],
    )


send_code()