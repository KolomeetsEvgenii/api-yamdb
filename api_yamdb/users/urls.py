from django.urls import path, include
from rest_framework.routers import DefaultRouter
from users.views import SendCodeViewSet, AuthViewSet


router_v1 = DefaultRouter()
router_v1.register('token', AuthViewSet, basename='token')
router_v1.register('signup', SendCodeViewSet, basename='signup')

urlpatterns = [
    path('', include(router_v1.urls)),
]

