from django.shortcuts import render
from django.db.models import Avg, Count

from rest_framework import generics
from rest_framework.views import APIView
from rest_framework.response import Response

from .models import UserProfile
from .serializers import UserProfileSerializer, UserArticleCountSerializer, AverageOrderPriceSerializer

class AdultsUsersListView(generics.ListAPIView):
    queryset = UserProfile.objects.all()
    serializer_class = UserProfileSerializer

    def filter_queryset(self, queryset):
        queryset = queryset.filter(age__gt=18).only('name')
        return queryset

class UsersStats(APIView):

    def get(self, request):
        total_users = UserProfile.objects.count()
        average_age = UserProfile.objects.aggregate(avg_age=Avg('age'))['avg_age'] or 0
        active_users = UserProfile.objects.annotate(article_count=Count('articles')).filter(article_count__gt=0).count()

        return Response({
            'total_users':total_users,
            'average_age':average_age,
            'active_users':active_users,
        })
    
class UserMore3Articles(APIView):
    def get(self, request):
        users = UserProfile.objects.annotate(article_count=Count('articles')).filter(article_count__gt=3)
        serializer = UserArticleCountSerializer(users, many=True)
        return Response(serializer.data)
    
class AverageOrderPrice(APIView):
    def get(self, request):
        average_order = UserProfile.objects.annotate(avg_order=Avg('orders__total'))
        serializer = AverageOrderPriceSerializer(average_order, many=True)
        return Response(serializer.data)
    
class GetUsers(APIView):
    def get(self, request):
        users = UserProfile.objects.annotate(article_count=Count('articles'))
        serializer = UserArticleCountSerializer(users, many=True)
        return Response(serializer.data)

    



 
