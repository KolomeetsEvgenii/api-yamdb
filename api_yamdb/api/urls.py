from django.urls import include, path
from rest_framework.routers import DefaultRouter

from api.views import (
    AuthViewSet,
    CategoryViewSet,
    GenreViewSet,
    SendCodeViewSet,
)

app_name = 'api'

router_v1 = DefaultRouter()
router_v1.register(r'categories', CategoryViewSet, basename='categories')
router_v1.register(r'genres', GenreViewSet, basename='genres')

auth_router_v1 = DefaultRouter()
auth_router_v1.register(r'token', AuthViewSet, basename='token')
auth_router_v1.register(r'signup', SendCodeViewSet, basename='signup')

urlpatterns = [
    path('v1/auth/', include(auth_router_v1.urls)),
    path('v1/', include(router_v1.urls)),
]
