<<<<<<< HEAD
from rest_framework import permissions


class IsAuthorModeratorAdminOrReadOnly(permissions.BasePermission):
    """
    Автор может редактировать своё,
    админ и staff — любое
    """

    def has_object_permission(self, request, view, obj):
        if request.method in permissions.SAFE_METHODS:
            return True

        user = request.user

        return (
            obj.author == user
            or user.is_staff
            or user.is_superuser
=======
from rest_framework.permissions import BasePermission, SAFE_METHODS


class IsAdminRoleOrSuperuser(BasePermission):
    """Разрешает доступ только пользователям 
    с role='admin' или суперпользователям.
    """

    def has_permission(self, request, view):
        user = request.user
        if not user or not user.is_authenticated:
            return False
        return getattr(user, 'is_admin', False)


class IsAdminOrReadOnly(BasePermission):
    """Разрешает чтение всем, изменение только администратору."""

    def has_permission(self, request, view):
        if request.method in SAFE_METHODS:
            return True

        user = request.user
        return (
            user.is_authenticated
            and (
                getattr(user, 'role', None) == 'admin'
                or user.is_superuser
                or user.is_staff
            )
>>>>>>> 36593b3cb7cf5d3f5cdb7eae10c260a3bc6a3cb1
        )
