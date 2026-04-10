from rest_framework.permissions import BasePermission

class IsAdminRoleOrSuperuser(BasePermission):
    """Разрешает доступ только пользователям 
    с role='admin' или суперпользователям.
    """

    def has_permission(self, request, view):
        user = request.user
        if not user or not user.is_authenticated:
            return False
        return getattr(user, 'is_admin', False)
