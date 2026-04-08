from rest_framework import status, serializers
from rest_framework.response import Response
from rest_framework import mixins, viewsets
from rest_framework_simplejwt.tokens import RefreshToken
from .serializers import (
    SendCodeEmailSerializer, AuthSerializer, UserProfileSerializer
)

class SendCodeViewSet(mixins.CreateModelMixin, viewsets.GenericViewSet):
    serializer_class = SendCodeEmailSerializer

    def create(self, request, *args, **kwargs):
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
        except serializers.ValidationError as e:
            return Response(e.detail, status=status.HTTP_400_BAD_REQUEST)


class AuthViewSet(mixins.CreateModelMixin, viewsets.GenericViewSet):
    serializer_class = AuthSerializer

    def create(self, request, *args, **kwargs):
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

class UserProfileViewSet(
    mixins.RetrieveModelMixin,
    mixins.UpdateModelMixin,
    viewsets.GenericViewSet
):
    serializer_class = UserProfileSerializer

    def get_object(self):
        return self.request
