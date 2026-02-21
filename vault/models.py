from django.db import models
from django.contrib.auth.models import User
from django.utils import timezone


class UserProfile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='profile')
    master_password_hash = models.CharField(max_length=120, null=True, blank=True)
    created_at = models.DateTimeField(default=timezone.now)

    def __str__(self):
        return f"{self.user.username}'s profile"


class Password(models.Model):
    website = models.CharField(max_length=200)
    username = models.CharField(max_length=100)
    encrypted_password = models.TextField()
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='passwords')
    created_at = models.DateTimeField(default=timezone.now)
    updated_at = models.DateTimeField(auto_now=True)
    strength_score = models.IntegerField(default=0)  # 0-100
    is_breached = models.BooleanField(default=False)
    breach_checked_at = models.DateTimeField(null=True, blank=True)
    is_favorite = models.BooleanField(default=False)
    notes = models.TextField(blank=True, null=True)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return f"{self.website} - {self.username}"


class PasswordHistory(models.Model):
    password = models.ForeignKey(Password, on_delete=models.CASCADE, related_name='history')
    encrypted_password = models.TextField()
    changed_at = models.DateTimeField(default=timezone.now)
    strength_score = models.IntegerField(default=0)

    class Meta:
        ordering = ['-changed_at']

    def __str__(self):
        return f"{self.password.website} - {self.changed_at.strftime('%Y-%m-%d %H:%M')}"


class Note(models.Model):
    title = models.CharField(max_length=200)
    encrypted_content = models.TextField()
    category = models.CharField(max_length=50, default='Personal')
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='notes')
    created_at = models.DateTimeField(default=timezone.now)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['-updated_at']

    def __str__(self):
        return self.title
