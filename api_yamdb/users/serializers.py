from rest_framework import serializers
from django.db import IntegrityError
from django.db.models import Q
from django.utils import timezone
from users.models import CustomUser
from users.utils import send_code, clean_code


class SendCodeEmailSerializer(serializers.Serializer):
    username = serializers.CharField(required=True, max_length=150)
    email = serializers.EmailField(required=True)

    def validate_username(self, value):
        if value.lower() == 'me':
            raise serializers.ValidationError(
                'Использование имени "me" в качестве username запрещено.'
            )
        return value

    def save(self):
        username = self.validated_data['username']
        email = self.validated_data['email']
        user = CustomUser.objects.get(username=username)
        if user:
            send_code(user)
            return user
        user = CustomUser.objects.create_user(username=username, email=email)
        send_code(user)
        return user


class AuthSerializer(serializers.Serializer):
    username = serializers.CharField(required=True, max_length=150)
    confirmation_code = serializers.CharField(write_only=True, required=True)

    def validate(self, data):
        username = data['username']
        confirmation_code = data['confirmation_code']
        now = timezone.now()

        try:
            user = CustomUser.objects.get(username=username)
        except CustomUser.DoesNotExist:
            raise serializers.ValidationError(
                'Пользователь с данным именем не найден.'
            )
        if user.confirmation_code != confirmation_code:
            raise serializers.ValidationError(
                'Вы ввели неверный код.'
            )
        if user.code_expires_at < now:
            raise serializers.ValidationError(
                'Токен больше не действителен.'
            )
        data['user'] = user
        return data


class UserProfileSerializer(serializers.ModelSerializer):
    class Meta:
        model = CustomUser
        fields = [
            'username', 'email', 'first_name',
            'last_name', 'bio', 'role'
        ]
        read_only_fields = ['role']

