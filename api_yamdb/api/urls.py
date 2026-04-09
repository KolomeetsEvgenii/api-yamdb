from django.urls import include, path
from rest_framework.routers import DefaultRouter

from .views import CategoryViewSet, GenreViewSet

app_name = 'api'

router = DefaultRouter()
router.register(r'v1/categories', CategoryViewSet, basename='categories')
router.register(r'v1/genres', GenreViewSet, basename='genres')

urlpatterns = [
    path('', include(router.urls)),
]
