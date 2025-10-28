from rest_framework import serializers

from .models import UserProfile

class UserProfileSerializer(serializers.ModelSerializer):
    class Meta:
        model = UserProfile
        fields = '__all__'

    article_count = serializers.SerializerMethodField()
    orders_total_sum = serializers.SerializerMethodField()

    def get_article_count(self, obj):
        return obj.get_articles_count()
    
    def get_orders_total_sum(self, obj):
        return obj.get_orders_total_sum()

class UserArticleCountSerializer(serializers.Serializer):
    name = serializers.CharField()
    article_count = serializers.IntegerField()

class AverageOrderPriceSerializer(serializers.Serializer):
    name = serializers.CharField()
    avg_order = serializers.FloatField()


    
    
    
    