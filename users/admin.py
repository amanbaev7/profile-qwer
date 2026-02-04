from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from modeltranslation.admin import TranslationAdmin
from .models import User

@admin.register(User)
class CustomUserAdmin(TranslationAdmin, UserAdmin):
    list_display = ('username', 'email', 'is_staff', 'is_active')

