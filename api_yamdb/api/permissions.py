from rest_framework.permissions import SAFE_METHODS, BasePermission


class IsAdminRoleOrSuperuser(BasePermission):
    """Доступно только пользователям с админ ролью или суперпользователям."""

    def has_permission(self, request, view):
        user = request.user
        return (
            user
            and user.is_authenticated
            and getattr(user, 'is_admin', False)
        )


class IsAdminOrReadOnly(BasePermission):
    """Разрешает чтение всем, изменение только администратору."""

    def has_permission(self, request, view):
        user = request.user
        return (
            request.method in SAFE_METHODS
            or user
            and user.is_authenticated
            and getattr(user, 'is_admin', False)
        )


class IsAuthorModeratorAdminOrReadOnly(BasePermission):
    """Разрешает редактирование только автору, модератору или админу."""

    def has_object_permission(self, request, view, obj):
        user = request.user
        return (
            request.method in SAFE_METHODS
            or (
                user
                and user.is_authenticated
                and (
                    obj.author == user
                    or getattr(user, 'is_moderator', False)
                    or getattr(user, 'is_admin', False)
                )
            )
        )
