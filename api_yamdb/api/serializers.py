from django.core.validators import RegexValidator
from django.db.models import Q
from django.shortcuts import get_object_or_404
from django.utils import timezone
from rest_framework import serializers

from reviews.models import Comment, Review
from users.models import CustomUser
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
        """Проверяет, что пользователь не оставил
        более одного отзыва на произведение.
        """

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
    rating = serializers.IntegerField(read_only=True)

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


class SendCodeEmailSerializer(serializers.Serializer):
    """Сериализатор для отправки кода подтверждения на email."""

    username = serializers.CharField(
        required=True,
        max_length=150,
        validators=[
            RegexValidator(
                regex=r'^[\w.@+-]+\Z',
                message=(
                    'Имя пользователя может содержать только буквы, '
                    'цифры и символы @/./+/-/_.'
                )
            )
        ]
    )
    email = serializers.EmailField(required=True, max_length=254)

    def validate_username(self, value):
        """Проверяет, что username не равен 'me'."""

        if value.lower() == 'me':
            raise serializers.ValidationError(
                'Использование имени "me" в качестве username запрещено.'
            )
        return value
    
    def validate(self, data):
        """Проверяет, что email не используется юзером с другим username."""

        email = data.get('email')
        cur_username = data.get('username')
        users = CustomUser.objects.filter(
            Q(email=email) | Q(username=cur_username)
        )
        for user in users:
            if user.email == email and user.username != cur_username:
                raise serializers.ValidationError({
                    'username': (
                        'Username не совпадает с указанным при регистрации.'
                    )
                })
            if user.username == cur_username and user.email != email:
                raise serializers.ValidationError({
                    'email': 'Email не совпадает с указанным при регистрации.'
                })
        return data

    def save(self):
        """Создаёт или обновляет user и отправляет код."""

        username = self.validated_data['username']
        email = self.validated_data['email']

        try:
            user = CustomUser.objects.get(username=username)
            if user:
                send_code(user)
                return user
        except CustomUser.DoesNotExist:
            user = CustomUser.objects.create_user(
                username=username,
                email=email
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
        user = get_object_or_404(CustomUser, username=username)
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
    """Сериализатор для модели CustomUser."""

    class Meta:
        model = CustomUser
        fields = (
            'username',
            'email',
            'first_name',
            'last_name',
            'bio',
            'role'
        )
