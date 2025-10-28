from django.db import models

class DailyReport(models.Model):
    date = models.DateField(auto_now_add=True)
    count = models.PositiveIntegerField()

    def __str__(self):
        return f"{self.date} {self.count} новых пользователей."
