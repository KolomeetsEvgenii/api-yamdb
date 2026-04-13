from django.contrib import admin
from django.contrib.auth.admin import UserAdmin

from users.models import Account


@admin.register(Account)
class AccountAdmin(UserAdmin):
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
    ordering = ('username',)
    readonly_fields = ('code_created_at', 'code_expires_at')

    fieldsets = (
        (None, {
            'fields': ('username', 'password')
        }),
        ('Personal info', {
            'fields': (
                'first_name', 'last_name', 'email', 'bio',
            )
        }),
        ('Permissions', {
            'fields': (
                'role',
                'is_active',
                'is_staff',
                'is_superuser',
                'groups',
                'user_permissions'
            )
        }),
        ('Confirmation code', {
            'fields': (
                'confirmation_code',
                'code_created_at',
                'code_expires_at'
            ),
            'classes': ('collapse',),
        }),
        ('Important dates', {
            'fields': ('last_login', 'date_joined')
        }),
    )

    add_fieldsets = (
        (None, {
            'classes': ('wide',),
            'fields': ('username', 'email', 'password1', 'password2'),
        }),
    )
