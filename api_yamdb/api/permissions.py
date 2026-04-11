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
        )


class IsAuthorModeratorAdminOrReadOnly(BasePermission):
    """Разрешает редактировать объект только автору,
    модератору или администратору."""

    def has_object_permission(self, request, view, obj):
        if request.method in SAFE_METHODS:
            return True

        user = request.user

        return (
            obj.author == user
            or getattr(user, 'is_moderator', False)
            or getattr(user, 'is_admin', False)
        )
