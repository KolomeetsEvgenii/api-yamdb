from django.core.validators import RegexValidator
from django.utils import timezone
from rest_framework import serializers

from reviews.models import Review, Comment
from users.models import CustomUser
from users.utils import send_code
from works.models import Category, Genre, Title


# ===== REVIEWS =====

class ReviewSerializer(serializers.ModelSerializer):
    author = serializers.SlugRelatedField(
        slug_field='username',
        read_only=True
    )
    title = serializers.IntegerField(read_only=True)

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


# ===== CATEGORY / GENRE =====

class CategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = Category
        fields = ('name', 'slug')


class GenreSerializer(serializers.ModelSerializer):
    class Meta:
        model = Genre
        fields = ('name', 'slug')


<<<<<<< HEAD
# ===== AUTH =====
=======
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
>>>>>>> bb287fc53b3a805b3b83792f7c522c1f413ec084

class SendCodeEmailSerializer(serializers.Serializer):
    username = serializers.CharField(
        max_length=150,
        validators=[
            RegexValidator(
                regex=r'^[\w.@+-]+\Z',
                message='Недопустимые символы в username'
            )
        ]
    )
    email = serializers.EmailField()

    def validate_username(self, value):
        if value.lower() == 'me':
            raise serializers.ValidationError(
                'Имя "me" запрещено'
            )
        return value

    def save(self):
        username = self.validated_data['username']
        email = self.validated_data['email']

        user, _ = CustomUser.objects.get_or_create(
            username=username,
            defaults={'email': email}
        )

        send_code(user)
        return user


class AuthSerializer(serializers.Serializer):
    username = serializers.CharField(max_length=150)
    confirmation_code = serializers.CharField()

    def validate(self, data):
        try:
            user = CustomUser.objects.get(
                username=data['username']
            )
        except CustomUser.DoesNotExist:
            raise serializers.ValidationError('Пользователь не найден')

        if user.confirmation_code != data['confirmation_code']:
            raise serializers.ValidationError('Неверный код')

        if user.code_expires_at < timezone.now():
            raise serializers.ValidationError('Код истёк')

        data['user'] = user
        return data


# ===== USERS =====

class UserSerializer(serializers.ModelSerializer):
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