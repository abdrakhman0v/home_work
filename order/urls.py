from django .urls import path, include

from rest_framework.routers import DefaultRouter

from .views import OrderViewSet, GetMostExpensiveOrders

router = DefaultRouter()
router.register('order', OrderViewSet)

urlpatterns = [
    path('', include(router.urls)),
    path('expensive_orders/', GetMostExpensiveOrders.as_view())
]