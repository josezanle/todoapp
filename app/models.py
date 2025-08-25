from django.db import models
from django.contrib.auth.models import User

# app/models.py
class Note(models.Model):
    title = models.CharField(max_length=255)
    content = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    owner = models.ForeignKey(User, on_delete=models.CASCADE, related_name='notes')
    is_deleted = models.BooleanField(default=False)  # ← Soft delete

    def __str__(self):
        return f"{self.title} ({self.owner.username})"
