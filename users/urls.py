from django.urls import path

from .views import AdultsUsersListView, UsersStats, UserMore3Articles, AverageOrderPrice, GetUsers

urlpatterns = [
    path('adults/', AdultsUsersListView.as_view()),
    path('stats/', UsersStats.as_view()),
    path('3-more-articles/', UserMore3Articles.as_view()),
    path('average_order/', AverageOrderPrice.as_view()),
    path('get_users/', GetUsers.as_view())
]