from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import CustomUser


class CustomUserAdmin(UserAdmin):
    model = CustomUser
    list_display = ['email', 'balance_tokens', 'is_premium', 'is_staff']

    fieldsets = UserAdmin.fieldsets + (
        ('Коммерческие данные', {'fields': ('balance_tokens', 'is_premium')}),
    )
    ordering = ['email']


admin.site.register(CustomUser, CustomUserAdmin)