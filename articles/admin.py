from django.contrib import admin
from django.contrib.auth import get_user_model
from django.contrib.auth.admin import UserAdmin

from .models import Article, Category, Rating, Bookmark

User = get_user_model()

@admin.register(Article)
class ArticleAdmin(admin.ModelAdmin):
    list_display = ('title', 'author', 'category', 'is_approved', 'created_at')
    list_filter = ('is_approved', 'category', 'created_at')
    search_fields = ('title', 'content', 'author__username')
    list_editable = ('is_approved',)
    ordering = ('-created_at',)

@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ('name', 'slug')
    search_fields = ('name',)
    prepopulated_fields = {"slug": ("name",)}

@admin.register(Rating)
class RatingAdmin(admin.ModelAdmin):
    list_display = ('user', 'article', 'value')
    list_filter = ('value',)
    search_fields = ('user__username', 'article__title')

@admin.register(Bookmark)
class BookmarkAdmin(admin.ModelAdmin):
    list_display = ('user', 'article')
    search_fields = ('user__username', 'article__title')

class CustomUserAdmin(UserAdmin):
    list_display = (
        'username',
        'email',
        'role',
        'is_banned',
        'is_staff',
        'is_superuser'
    )

    list_filter = (
        'role',
        'is_banned',
        'is_staff',
        'is_superuser'
    )
    search_fields = ('username', 'email')

    fieldsets = UserAdmin.fieldsets + (
        ("Custom fields", {
            "fields": ("role", "is_banned")
        }),
    )
