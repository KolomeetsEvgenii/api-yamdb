<<<<<<< HEAD
from django.urls import path
from .views import ReviewViewSet, CommentViewSet

review_list = ReviewViewSet.as_view({
    'get': 'list',
    'post': 'create'
})

review_detail = ReviewViewSet.as_view({
    'get': 'retrieve',
    'patch': 'partial_update',
    'delete': 'destroy'
})

comment_list = CommentViewSet.as_view({
    'get': 'list',
    'post': 'create'
})

comment_detail = CommentViewSet.as_view({
    'get': 'retrieve',
    'patch': 'partial_update',
    'delete': 'destroy'
})

urlpatterns = [
    path(
        'titles/<int:title_id>/reviews/',
        review_list
    ),
    path(
        'titles/<int:title_id>/reviews/<int:pk>/',
        review_detail
    ),
    path(
        'titles/<int:title_id>/reviews/<int:review_id>/comments/',
        comment_list
    ),
    path(
        'titles/<int:title_id>/reviews/<int:review_id>/comments/<int:pk>/',
        comment_detail
    ),
=======
from django.urls import include, path
from rest_framework.routers import DefaultRouter

from api.views import (
    AuthViewSet,
    CategoryViewSet,
    GenreViewSet,
    SendCodeViewSet,
    UserViewSet
)


app_name = 'api'

router_v1 = DefaultRouter()
router_v1.register('auth/token', AuthViewSet, basename='token')
router_v1.register('auth/signup', SendCodeViewSet, basename='signup')
router_v1.register('categories', CategoryViewSet, basename='categories')
router_v1.register('genres', GenreViewSet, basename='genres')
router_v1.register('users', UserViewSet, basename='users') 

urlpatterns = [
    path('v1/', include(router_v1.urls)),
>>>>>>> 36593b3cb7cf5d3f5cdb7eae10c260a3bc6a3cb1
]
