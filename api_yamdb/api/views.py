from rest_framework import filters, mixins, serializers, status, viewsets
from rest_framework.response import Response
from rest_framework_simplejwt.tokens import RefreshToken

from api.permissions import IsAdminOrReadOnly
from api.serializers import (
    AuthSerializer,
    CategorySerializer,
    GenreSerializer,
    SendCodeEmailSerializer,
)
from users.models import CustomUser
from works.models import Category, Genre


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


class SendCodeViewSet(mixins.CreateModelMixin, viewsets.GenericViewSet):
    """ViewSet для отправки кода подтверждения на email."""

    queryset = CustomUser.objects.all()
    serializer_class = SendCodeEmailSerializer

    def create(self, request, *args, **kwargs):
        """Обрабатывает отправку кода подтверждения."""

        serializer = self.get_serializer(data=request.data)
        try:
            serializer.is_valid(raise_exception=True)
            user = serializer.save()
            return Response(
                {
                    'message': 'Код отправлен на указанный адрес.',
                    'email': user.email
                },
                status=status.HTTP_200_OK
            )
        except serializers.ValidationError as error:
            return Response(error.detail, status=status.HTTP_400_BAD_REQUEST)


class AuthViewSet(mixins.CreateModelMixin, viewsets.GenericViewSet):
    """ViewSet для аутентификации пользователя по коду подтверждения."""

    queryset = CustomUser.objects.all()
    serializer_class = AuthSerializer

    def create(self, request, *args, **kwargs):
        """Обрабатывает аутентификацию."""

        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        user = serializer.validated_data['user']
        refresh = RefreshToken.for_user(user)
        return Response(
            {
                'token': str(refresh.access_token),
            },
            status=status.HTTP_200_OK
        )
