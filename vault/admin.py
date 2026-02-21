from django.contrib import admin
from .models import UserProfile, Password, Note

@admin.register(UserProfile)
class UserProfileAdmin(admin.ModelAdmin):
    list_display = ['user', 'created_at']
    search_fields = ['user__username', 'user__email']

@admin.register(Password)
class PasswordAdmin(admin.ModelAdmin):
    list_display = ['website', 'username', 'user', 'created_at']
    list_filter = ['created_at', 'user']
    search_fields = ['website', 'username', 'user__username']

@admin.register(Note)
class NoteAdmin(admin.ModelAdmin):
    list_display = ['title', 'category', 'user', 'created_at', 'updated_at']
    list_filter = ['category', 'created_at', 'user']
    search_fields = ['title', 'user__username']
