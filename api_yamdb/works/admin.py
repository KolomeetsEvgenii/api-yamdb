from django.contrib import admin

from .models import Category, Genre, Title


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    """Настройки отображения модели Category в админ-зоне."""

    list_display = ('name', 'slug')
    search_fields = ('name',)
    ordering = ('name',)


@admin.register(Genre)
class GenreAdmin(admin.ModelAdmin):
    """Настройки отображения модели Genre в админ-зоне."""

    list_display = ('name', 'slug')
    search_fields = ('name',)
    ordering = ('name',)


@admin.register(Title)
class TitleAdmin(admin.ModelAdmin):
    """Настройки отображения модели Title в админ-зоне."""

    list_display = ('id', 'name', 'year', 'category')
    search_fields = ('name',)
    list_filter = ('year', 'category', 'genre')
    ordering = ('name',)
    filter_horizontal = ('genre',)
