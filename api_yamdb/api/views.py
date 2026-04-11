<<<<<<< HEAD
from rest_framework import filters, mixins, status, viewsets
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticatedOrReadOnly, IsAuthenticated
from rest_framework.decorators import action
from django.shortcuts import get_object_or_404
from rest_framework_simplejwt.tokens import RefreshToken

from reviews.models import Review, Comment
from works.models import Category, Genre
from users.models import CustomUser

from .serializers import (
    ReviewSerializer,
    CommentSerializer,
    CategorySerializer,
    GenreSerializer,
    SendCodeEmailSerializer,
    AuthSerializer,
    UserSerializer
)
=======
from django.db.models import Avg
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework import filters, mixins, serializers, status, viewsets
from rest_framework.decorators import action
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework_simplejwt.tokens import RefreshToken

from api.filters import TitleFilter
from api.permissions import IsAdminOrReadOnly, IsAdminRoleOrSuperuser
from api.serializers import (
    AuthSerializer,
    CategorySerializer,
    GenreSerializer,
    SendCodeEmailSerializer,
    TitleReadSerializer,
    TitleWriteSerializer,
    UserSerializer,
)
from users.models import CustomUser
from works.models import Category, Genre, Title
>>>>>>> bb287fc53b3a805b3b83792f7c522c1f413ec084

from .permissions import (
    IsAuthorModeratorAdminOrReadOnly,
    IsAdminOrReadOnly,
    IsAdminRoleOrSuperuser
)


# ===== REVIEWS =====

class ReviewViewSet(viewsets.ModelViewSet):
    serializer_class = ReviewSerializer
    permission_classes = [
        IsAuthenticatedOrReadOnly,
        IsAuthorModeratorAdminOrReadOnly
    ]

    def get_queryset(self):
        title_id = self.kwargs.get('title_id')
        return Review.objects.filter(title_id=title_id)

    def perform_create(self, serializer):
        serializer.save(
            author=self.request.user,
            title_id=self.kwargs.get('title_id')
        )


class CommentViewSet(viewsets.ModelViewSet):
    serializer_class = CommentSerializer
    permission_classes = [
        IsAuthenticatedOrReadOnly,
        IsAuthorModeratorAdminOrReadOnly
    ]

    def get_queryset(self):
        review_id = self.kwargs.get('review_id')
        return Comment.objects.filter(review_id=review_id)

    def perform_create(self, serializer):
        review = get_object_or_404(
            Review,
            id=self.kwargs.get('review_id')
        )
        serializer.save(
            author=self.request.user,
            review=review
        )


# ===== CATEGORY / GENRE =====

class CreateListDestroyViewSet(
    mixins.CreateModelMixin,
    mixins.ListModelMixin,
    mixins.DestroyModelMixin,
    viewsets.GenericViewSet,
):
    permission_classes = (IsAdminOrReadOnly,)
    filter_backends = (filters.SearchFilter,)
    search_fields = ('name',)
    lookup_field = 'slug'


class CategoryViewSet(CreateListDestroyViewSet):
    queryset = Category.objects.all()
    serializer_class = CategorySerializer


class GenreViewSet(CreateListDestroyViewSet):
    queryset = Genre.objects.all()
    serializer_class = GenreSerializer


<<<<<<< HEAD
# ===== AUTH =====
=======
class TitleViewSet(viewsets.ModelViewSet):
    """Вьюсет для произведений."""

    permission_classes = (IsAdminOrReadOnly,)
    http_method_names = ['get', 'post', 'patch', 'delete', 'head', 'options']
    filter_backends = (DjangoFilterBackend,)
    filterset_class = TitleFilter

    def get_queryset(self):
        """Возвращает queryset произведений."""
        return Title.objects.all().order_by('id')

    def get_serializer_class(self):
        """Возвращает сериализатор в зависимости от метода."""
        if self.request.method in ('POST', 'PATCH'):
            return TitleWriteSerializer
        return TitleReadSerializer

    def create(self, request, *args, **kwargs):
        """
        Создаёт произведение и возвращает данные в формате read serializer.
         """
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        self.perform_create(serializer)
        read_serializer = TitleReadSerializer(serializer.instance)
        return Response(read_serializer.data, status=status.HTTP_201_CREATED)


class SendCodeViewSet(mixins.CreateModelMixin, viewsets.GenericViewSet):
    """ViewSet для отправки кода подтверждения на email."""
>>>>>>> bb287fc53b3a805b3b83792f7c522c1f413ec084

class SendCodeViewSet(mixins.CreateModelMixin, viewsets.GenericViewSet):
    queryset = CustomUser.objects.all()
    serializer_class = SendCodeEmailSerializer

    def create(self, request, *args, **kwargs):
<<<<<<< HEAD
=======
        """Обрабатывает отправку кода подтверждения."""
>>>>>>> bb287fc53b3a805b3b83792f7c522c1f413ec084
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        user = serializer.save()
        return Response(
            {
                'message': 'Код отправлен',
                'email': user.email
            },
            status=status.HTTP_200_OK
        )


class AuthViewSet(mixins.CreateModelMixin, viewsets.GenericViewSet):
    queryset = CustomUser.objects.all()
    serializer_class = AuthSerializer

    def create(self, request, *args, **kwargs):
<<<<<<< HEAD
=======
        """Обрабатывает аутентификацию."""
>>>>>>> bb287fc53b3a805b3b83792f7c522c1f413ec084
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        user = serializer.validated_data['user']
        refresh = RefreshToken.for_user(user)
        return Response(
            {'token': str(refresh.access_token)},
            status=status.HTTP_200_OK
        )

<<<<<<< HEAD
=======

class UserViewSet(viewsets.ModelViewSet):
    """ViewSet для управления пользователями."""
>>>>>>> bb287fc53b3a805b3b83792f7c522c1f413ec084

# ===== USERS =====

class UserViewSet(viewsets.ModelViewSet):
    queryset = CustomUser.objects.all()
    serializer_class = UserSerializer
    lookup_field = 'username'

    def get_permissions(self):
<<<<<<< HEAD
        if self.action == 'me':
=======
        """Выдаёт разные права для стандартных операций и для `me` action."""
        if getattr(self, 'action', None) == 'me':
>>>>>>> bb287fc53b3a805b3b83792f7c522c1f413ec084
            return [IsAuthenticated()]
        return [IsAdminRoleOrSuperuser()]

    @action(detail=False, methods=['get', 'patch'], url_path='me')
    def me(self, request):
<<<<<<< HEAD
=======
        """Эндпоинт `/users/me/` — получение и изменение своего профиля."""
>>>>>>> bb287fc53b3a805b3b83792f7c522c1f413ec084
        user = request.user

        if request.method == 'GET':
            serializer = self.get_serializer(user)
            return Response(serializer.data)

        data = request.data.copy()

        if not getattr(user, 'is_admin', False):
            data.pop('role', None)

        serializer = self.get_serializer(user, data=data, partial=True)
        serializer.is_valid(raise_exception=True)
        serializer.save()

        return Response(serializer.data)
