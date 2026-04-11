from rest_framework.permissions import BasePermission, SAFE_METHODS


class IsAuthorModeratorAdminOrReadOnly(BasePermission):
    def has_object_permission(self, request, view, obj):
        if request.method in SAFE_METHODS:
            return True

        user = request.user

        return (
            obj.author == user
            or getattr(user, 'is_moderator', False)
            or getattr(user, 'is_admin', False)
        )


class IsAdminRoleOrSuperuser(BasePermission):
    def has_permission(self, request, view):
        user = request.user
        return user.is_authenticated and getattr(user, 'is_admin', False)


class IsAdminOrReadOnly(BasePermission):
    def has_permission(self, request, view):
        if request.method in SAFE_METHODS:
            return True

        user = request.user
        return (
            user.is_authenticated
            and (
                getattr(user, 'is_admin', False)
                or user.is_superuser
                or user.is_staff
            )
        )
