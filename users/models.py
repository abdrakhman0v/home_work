from django.db import models
from django.db.models import Sum

class UserProfile(models.Model):
    name = models.CharField(max_length=100)
    age = models.PositiveIntegerField()
    email = models.EmailField()

    def __str__(self):
        return self.name

    def get_articles_count(self):
        return self.articles.count()
    
    def get_orders_total_sum(self):
        return self.orders.aggregate(total_sum=Sum('total'))['total_sum'] or 0
    
