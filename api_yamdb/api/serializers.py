from django.core.validators import RegexValidator
from django.shortcuts import get_object_or_404
from django.utils import timezone
from rest_framework import serializers

from api.constants import (
    USER_EMAIL_MAX_LENGTH,
    USER_NAME_MAX_LENGTH,
    REGEX_USERNAME,
    RESERVED_USERNAME
)
from api.decorators import dynamic_doc
from reviews.models import Comment, Review
from users.models import Account
from users.utils import send_code
from works.models import Category, Genre, Title


class ReviewSerializer(serializers.ModelSerializer):
    """Сериализатор для отзывов."""

    author = serializers.SlugRelatedField(
        slug_field='username',
        read_only=True
    )
    title = serializers.PrimaryKeyRelatedField(read_only=True)

    class Meta:
        model = Review
        fields = (
            'id',
            'text',
            'author',
            'score',
            'pub_date',
            'title'
        )

    def validate(self, data):
        """Проверяет, что пользователь не оставил более одного отзыва на произведение."""
        request = self.context.get('request')

        if request.method == 'POST':
            title_id = self.context['view'].kwargs.get('title_id')

            if Review.objects.filter(
                title_id=title_id,
                author=request.user
            ).exists():
                raise serializers.ValidationError(
                    'Вы уже оставили отзыв на это произведение'
                )

        return data


class CommentSerializer(serializers.ModelSerializer):
    """Сериализатор для комментариев."""

    author = serializers.SlugRelatedField(
        slug_field='username',
        read_only=True
    )
    review = serializers.PrimaryKeyRelatedField(read_only=True)

    class Meta:
        model = Comment
        fields = (
            'id',
            'text',
            'author',
            'pub_date',
            'review'
        )


class CategorySerializer(serializers.ModelSerializer):
    """Сериализатор для категорий."""

    class Meta:
        model = Category
        fields = ('name', 'slug')


class GenreSerializer(serializers.ModelSerializer):
    """Сериализатор для жанров."""

    class Meta:
        model = Genre
        fields = ('name', 'slug')


class TitleReadSerializer(serializers.ModelSerializer):
    """Сериализатор для чтения произведений."""

    genre = GenreSerializer(many=True, read_only=True)
    category = CategorySerializer(read_only=True)
    rating = serializers.IntegerField(read_only=True, default=None)

    class Meta:
        model = Title
        fields = (
            'id',
            'name',
            'year',
            'rating',
            'description',
            'genre',
            'category',
        )


class TitleWriteSerializer(serializers.ModelSerializer):
    """Сериализатор для создания и обновления произведений."""

    genre = serializers.SlugRelatedField(
        many=True,
        slug_field='slug',
        queryset=Genre.objects.all(),
        allow_empty=False,
    )
    category = serializers.SlugRelatedField(
        slug_field='slug',
        queryset=Category.objects.all(),
    )

    class Meta:
        model = Title
        fields = (
            'name',
            'year',
            'description',
            'genre',
            'category',
        )

    def to_representation(self, instance):
        """Возвращает данные в формате read serializer."""
        return TitleReadSerializer(instance, context=self.context).data


class SendCodeEmailSerializer(serializers.Serializer):
    """Сериализатор для отправки кода подтверждения на email."""

    username = serializers.CharField(
        required=True,
        max_length=USER_NAME_MAX_LENGTH,
        validators=[
            RegexValidator(
                regex=REGEX_USERNAME,
                message=(
                    'Имя пользователя может содержать только буквы, '
                    f'цифры и символы {REGEX_USERNAME}'
                )
            )
        ]
    )
    email = serializers.EmailField(
        required=True,
        max_length=USER_EMAIL_MAX_LENGTH
    )

    @dynamic_doc(reserve=RESERVED_USERNAME)
    def validate_username(self, value):
        """Проверяет, что username не равен {reserve}."""
        if value == RESERVED_USERNAME:
            raise serializers.ValidationError(
                f'Использование имени {RESERVED_USERNAME}'
                'в качестве username запрещено.'
            )
        return value

    def validate(self, data):
        """Проверяет, что email не используется юзером с другим username."""
        email = data.get('email')
        cur_username = data.get('username')
        if Account.objects.filter(username=cur_username, email=email).exists():
            return data
        if Account.objects.filter(username=cur_username).exists():
            raise serializers.ValidationError({
                'username': 'Username уже занят другим пользователем.'
            })
        if Account.objects.filter(email=email).exists():
            raise serializers.ValidationError({
                'email': 'Email уже используется другим пользователем.'
            })
        return data

    def save(self):
        """Создаёт или обновляет user и отправляет код."""
        username = self.validated_data['username']
        email = self.validated_data['email']

        user, created = Account.objects.get_or_create(
            username=username,
            defaults={'email': email}
        )
        send_code(user)
        return user


class AuthSerializer(serializers.Serializer):
    """Сериализатор для аутентификации пользователя."""

    username = serializers.CharField(required=True, max_length=150)
    confirmation_code = serializers.CharField(write_only=True, required=True)

    def validate(self, data):
        """Валидирует username и confirmation_code."""
        username = data['username']
        confirmation_code = data['confirmation_code']
        now = timezone.now()
        user = get_object_or_404(Account, username=username)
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


class UserSerializer(serializers.ModelSerializer):
    """Сериализатор для модели Account."""

    class Meta:
        model = Account
        fields = (
            'username',
            'email',
            'first_name',
            'last_name',
            'bio',
            'role'
        )
