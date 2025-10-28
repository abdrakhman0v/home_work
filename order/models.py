from django.db import models

from users.models import UserProfile

class Order(models.Model):
    user = models.ForeignKey(UserProfile, on_delete=models.CASCADE, related_name='orders')
    total = models.PositiveIntegerField(null=True)
    created_at = models.DateField(auto_now_add=True)
