from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from django.contrib.auth import get_user_model

User = get_user_model()


@admin.register(User)
class CustomUserAdmin(UserAdmin):
    list_display = ('username', 'email', 'is_staff', 'is_superuser', 'role', 'is_banned')
    list_filter = ('is_staff', 'is_superuser', 'role', 'is_banned')
    search_fields = ('username', 'email')

    fieldsets = UserAdmin.fieldsets + (
        ("Custom fields", {
            "fields": ("role", "is_banned")
        }),
    )