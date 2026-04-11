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
                getattr(user, 'is_admin', False)
                or getattr(user, 'is_staff', False)
            )
        )
