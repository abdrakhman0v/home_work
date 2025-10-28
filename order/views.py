from django.shortcuts import render

from rest_framework.viewsets import ModelViewSet
from rest_framework.views import APIView
from rest_framework.response import Response

from .models import Order 
from .serializers import OrderSerializer

class OrderViewSet(ModelViewSet):
    queryset = Order.objects.all()
    serializer_class = OrderSerializer

class GetMostExpensiveOrders(APIView):
    def get(self, request):
        orders = Order.objects.order_by('-total')[:5]
        serializer = OrderSerializer(orders, many=True)
        return Response(serializer.data)