from rest_framework import serializers

from .models import Article

class ArticleSerializer(serializers.ModelSerializer):
    class Meta:
        model = Article
        fields = '__all__'

    summary = serializers.SerializerMethodField()

    def get_summary(self, obj):
        return obj.content[:50]