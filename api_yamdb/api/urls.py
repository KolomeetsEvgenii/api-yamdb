from django.urls import include, path
from rest_framework.routers import DefaultRouter

from api.views import AuthViewSet, SendCodeViewSet, UserViewSet

router_v1 = DefaultRouter()
router_v1.register('auth/token', AuthViewSet, basename='token')
router_v1.register('auth/signup', SendCodeViewSet, basename='signup')
router_v1.register('users', UserViewSet, basename='users')  

urlpatterns = [
    path('v1/', include(router_v1.urls)),
]
    