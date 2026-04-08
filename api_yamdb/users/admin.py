from django.contrib import admin
from django.contrib.auth.admin import UserAdmin

from users.models import CustomUser


@admin.register(CustomUser)
class CustomUserAdmin(UserAdmin):
    list_display = (
        'username',
        'role',
        'email',
        'first_name',
        'last_name',
        'bio',
    )
    list_editable = (
        'role',
        'email',
        'first_name',
        'last_name',
        'bio',
    )
    search_fields = ('username', 'email', 'first_name', 'last_name')
    list_filter = ('role', )
