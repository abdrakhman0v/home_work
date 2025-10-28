from django.shortcuts import render

from rest_framework.viewsets import ModelViewSet
from rest_framework.filters import OrderingFilter

from .models import Article
from .serializers import ArticleSerializer
from .pagination import ArticlePagination

class ArticleViewSet(ModelViewSet):
    queryset = Article.objects.all()
    serializer_class = ArticleSerializer
    filter_backends = [OrderingFilter]
    ordering_fields = ['title', 'created_at']
    pagination_class = ArticlePagination

    def filter_queryset(self, queryset):
        queryset = super().filter_queryset(queryset)

        author_name = self.request.query_params.get('author')
        date = self.request.query_params.get('date')

        if author_name:
            queryset = queryset.filter(author__name__icontains=author_name)
        if date:
            queryset = queryset.filter(created_at=date)

        return queryset


        
