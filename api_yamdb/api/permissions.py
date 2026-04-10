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
        )
