from django.db import models

from users.models import UserProfile

class Article(models.Model):
    title = models.CharField(max_length=100)
    content = models.TextField()
    author = models.ForeignKey(UserProfile, on_delete=models.CASCADE, related_name='articles')
    created_at = models.DateField(auto_now_add=True)

    