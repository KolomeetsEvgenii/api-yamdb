from django.db.models import Avg
from django.shortcuts import get_object_or_404
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework import filters, mixins, serializers, status, viewsets
from rest_framework.decorators import action, permission_classes
from rest_framework.permissions import (
    IsAuthenticated,
    IsAuthenticatedOrReadOnly
)
from rest_framework.response import Response
from rest_framework_simplejwt.tokens import RefreshToken
from rest_framework.views import APIView

from api.constants import REQUEST_METHODS, RESERVED_USERNAME
from api.filters import TitleFilter
from api.permissions import (
    IsAdminOrReadOnly,
    IsAdminRoleOrSuperuser,
    IsAuthorModeratorAdminOrReadOnly
)
from api.serializers import (
    AuthSerializer, CategorySerializer,
    CommentSerializer, GenreSerializer,
    ReviewSerializer, SendCodeEmailSerializer,
    TitleReadSerializer, TitleWriteSerializer,
    UserSerializer
)
from api.decorators import dynamic_doc
from reviews.models import Comment, Review
from users.models import Account
from works.models import Category, Genre, Title


class CreateListDestroyViewSet(
    mixins.CreateModelMixin,
    mixins.ListModelMixin,
    mixins.DestroyModelMixin,
    viewsets.GenericViewSet,
):
    """Вьюсет с действиями list, create, destroy."""

    permission_classes = (IsAdminOrReadOnly,)
    filter_backends = (filters.SearchFilter,)
    search_fields = ('name',)
    lookup_field = 'slug'


class CategoryViewSet(CreateListDestroyViewSet):
    """Вьюсет для категорий."""

    queryset = Category.objects.all()
    serializer_class = CategorySerializer


class GenreViewSet(CreateListDestroyViewSet):
    """Вьюсет для жанров."""

    queryset = Genre.objects.all()
    serializer_class = GenreSerializer


class TitleViewSet(viewsets.ModelViewSet):
    """Вьюсет для произведений."""

    permission_classes = (IsAdminOrReadOnly,)
    http_method_names = ['get', 'post', 'patch', 'delete', 'head', 'options']
    filter_backends = (DjangoFilterBackend,)
    filterset_class = TitleFilter

    def get_queryset(self):
        """Возвращает queryset произведений."""
        return Title.objects.annotate(
            rating=Avg('reviews__score')
        ).order_by('id')

    def get_serializer_class(self):
        """Возвращает сериализатор в зависимости от метода."""
        if self.request.method in ('POST', 'PATCH'):
            return TitleWriteSerializer
        return TitleReadSerializer

    def create(self, request, *args, **kwargs):
        """Создаёт произведение и возвращает данные в формате read serializer. """
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        self.perform_create(serializer)
        read_serializer = TitleReadSerializer(serializer.instance)
        return Response(read_serializer.data, status=status.HTTP_201_CREATED)


class APISendCode(APIView):
    """ViewSet для отправки кода подтверждения на email."""

    def post(self, request):
        serializer = SendCodeEmailSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        serializer.save()
        return Response(serializer.data, status=status.HTTP_200_OK)


class APIAuthenticate(APIView):
    """ViewSet для аутентификации пользователя по коду подтверждения."""

    def post(self, request):
        serializer = AuthSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        user = serializer.validated_data['user']
        refresh = RefreshToken.for_user(user)
        return Response(
            {
                'token': str(refresh.access_token),
            },
            status=status.HTTP_200_OK
        )


class UserViewSet(viewsets.ModelViewSet):
    """ViewSet для управления пользователями."""

    queryset = Account.objects.all()
    serializer_class = UserSerializer
    filter_backends = [filters.SearchFilter]
    lookup_field = 'username'
    search_fields = ['username',]
    http_method_names = REQUEST_METHODS
    permission_classes = [IsAdminRoleOrSuperuser,]

    @dynamic_doc(reserve=RESERVED_USERNAME)
    @action(
        permission_classes = [IsAuthenticated,],
        detail=False,
        methods=['get', 'patch'],
        url_path=RESERVED_USERNAME
    )
    def me(self, request):
        """Эндпоинт `/users/{reserve}/` — получение и изменение своего профиля."""
        user = request.user
        if request.method == 'GET':
            serializer = self.get_serializer(user)
            return Response(serializer.data, status=status.HTTP_200_OK)
        data = request.data.copy()
        if not getattr(user, 'is_admin', False):
            data.pop('role', None)
        serializer = self.get_serializer(user, data=data, partial=True)
        serializer.is_valid(raise_exception=True)
        serializer.save()
        return Response(serializer.data, status=status.HTTP_200_OK)


class ReviewViewSet(viewsets.ModelViewSet):
    """Вьюсет для отзывов."""

    serializer_class = ReviewSerializer
    permission_classes = [
        IsAuthenticatedOrReadOnly,
        IsAuthorModeratorAdminOrReadOnly
    ]
    http_method_names = REQUEST_METHODS

    def get_title(self):
        """Получает объект произведения по title_id из URL."""
        title_id = self.kwargs.get('title_id')
        return get_object_or_404(Title, pk=title_id)

    def get_queryset(self):
        """Возвращает queryset отзывов для конкретного произведения."""
        title = self.get_title()
        return title.reviews.all()

    def perform_create(self, serializer):
        """Создаёт отзыв, связывая его с пользователем и произведением."""
        title = self.get_title()
        serializer.save(
            author=self.request.user,
            title=title
        )


class CommentViewSet(viewsets.ModelViewSet):
    """Вьюсет для комментариев."""

    serializer_class = CommentSerializer
    permission_classes = [
        IsAuthenticatedOrReadOnly,
        IsAuthorModeratorAdminOrReadOnly
    ]
    http_method_names = REQUEST_METHODS

    def get_review(self):
        """Получает объект отзыва по review_id из URL."""
        review_id = self.kwargs.get('review_id')
        return get_object_or_404(Review, pk=review_id)

    def get_queryset(self):
        """Возвращает queryset комментариев для конкретного отзыва."""
        review = self.get_review()
        return review.comments.all()

    def perform_create(self, serializer):
        """Создаёт комментарий, связывая его с пользователем и отзывом."""
        review = self.get_review()
        serializer.save(
            author=self.request.user,
            review=review
        )
