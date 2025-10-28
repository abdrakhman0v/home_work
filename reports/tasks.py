from celery import shared_task
from datetime import datetime

from users.models import UserProfile
from .models import DailyReport

@shared_task
def daile_user_report():
    today = datetime.now().date()

    count = UserProfile.objects.filter(date_joined__date=today).count()

    DailyReport.objects.update_or_create(date=today, defaults={'counts':count})

    return f"Отсчет за сегодня {today}. {count} новых пользователей."

# В любом приложении, например reports/tasks.py
from celery import shared_task

@shared_task
def test_task():
    print("Celery работает!")
    return "OK"
