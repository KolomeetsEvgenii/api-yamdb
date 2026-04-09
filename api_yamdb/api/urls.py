from django.urls import include, path
from rest_framework.routers import DefaultRouter

from api.views import AuthViewSet, SendCodeViewSet


auth_router_v1 = DefaultRouter()
auth_router_v1.register('token', AuthViewSet, basename='token')
auth_router_v1.register('signup', SendCodeViewSet, basename='signup')

urlpatterns = [
    path('v1/auth/', include(auth_router_v1.urls)),
]
